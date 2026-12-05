"""Produce el DOCX y el PDF de PROY con Microsoft Word en Windows."""
from __future__ import annotations

import html
import re
import tempfile
import zipfile
from io import BytesIO
from pathlib import Path

from PIL import Image
from win32com.client import DispatchEx

ROOT = Path(__file__).resolve().parents[2]
DELIVERABLES = ROOT / "entregables"
STEM = "PROY_Proyecto_Final"
TOC_MARKER = "INDICEAUTOMATICOKAISEN"
WIDTHS = {
    "2": (31, 23, 23, 23), "2A": (12, 14, 13, 21, 17, 23),
    "3": (38, 10, 17, 17, 18), "6": (43, 19, 19, 19),
    "7": (22, 13, 13, 13, 13, 13, 13),
    "8": (26, 8, 16, 9, 8, 10, 11, 12),
    "9": (35, 17, 11, 11, 11, 15),
    "10": (11, 39, 6, 6, 15, 23), "10A": (20, 23, 23, 34),
    "11": (28, 14.4, 14.4, 14.4, 14.4, 14.4),
    "12": (15, 25, 12, 22, 26),
    "13": (7, 13, 15, 13, 11, 16, 12.5, 12.5),
}
FONT = "Arial"
STYLE = """
@page {size:595.3pt 841.9pt; margin:47pt 49pt 45pt 49pt}
body,h1,h2,h3,p,table,td,th,li {font-family:Arial; font-size:11pt;}
body {color:#191919}
p {margin:0 0 6pt; line-height:13pt}
h1,h2,h3 {font-weight:bold; margin:10pt 0 5pt; page-break-after:avoid; color:#17334d}
h1 {margin-top:0}
p.title {text-align:center; font-weight:bold; margin:16pt 0 8pt}
p.center {text-align:center}
p.cap {page-break-after:avoid; margin:9pt 0 4pt}
p.pic {text-align:center; margin:2pt 0 3pt}
table {border-collapse:collapse; width:100%; margin-bottom:6pt}
td,th {border:0.5pt solid #a5b2bf; padding:3pt 4pt; line-height:12pt; vertical-align:top}
th {background-color:#e3ecf4; text-align:left}
tr {page-break-inside:avoid}
ol {margin-top:0; margin-bottom:5pt}
li {margin-bottom:4pt}
"""

def inline(value: str) -> str:
    value = html.escape(value.replace(chr(96), "").replace(r"\*", "*"))
    value = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", value)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", value)

def image_data(match: re.Match[str]) -> tuple[Path, str, float, float]:
    alt, rel = match.groups()
    source = DELIVERABLES / rel
    if source.suffix.lower() == ".svg":
        # Las dimensiones provienen de la vista de compatibilidad del mismo SVG.
        with zipfile.ZipFile(DELIVERABLES / "APF Word/APF2_Avance_Proyecto_Final_2.docx") as origin:
            assert source.read_bytes() == origin.read("word/media/image6.svg")
            size_source = BytesIO(origin.read("word/media/image5.png"))
    else:
        size_source = source
    with Image.open(size_source) as picture:
        width, height = picture.size
    max_width, max_height = (210, 110) if source.stem == "logotipo" else (655, 825)
    scale = min(max_width / width, max_height / height)
    return source, alt, width * scale * 0.75, height * scale * 0.75

def render_html(source: str):
    output = ['<!doctype html><html lang="es-PE"><head><meta charset="utf-8">',
              f"<style>{STYLE}</style></head><body>"]
    blocks = re.split(r"\n[ \t]*\n", source.strip())
    section = ""
    table_number = ""
    pictures = []
    columns = []
    for block in blocks:
        block = block.strip()
        if block.startswith("# ") or block == "---" or block == "## Carátula":
            continue
        if block == "## Índice":
            section = "index"
            output.append(f'<p class="title" style="page-break-before:always">Índice</p><p>{TOC_MARKER}</p>')
            continue
        if block.startswith("## "):
            section = "body"
            title = inline(block[3:])
            chapter = re.match(r"(\d+)\.", block[3:])
            separate = chapter and chapter[1] in {"1", "10", "11"}
            page_break = ' style="page-break-before:always"' if separate else ""
            output.append(f"<h1{page_break}>{title}</h1>")
            continue
        if section == "index":
            continue
        if block.startswith("### "):
            output.append(f"<h2>{inline(block[4:])}</h2>")
        elif block.startswith("|"):
            rows = [[c.strip() for c in line.strip().strip("|").split("|")] for line in block.splitlines()]
            weights = WIDTHS.get(table_number, (100 / len(rows[0]),) * len(rows[0]))
            assert len(weights) == len(rows[0]), (table_number, rows[0])
            columns.append(weights)
            output.append("<table>")
            for i, row in enumerate(rows):
                if i == 1:
                    continue
                cell = "th" if i == 0 else "td"
                cells = "".join(f'<{cell} style="width:{w / 100 * 495:.2f}pt">{inline(v)}</{cell}>' for v, w in zip(row, weights, strict=True))
                output.append(f"<tr>{cells}</tr>")
            output.append("</table>")
        elif match := re.fullmatch(r"!\[([^\]]*)\]\(([^)]+)\)", block):
            marker = f"FIGURAINCRUSTADAKAISEN{len(pictures) + 1:02}"
            pictures.append((marker, *image_data(match)))
            output.append(f'<p class="pic">{marker}</p>')
            if match[2].endswith("logotipo.png"):
                output.append('<p class="title">Informe gerencial del proyecto final</p>')
        elif block.startswith(("**Tabla ", "**Figura ")):
            caption = re.match(r"\*\*Tabla (\d+[A-Z]?)", block)
            table_number = caption[1] if caption else ""
            output.append(f'<p class="cap">{inline(block)}</p>')
        elif re.match(r"1\. ", block):
            output.append("<ol>")
            for line in block.splitlines():
                output.append(f"<li>{inline(re.sub(r'^\d+\. ', '', line))}</li>")
            output.append("</ol>")
        else:
            lines = "<br>".join(inline(line.strip()) for line in block.splitlines())
            klass = ' class="center"' if section == "" else ""
            output.append(f"<p{klass}>{lines}</p>")
    output.append("</body></html>")
    return "\n".join(output), pictures, columns


def find_range(doc, marker: str):
    position = doc.Content.Duplicate
    if not position.Find.Execute(FindText=marker):
        raise RuntimeError(f"No se encontró {marker}.")
    return position


def restore_vector_source(document: Path, original: Path) -> None:
    """Conserva la fuente vectorial de APF2 tras la normalización de Word."""
    updated = document.with_suffix(".revisado.docx")
    with zipfile.ZipFile(document) as saved, zipfile.ZipFile(updated, "w") as output:
        vector, = [entry for entry in saved.namelist() if entry.startswith("word/media/") and entry.endswith(".svg")]
        for entry in saved.infolist():
            content = original.read_bytes() if entry.filename == vector else saved.read(entry)
            output.writestr(entry, content)
    updated.replace(document)

def publish() -> None:
    word = DispatchEx("Word.Application")
    try:
        word.Visible = False
        word.DisplayAlerts = 0
        word.ScreenUpdating = False
        with tempfile.TemporaryDirectory(prefix="kaisen_proy_") as folder:
            scratch = Path(folder)
            source = (DELIVERABLES / f"{STEM}.md").read_text(encoding="utf-8")
            web_document = scratch / "proy.html"
            markup, pictures, columns = render_html(source)
            web_document.write_text(markup, encoding="utf-8-sig")
            doc = word.Documents.Open(str(web_document), AddToRecentFiles=False)
            try:
                page = doc.PageSetup
                page.TopMargin = 47
                page.BottomMargin = 45
                page.LeftMargin = 49
                page.RightMargin = 49
                for marker, path, alt, width, height in pictures:
                    position = find_range(doc, marker)
                    position.Text = ""
                    position.Collapse(1)
                    shape = doc.InlineShapes.AddPicture(
                        FileName=str(path), LinkToFile=False, SaveWithDocument=True, Range=position,
                    )
                    shape.LockAspectRatio = False
                    shape.Width = width
                    shape.Height = height
                    shape.AlternativeText = alt
                for style_id in (-1, -2, -3, -20, -21, -22, -23, -24, -25, -26, -27, -28, -35):
                    style = doc.Styles(style_id)
                    style.Font.Name = FONT
                    style.Font.Size = 11
                    if style_id in (-20, -21, -22, -23, -24, -25, -26, -27, -28, -35):
                        style.Font.Color = 0
                        style.Font.Underline = 0
                for table, weights in zip(doc.Tables, columns, strict=True):
                    table.Rows.AllowBreakAcrossPages = False
                    table.Rows(1).HeadingFormat = True
                    table.AllowAutoFit = False
                    table.LeftPadding = 3
                    table.RightPadding = 3
                    paragraphs = table.Range.ParagraphFormat
                    paragraphs.SpaceBefore = 0
                    paragraphs.SpaceAfter = 0
                    paragraphs.LineSpacingRule = 0  # wdLineSpaceSingle
                    if len(weights) == 2:
                        weights = (74, 26)
                    for column, pct in zip(table.Columns, weights, strict=True):
                        column.SetWidth(495 * pct / sum(weights), 0)
                where = find_range(doc, TOC_MARKER)
                where.Text = ""
                where.Collapse(1)
                toc = doc.TablesOfContents.Add(
                    Range=where, UseHeadingStyles=True, UpperHeadingLevel=1,
                    LowerHeadingLevel=1, IncludePageNumbers=False, UseHyperlinks=True,
                )
                for field in doc.Fields:
                    if field.Type == 13:  # wdFieldTOC
                        field.Code.Text = ' TOC \\o "1-1" \\n \\h '
                        break
                toc.Update()
                font = doc.Content.Font
                font.Name = FONT
                font.NameAscii = FONT
                font.NameOther = FONT
                font.Size = 11
                toc.Range.Font.Color = 0
                toc.Range.Font.Underline = 0
                doc.Repaginate()
                pages = doc.ComputeStatistics(2)
                if pages > 20 or "FIGURAINCRUSTADAKAISEN" in doc.Content.Text:
                    raise RuntimeError(f"El documento requiere ajustar la maquetación ({pages} páginas).")
                for paragraph in doc.Paragraphs:
                    if paragraph.OutlineLevel == 1:
                        print(f"{paragraph.Range.Information(3)}: {paragraph.Range.Text.strip()}")
                print(f"Word: {pages} páginas, {doc.Tables.Count} tablas, {doc.InlineShapes.Count} figuras.")
                out_word = scratch / f"{STEM}.docx"
                out_pdf = scratch / f"{STEM}.pdf"
                doc.SaveAs2(str(out_word), FileFormat=16, AddToRecentFiles=False)
                doc.ExportAsFixedFormat(
                    OutputFileName=str(out_pdf), ExportFormat=17, OpenAfterExport=False,
                    CreateBookmarks=1, DocStructureTags=True,
                )
                vector, = [path for _, path, *_ in pictures if path.suffix.lower() == ".svg"]
                restore_vector_source(out_word, vector)
                for path in (out_word, out_pdf):
                    (DELIVERABLES / path.name).write_bytes(path.read_bytes())
            finally:
                doc.Close(False)
    finally:
        word.Quit()

if __name__ == "__main__":
    publish()

