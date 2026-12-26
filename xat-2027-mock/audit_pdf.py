# Executed inside build.py (Mock 2 only): appends the audit section to the PDF story.
import audit as _audit

_s = _audit.stats()
_cell = ParagraphStyle("cell", parent=base, fontSize=7.6, leading=10.2)
_cellb = ParagraphStyle("cellb", parent=_cell, fontName="DV-B")


def _p(t, st=_cell):
    return Paragraph(t, st)


def _tbl(rows, widths):
    t = Table([[_p(c, _cellb if i == 0 else _cell) for c in r] for i, r in enumerate(rows)], colWidths=[w * mm for w in widths], repeatRows=1)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), SOFT), ("GRID", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3), ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4)]))
    return t


_cat = _s["qa_cat"]
_d = lambda k: ", ".join(f"{n} {v}" for n, v in (("moderate", _s[k + "_diff"]["M"]), ("hard", _s[k + "_diff"]["H"]), ("very hard", _s[k + "_diff"]["X"])))
story += [PageBreak(), Paragraph("Audit against XAT 2022 to 2026", H1),
          Paragraph("<b>What this audit can and cannot do.</b> The official papers and the coaching sites' full analysis pages could not be opened from this environment, "
                    "so the audit compares Mock 2 with <b>published analyses</b> (search-result summaries from IMS, Careers360, MBAUniverse, Time4 Education, CollegeDekho, Collegedunia, Career Launcher and others) "
                    "and with the quant breakdown in the Instagram post from your screenshot. No question here is copied or paraphrased from any past paper: every item is original, "
                    "and any link to a past paper below is to a <i>type</i> of question or set, not to a specific past question. Counts in the 'Mock 2' column are computed from the question bank by code. "
                    "Difficulty tags and solve-time estimates are my design estimates, not measured on test-takers.", base),
          Spacer(1, 6)]
_rows = [["Dimension", "What published analyses report (2022 to 2026)", "Mock 2", "Verdict"],
         ["Sections, order, counts", "From 2025: QA-DI first, then DM, then VALR, then GK. 28 + 21 + 26 in Part 1, 20 GK.", "QA-DI Q1–28, DM Q29–49, VALR Q50–75, GK Q76–95 (asserted in code).", "Match"],
         ["Timing and marking", "170 min free movement for Part 1, 10 min GK. +1 / −0.25; skip rule 12 free (8 in older papers); GK has no negative marking and is outside the percentile.", "Same engine as Mock 1 (12/8 toggle on the score screen).", "Match"],
         ["QA vs DI split", "2026: 19 QA + 9 DI. 2025: 12 DI in four sets of three.", f"{_s['qa_n']} QA + {_s['di_n']} DI in {_s['di_sets']} sets of three.", "Follows 2026"],
         ["QA topic mix", "Instagram post (last year): number theory 7, geometry 5, modern maths 3, arithmetic 3, algebra 1. Third-party tables differ slightly.",
          f"Number theory {_cat['Number theory']}, geometry {_cat['Geometry (incl. mensuration, trig)']}, modern maths {_cat['Modern maths']}, arithmetic {_cat['Arithmetic']}, algebra {_cat['Algebra']}.", "Exact match"],
         ["QA-DI difficulty", "Hardest section for three years running. Good attempts quoted at about 13 to 17.", f"{_d('QA')} (of 28). Estimated solve time {_s['QA_mins']:g} min for the section.", "Harder than PYQ on purpose"],
         ["DI set types", "2025: table with missing values and four reviewers; road network using similar triangles; line graph of incomes; an 'eight tests' progression caselet rated hardest. 2026: numbers, geometry and logic set; sunburst chart; logical data table.",
          "Reviewer-score table with hidden cells (unique solution, checked by exhaustive search); revenue caselet with an AP followed by a GP and a repayment rule; road-network set built on a right triangle with three competing routes.", "Three 2025-type sets, each pushed a step up; no chart set (Mock 1 had one)"],
         ["DM structure", "2026: seven caselets of three, 15 moderate, 3 easy, 3 difficult. 2022 to 2024 also had quantitative and conditioning sets (2024: discount coupons, bonus distribution, gas extraction).",
          f"{_s['dm_groups']} caselets of three. {_d('DM')}. One calculation caselet (coupons, echoing 2024).", "Match, with one quant set (2026 had none)"],
         ["DM themes", "2026: people management 3, personal or career 3, ethical 1; no business-operations set.",
          "Ethics under pressure 2 (drug batch, plant safety), people management 1, business crisis 1, start-up and personal dilemma 1, public policy 1, calculation 1.", "Deviates: people management is under-weighted (1 vs 3)"],
         ["DM question types", "Best action, least appropriate, combination of statements.", f"Best or most relevant {_s['dm_best']}, least or weakest {_s['dm_least']}, combination of statements {_s['dm_comb']}.", "Match"],
         ["DM key pattern", "Across 53 questions (2022 to 2026) about 28% of keys favour consulting or communicating first; others favour a practical step now and balancing stakeholders.",
          "Keys favour assess, escalate with evidence, and act proportionately; extreme and avoidant options are distractors. Keys are judgement-based.", "Consistent (judgement)"],
         ["VALR composition", "About 12 to 15 RC questions over about five passages including one poem set of two; 2 to 3 para jumbles; critical reasoning 2 to 6; fill-in-the-blank and grammar.",
          f"RC {_s['va_rc']} (poem {_s['va_poem']} + five passages of 3), critical reasoning {_s['va_cr']}, para jumbles {_s['va_pj']}, vocabulary 1, grammar 2.", "Deviates: RC is 2 to 3 above the usual range; no 'best contradicts' item"],
         ["RC topics", "Philosophy, economics, social issues, literature and abstract ideas; inference is the most frequent question type.", "Philosophy of language, metrics and Goodhart's law, narration theory, philosophy of science, commons governance. Mostly inference and application.", "Match, tilted abstract"],
         ["GK", "20 questions, mix of current affairs and static facts.", f"{_s['gk_cur']} current affairs (to Dec 2026) and {_s['gk_static']} static. Easier than the rest by design.", "Match"],
         ["Overall load", "Real papers cannot be finished by most candidates; strong attempts leave a fair number of questions out.",
          f"Part 1 estimated at {_s['p1_mins']:g} min of work against 170 available; {_s['p1_hx']} of 75 items tagged hard or very hard.", "Designed to force choices"]]
story += [_tbl(_rows, [26, 62, 54, 32])]
story += [Paragraph("Checks run", H2)]
for _b in [
    "<b>Numerical answers:</b> every quant and DI answer (QA Q1–19, DI Q20–28) and the DM calculation items (Q32 and Q33) were recomputed by separate scripts that do not use the worked solutions: modular arithmetic by direct power computation, divisor and palindrome counts by enumeration, geometry by coordinates and numeric search, expectations by solving the linear system, distributions and idempotent maps by full enumeration.",
    "<b>DI reasoning table:</b> a search over all 4-reviewer permutation sets confirmed the table has exactly one solution.",
    "<b>Logic item:</b> the parallel-flaw question was checked by testing each option against all models on a three-element universe: only the keyed option shares the stem's invalid form.",
    "<b>GK facts</b> (Q76–87) were checked against search results from news and official sites: Nobel 2025 laureates, Booker 2025, Women's World Cup 2025, T20 World Cup 2026, FIFA World Cup 2026, Budget 2026–27, GST changes of 22 September 2025, the CJI's oath on 24 November 2025, Axiom-4, and the RBI's December 2026 decision.",
    "<b>Answer positions:</b> options were re-ordered by code so the key is spread evenly within each section (statement-combination and data-sufficiency items keep their order).",
]:
    story += [Paragraph("•  " + _b, ParagraphStyle("b2", parent=base, fontSize=8.4, leading=12, leftIndent=10, firstLineIndent=-10, spaceAfter=3))]
story += [Paragraph("Known limits", H2)]
for _b in [
    "<b>No past paper was read.</b> The audit measures structure, topic mix, set types and difficulty claims from published analyses. It does not prove an item is as hard as a specific real question.",
    "<b>Difficulty is my estimate.</b> The H and X tags and the minute estimates are design judgements. Treat the overall difficulty as 'harder than Mock 1 and likely harder than the real paper', not as a calibrated score predictor.",
    "<b>DM keys are judgement calls.</b> Where two options both look defensible, I chose the one that fits the recurring key pattern. If you disagree after reading the explanation, you are probably seeing the same ambiguity the real papers have.",
    "<b>VALR leans abstract</b> and has more RC and less critical reasoning than recent papers report. The 'best contradicts' type is not included.",
    "<b>The skip rule (12 or 8) is unconfirmed</b>; check the official brochure.",
]:
    story += [Paragraph("•  " + _b, ParagraphStyle("b3", parent=base, fontSize=8.4, leading=12, leftIndent=10, firstLineIndent=-10, spaceAfter=3))]
