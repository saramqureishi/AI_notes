"""Convert a study-notes Markdown file into an editable Word file.

Usage (from STUDY_NOTES/):  python3 tools/md_to_docx.py GA_EXAM_NOTES.md
Writes GA_EXAM_NOTES.docx next to it. Needs python-docx.

Extra syntax understood on top of normal Markdown:
  :::question TITLE        start of a yellow exam-question box (TITLE in bold)
  ...lines...              each line becomes a paragraph in the box
  :::                      end of the box
  [[FIG:path|width_in|caption]]   insert an image (path relative to the .md file)
  [[PAGEBREAK]]            page break (one is also added before every "# PART" heading)
"""
import os
import re
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

TOKEN = re.compile(r"(\*\*(?:\\\*|[^*]|\*(?!\*))+?\*\*|`[^`]+`|\\\*|"
                   r"(?<![\w*\\])\*(?![\s*])[^*\n]+?(?<![\s\\])\*(?![\w*]))")


def shade(el, color):
    pr = el.get_or_add_tcPr() if el.tag.endswith("tc") else el.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), color)
    pr.append(shd)


def add_inline(par, text, size=None, bold=False):
    text = text.replace("\\|", "|")
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            r = par.add_run(part[1:-1]); r.italic = True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            r = par.add_run(part[1:-1]); r.font.name = "Consolas"
        else:
            r = par.add_run(part); r.bold = bold or None
        r.text = r.text.replace("\\*", "*")
        if size:
            r.font.size = Pt(size)


def split_row(line):
    return [c.strip() for c in re.split(r"(?<!\\)\|", line.strip().strip("|"))]


def add_table(doc, rows):
    header, body = rows[0], rows[2:]
    t = doc.add_table(rows=1, cols=len(header))
    t.style = "Table Grid"
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]
        add_inline(c.paragraphs[0], h, 9, bold=True)
        shade(c._tc, "D9E2F3")
    for r in body:
        cells = t.add_row().cells
        for j in range(len(header)):
            add_inline(cells[j].paragraphs[0], r[j] if j < len(r) else "", 9)
    doc.add_paragraph()


def add_code(doc, lines):
    for line in lines:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.space_before = Pt(0)
        r = p.add_run(line if line else " ")
        r.font.name = "Consolas"; r.font.size = Pt(9)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        shade(p._p, "F2F2F2")
    doc.add_paragraph()


def add_question(doc, title, lines):
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    c = t.rows[0].cells[0]
    shade(c._tc, "FFF2CC")
    r = c.paragraphs[0].add_run(title)
    r.bold = True; r.font.size = Pt(11); r.font.color.rgb = RGBColor(0x80, 0x40, 0x00)
    for line in lines:
        add_inline(c.add_paragraph(), line, 10.5)
    doc.add_paragraph()


def build(src):
    base = os.path.dirname(os.path.abspath(src))
    out = os.path.splitext(src)[0] + ".docx"
    lines = open(src, encoding="utf-8").read().split("\n")
    doc = Document()
    doc.styles["Normal"].font.name = "Calibri"
    doc.styles["Normal"].font.size = Pt(11)
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(0.8)
        s.top_margin = s.bottom_margin = Inches(0.7)
    i = 0
    while i < len(lines):
        line = lines[i]; s = line.strip()
        if s.startswith(":::question"):
            title = s[len(":::question"):].strip(); body = []; i += 1
            while i < len(lines) and lines[i].strip() != ":::":
                if lines[i].strip():
                    body.append(lines[i].strip())
                i += 1
            add_question(doc, title, body); i += 1; continue
        if s.startswith("```"):
            j = i + 1; block = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                block.append(lines[j]); j += 1
            add_code(doc, block); i = j + 1; continue
        if s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(split_row(lines[i])); i += 1
            add_table(doc, rows); continue
        fig = re.match(r"\[\[FIG:(.+)\]\]$", s)
        if s == "[[PAGEBREAK]]":
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif fig:
            path, width, caption = fig.group(1).split("|")
            doc.add_picture(os.path.join(base, path), width=Inches(float(width)))
            doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
            p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            r = p.add_run(caption); r.italic = True; r.font.size = Pt(9)
        elif s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            if level == 1 and s.lstrip("#").strip().startswith("PART"):
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
            h = doc.add_heading("", level=0 if i == 0 else min(level, 4))
            add_inline(h, s.lstrip("#").strip())
        elif s == "---" or not s:
            pass
        elif s.startswith(">"):
            text = s.lstrip("> ").strip()
            while i + 1 < len(lines) and lines[i + 1].strip().startswith(">"):
                i += 1; text += " " + lines[i].strip().lstrip("> ").strip()
            p = doc.add_paragraph(); p.paragraph_format.left_indent = Inches(0.3)
            add_inline(p, text); shade(p._p, "EAF1E4")
        elif re.match(r"^\s*[-*] ", line):
            indent = (len(line) - len(line.lstrip())) // 2
            p = doc.add_paragraph(style="List Bullet 2" if indent else "List Bullet")
            text = re.sub(r"^\s*[-*] ", "", line)
            while i + 1 < len(lines):
                nxt = lines[i + 1]
                if not nxt.strip() or not nxt.startswith(" ") or re.match(r"^\s*[-*] ", nxt):
                    break
                text += " " + nxt.strip(); i += 1
            add_inline(p, text)
        else:
            text = s
            while i + 1 < len(lines):
                ns = lines[i + 1].strip()
                if (not ns or ns.startswith(("#", "|", "```", ">", "[[", "---", ":::")) or
                        re.match(r"^\s*[-*] ", lines[i + 1]) or re.match(r"^\d+\.\s", ns) or
                        (ns.startswith("**") and text.endswith((".", ":", ")")))):
                    break
                text += " " + ns; i += 1
            p = doc.add_paragraph()
            if re.match(r"^\d+\.\s", text):
                p.paragraph_format.left_indent = Inches(0.25)
            add_inline(p, text)
        i += 1
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    build(sys.argv[1])
