// Usage: node capturar-sigsat.cjs <Angular browser build> <output dir> <T1 evidence dir>.
// Restores the view of T1 in the current Angular frontend from local, read-only records.
const assert = require('node:assert/strict');
const { createServer } = require('node:http');
const fs = require('node:fs/promises');
const path = require('node:path');
const { chromium } = require('playwright');

const [build, out, evidence] = process.argv.slice(2).map(p => path.resolve(p));
const openJson = async file => JSON.parse((await fs.readFile(path.join(evidence, file), 'utf8')).replace(/^\uFEFF/, ''));
const parse = (value, fallback) => value == null ? fallback : typeof value === 'string' ? JSON.parse(value) : value;
const types = {'.js':'text/javascript','.css':'text/css','.html':'text/html','.svg':'image/svg+xml','.png':'image/png','.ico':'image/x-icon'};

async function capture() {
  const archive = await openJson('snapshot_proyecto_solo_lectura.json');
  const t1 = await openJson('T1_original_sin_edicion.json');
  assert.equal(archive.projects.length, 1);
  assert.equal(archive.sources.length, 16);
  const archived = archive.projects[0];
  const projectId = archived.id;
  const sources = archive.sources.map(({ stored_path, ...safe }) => safe);
  const artifacts = t1.map(({ artifact_id, ...item }) => {
    const record = archive.artifacts.find(row => row.artifact_key === artifact_id);
    assert.equal(record.title, item.title);
    assert.equal(record.description, item.description);
    assert.deepEqual(parse(record.source_fragments_json, []), item.source_fragments);
    return {...item, artifact_key:artifact_id, id:record.id, project_id:projectId,
      created_at:record.created_at, updated_at:record.updated_at, validation:parse(record.validation_json,{})};
  });
  const counts = Object.fromEntries(['RF','RNF','HU'].map(type => [type, artifacts.filter(a => a.artifact_type === type).length]));
  assert.deepEqual(counts, { RF:24, RNF:19, HU:20 });
  const project = {...archived, name:'SIGSAT', source_count:sources.length,
    fragment_count:archive.fragments.length, artifact_count:artifacts.length};
  const questions = archive.definition_questions.map(({ evidence_json, ...q }) => ({...q,evidence:parse(evidence_json,[])}));
  const runJson = row => ({...row,parameters:parse(row.parameters_json,{})});
  const run = runJson(archive.runs.find(r => r.agent_id === 'orchestrator.main' && r.status === 'completed'));
  assert.deepEqual(run.parameters.metrics.generated_counts,counts);
  const definitionRun = runJson(archive.runs.find(r => r.phase === 'definition' && r.status === 'completed'));
  const latestValidation = [...archive.validation_reports].sort((a,b)=>b.created_at.localeCompare(a.created_at))[0];
  const fragments = archive.fragments.map(({ metadata_json, ...f }) => {
    const source = sources.find(s => s.id === f.source_id);
    return {...f,source_code:source?.source_code ?? 'USR-DEF',source_name:source?.original_name ?? 'Decisión confirmada',metadata:parse(metadata_json,{})};
  });
  const id = 'SRC-003-F006';
  assert.ok(artifacts.find(a => a.artifact_key === 'RF-007').source_fragments.includes(id));
  const fragment = fragments.find(f => f.fragment_key === id);
  assert.ok(fragment.text.includes('acordamos una ventana con el contacto'));
  const mock = {'':project,sources,artifacts,'definition/questions':questions,
    validation:{report:parse(latestValidation.report_json,null),created_at:latestValidation.created_at},
    'runs/latest':{run},'definition/run/latest':{run:definitionRun},
    'token-usage':{ total_tokens:run.parameters.metrics.total_tokens, by_phase:{}, unreported_runs:0, scope:'generation' }};

  await fs.mkdir(out,{recursive:true});
  const server = createServer(async (req,res) => {
    const pathname = new URL(req.url, 'http://localhost').pathname;
    if (pathname.startsWith('/api/')) { res.writeHead(500).end(); return; }
    const leaf = path.basename(pathname);
    const target = path.join(build,path.extname(leaf) ? leaf : 'index.html');
    try { const file=await fs.readFile(target); res.writeHead(200,{'Content-Type':types[path.extname(target)] || 'application/octet-stream'}).end(file); }
    catch { res.writeHead(404).end(); }
  });
  await new Promise(resolve => server.listen(0,'127.0.0.1',resolve));
  const address = 'http://127.0.0.1:' + server.address().port;
  let browser;
  try {
    browser = await chromium.launch({channel:'msedge',headless:true});
    const page = await browser.newPage({viewport:{width:1220,height:870},deviceScaleFactor:3,reducedMotion:'reduce'});
    const missing = [];
    const errors = [];
    page.on('pageerror',error=>errors.push(error.message));
    await page.route('**/*',route => {
      const req = route.request();
      const url = new URL(req.url());
      if (url.origin !== address) return route.abort();
      if (!url.pathname.startsWith('/api/')) return route.continue();
      assert.equal(req.method(),'GET');
      const key = url.pathname.split('/').slice(4).join('/');
      if (key.startsWith('fragments/')) {
        const match = fragments.find(f=>f.fragment_key === decodeURIComponent(key.slice('fragments/'.length)));
        if (match) return route.fulfill({json:match});
      }
      if (key.startsWith('artifacts/') && key.endsWith('/versions')) return route.fulfill({json:[]});
      if (Object.hasOwn(mock,key)) return route.fulfill({json:mock[key]});
      missing.push(key); return route.fulfill({status:404,json:{}});
    });
    const go = async (phase,suffix='') => {
      await page.goto(`${address}/projects/${projectId}/${phase}${suffix}`);
      await page.getByText('SIGSAT',{exact:true}).first().waitFor();
      await page.evaluate(()=>document.fonts.ready);
      assert.equal(await page.locator('html').getAttribute('data-theme'),'light');
    };
    const image = name=>path.join(out,`reqlab-${name}.png`);
    const shot = (locator,name,style) => locator.screenshot({path:image(name),animations:'disabled',style});

    await go('definition');
    const q = questions.find(x=>x.question_key==='DEF-DYN-003');
    const field = page.locator('#DEF-DYN-003');
    assert.equal(await field.inputValue(),q.answer);
    const card = page.locator('.clarification-card').filter({has:field});
    await shot(card,'definicion-formulario','.clarification-card {scroll-margin-block:26px}');
    await shot(page.locator('.sticky-actions').first(),'definicion-confirmada');

    await go('review','?tab=trace');
    const table = page.locator('.review-stage .table-wrap').first();
    const row = table.locator('tbody > tr').filter({has:page.getByRole('button',{name:'RF-007',exact:true})}).first();
    const citation = row.getByRole('button',{name:id,exact:true}).first();
    await citation.waitFor();
    await page.screenshot({path:image('interfaz-completa'),animations:'disabled'});
    await row.evaluate(el=>el.dataset.capture='trace');
    await citation.evaluate(el=>el.dataset.capture='cite');
    await shot(table,'trazabilidad',`.review-stage .table-wrap tbody tr:not([data-capture="trace"]),.review-stage .table-wrap th:nth-child(n+3),.review-stage .table-wrap td:nth-child(n+3){display:none}.review-stage .table-wrap{max-width:365px}.review-stage .table-wrap th,.review-stage .table-wrap td{font-size:15px}.review-stage .table-wrap button{font-size:13px}[data-capture="cite"]{outline:2px solid #a33d1f;outline-offset:2px}`);
    await citation.click();
    const panel = page.locator('.results-panel');
    const label = panel.locator('.evidence-label').getByText(id,{exact:true});
    await label.waitFor();
    assert.equal((await panel.locator('.evidence').textContent()).trim(),fragment.text.trim());
    await label.evaluate(el=>el.style.cssText='outline:2px solid #a33d1f;outline-offset:3px;width:fit-content');
    await page.locator('.workspace').evaluate(el=>el.style.setProperty('--results-width','440px'));
    const box = await panel.boundingBox();
    const text = await panel.locator('.evidence').boundingBox();
    assert.ok(text.y+text.height+12<870);
    await page.screenshot({path:image('fragmento'),clip:{x:box.x,y:box.y,width:box.width,height:text.y+text.height+12-box.y},animations:'disabled'});

    await go('sources');
    const sourcesPanel = await page.locator('.main-panel').boundingBox();
    const lastVisibleSource = await page.locator('.main-panel .file-row').nth(5).boundingBox();
    await page.screenshot({path:image('fuentes'),clip:{x:sourcesPanel.x,y:sourcesPanel.y,width:sourcesPanel.width,height:lastVisibleSource.y+lastVisibleSource.height+5-sourcesPanel.y},animations:'disabled'});
    await go('generation');
    await shot(page.locator('.generation-summary'),'generacion');
    await go('export');
    const heading = await page.getByText('Formato de entrega',{exact:true}).boundingBox();
    const lastFormat = await page.locator('.export-stage .format-card').last().boundingBox();
    await page.screenshot({path:image('exportacion'),clip:{x:lastFormat.x-8,y:heading.y-8,width:lastFormat.width+16,height:lastFormat.y+lastFormat.height-heading.y+16},animations:'disabled'});
    assert.deepEqual(missing,[]);
    assert.deepEqual(errors,[]);
    console.log(`SIGSAT: ${sources.length} fuentes / ${fragments.length} fragmentos / ${artifacts.length} artefactos; solo lectura.`);
  } finally {
    await browser?.close();
    server.close();
  }
}

capture().catch(error=>{console.error(error);process.exitCode=1;});
