"""Export the three revised vector figures from the canonical offline HTML gallery.

    python exportar_vistas_arquitectura.py ../edicion_ucuenca/figuras

Dependencies: ReportLab and Arial (on non-Windows hosts, pass --fonts with a
directory containing arial.ttf and arialbd.ttf). Coordinates are in PDF points.
"""
import argparse
import os
import re
from pathlib import Path
from xml.etree import ElementTree

from reportlab.graphics import renderPDF
from reportlab.graphics.shapes import Drawing
from reportlab.graphics.svgpath import SvgPath
from reportlab.lib.colors import HexColor
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas


REVISED = ("tesis-orquestacion", "tesis-detalle-servicios", "tesis-arquitectura-integral")
GALLERY = Path(__file__).with_name("diagramas-editoriales.html")


def revised_sections():
    sections = re.findall(r"<section>.*?</section>", GALLERY.read_text(encoding="utf-8"), re.S)
    by_slug = {}
    for slug in REVISED:
        section, = (s for s in sections if f'id="{slug}-title"' in s)
        by_slug[slug] = section
    return by_slug


def export_section(section, target, fonts=None):
    fonts = fonts or Path(os.getenv("WINDIR", "C:/Windows")) / "Fonts"
    for key, file in [("Arial", "arial.ttf"), ("Arial-Bold", "arialbd.ttf")]:
        if key not in pdfmetrics.getRegisteredFontNames():
            pdfmetrics.registerFont(TTFont(key, str(fonts / file)))
    svg = ElementTree.fromstring(re.search(r"<svg\b.*?</svg>", section, re.S).group())
    x0, y0, w, h = map(float, svg.attrib["viewBox"].split())
    pdf = canvas.Canvas(str(target), pagesize=(w, h), invariant=True)
    pdf.setTitle(svg.findtext("title"))
    pdf.setSubject(svg.findtext("desc"))
    pdf.translate(-x0, h+y0)
    for el in svg:
        a = el.attrib
        if el.tag in {"title", "desc"}:
            continue
        if el.tag == "rect":
            x, y, width, height = map(float, (a[k] for k in ("x","y","width","height")))
            pdf.setFillColor(HexColor(a["fill"]))
            pdf.rect(x, -y-height, width, height, fill=1, stroke=0)
        elif el.tag == "text":
            pdf.setFillColor(HexColor(a["fill"]))
            pdf.setFont("Arial-Bold" if a["font-weight"] == "700" else "Arial", float(a["font-size"]))
            draw = pdf.drawCentredString if a.get("text-anchor") == "middle" else pdf.drawString
            draw(float(a["x"]), -float(a["y"]), el.text)
        elif el.tag == "path":
            color = lambda s: None if s == "none" else HexColor(s)
            shape = SvgPath(a["d"], fillColor=color(a["fill"]), strokeColor=color(a["stroke"]),
                            strokeWidth=float(a["stroke-width"]), strokeLineCap=1, strokeLineJoin=1,
                            strokeDashArray=list(map(float,a.get("stroke-dasharray","").split())))
            drawing = Drawing(w, h)
            drawing.add(shape)
            pdf.saveState()
            pdf.scale(1, -1)
            renderPDF.draw(drawing, pdf, 0, 0)
            pdf.restoreState()
        else:
            raise ValueError(f"Unsupported geometry: {el.tag}")
    pdf.showPage()
    pdf.save()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path)
    parser.add_argument("--fonts", type=Path)
    parser.add_argument("--figure", action="append", choices=REVISED, help="Export only the selected figure(s).")
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    sections = revised_sections()
    for name in args.figure or REVISED:
        export_section(sections[name], args.output / (name+".pdf"), args.fonts)
