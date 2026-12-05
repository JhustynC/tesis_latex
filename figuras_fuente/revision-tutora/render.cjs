// Usage: node render.cjs <preview-dir>. Requires Playwright and a system Chrome.
const { mkdir } = require('node:fs/promises');
const path = require('node:path');
const { pathToFileURL } = require('node:url');
const { chromium } = require('playwright');

async function render() {
  const preview = path.resolve(process.argv[2]);
  const figures = path.resolve(__dirname, '../../edicion_ucuenca/figuras');
  await mkdir(preview, { recursive: true });
  const browser = await chromium.launch({ channel: 'chrome', headless: true });
  try {
    const page = await browser.newPage({viewport:{width:960,height:600},deviceScaleFactor:2});
    for (const [source, output] of [
      ['arquitectura-por-capas', 'tesis-arquitectura-capas'],
      ['flujo-operativo', 'tesis-proceso'],
    ]) {
      await page.goto(pathToFileURL(path.join(__dirname, `${source}.html`)).href);
      await page.evaluate(() => document.fonts.ready);
      await page.addStyleTag({content:'@page{size:960px 600px;margin:0}html,body,.diagram-container{width:960px;height:600px;margin:0;max-width:none;overflow:visible}svg{width:960px;height:600px;min-width:0}'});
      const overflow = await page.locator('svg text').evaluateAll(items => items.filter(item => {
        const { x, y, width, height } = item.getBBox();
        return x<0 || y<0 || x+width>960 || y+height>600;
      }).map(item => item.textContent));
      if (overflow.length) throw new Error(`Text outside figure: ${overflow.join(', ')}`);
      await page.screenshot({path:path.join(preview,`${output}.png`)});
      await page.pdf({path:path.join(figures,`${output}.pdf`),printBackground:true,preferCSSPageSize:true});
      console.log(output);
    }
  } finally {
    await browser.close();
  }
}

render().catch(error => {console.error(error); process.exitCode=1;});
