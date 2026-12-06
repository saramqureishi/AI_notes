"""Build STUDY_NOTES/SEARCH_EXAM_NOTES.docx from SEARCH_EXAM_NOTES.md.

Adds exam-style question boxes (exact wording from the seminar sheet and past papers) and
the figures. Needs python-docx. Run from STUDY_NOTES/:  python3 week2/build_search_docx.py
"""
import re, os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
NOTES = os.path.dirname(HERE)
FIG = os.path.join(HERE, "figures")
SRC = os.path.join(NOTES, "SEARCH_EXAM_NOTES.md")
OUT = os.path.join(NOTES, "SEARCH_EXAM_NOTES.docx")

# ---------------------------------------------------------------- question boxes
Q = {}
Q["practice"] = """PRACTICE QUESTION (my own, in exam style)
For the graph shown below, the true distances are on the edges and the heuristic distance to G is shown above each node in blue. Start from S; the destination is G. Apply the following search algorithms to find a path. Provide details of the node expansion and the found path and its cost.
1) Breadth-first search (use alphabetic order for queue management)
2) Depth-first search (use alphabetic order for queue management)
3) Uniform-cost search
4) Greedy best-first search
5) A* search"""
Q["sem1"] = """SEMINAR W2, QUESTION 1
Formulate the 8-puzzle problem by specifying the states, actions, goal test and path costs."""
Q["sem2"] = """SEMINAR W2, QUESTION 2
For the route planning problem shown in the figure, six cities are labelled as 1-6, and their connectivity and distances are given on the edges in the graph. If we start from city 1 and the destination is city 5, apply the following search algorithms to find a path. Provide details of the node expansion and the found path from start to goal.
1) Breadth-first search
2) Depth-first search
3) Uniform-cost search"""
Q["sem3"] = """SEMINAR W2, QUESTION 3
In the previous problem, if cost(3,4)=9 and cost(4,5)=1, apply the same search methods:
1) Breadth-first search
2) Depth-first search
3) Uniform-cost search
Would the search process and the final path be different for each method? Why?"""
Q["sem4"] = """SEMINAR W2, QUESTION 4
Revise the Romania problem in the lecture. The start is Arad and the destination is Bucharest. If the heuristic function is defined by the straight-line distance to Bucharest as provided in the figure below, apply the following search algorithms to find a path. Provide details of node expansion, the found path and its total distance.
1) Greedy best-first search
2) A* search
Please note that the straight-line distance for Pitesti in the table has been changed from 100 (as in the book) to 98."""
Q["sem5"] = """SEMINAR W2, QUESTION 5
Discuss the conditions for optimality of A* search. In the following graph, the true distances between nodes are shown on the edges (in black), and the heuristic distance to G are shown on top of the node (in blue). Explain if these heuristic values are (1) admissible and (2) consistent. Apply the A* search to find a path from S to G, and verify if it is on the optimal path when first time reaching G."""
Q["e24"] = """CS5807 EXAMINATION 2024-25, QUESTION 1 (16 marks)
For the route planning problem shown in the figure, six cities are labelled as 1-6, and their connectivity and distances are given on the edges in the graph. If we start from City 1 and the destination is City 5, apply the following search algorithms to find a path. Provide details of the node expansion and the found path from the start to the destination.
1) Breadth-first search (use alphabetic order for queue management)
2) Depth-first search (use alphabetic order for queue management)
3) Uniform-cost search
4) A* search (use the straight-line distances as heuristics)
Straight-line distance to destination (City 5):  City 1: 18   City 2: 12   City 3: 5   City 4: 6   City 5: 0   City 6: 9"""
Q["e25"] = """CS5807 EXAMINATION 2025-26, SECTION II QUESTION 1 (12 marks)
For the route planning problem shown in the map below, we will start from Sibiu, aiming for the destination of Bucharest. Use each of the following search algorithms to find a path.
(1) Breadth-first search (use alphabetic order for queue management)
(2) Depth-first search (use alphabetic order for queue management)
(3) Uniform-cost search
(4) A* search (use the straight-line distances as heuristics)
Straight-line distance to Bucharest:  Bucharest 0   Fagaras 178   Pitesti 98   Rimnicu Vilcea 193   Sibiu 253"""
Q["mcq"] = """CS5807 EXAMINATION 2025-26, SECTION I, ITEMS 1-3
Item 1. Under which specific condition is breadth-first search (BFS) guaranteed to find a cost-optimal solution?
   (a) When a good heuristic function is available.   (b) When all action costs are identical.   (c) When the state space is a tree.   (d) When using a LIFO queue for the frontier.
Item 2. What is the primary advantage of depth-first search (DFS) when compared to breadth-first search, especially in problems with limited system memory?
   (a) It is guaranteed to find the solution with the fewest steps.   (b) It is complete, even in infinite state spaces.   (c) It has significantly lower memory requirements.   (d) It systematically explores all nodes at one depth before moving to the next.
Item 3. For A* search to guarantee finding the cost-optimal solution, what property must its heuristic function possess?
   (a) Consistency, meaning it abides by the triangle inequality.   (b) Dominance, meaning it has a higher value than another admissible heuristic.   (c) Admissibility, meaning it never overestimates the true cost to the goal.   (d) Monotonicity, meaning the f-values along any path are non-decreasing."""

# insert BEFORE the line that starts with the given text
INSERT = [
    ("# PART B", ["[[PAGEBREAK]]"]),
    ("```\n          A\n        / | \\", ["[[Q:practice]]", "[[FIG:practice_graph.png|4.2|Practice graph (my own example)]]", "**Diagram as text:**"]),
    ("# PART C", ["[[PAGEBREAK]]"]),
    ("Model answer:\n- **States:**", ["[[Q:sem1]]", "[[FIG:eight_puzzle.png|4.8|Seminar W2 figure: 8-puzzle start and goal states]]"]),
    ("## The 6-city graph", ["[[PAGEBREAK]]"]),
    ("Edges: **1-2: 7", ["[[FIG:six_city.png|3.2|The 6-city route planning graph (seminar sheet and 2024-25 paper)]]"]),
    ("## Seminar Q2", ["[[PAGEBREAK]]"]),
    ("### Q2(1) Breadth-first search", ["[[Q:sem2]]", "[[FIG:six_city.png|2.8|Figure for Question 2]]"]),
    ("## Seminar Q3", ["[[PAGEBREAK]]"]),
    ("**BFS:** expansion order and path **identical**", ["[[Q:sem3]]"]),
    ("## Seminar Q4", ["[[PAGEBREAK]]"]),
    ("Heuristic h = straight-line distance to Bucharest:", ["[[Q:sem4]]", "[[FIG:romania.png|6.3|Romania map with straight-line distances (book table; use Pitesti = 98)]]"]),
    ("## Seminar Q5", ["[[PAGEBREAK]]"]),
    ("Graph from the seminar sheet", ["[[Q:sem5]]", "[[FIG:sg_graph.png|3.2|Seminar Q5 graph: edge costs in black, h in blue]]"]),
    ("# PART D", ["[[PAGEBREAK]]"]),
    ("Parts 1-3 are exactly Seminar Q2 above:", ["[[Q:e24]]", "[[FIG:six_city.png|2.8|Figure from the 2024-25 paper]]"]),
    ("## 2025-26 Q1 (12 marks)", ["[[PAGEBREAK]]"]),
    ("Map in the paper (only 5 cities):", ["[[Q:e25]]", "[[FIG:sibiu_map.png|4.5|Figure from the 2025-26 paper]]"]),
    ("## 2025-26 MCQ items 1-3", ["[[PAGEBREAK]]"]),
    ("1. **BFS is cost-optimal when:", ["[[Q:mcq]]"]),
    ("# PART E", ["[[PAGEBREAK]]"]),
    ("# PART F", ["[[PAGEBREAK]]"]),
    ("**F1 (12 marks).**", ["[[FIG:six_city.png|2.8|Figure for F1]]"]),
    ("**F2 (10 marks).**", ["[[FIG:romania.png|6.0|Figure for F2]]"]),
    ("**F3 (6 marks).**", ["[[FIG:practice_graph.png|3.5|Figure for F3 (before the change to h(A))]]"]),
    ("# PART G", ["[[PAGEBREAK]]"]),
]

def prepare(md):
    for anchor, lines in INSERT:
        i = md.find(anchor)
        if i < 0:
            raise SystemExit("anchor not found: " + anchor)
        md = md[:i] + "\n".join(lines) + "\n\n" + md[i:]
    return md

# ---------------------------------------------------------------- docx helpers
def shade(el, color):
    pr = el.get_or_add_tcPr() if el.tag.endswith("tc") else el.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear"); shd.set(qn("w:color"), "auto"); shd.set(qn("w:fill"), color)
    pr.append(shd)

TOKEN = re.compile(r"(\*\*(?:\\\*|[^*]|\*(?!\*))+?\*\*|`[^`]+`|\\\*|(?<![\w*\\])\*(?![\s*])[^*\n]+?(?<![\s\\])\*(?![\w*]))")

def add_inline(par, text, size=None, bold=False):
    text = text.replace("\\|", "|")
    for part in TOKEN.split(text):
        if not part:
            continue
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            r = par.add_run(part[2:-2]); r.bold = True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2 and not part.startswith("**"):
            r = par.add_run(part[1:-1]); r.italic = True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            r = par.add_run(part[1:-1]); r.font.name = "Consolas"
        else:
            r = par.add_run(part); r.bold = bold or None
        r.text = r.text.replace("\\*", "*")
        if size:
            r.font.size = Pt(size)

def split_row(line):
    line = line.strip().strip("|")
    cells = re.split(r"(?<!\\)\|", line)
    return [c.strip() for c in cells]

def add_table(doc, rows):
    header, body = rows[0], [r for r in rows[2:]]
    n = len(header)
    t = doc.add_table(rows=1, cols=n); t.style = "Table Grid"
    for j, h in enumerate(header):
        c = t.rows[0].cells[j]; c.paragraphs[0].text = ""
        add_inline(c.paragraphs[0], h, 9, bold=True); shade(c._tc, "D9E2F3")
    for r in body:
        cells = t.add_row().cells
        for j in range(n):
            add_inline(cells[j].paragraphs[0], r[j] if j < len(r) else "", 9)
    doc.add_paragraph()

def add_code(doc, lines):
    for k, l in enumerate(lines):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0); p.paragraph_format.space_before = Pt(0)
        r = p.add_run(l if l else " "); r.font.name = "Consolas"; r.font.size = Pt(9)
        r._element.rPr.rFonts.set(qn("w:eastAsia"), "Consolas")
        shade(p._p, "F2F2F2")
    doc.add_paragraph()

def add_question(doc, key):
    lines = Q[key].split("\n")
    t = doc.add_table(rows=1, cols=1); t.style = "Table Grid"
    c = t.rows[0].cells[0]; shade(c._tc, "FFF2CC")
    p = c.paragraphs[0]; r = p.add_run(lines[0]); r.bold = True; r.font.size = Pt(11)
    r.font.color.rgb = RGBColor(0x80, 0x40, 0x00)
    for l in lines[1:]:
        p = c.add_paragraph(); add_inline(p, l, 10.5)
    doc.add_paragraph()

def add_figure(doc, name, width, caption):
    doc.add_picture(os.path.join(FIG, name), width=Inches(float(width)))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    p = doc.add_paragraph(); p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run(caption); r.italic = True; r.font.size = Pt(9)

def build(md):
    doc = Document()
    st = doc.styles["Normal"]; st.font.name = "Calibri"; st.font.size = Pt(11)
    for s in doc.sections:
        s.left_margin = s.right_margin = Inches(0.8)
        s.top_margin = s.bottom_margin = Inches(0.7)
    lines = md.split("\n"); i = 0
    while i < len(lines):
        line = lines[i]; s = line.strip()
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
        m = re.match(r"\[\[(\w+):?(.*)\]\]$", s)
        if s == "[[PAGEBREAK]]":
            doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
        elif m and m.group(1) == "Q":
            add_question(doc, m.group(2))
        elif m and m.group(1) == "FIG":
            add_figure(doc, *m.group(2).split("|"))
        elif s.startswith("#"):
            level = len(s) - len(s.lstrip("#"))
            h = doc.add_heading("", level=0 if level == 1 and i == 0 else min(level, 4))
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
            # join wrapped continuation lines into one paragraph
            text = s
            while i + 1 < len(lines):
                nxt = lines[i + 1]; ns = nxt.strip()
                if (not ns or ns.startswith(("#", "|", "```", ">", "[[", "---")) or
                        re.match(r"^\s*[-*] ", nxt) or re.match(r"^\d+\.\s", ns) or
                        ns.startswith("**") and text.endswith((".", ":", ")"))):
                    break
                text += " " + ns; i += 1
            p = doc.add_paragraph()
            if re.match(r"^\d+\.\s", text):
                p.paragraph_format.left_indent = Inches(0.25)
            add_inline(p, text)
        i += 1
    doc.save(OUT)
    print("saved", OUT)

if __name__ == "__main__":
    build(prepare(open(SRC, encoding="utf-8").read()))
