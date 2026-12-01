"""Restyle the compact institutional vector figures without redrawing the topology.

Run against the original figures from commit 2caeca3 (not against the outputs).
Requires pdfplumber and pypdf, plus ReportLab and Arial for the three figures
whose corrected flow is now authored directly in diagramas-editoriales.html.
Emits vector PDFs and a single offline SVG gallery.
"""
from __future__ import annotations

import argparse
from collections import defaultdict
from dataclasses import dataclass, field
from html import escape
from pathlib import Path

import pdfplumber
from pypdf import PdfReader, PdfWriter
from pypdf.generic import ByteStringObject, DecodedStreamObject, FloatObject, RectangleObject
from exportar_vistas_arquitectura import revised_sections, export_section


FIGURES = {
    "tesis-metodologia": ("4.1", "Fases metodológicas", "Seis fases agrupadas en fundamentación y diseño, y construcción y evaluación."),
    "tesis-arquitectura-capas": ("5.1", "Arquitectura de ReqLab por capas", "Capas del prototipo y su conexión con servicios externos."),
    "tesis-orquestacion": ("5.2", "Secuencia de generación y control", "Intervención del orquestador, los agentes de RF, RNF y HU y el control."),
    "tesis-trazabilidad": ("5.3", "Información y trazabilidad", "De los documentos y decisiones confirmadas a la revisión y el historial de los artefactos."),
    "tesis-proceso": ("6.1", "Proceso de transformación", "Doce pasos de preparación contextual, transformación automática, control humano y entrega."),
    "tesis-detalle-web": ("B.1", "Vista de la interfaz web", "Interacción del analista con las etapas de ReqLab y la API."),
    "tesis-detalle-api": ("B.2", "Vista de la capa API", "Responsabilidades de FastAPI y conexión con la capa de aplicación."),
    "tesis-detalle-servicios": ("B.3", "Vista de aplicación y orquestación", "Herramientas, agentes, contratos y controles coordinados desde la aplicación."),
    "tesis-detalle-persistencia": ("B.4", "Vista de persistencia", "Separación de estado transaccional, índice vectorial y archivos."),
    "tesis-arquitectura-integral": ("B.5", "Vista integral de la arquitectura", "Recorrido por la interfaz, la API, la coordinación, los agentes y los servicios de ReqLab."),
}
PAPER = "#f5f5f5"
INK = "#2d3142"
MUTED = "#414e66"
CORAL = "#a84120"
OLD_ZONE_STROKE = "#a7b7c1"
OLD_CORAL_BOX = "#f6ece2"
# Taller rows let the typography breathe without reducing it on the A4 page.
HEIGHT_FACTOR = {"4.1":1.16,"5.1":1.10,"5.2":1.07,"5.3":1.12,"6.1":1.14,
                 "B.1":1.13,"B.2":1.10,"B.3":1.09,"B.4":1.16,"B.5":1.12}
ACCENT_STROKE = "#eb6c36"
PALETTE = {
    "#1f2d3b": INK, "#405768": MUTED, "#567080": "#4f5d75",
    "#a65a35": CORAL, "#a7b7c1": "#a1a3ad",
    "#f0f4f7": "#ececec", "#eaf2f7": "#ffffff", "#edf4ef": "#ffffff",
    "#f6ece2": "#fce9e0", "#f6f8fa": "#f5f5f5", "#fbfcfd": "#ffffff",
}


def color(args):
    return "#" + "".join(f"{round(float(x) * 255):02x}" for x in args)


def rgb(code):
    return [FloatObject(int(code[i:i+2], 16) / 255) for i in (1, 3, 5)]


def fmt(n):
    return f"{float(n):.4f}".rstrip("0").rstrip(".") or "0"


@dataclass
class Run:
    text: str
    raw: bytes
    width: float
    x: float = 0
    y: float = 0


@dataclass
class Text:
    index: int
    matrix: int
    text: str
    bold: bool
    x: float
    y: float
    width: float
    ymin: float
    ymax: float
    size: float
    fill: str
    show: int
    raw: bytes
    widths: list
    runs: list[Run] = field(default_factory=list)
    box: int | None = None
    scale: float = 1.0
    nx: float = 0
    ny: float = 0


@dataclass
class Shape:
    index: int
    mode: bytes
    path: list
    fill: str
    stroke: str
    width: float
    dash: list
    color_index: int

    @property
    def box(self):
        points = [(q[i], q[i+1]) for _, q in self.path for i in range(0,len(q),2)]
        return (min(p[0] for p in points), min(p[1] for p in points),
                max(p[0] for p in points), max(p[1] for p in points))


def get_layout(ops, chars):
    shapes, texts, path = [], [], []
    matrix_idx = font_idx = fill_idx = stroke_idx = -1
    weight, dash = 1., []
    cursor = 0
    for idx, (a, op) in enumerate(ops):
        if op == b"RG": stroke_idx = idx
        if op == b"rg": fill_idx = idx
        if op == b"w": weight = float(a[0])
        if op == b"d": dash = [float(v) for v in a[0]]
        if op == b"n": path = []
        if op in (b"m", b"l", b"c", b"h"): path.append((op.decode().upper(), list(map(float,a))))
        if op in (b"B*", b"f*", b"S"):
            shapes.append(Shape(idx, op, path, color(ops[fill_idx][0]),
                                color(ops[stroke_idx][0]), weight, dash, stroke_idx))
            path = []
        if op == b"Tm": matrix_idx = idx
        if op == b"Tf": font_idx = idx
        if op == b"Tj":
            n = len(a[0].original_bytes)
            row = chars[cursor:cursor+n]
            cursor += n
            x,y = map(float,ops[matrix_idx][0][-2:])
            assert abs(row[0]["x0"]-x)<.05
            size = float(ops[font_idx][0][1])
            texts.append(Text(font_idx,matrix_idx,"".join(c["text"] for c in row),
                              "Bold" in row[0]["fontname"],x,y,max(c["x1"] for c in row)-x,
                              min(c["y0"] for c in row),max(c["y1"] for c in row),size,color(ops[fill_idx][0]),
                              idx,a[0].original_bytes,[c["x1"]-c["x0"] for c in row]))
    assert cursor == len(chars)
    return shapes,texts


def wrap(t, room, scale):
    """Wrap only at spaces in the embedded font encoding."""
    if t.width * scale <= room:
        return [Run(t.text,t.raw,t.width)]
    spaces=[i for i,c in enumerate(t.text) if c==" "]
    if not spaces:
        return [Run(t.text,t.raw,t.width)]
    options=[]
    for s in spaces:
        a,b=sum(t.widths[:s]),sum(t.widths[s+1:])
        if max(a,b)*scale<=room:
            options.append((abs(a-b),s,a,b))
    if not options:
        return [Run(t.text,t.raw,t.width)]
    _,s,a,b=min(options)
    return [Run(t.text[:s],t.raw[:s],a),Run(t.text[s+1:],t.raw[s+1:],b)]


def fit_text(texts, shapes, crop, stretch):
    groups = defaultdict(list)
    for t in texts:
        hits=[]
        for i, shape in enumerate(shapes):
            if shape.mode != b"B*": continue
            l,b,r,h=shape.box
            if l-.2<=t.x and t.x+t.width<=r+.55 and b-.7<=t.ymin and t.ymax<=h+.6:
                hits.append(((r-l)*(h-b), i))
        t.box=min(hits)[1] if hits else None
        groups[t.box].append(t)
    for s in shapes:
        s.path=[(op,[v*stretch if i%2 else v for i,v in enumerate(args)]) for op,args in s.path]
    for t in texts:
        delta=t.y*(stretch-1)
        t.y+=delta
        t.ymin+=delta
        t.ymax+=delta
    for idx, group in groups.items():
        l,b,r,h = crop if idx is None else shapes[idx].box
        is_core=any(t.text=="NÚCLEO REQLAB" for t in group)
        zone=idx is None or shapes[idx].stroke==OLD_ZONE_STROKE or is_core
        if zone:
            for t in group:
                t.nx=t.x
                t.ny=t.y
                if t.text=="SERVICIOS EXTERNOS" and r-l<120:
                    t.scale=1.22
                    t.runs=wrap(t,r-l-20,t.scale)
                    for i,run in enumerate(t.runs):
                        run.x=(l+r-run.width*t.scale)/2
                        run.y=t.y+2-i*12
                    continue
                if t.bold and idx is not None:
                    if abs(t.x+t.width/2-(l+r)/2) <= 2:
                        t.nx=max(l+4,(l+r-t.width*1.12)/2)
                    else:
                        t.nx=l+10   # Shared title grid; leave side labels on their original rail.
                t.scale=min(1.12,(r-3-t.nx)/t.width)
                if t.text=="RUTAS Y VALIDACIÓN DE ENTRADAS":
                    t.scale=min(t.scale,(214-t.nx)/t.width)
                if t.text in {"Consultar fragmentos","Validar artefactos","Intercambio HTTP"}:
                    t.nx=max(t.nx,235.0)  # Clearance to the vertical connector at x=224.
                t.runs=[Run(t.text,t.raw,t.width,t.nx,t.ny)]
            continue

        if any(t.text=="Servicios LLM" for t in group):
            rules=[s.box[1] for s in shapes if s.mode==b"S"
                   and l<s.box[0]<s.box[2]<r and b<s.box[1]==s.box[3]<h]
            divider,=rules
            # Fit two independent stacks so no label hits the divider.
            for low,high in ((b,divider),(divider,h)):
                stack=[]
                for t in sorted(group,key=lambda item:-item.y):
                    if not low<t.y<high: continue
                    t.scale=1.12
                    t.runs=wrap(t,r-l-14,t.scale)
                    t.scale=min(t.scale,(r-l-14)/max(run.width for run in t.runs))
                    stack.extend((t,run,(t.ymax-t.ymin)*t.scale) for run in t.runs)
                leading=1.5
                total=sum(size for _,_,size in stack)+leading*(len(stack)-1)
                assert total<=high-low-7.5
                top=(high+low+total)/2
                for t,run,height in stack:
                    run.x=(l+r-run.width*t.scale)/2
                    run.y=top-(t.ymax-t.y)*t.scale
                    top-=height+leading
            continue

        # Numbered cards and prose blocks share a left edge. Center the other boxes.
        numbered=any(len(t.text)==2 and t.text.isdigit() for t in group)
        aligned=numbered or (
            len(group)>1 and max(t.x for t in group)-min(t.x for t in group)<.25)
        group.sort(key=lambda t:-t.y)
        padding=5.5 if r-l<60 else 7
        room=r-l-2*padding
        for factor in (1.,.98,.96,.94,.92,.90,.88):
            lines=[]
            for t in group:
                t.scale=min(1.17,max(1.08,10.9/t.size))*factor
                t.runs=wrap(t,room,t.scale)
                t.scale=min(t.scale,room/max(run.width for run in t.runs))
                for run in t.runs:
                    lines.append((t,run))
            leading=1.30
            heights=[(t.ymax-t.ymin)*t.scale for t,_ in lines]
            total=sum(heights)+leading*(len(lines)-1)
            if total<=h-b-7.5: break
        if total>h-b-7.5:
            detail=", ".join(t.text for t in group)
            raise ValueError(f"Not enough vertical space: {detail}")
        top=h-min(6,(h-b-total)/2) if numbered else (b+h+total)/2
        for (t,run),line_height in zip(lines,heights):
            run.x=l+padding if aligned else (l+r-run.width*t.scale)/2
            run.y=top-(t.ymax-t.y)*t.scale
            top-=line_height+leading

    # Verify ink clearance against borders and the real segments of connectors.
    for t in texts:
        for run in t.runs:
            r0,r1=run.x,run.x+run.width*t.scale
            low=run.y+(t.ymin-t.y)*t.scale
            high=run.y+(t.ymax-t.y)*t.scale
            if t.box is not None:
                box=shapes[t.box]
                l,b,r,h=box.box
                if box.stroke!=OLD_ZONE_STROKE and t.text!="NÚCLEO REQLAB":
                    assert min(r0-l,r-r1)>=(5.45 if r-l<60 else 6.95), (run.text,"horizontal margins")
                    assert min(low-b,h-high)>=3.7, (run.text,"vertical margins")
            for connector in shapes:
                if connector.mode!=b"S":
                    continue
                last=None
                for op,coord in connector.path:
                    if op=="M": last=coord
                    if op=="L" and last:
                        x,y=last
                        u,v=coord
                        half=connector.width/2
                        if max(min(x,u)-r1,r0-max(x,u),min(y,v)-high,low-max(y,v)) < half:
                            raise ValueError(f"Label touches a connector: {run.text}")
                        last=coord


def render(p, figure, target):
    source=PdfReader(p)
    page=source.pages[0]
    ops=page.get_contents().operations
    with pdfplumber.open(p) as doc:
        shapes,texts=get_layout(ops,doc.pages[0].chars)
        old_text=doc.pages[0].extract_text()
    stretch=HEIGHT_FACTOR[figure[0]]
    W,H=float(page.mediabox.width),float(page.mediabox.height)*stretch
    boxes=[s.box for s in shapes]
    # Keep a slim paper margin, but never crop a connector, legend or label.
    bounds=(min([q[0] for q in boxes]+[t.x for t in texts]),
            min([q[1] for q in boxes]+[t.ymin for t in texts]),
            max([q[2] for q in boxes]+[t.x+t.width for t in texts]),
            max([q[3] for q in boxes]+[t.ymax for t in texts]))
    crop=(max(0,bounds[0]-4),max(0,bounds[1]*stretch-4),min(W,bounds[2]+4),min(H,bounds[3]*stretch+4))
    fit_text(texts,shapes,crop,stretch)
    mapped=[]
    for a,op in ops:
        if op in (b'RG',b'rg'): a=rgb(PALETTE.get(color(a),color(a)))
        elif op in (b"m",b"l",b"c"):
            a=[FloatObject(float(v)*stretch) if i%2 else v for i,v in enumerate(a)]
        else: a=list(a)
        mapped.append((a,op))
    # Each highlighted card gets the original palette's warmer border.
    for s in shapes:
        if s.mode==b"B*" and s.fill==OLD_CORAL_BOX:
            mapped[s.color_index]=(rgb(ACCENT_STROKE),b"RG")
    additional={}
    for t in texts:
        first,*remaining=t.runs
        mapped[t.index][0][1]=FloatObject(t.size*t.scale)
        mapped[t.matrix][0][-2:]=[FloatObject(first.x),FloatObject(first.y)]
        mapped[t.show]=([ByteStringObject(first.raw)],b"Tj")
        additional[t.show]=[
            cmd for run in remaining for cmd in
            (([FloatObject(v) for v in (1,0,0,1,run.x,run.y)],b"Tm"),([ByteStringObject(run.raw)],b"Tj"))
        ]
    mapped=[cmd for i,original in enumerate(mapped) for cmd in (original,*additional.get(i,[]))]
    stream=page.get_contents()
    stream.operations=[([],b"q"),(rgb(PAPER),b"rg"),
                       ([FloatObject(v) for v in (0,0,W,H)],b"re"),([],b"f"),([],b"Q")]+mapped
    newstream=DecodedStreamObject()
    newstream.set_data(stream.get_data())
    out=PdfWriter()
    current=out.add_page(page)
    current.replace_contents(newstream)
    current.cropbox=RectangleObject(crop)
    current.mediabox=RectangleObject(crop)
    out.write(target)
    # Every text run, connector and rounded shape remains; fonts stay selectable.
    new=PdfReader(target).pages[0].get_contents().operations
    words=lambda seq: b"".join(a[0].original_bytes for a,op in seq if op==b"Tj").replace(b" ",b"")
    assert words(new)==words(ops)
    assert [op for _,op in new if op in (b"m",b"l",b"c",b"h",b"S",b"B*",b"f*")]==[
        op for _,op in ops if op in (b"m",b"l",b"c",b"h",b"S",b"B*",b"f*")]
    with pdfplumber.open(target) as check:
        assert len(check.pages[0].chars)==sum(len(run.text) for t in texts for run in t.runs)
        assert set(check.pages[0].extract_text().split())==set(old_text.split())
    number,title,desc=figure
    slug=p.stem
    svg=[f'<svg role="img" aria-labelledby="{slug}-title {slug}-desc" style="min-width:{fmt(crop[2]-crop[0])}px" viewBox="{fmt(crop[0])} {fmt(H-crop[3])} {fmt(crop[2]-crop[0])} {fmt(crop[3]-crop[1])}">',
         f'<title id="{slug}-title">{escape(title)}</title><desc id="{slug}-desc">{escape(desc)}</desc>',
         f'<rect x="{fmt(crop[0])}" y="{fmt(H-crop[3])}" width="{fmt(crop[2]-crop[0])}" height="{fmt(crop[3]-crop[1])}" fill="{PAPER}"/>']
    # Draw geometry from the original coordinates and preserve its drawing order.
    for item in sorted(shapes+texts,key=lambda k:k.index):
        if isinstance(item,Text):
            for run in item.runs:
                svg.append(f'<text x="{fmt(run.x)}" y="{fmt(H-run.y)}" font-size="{fmt(item.size*item.scale)}" font-weight="{700 if item.bold else 400}" fill="{PALETTE.get(item.fill,item.fill)}">{escape(run.text)}</text>')
        else:
            path=" ".join(op+" ".join(fmt(H-v if j%2 else v) for j,v in enumerate(a)) for op,a in item.path)
            fill="none" if item.mode==b"S" else PALETTE.get(item.fill,item.fill)
            border="none" if item.mode==b"f*" else ACCENT_STROKE if item.fill==OLD_CORAL_BOX else PALETTE.get(item.stroke,item.stroke)
            dash=' stroke-dasharray="'+" ".join(map(fmt,item.dash))+'"' if item.dash else ""
            svg.append(f'<path d="{path}" fill="{fill}" stroke="{border}" stroke-width="{fmt(item.width)}" stroke-linecap="round" stroke-linejoin="round"{dash}/>')
    svg.append("</svg>")
    if number=="B.5":
        old_print_width=min(700.5*.86,452.97*.72*W/(H/stretch))
        new_print_width=min(700.5*.90,452.97*.746*(crop[2]-crop[0])/(crop[3]-crop[1]))
    else:
        old_print_width=new_print_width=452.97*.97
    old=[t.size*old_print_width/W for t in texts]
    new=[t.size*t.scale*new_print_width/(crop[2]-crop[0]) for t in texts]
    ratios=[100*(v/u-1) for u,v in zip(old,new)]
    print(f"{number}: {len(texts)} rótulos; tamaño menor {min(old):.2f}→{min(new):.2f} pt; aumento máximo {max(ratios):.1f} %")
    return f'<section><h2>{number} · {escape(title)}</h2><div class="diagram-container">'+"\n".join(svg)+"</div></section>"


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source",type=Path)
    parser.add_argument("output",type=Path)
    a=parser.parse_args()
    a.output.mkdir(parents=True,exist_ok=True)
    revised=revised_sections()
    sections=[]
    for slug,data in FIGURES.items():
        target=a.output/(slug+".pdf")
        if slug in revised:
            export_section(revised[slug],target)
            sections.append(revised[slug])
        else:
            sections.append(render(a.source/(slug+".pdf"),data,target))
    (a.output/"diagramas-editoriales.html").write_text(
        '<!doctype html><html lang="es"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Diagramas de ReqLab</title><style>body{background:#f5f5f5;color:#2d3142;font:16px Arial,sans-serif;margin:0}'
        'main{max-width:760px;margin:2rem auto;padding:0 1rem}h1{font:2.2rem Georgia,serif}h2{font:1.25rem Georgia,serif}'
        'section{margin-block:2rem}.diagram-container{overflow-x:auto}svg{display:block;width:100%;font-family:Arial,sans-serif}</style>'
        '<main><h1>Diagramas de ReqLab</h1><p>Figuras de la tesis en formato compacto y con la paleta editorial original.</p>'
        +'\n'.join(sections)+'</main></html>',encoding="utf-8")


if __name__=="__main__":
    main()
