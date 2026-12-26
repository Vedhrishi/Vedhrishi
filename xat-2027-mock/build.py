"""Builds index.html (the mock test page, no answers inside) and the answer-key PDF from questions.py."""
import json
import os
import re
from collections import Counter

from questions import QS, GROUPS, SECTIONS

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------- page (no answers, no explanations)
sections = [{"k": k, "name": n, "a": a, "b": b} for k, n, a, b in SECTIONS]
used = {q["group"] for q in QS if q["group"]}
payload = {
    "sections": sections,
    "groups": {g: GROUPS[g] for g in used},
    "qs": [{"id": q["id"], "text": q["text"], "opts": q["opts"], "group": q["group"]} for q in QS],
}
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
data_js = json.dumps(payload, ensure_ascii=False, indent=1).replace("</", "<\\/")
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(tpl.replace("__DATA__", data_js))
assert '"ans"' not in data_js and '"expl"' not in data_js

# ---------------------------------------------------------------- stats
key = "".join(q["ans"] for q in QS)
print("answer spread overall", dict(sorted(Counter(key).items())))
for k, n, a, b in SECTIONS:
    print(n, dict(sorted(Counter(key[a - 1:b]).items())))

# ---------------------------------------------------------------- PDF
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle)

FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DV-I", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-BI", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", FD + "DejaVuSansMono.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-BI")
# make sure the characters we rely on exist in the font
cmap = pdfmetrics.getFont("DV").face.charToGlyph
for ch in "₹√π²³−≈×→✓–·":
    assert ord(ch) in cmap, ch

INK = colors.HexColor("#18212b")
ACC = colors.HexColor("#0c5d73")
SOFT = colors.HexColor("#dcebf0")
LINE = colors.HexColor("#c9c6bb")

ss = getSampleStyleSheet()
base = ParagraphStyle("base", parent=ss["Normal"], fontName="DV", fontSize=9, leading=13, textColor=INK, alignment=TA_LEFT)
H1 = ParagraphStyle("h1", parent=base, fontName="DV-B", fontSize=20, leading=25, spaceAfter=4)
H2 = ParagraphStyle("h2", parent=base, fontName="DV-B", fontSize=13, leading=17, textColor=ACC, spaceBefore=12, spaceAfter=6)
SM = ParagraphStyle("sm", parent=base, fontSize=8, leading=11, textColor=colors.HexColor("#4a5560"))
EX = ParagraphStyle("ex", parent=base, fontSize=8.6, leading=12.2, spaceAfter=4.5, leftIndent=0)
MONO = ParagraphStyle("mono", parent=base, fontName="DVM", fontSize=8.4, leading=12)


def on_page(canvas, doc):
    canvas.saveState()
    canvas.setFont("DV", 7.5)
    canvas.setFillColor(colors.HexColor("#6b7683"))
    canvas.drawString(18 * mm, 10 * mm, "XAT 2027 Mock 1: answer key and explanations")
    canvas.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


def esc_expl(t):
    return t.replace("<super>", "<super>").replace("<br>", "<br/>")


story = []
story += [Paragraph("XAT 2027 Mock 1", H1),
          Paragraph("Answer key and explanations. Keep this away from the test page until you have finished.", base),
          Spacer(1, 8)]

# key line
line = key
rows = [[Paragraph("<b>Key line</b> (copy this into the box on the results screen)", base)],
        [Paragraph(line, ParagraphStyle("k", parent=MONO, fontSize=8.2, leading=12, wordWrap="CJK"))]]
t = Table(rows, colWidths=[174 * mm])
t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.8, ACC), ("BACKGROUND", (0, 0), (-1, 0), SOFT),
                       ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
story += [t, Spacer(1, 6)]
grouped = []
for k, n, a, b in SECTIONS:
    chunks = [key[i:min(i + 5, b)] for i in range(a - 1, b, 5)]
    grouped.append(Paragraph(f"<b>{n}</b> (Q{a}–{b}): <font name='DVM'>{' '.join(chunks)}</font>", SM))
story += grouped

story += [Paragraph("Scoring", H2),
          Paragraph("Part 1 (Q1–75): +1 for a right answer, −0.25 for a wrong answer. Each unanswered question beyond the free skips costs 0.10. "
                    "Most 2027 sources report 12 free skips (older papers: 8), so check the official brochure. "
                    "Part 2, General Knowledge (Q76–95): +1 per right answer, no negative marking, not part of the percentile.", base),
          Spacer(1, 4),
          Paragraph("Rough guide from third-party XAT 2026 estimates: about 35+ out of 75 has pointed to 95+ percentile and about 40+ to 99+. "
                    "Good-attempt ranges quoted by coaching analyses: QA-DI roughly 13–17, DM roughly 10–15, VALR roughly 13–18. "
                    "This mock is not scaled by XLRI, so treat these as signposts.", SM)]

# answer grid
story += [Paragraph("Answer grid", H2)]
for k, n, a, b in SECTIONS:
    data = [["Q", "Ans", "Topic"]]
    for q in QS[a - 1:b]:
        data.append([str(q["id"]), q["ans"], Paragraph(q["topic"], SM)])
    half = (len(data) - 1 + 1) // 2
    left, right = data[1:1 + half], data[1 + half:]
    right += [["", "", ""]] * (len(left) - len(right))
    grid = [["Q", "Ans", "Topic", "Q", "Ans", "Topic"]] + [l + r for l, r in zip(left, right)]
    tt = Table(grid, colWidths=[9 * mm, 10 * mm, 68 * mm, 9 * mm, 10 * mm, 68 * mm], repeatRows=1)
    tt.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "DV"), ("FONTSIZE", (0, 0), (-1, -1), 8),
        ("FONTNAME", (0, 0), (-1, 0), "DV-B"), ("BACKGROUND", (0, 0), (-1, 0), SOFT),
        ("FONTNAME", (1, 1), (1, -1), "DV-B"), ("FONTNAME", (4, 1), (4, -1), "DV-B"),
        ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("TOPPADDING", (0, 0), (-1, -1), 2.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
        ("LINEAFTER", (2, 0), (2, -1), 1.2, ACC)]))
    story += [KeepTogether([Paragraph(f"{n}  ·  Q{a}–{b}", ParagraphStyle("sec", parent=base, fontName="DV-B", fontSize=10, spaceBefore=6, spaceAfter=3)), tt])]

story += [PageBreak(), Paragraph("Explanations", H1)]
for k, n, a, b in SECTIONS:
    story += [Paragraph(f"{n}  ·  Q{a}–{b}", H2)]
    for q in QS[a - 1:b]:
        story += [Paragraph(f"<b>Q{q['id']}. {q['ans']}.</b>  {esc_expl(q['expl'])}", EX)]
    if k == "DM":
        story += [Paragraph("Decision Making keys are judgement calls. They follow the recurring pattern in published analyses: consult or communicate before acting, take a practical step now, balance stakeholders, fix the process rather than the person, and avoid options that wait, ignore, or punish before hearing the facts.", SM)]
    if k == "GK":
        story += [Paragraph("These GK items use events up to 2025. XAT 2027 will also draw on late 2025 and 2026, so read the last 12 months of current affairs separately. Verify any fact you are unsure of.", SM)]

story += [PageBreak(), Paragraph("What this mock assumes about XAT 2027", H1), Spacer(1, 4)]
bul = [
    "<b>Date and mode:</b> Sunday 3 January 2027, 2:00 to 5:00 pm, computer-based test.",
    "<b>Structure:</b> about 95 MCQs. Part 1 has QA-DI (28), Decision Making (21), VALR (26); Part 2 has General Knowledge (20, about 10 minutes). Since 2025 the paper has put QA-DI first, then DM, then VALR.",
    "<b>Marking:</b> +1 / −0.25 in Part 1; no negative marking in GK. Free skips reported as 12 for 2027 (some sites still print 8), with −0.10 per unanswered question beyond that. Confirm in the official brochure.",
    "<b>QA-DI:</b> 19 QA + 9 DI (three sets of three). Last year's quant mix as shown in a coaching post: Number Theory 7, Geometry 5, Modern Math 3, Arithmetic 3, Algebra 1. Third-party tables differ slightly. QA-DI has been the hardest section for three years running.",
    "<b>DM:</b> seven caselets of three questions, no separate quant set in 2026; themes are people management, personal and career choices, ethics, business and public policy. Questions are 'best action', 'least appropriate', and 'which combination of statements'.",
    "<b>VALR:</b> 26 questions, with RC the biggest block (12 to 15, across about five passages), one poem set roughly every other year, critical reasoning (including 'best contradicts'), para jumbles, fill-in-the-blanks and grammar.",
    "<b>Essay:</b> not scored in the main test; sources say it is assessed at the GD/PI stage.",
]
for b_ in bul:
    story += [Paragraph("•  " + b_, ParagraphStyle("b", parent=base, leftIndent=10, firstLineIndent=-10, spaceAfter=4))]
story += [Spacer(1, 6), Paragraph("Where the pattern comes from", H2),
          Paragraph("Compiled from roughly 20 searches across coaching and news sites, plus the Instagram posts visible in your screenshot "
                    "(strategy, last-year quant breakdown, new skip rule, DM as the section CAT does not have). "
                    "Instagram post text could not be retrieved directly, so those posts are used only for what is visible in the screenshot. "
                    "None of these are official XLRI documents; the XLRI site itself could not be reached from this environment.", base),
          Spacer(1, 4)]
srcs = [
    ("Careers360, XAT exam pattern", "https://www.careers360.com/mba/articles/xat-exam-pattern"),
    ("MBAUniverse, XAT exam pattern (12-skip rule)", "https://www.mbauniverse.com/xat/pattern"),
    ("MBAUniverse, XAT analysis 2022–26", "https://www.mbauniverse.com/xat/analysis"),
    ("Collegedunia, 2027 skip penalty and GK scoring", "https://collegedunia.com/articles/e-313-xat-2027-exam-pattern-skip-penalty-rule-and-gk-scoring-explained"),
    ("Cracku, XAT exam pattern 2027: latest changes", "https://cracku.in/xat-exam-pattern-2027-latest-changes/"),
    ("iQuanta, XAT exam pattern 2027", "https://www.iquanta.in/blog/xat-exam-pattern-2027/"),
    ("Careers360, XAT 2026 topic-wise weightage", "https://bschool.careers360.com/articles/xat-2026-topic-wise-weightage-analysis-question-distribution"),
    ("IMS, XAT 2026 analysis", "https://www.imsindia.com/xat-exam-analysis-2026/"),
    ("Time4Education, XAT 2026 written analysis", "https://time4education.com/local/articlecms/page.php?id=9091"),
    ("CollegeDekho, decision-making set types in XAT 2026", "https://www.collegedekho.com/articles/understanding-different-types-of-decision-making-sets-in-xat-2026/"),
    ("Cracku, which section to attempt first in XAT 2027", "https://cracku.in/which-section-should-you-attempt-first-in-xat-2027/"),
    ("Collegedunia, XAT 2027 expected difficulty and skip rule", "https://collegedunia.com/articles/e-313-xat-2027-difficulty-prediction-skip-penalty-rule-impact-on-score"),
]
for label, url in srcs:
    story += [Paragraph(f"•  <link href='{url}' color='#0c5d73'>{label}</link>", ParagraphStyle("s", parent=SM, leftIndent=10, firstLineIndent=-10, spaceAfter=2))]

pdf_path = os.path.join(HERE, "XAT_2027_Mock_1_Answer_Key.pdf")
doc = SimpleDocTemplate(pdf_path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                        title="XAT 2027 Mock 1: Answer key", author="")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("wrote", pdf_path, "key", key)
