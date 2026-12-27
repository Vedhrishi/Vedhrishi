"""Builds the set-wise hard pack: index_sets.html (no answers inside) and the key PDF, from questions3.py."""
import json
import os
import random
import re
import statistics
from collections import Counter

from questions3 import SETS

HERE = os.path.dirname(os.path.abspath(__file__))
L = "ABCDE"

# ---------------------------------------------------------------- shuffle options, balanced answer positions
rng = random.Random(4242)
allq = [q for s in SETS for b in s["blocks"] for q in b["qs"]]
pool = [L[i % 5] for i in range(len(allq))]
rng.shuffle(pool)
for q, t in zip(allq, pool):
    correct = q["opts"][0]
    others = q["opts"][1:]
    rng.shuffle(others)
    ti = L.index(t)
    q["opts"] = others[:ti] + [correct] + others[ti:]
    q["ans"] = t
    assert q["opts"][ti] == correct

# ---------------------------------------------------------------- page
payload = {
    "meta": dict(ls="xat-hard-sets-v1", eyebrow="Hard set pack · English and Decision Making",
                 h1="XAT hard sets: 2 English, 2 Decision Making",
                 lede="Four separate sets, each with its own clock. Take them in any order, one at a time. Every question has five options, as in the real XAT, and nothing here is copied from a past paper. The answers are in the separate PDF.",
                 how="Each set is timed against a suggested limit but nothing stops you at zero. Answers and time are saved on this device. When you finish a set, paste its key from the PDF to score it."),
    "sets": [{"id": s["id"], "title": s["title"], "section": s["section"], "mins": s["mins"], "blurb": s["blurb"],
              "blocks": [{"title": b["title"], "stim": b["stim"], "qs": [{"text": q["text"], "opts": q["opts"]} for q in b["qs"]]} for b in s["blocks"]]} for s in SETS],
}
data_js = json.dumps(payload, ensure_ascii=False, indent=1).replace("</", "<\\/")
assert '"ans"' not in data_js and '"expl"' not in data_js
tpl = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
head = tpl[: tpl.index("</style>") + len("</style>")]
head = re.sub(r"<title>.*?</title>", "<title>XAT hard sets: English and Decision Making</title>", head)
head = re.sub(r'<meta name="claude:search"[^>]*>', '<meta name="claude:search" content="Timed practice sets for the XAT management entrance exam: two English (verbal ability and logical reasoning) sets and two Decision Making sets, with five options per question, individual set timers and scoring against a separate answer key.">', head)
body = open(os.path.join(HERE, "sets_body.html"), encoding="utf-8").read().replace("__DATA__", data_js)
open(os.path.join(HERE, "index_sets.html"), "w", encoding="utf-8").write(head + "\n</head>\n<body>\n" + body)

# ---------------------------------------------------------------- stats
keys = {s["id"]: "".join(q["ans"] for b in s["blocks"] for q in b["qs"]) for s in SETS}
allkey = "".join(keys.values())
print("answer spread", dict(sorted(Counter(allkey).items())), "questions", len(allkey))
ranks = Counter()
longest = 0
n_checked = 0
for q in allq:
    o = q["opts"]
    if all(len(x) <= 40 for x in o):
        continue
    ls = [len(x) for x in o]
    ki = L.index(q["ans"])
    ranks[sorted(ls, reverse=True).index(ls[ki]) + 1] += 1
    longest += ls[ki] == max(ls)
    n_checked += 1
print("keyed option length rank (1 = longest):", dict(sorted(ranks.items())), "longest in", longest, "of", n_checked)

# ---------------------------------------------------------------- PDF
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

FD = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("DV", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-B", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DV-I", FD + "DejaVuSans.ttf"))
pdfmetrics.registerFont(TTFont("DV-BI", FD + "DejaVuSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DVM", FD + "DejaVuSansMono.ttf"))
pdfmetrics.registerFontFamily("DV", normal="DV", bold="DV-B", italic="DV-I", boldItalic="DV-BI")
cmap = pdfmetrics.getFont("DV").face.charToGlyph
for ch in "₹−“”’–·→":
    assert ord(ch) in cmap, ch

INK = colors.HexColor("#18212b")
ACC = colors.HexColor("#0c5d73")
SOFT = colors.HexColor("#dcebf0")
ss = getSampleStyleSheet()
base = ParagraphStyle("base", parent=ss["Normal"], fontName="DV", fontSize=9, leading=13, textColor=INK, alignment=TA_LEFT)
H1 = ParagraphStyle("h1", parent=base, fontName="DV-B", fontSize=19, leading=24, spaceAfter=4)
H2 = ParagraphStyle("h2", parent=base, fontName="DV-B", fontSize=12.5, leading=16, textColor=ACC, spaceBefore=12, spaceAfter=5)
SM = ParagraphStyle("sm", parent=base, fontSize=8, leading=11, textColor=colors.HexColor("#4a5560"))
EX = ParagraphStyle("ex", parent=base, fontSize=8.6, leading=12.2, spaceAfter=4.5)
MONO = ParagraphStyle("mono", parent=base, fontName="DVM", fontSize=12, leading=16)


def on_page(c, d):
    c.saveState()
    c.setFont("DV", 7.5)
    c.setFillColor(colors.HexColor("#6b7683"))
    c.drawString(18 * mm, 10 * mm, "XAT hard set pack (English and Decision Making): answer key and explanations")
    c.drawRightString(A4[0] - 18 * mm, 10 * mm, f"Page {d.page}")
    c.restoreState()


story = [Paragraph("XAT hard set pack: answer key", H1),
         Paragraph("English (2 sets) and Decision Making (2 sets). Keep this away from the test page until you have finished a set. For each set, copy its key line into the box on the score screen.", base), Spacer(1, 8)]
rows = [["Set", "Questions", "Suggested time", "Key line"]]
for s in SETS:
    n = len(keys[s["id"]])
    k = keys[s["id"]]
    rows.append([Paragraph(f"<b>{s['title']}</b>", base), str(n), f"{s['mins']} min", Paragraph(" ".join(k[i:i + 5] for i in range(0, n, 5)), MONO)])
t = Table(rows, colWidths=[42 * mm, 22 * mm, 34 * mm, 76 * mm])
t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), SOFT), ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#c9c6bb")), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                       ("FONTNAME", (0, 0), (-1, 0), "DV-B"), ("FONTSIZE", (0, 0), (-1, -1), 8.5), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
story += [t, Spacer(1, 8),
          Paragraph("Scoring: +1 for each right answer, −0.25 for each wrong answer, 0 for unanswered (the skip penalty only applies across a whole paper, so it is not used for single sets). Every question has five options, A to E.", base),
          Paragraph("How this pack was made", H2)]
for b in [
    "<b>Five options, balanced answer positions.</b> The real XAT 2025 VALR paper has five options per question; the earlier mocks had four. Here the correct option is spread evenly: " + ", ".join(f"{k} {v}" for k, v in sorted(Counter(allkey).items())) + ".",
    f"<b>Option length is no longer a clue.</b> In the earlier mocks the keyed option was the longest in most Decision Making and VALR items. Here it is the longest in {longest} of {n_checked} questions with sentence-length options (about 1 in 5 would be chance), and its length rank is spread across all five positions: " + ", ".join(f"rank {k}: {v}" for k, v in sorted(ranks.items())) + ".",
    "<b>What was verified by code:</b> the Decision Making team-selection caselet (all five-rule combinations were enumerated: exactly 7 valid teams; Farid forces Esha and Gita; with Anita and Dev unavailable the team is unique) and the parallel-reasoning item (each option tested against all models on a three-element universe: only the keyed one shares the stem's valid form).",
    "<b>What was not verified by code:</b> reading comprehension, critical reasoning and the other Decision Making keys are judgement. For the Decision Making keys I followed the recurring principles in published analyses (protect people and safety first, verify before acting on thin evidence, use proportionate and process-based steps, avoid options that trade integrity for convenience). If you disagree with a key after reading the explanation, note which principle you think should have won.",
    "<b>Difficulty.</b> These sets are written to be harder than the earlier mocks (denser passages, options that are all plausible, two-step logic in the verbal items), but no real test-taker has attempted them, so I cannot give a calibrated percentile for a set score. Use the time used and the accuracy for each set to judge yourself.",
    "<b>Originality.</b> All passages, caselets and options are original. They were written to match the types and themes reported for recent XAT papers, not copied or adapted from any specific past question.",
]:
    story += [Paragraph("•  " + b, ParagraphStyle("b", parent=base, fontSize=8.6, leading=12.4, leftIndent=10, firstLineIndent=-10, spaceAfter=4))]

for s in SETS:
    story += [PageBreak(), Paragraph(f"{s['title']}: explanations", H1),
              Paragraph(f"Key: <font name='DVM'>{keys[s['id']]}</font>", base), Spacer(1, 4)]
    n = 0
    for b in s["blocks"]:
        story += [Paragraph(b["title"], H2)]
        for q in b["qs"]:
            n += 1
            story += [Paragraph(f"<b>Q{n}. {q['ans']}.</b>  {q['expl']}", EX)]

doc = SimpleDocTemplate(os.path.join(HERE, "XAT_Hard_English_DM_Sets_Key.pdf"), pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm, topMargin=16 * mm, bottomMargin=18 * mm,
                        title="XAT hard set pack: answer key", author="")
doc.build(story, onFirstPage=on_page, onLaterPages=on_page)
print("keys", keys)
