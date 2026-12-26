# XAT 2027 Mock 2 ("Hard"): question bank. Same structure as Mock 1: QA-DI 28, DM 21, VALR 26, GK 20.
# Every item is original. Each question carries a design-intent difficulty (M moderate, H hard, X very hard)
# and an estimated solve time in minutes, used by audit.py to check the paper against the PYQ pattern.

QS = []
GROUPS = {}


def grp(gid, title, html):
    GROUPS[gid] = {"title": title, "html": html}


def q(sec, topic, text, opts, ans, expl, group=None, diff="H", mins=2.5):
    assert len(opts) == 4 and ans in "ABCD" and diff in ("M", "H", "X")
    QS.append({"id": len(QS) + 1, "sec": sec, "topic": topic, "text": text, "opts": opts,
               "ans": ans, "expl": expl, "group": group, "diff": diff, "mins": mins})


def table(head, rows):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


# =================================================================== QA-DI (28)
QA = "QA"
q(QA, "Number theory: power tower",
  "The last three digits of 7<sup>(7<sup>7</sup>)</sup> are",
  ["143", "343", "543", "807"], "B",
  "7<super>20</super> ≡ 1 (mod 1000), so only the exponent mod 20 matters. 7² = 49 ≡ 9 and 7<super>4</super> ≡ 81 ≡ 1 (mod 20), so 7<super>7</super> = 7<super>4</super>·7³ ≡ 343 ≡ 3 (mod 20). Hence 7<super>(7<super>7</super>)</super> ≡ 7³ = <b>343</b>. The trap is 543, the last three digits of 7<super>7</super> itself.", diff="X", mins=4)
q(QA, "Geometry: tangent circles",
  "Two circles of radii 9 and 4 touch each other externally, and both touch the same straight line ℓ on the same side of it. A third circle, smaller than both, lies in the gap and touches ℓ and both circles. Its radius is",
  ["6/5", "36/25", "36/13", "2"], "B",
  "For circles touching a line and each other, 1/√r₃ = 1/√r₁ + 1/√r₂. So 1/√r₃ = 1/3 + 1/2 = 5/6, √r₃ = 6/5 and r₃ = <b>36/25</b>. (6/5 is √r₃, the usual slip.)", diff="X", mins=4)
q(QA, "Modern maths: expected value",
  "A fair coin is tossed repeatedly until the sequence H T H first appears. The expected number of tosses is",
  ["8", "9", "10", "12"], "C",
  "Let e₀, e_H, e_HT be the expected further tosses from no progress, after H, after HT. e₀ = 1 + ½e_H + ½e₀; e_H = 1 + ½e_H + ½e_HT; e_HT = 1 + ½e₀ (HTT restarts, HTH ends). Solving gives e₀ = <b>10</b>, e_H = 8, e_HT = 6. (HTT would take 8; HTH overlaps itself, which adds 2.)", diff="X", mins=4)
q(QA, "Number theory: palindromes and 11",
  "How many five-digit palindromes are divisible by 11?",
  ["72", "80", "82", "90"], "C",
  "abcba = 10001a + 1010b + 100c ≡ 2a + 9b + c (mod 11), so c ≡ 2(b − a) (mod 11). Each of the 90 pairs (a, b), a ∈ 1..9, b ∈ 0..9, fixes a residue 0..10 for c; it is usable unless that residue is 10, which happens when b − a = 5 or b − a = −6: 4 + 4 = 8 pairs. 90 − 8 = <b>82</b>.", diff="H", mins=4)
q(QA, "Arithmetic: successive replacement",
  "A 60-litre vessel is full of milk. 12 litres are drawn off and replaced by water. The same operation (drawing off 12 litres of the mixture and replacing it with water) is carried out twice more, three operations in all. The ratio of milk to water in the final mixture is",
  ["61 : 64", "64 : 61", "3 : 2", "16 : 9"], "B",
  "Each operation keeps 4/5 of the milk: 60 × (4/5)³ = 30.72 L milk, so 29.28 L water. 30.72 : 29.28 = <b>64 : 61</b>.", diff="M", mins=2)
q(QA, "Geometry: Euler's relation",
  "In triangle ABC, AB = 13, BC = 14 and CA = 15. The distance between its circumcentre and its incentre is",
  ["√65 / 8", "√65 / 4", "13 / 8", "√13 / 2"], "A",
  "Area = 84, s = 21, so r = 4 and R = (13·14·15)/(4·84) = 65/8. Euler: OI² = R(R − 2r) = (65/8)(65/8 − 8) = (65/8)(1/8) = 65/64, so OI = <b>√65 / 8</b>.", diff="H", mins=3.5)
q(QA, "Number theory: n² − 1 and 24",
  "The sum of all positive integers n below 100 for which n² − 1 is divisible by 24 is",
  ["1617", "1633", "1649", "1683"], "B",
  "24 | n² − 1 exactly when gcd(n, 6) = 1 (odd n gives n² ≡ 1 mod 8; 3 ∤ n gives n² ≡ 1 mod 3). The numbers 6k + 1 (1 to 97, 17 terms) sum to 833; the numbers 6k + 5 (5 to 95, 16 terms) sum to 800. Total <b>1633</b>.", diff="H", mins=3)
q(QA, "Algebra: constrained minimum",
  "x, y and z are positive real numbers with x + y + z = 1. The minimum value of 1/x + 4/y + 9/z is",
  ["24", "30", "36", "48"], "C",
  "By Cauchy–Schwarz, (1/x + 4/y + 9/z)(x + y + z) ≥ (1 + 2 + 3)² = 36. Equality holds when x : y : z = 1 : 2 : 3, so the minimum is <b>36</b>.", diff="H", mins=2.5)
q(QA, "Number theory: Wilson's theorem",
  "What is the remainder when 1·1! + 2·2! + 3·3! + … + 27·27! is divided by 29?",
  ["0", "1", "27", "28"], "C",
  "Since k·k! = (k + 1)! − k!, the sum telescopes to 28! − 1. By Wilson's theorem 28! ≡ −1 (mod 29), so the sum ≡ −2 ≡ <b>27</b>.", diff="X", mins=3.5)
q(QA, "Mensuration: optimisation",
  "A right circular cylinder is inscribed in a sphere of radius 13 cm. The maximum possible curved (lateral) surface area of the cylinder, in cm², is",
  ["169π", "288π", "338π", "676π"], "C",
  "With base radius r, height h = 2√(169 − r²), lateral area = 2πrh = 4π·r√(169 − r²). By AM–GM, r√(169 − r²) ≤ 169/2, attained at r = 13/√2. Maximum = 4π · 169/2 = <b>338π</b>.", diff="H", mins=3)
q(QA, "Modern maths: bounded distributions",
  "In how many ways can 12 identical chocolates be distributed among 4 children so that every child gets at least 1 and no child gets more than 5?",
  ["68", "80", "85", "91"], "C",
  "Give each child 1 first: 8 left, each child may take 0 to 4 more. Unrestricted: C(11, 3) = 165. Subtract those where some child takes at least 5 more: 4 × C(6, 3) = 80 (two children cannot both take 5, as 10 > 8). 165 − 80 = <b>85</b>.", diff="H", mins=3)
q(QA, "Arithmetic: work with early exits",
  "A, B and C can individually finish a job in 20, 30 and 60 days. They start together, but A leaves 2 days before the work is completed and B leaves 6 days before it is completed, while C works throughout. The job is completed in",
  ["12 days", "13 days", "14 days", "15 days"], "B",
  "Let the total time be T. In units of 1/60 of the job per day, A = 3, B = 2, C = 1: 3(T − 2) + 2(T − 6) + T = 60, so 6T − 18 = 60 and T = <b>13</b>.", diff="M", mins=2.5)
q(QA, "Number theory: divisors of 10!",
  "How many divisors of 10! are multiples of 15 but are NOT perfect squares?",
  ["124", "134", "144", "154"], "B",
  "10! = 2<super>8</super>·3<super>4</super>·5²·7. Multiples of 15: exponent of 3 in 1..4, of 5 in 1..2, of 2 in 0..8, of 7 in 0..1: 9·4·2·2 = 144. Perfect squares among them need even exponents: 2 → 5 choices, 3 → {2, 4}, 5 → {2}, 7 → {0}: 10. So 144 − 10 = <b>134</b>.", diff="H", mins=3)
q(QA, "Geometry: lattice points",
  "How many points with integer coordinates lie strictly inside the triangle with vertices (0, 0), (20, 0) and (0, 15)?",
  ["121", "126", "131", "136"], "C",
  "Area = ½·20·15 = 150. Boundary lattice points = 20 + 15 + gcd(20, 15) = 40. Pick's theorem: A = I + B/2 − 1, so I = 150 − 20 + 1 = <b>131</b>.", diff="H", mins=3)
q(QA, "Number theory: CRT and remainders",
  "The remainder when 2<sup>2026</sup> is divided by 1001 is",
  ["512", "744", "933", "977"], "C",
  "1001 = 7·11·13. Mod 7: 2³ ≡ 1 and 2026 ≡ 1 (mod 3), so 2. Mod 11: 2<super>10</super> ≡ 1 and 2026 ≡ 6 (mod 10), so 2⁶ = 64 ≡ 9. Mod 13: 2<super>12</super> ≡ 1 and 2026 ≡ 10 (mod 12), so 2<super>10</super> = 1024 ≡ 10. The number congruent to (2, 9, 10) is <b>933</b>.", diff="X", mins=4.5)
q(QA, "Arithmetic: meeting problem",
  "Two cyclists start at the same time from towns P and Q, 168 km apart, and ride towards each other at constant speeds. After meeting, the cyclist from P takes 16 hours to reach Q and the cyclist from Q takes 9 hours to reach P. The speed of the faster cyclist, in km/h, is",
  ["7.5", "8", "9", "10.5"], "B",
  "If they meet after t hours, t² = 16 × 9, so t = 12. The cyclist from P takes 12 + 16 = 28 h for 168 km (6 km/h) and the one from Q takes 12 + 9 = 21 h (8 km/h). The faster is <b>8 km/h</b>.", diff="M", mins=2.5)
q(QA, "Trigonometry: triangle identity",
  "In triangle ABC, tan A + tan B + tan C = 6 and tan A · tan B = 2. Then sin²A + sin²B + sin²C equals",
  ["9/5", "2", "11/5", "12/5"], "C",
  "In a triangle tan A + tan B + tan C = tan A tan B tan C = 6, so tan C = 3, tan A + tan B = 3, and tan A, tan B are 1 and 2. sin² = tan²/(1 + tan²): 1/2, 4/5, 9/10. Sum = 0.5 + 0.8 + 0.9 = <b>11/5</b>.", diff="X", mins=4)
q(QA, "Modern maths: idempotent maps",
  "How many functions f from {1, 2, 3, 4, 5} to itself satisfy f(f(x)) = f(x) for every x?",
  ["120", "156", "196", "225"], "C",
  "An idempotent map fixes each element of its image. Choose the image (k elements fixed): C(5, k) ways, and each of the other 5 − k elements maps into the image: k<super>5−k</super>. Sum over k = 1..5: 5·1 + 10·8 + 10·9 + 5·4 + 1 = <b>196</b>.", diff="X", mins=4)
q(QA, "Number theory: data sufficiency",
  "Is the positive integer n divisible by 48?<br><b>Statement I:</b> n² is divisible by 384.<br><b>Statement II:</b> n³ is divisible by 1536.",
  ["Statement I alone is sufficient, but Statement II alone is not",
   "Statement II alone is sufficient, but Statement I alone is not",
   "Each statement alone is sufficient",
   "Neither statement alone is sufficient"], "A",
  "48 = 2<super>4</super>·3. I: 384 = 2<super>7</super>·3, so v₂(n) ≥ ⌈7/2⌉ = 4 and v₃(n) ≥ 1, so 48 | n: sufficient. II: 1536 = 2<super>9</super>·3, so v₂(n) ≥ 3 and v₃(n) ≥ 1; n = 24 satisfies it (24³ = 13824 = 1536 × 9) but 24 is not divisible by 48: not sufficient. <b>I alone</b>.", diff="X", mins=3.5)

# ---- DI set 1: reviewers (logic table)
grp("di1", "DI set 1 (Questions 20 to 22)",
    "<p>Four reviewers, R1 to R4, each scored five applicants, A to E. Every reviewer gave each of the scores 6, 7, 8, 9 and 10 to exactly one applicant (so each reviewer's five scores are a rearrangement of 6, 7, 8, 9, 10). The table shows each applicant's total over the four reviewers and some of the individual scores; a dash means the score is not shown.</p>" +
    table(["Applicant", "R1", "R2", "R3", "R4", "Total"],
          [["A", "10", "–", "8", "–", "36"], ["B", "–", "–", "–", "–", "26"], ["C", "–", "10", "–", "–", "33"],
           ["D", "–", "–", "–", "6", "34"], ["E", "–", "–", "–", "7", "31"]]))
q(QA, "DI: reasoning table",
  "What score did R2 give to applicant D?",
  ["7", "8", "9", "10"], "C",
  "Totals add to 160 = 4 × 40, which is consistent. B = 26 from four scores of at least 6 forces at least two 6s ({6,6,6,8} or {6,6,7,7}). A needs 36 and already has 10 and 8, so R2 + R4 for A = 18; R2 cannot be 10 (C has it) and R4 cannot be 6 or 7 (D, E), leaving (9, 9) or (8, 10). Working through the other totals leaves exactly one consistent table: R1 = (A 10, B 6, C 7, D 9, E 8), R2 = (8, 6, 10, 9, 7), R3 = (8, 6, 7, 10, 9), R4 = (10, 8, 9, 6, 7). Its uniqueness was confirmed by exhaustive search over all permutations. R2 gave D <b>9</b>.", "di1", diff="X", mins=6)
q(QA, "DI: reasoning table",
  "The applicant whose highest and lowest scores differ the most is",
  ["A", "C", "D", "E"], "C",
  "Using the full table: A (10, 8, 8, 10) spread 2; C (7, 10, 7, 9) spread 3; D (9, 9, 10, 6) spread 4; E (8, 7, 9, 7) spread 2. The answer is <b>D</b>.", "di1", diff="H", mins=2)
q(QA, "DI: reasoning table",
  "The committee ignores R4 and ranks applicants by the sum of the scores from R1, R2 and R3. Who ranks first now, and where did that applicant rank on the total of all four reviewers?",
  ["D, who was ranked 2nd on all four", "A, who was ranked 1st on all four", "D, who was ranked 3rd on all four", "C, who was ranked 3rd on all four"], "A",
  "Sums of R1 + R2 + R3: A = 26, B = 18, C = 24, D = 28, E = 24, so D is first now. On all four totals: A 36, D 34, C 33, E 31, B 26, so D was ranked 2nd. The answer is <b>D, who was ranked 2nd on all four</b>.", "di1", diff="H", mins=2.5)

# ---- DI set 2: progression caselet
grp("di2", "DI set 2 (Questions 23 to 25)",
    "<p>A start-up's monthly revenue (₹ lakh) over eight consecutive months is such that: the revenues of months 1 to 4 are in arithmetic progression; the revenues of months 4 to 8 are in geometric progression with a positive common ratio. The average revenue over the first four months was ₹13 lakh, the revenue in month 3 was ₹14 lakh and the revenue in month 8 was ₹81 lakh.</p>"
    "<p>A lender is to be repaid 10% of each month's revenue, starting with the first month in which revenue exceeds ₹30 lakh, until a total of ₹10 lakh has been repaid.</p>")
q(QA, "DI: AP and GP caselet",
  "The total revenue over the eight months, in ₹ lakh, was",
  ["231", "239", "247", "255"], "C",
  "AP: a + 2d = 14 and (4a + 6d)/4 = 13, so a = 10 and d = 2: months 1 to 4 are 10, 12, 14, 16. GP from month 4: 16·r⁴ = 81, so r = 3/2: months 5 to 8 are 24, 36, 54, 81. Total = 52 + 195 = <b>247</b>.", "di2", diff="H", mins=3.5)
q(QA, "DI: AP and GP caselet",
  "The share of the total revenue earned in the last three months was closest to",
  ["64.8%", "66.7%", "69.2%", "72.5%"], "C",
  "Months 6 to 8: 36 + 54 + 81 = 171. 171/247 = 9/13 = <b>69.2%</b>.", "di2", diff="M", mins=1.5)
q(QA, "DI: AP and GP caselet",
  "The lender is fully repaid in",
  ["Month 7, with a final payment of ₹1.0 lakh", "Month 8, with a final payment of ₹1.0 lakh", "Month 8, with a final payment of ₹8.1 lakh", "Month 9, with a final payment of ₹1.0 lakh"], "B",
  "Revenue first exceeds 30 in month 6 (36). Repayments: month 6, 3.6; month 7, 5.4 (total 9.0); month 8 would be 8.1, but only 1.0 is still owed. Repaid in <b>month 8, final payment ₹1.0 lakh</b>.", "di2", diff="H", mins=3)

# ---- DI set 3: road network (geometry DI)
grp("di3", "DI set 3 (Questions 26 to 28)",
    "<p>Three towns P, Q and R are joined by straight roads. PQ = 60 km and QR = 80 km, and the angle at Q is 90°. PR is a 100 km expressway. A new link road QS is built from Q to the point S on PR such that QS is perpendicular to PR. Speed limits: PQ 50 km/h, QR 35 km/h, PR (including the parts PS and SR) 80 km/h, QS 36 km/h. Travel time is length divided by the speed limit; assume no waiting at junctions and that vehicles may change roads only at P, Q, R and S.</p>")
q(QA, "DI: geometry and routes",
  "The fastest way from Q to R takes",
  ["2 h 8 min", "2 h 17 min", "2 h 27 min", "2 h 34 min"], "A",
  "In the 60-80-100 right triangle, QS = (60 × 80)/100 = 48, PS = 60²/100 = 36 and SR = 80²/100 = 64. Q to R: direct 80/35 h = 137 min; via S: 48/36 h + 64/80 h = 80 + 48 = <b>128 min</b>; via P: 60/50 h + 100/80 h = 72 + 75 = 147 min.", "di3", diff="X", mins=4)
q(QA, "DI: geometry and routes",
  "For the route Q → S → R to take exactly 100 minutes, the speed limit on QS would have to be closest to (km/h)",
  ["48", "52", "55", "60"], "C",
  "SR takes 48 min, leaving 52 min for QS: 48 km in 52/60 h gives 48 ÷ (52/60) = 55.4 km/h, closest to <b>55</b>.", "di3", diff="H", mins=2.5)
q(QA, "DI: geometry and routes",
  "A courier must go from P to Q and then from Q to R. The fastest total time is",
  ["3 h 20 min", "3 h 29 min", "3 h 39 min", "3 h 55 min"], "A",
  "P to Q: direct 60/50 h = 72 min (via S it would be 27 + 80 = 107). Q to R: 128 min (previous question). Total 200 min = <b>3 h 20 min</b>. Using the direct QR road gives 3 h 29 min, and going via P gives 3 h 39 min.", "di3", diff="H", mins=3)

# =================================================================== Decision Making (21)
DM = "DM"
grp("c1", "Caselet 1: The syrup batch",
    "<p>Priya heads quality at a mid-sized pharmaceutical company that sells a paediatric antibiotic syrup with a 24-month shelf life. An ongoing stability study on one of three production batches suggests that potency may fall below the permitted limit at about month 20. The other two batches are still under test and will give results in 10 days. No adverse event has been reported. About 60% of the affected batch has already been sold. A recall would cost ₹6 crore and the company is already in financial difficulty.</p>"
    "<p>The CEO says, \"It is one batch and the data is preliminary. Let us monitor quietly.\" Regulations require the company to report confirmed non-compliance within 15 days of confirmation.</p>")
q(DM, "Ethics under pressure: best action",
  "What should Priya do?",
  ["Follow the CEO and monitor quietly until all three batches are confirmed.",
   "Recall the whole batch immediately and inform the regulator, since children are involved.",
   "Escalate in writing to the CEO and the board now; quarantine unsold stock of the batch; expedite the other two batches' tests; agree in advance the result that triggers regulator notification and recall; and prepare the recall.",
   "Inform the regulator and the media that the syrup may be ineffective, so that the company cannot be blamed later."], "C",
  "The data is preliminary but the potential harm is to children, so a proportionate, documented response is best: stop further exposure, verify quickly, pre-commit to triggers, and escalate. Silence is unacceptable, and a full recall or media disclosure on one unconfirmed batch is premature.", "c1", diff="H", mins=2.5)
q(DM, "Ethics under pressure: information",
  "Which information would most change Priya's view of how urgent a recall is?",
  ["How far below the limit potency would fall by month 24, and whether that shortfall could affect efficacy for the infections the syrup treats",
   "The CEO's estimate of what the recall would cost",
   "Whether competitors have faced similar stability problems",
   "How many of the units already sold are in rural areas"], "A",
  "Urgency depends on clinical significance: the size of the shortfall and its effect on efficacy. Cost, competitors and geography do not change the risk to patients.", "c1", diff="M", mins=2)
q(DM, "Ethics under pressure: weakest reason",
  "Which of the CEO's reasons for delay is the weakest?",
  ["\"It is one batch.\"", "\"The data is preliminary.\"", "\"Reporting is required only when non-compliance is confirmed.\"", "\"We cannot afford a recall.\""], "D",
  "Affordability is not a legitimate reason to withhold safety action. The other three are partly valid (the other batches are pending; the data is preliminary; the legal duty attaches to confirmation).", "c1", diff="M", mins=1.5)

grp("c2", "Caselet 2: The coupons",
    "<p>Ravi manages a lifestyle store. For a festive month it offers three coupons, of which a customer may use <b>only one on any single bill</b>:</p>"
    "<p><b>Coupon A:</b> 10% off a bill of ₹2,000 or more.<br><b>Coupon B:</b> flat ₹300 off a bill of ₹3,000 or more.<br><b>Coupon C:</b> ₹120 off for every full ₹1,000 in the bill (bills of ₹1,000 or more).</p>"
    "<p>Items may be billed together or separately at the customer's choice. The store's gross margin on all items is 25%. Ravi notices that many customers ask for their purchases to be split across several bills.</p>")
q(DM, "Quantitative DM: optimisation",
  "A customer buys three items priced ₹2,500, ₹1,900 and ₹1,000. The maximum total discount the customer can obtain is",
  ["₹540", "₹580", "₹600", "₹610"], "C",
  "Single bill of ₹5,400: A = 540, B = 300, C = 600, so 600. Split {₹2,500 + ₹1,900} and {₹1,000}: bill ₹4,400 gives max(440, 300, 480) = 480 and ₹1,000 gives 120, total 600. Other splits: {2,500} + {1,900 + 1,000} = 250 + 290 = 540; {2,500 + 1,000} + {1,900} = 360 + 120 = 480; all three separate = 250 + 120 + 120 = 490. Maximum <b>₹600</b>.", "c2", diff="H", mins=4)
q(DM, "Quantitative DM: coupon comparison",
  "For how many of these single bill values does Coupon A give a strictly larger discount than both B and C: ₹2,300; ₹2,700; ₹3,300; ₹3,800; ₹4,900?",
  ["Two", "Three", "Four", "Five"], "B",
  "₹2,300: A = 230, C = 240 (C wins). ₹2,700: A = 270, C = 240 (A). ₹3,300: A = 330, C = 360 (C). ₹3,800: A = 380, B = 300, C = 360 (A). ₹4,900: A = 490, C = 480 (A). <b>Three</b>.", "c2", diff="H", mins=3)
q(DM, "Quantitative DM: policy response",
  "Which course best serves the store?",
  ["Refuse all split-bill requests without explanation, to prevent abuse.",
   "Work out the margin impact of the coupons under split and unsplit billing, then redesign the rules (for example one coupon per customer per day, or a discount on the total purchase) with advance notice, honouring the current rules until then.",
   "Withdraw Coupons B and C immediately and keep only A.",
   "Let customers split freely, since it is allowed under the offer and nothing needs to change."], "B",
  "Quantify the problem first, then change the rule prospectively and transparently. Refusing without explanation or withdrawing coupons midway breaks the promise made to customers; doing nothing ignores a margin leak.", "c2", diff="M", mins=2)

grp("c3", "Caselet 3: Outstanding or consistent",
    "<p>Rajesh manages ten sales executives. HR's forced rating allows at most one \"Outstanding\" (which carries a double bonus and promotion eligibility). Two executives are candidates. Meena met 105% of her target in each of four quarters and mentored two juniors. Arjun missed his targets in the first two quarters, then closed a ₹3 crore account in the fourth quarter that took his year to 118% of target; that account was won with discounts approved by Rajesh himself, which cut the margin by ₹40 lakh. Ratings are due tomorrow.</p>")
q(DM, "People management: rating decision",
  "What should Rajesh do?",
  ["Rate Arjun \"Outstanding\", since total revenue is what matters.",
   "Rate Meena \"Outstanding\", since consistency matters more than one deal.",
   "Assess both against the same criteria (target attainment, margin, consistency, team contribution), disclose to HR that he approved the discounts on Arjun's account, and then decide, even if it is close.",
   "Rate both \"Outstanding\" and let HR sort out the constraint."], "C",
  "A fair process using the same criteria, with disclosure of Rajesh's own involvement, is best. Both extreme picks pre-judge the criteria, and rating both ignores the forced-rating rule.", "c3", diff="H", mins=2.5)
q(DM, "People management: combination of statements",
  "Rajesh considers these statements about his own role.<br>"
  "<b>I.</b> His approval of the discounts is relevant and should be disclosed.<br>"
  "<b>II.</b> Since he approved the discounts, he is the best person to judge Arjun's performance.<br>"
  "<b>III.</b> He should discuss the margin impact with Arjun before rating.<br>"
  "<b>IV.</b> He should ask HR for a tie-break rule if the criteria give a tie.<br>"
  "Which combination is the most appropriate?",
  ["I and II", "II and III", "I and IV", "I, III and IV"], "D",
  "I (disclosure), III (a fair hearing on the margin issue) and IV (a rule for a tie) are appropriate. II treats his involvement as a qualification when it is a conflict.", "c3", diff="H", mins=2.5)
q(DM, "People management: least relevant",
  "Which consideration is LEAST relevant to the rating?",
  ["The margin lost on Arjun's account", "Meena's mentoring of two juniors", "Which of the two has been in the company longer", "Consistency of performance across the four quarters"], "C",
  "Tenure is not a rating criterion here; the others are directly about performance.", "c3", diff="M", mins=1.5)

grp("c4", "Caselet 4: The viral video",
    "<p>TastyTrails is a restaurant chain with 120 outlets: 40 company-owned and 80 franchised. A video showing a rat in a restaurant kitchen goes viral. It names TastyTrails and one city in the caption, shows an apron that resembles the chain's, and has no other branding. The franchisee in that city says the video is from a different restaurant. Sales across the chain have fallen 18% in three days. The board wants a public statement within hours. Legal advises admitting nothing. The head of operations suggests closing the named outlet for inspection.</p>")
q(DM, "Crisis response: best action",
  "What should the chain do first?",
  ["Issue a statement flatly denying any link between the video and the chain.",
   "Stay silent until the investigation is complete, to avoid making errors.",
   "Issue a short statement acknowledging the concern, announce an immediate independent inspection of the named outlet (closing it temporarily if the inspection needs it), commit to publishing the findings, and say the chain is verifying the video's origin.",
   "Close all 120 outlets for inspection."], "C",
  "A prompt, factual, non-defensive statement with a verifiable commitment protects trust without asserting what is not yet known. Denial is risky if the video turns out to be genuine; silence lets the story run; closing every outlet is disproportionate.", "c4", diff="H", mins=2.5)
q(DM, "Crisis response: key fact",
  "Which fact would most help decide whether the video is from one of the chain's outlets?",
  ["Whether the kitchen layout, equipment and the video's location data match the named outlet",
   "How many times the video has been shared",
   "Which hashtags were used with the video",
   "Whether a competitor has commented on it"], "A",
  "Matching the physical evidence to the outlet is the most direct test of origin. The other options measure reach or noise.", "c4", diff="M", mins=1.5)
q(DM, "Crisis response: combination of statements",
  "Which pair of statements should the chain AVOID in its public message?<br>"
  "<b>I.</b> Naming the franchisee as responsible.<br>"
  "<b>II.</b> Promising to publish the inspection results.<br>"
  "<b>III.</b> Claiming the video is fake before it is verified.<br>"
  "<b>IV.</b> Describing the steps being taken.",
  ["I and III", "II and IV", "I and II", "III and IV"], "A",
  "Blaming a party or asserting a conclusion before the facts are in is what to avoid. Promising publication and describing steps build credibility.", "c4", diff="M", mins=2)

grp("c5", "Caselet 5: The investor's condition",
    "<p>Kabir (technology) and Zoya (sales) co-founded an ed-tech start-up in Indore with 14 employees. An investor offers ₹5 crore for 30% equity, on the condition that the technology team moves to Bengaluru within three months, with Kabir leading from there. Kabir's father is undergoing treatment in Indore and Kabir says he cannot move for at least a year. Zoya wants to accept: such an offer may not return, and the company has five months of cash left. Three of the five engineers say they would move.</p>")
q(DM, "Start-up dilemma: best course",
  "What is the best course of action?",
  ["Zoya accepts the offer and replaces Kabir with a CTO hired in Bengaluru.",
   "Kabir refuses to move and the funding talks end.",
   "Both put Kabir's constraint and the company's cash position openly on the table, ask the investor about alternatives (Kabir leading remotely with a senior engineer in Bengaluru, a phased move, or staged funding), and explore other funding in parallel, deciding well before the cash runs short.",
   "Borrow from family to cover a year of costs and postpone the decision."], "C",
  "A negotiated, transparent alternative preserves both the relationship and the funding option; the other options either sacrifice a co-founder, the funding, or simply defer the problem.", "c5", diff="H", mins=2.5)
q(DM, "Start-up dilemma: assumption",
  "Which assumption underlies Zoya's argument that she must accept?",
  ["The investor will not negotiate the condition, and no other investor will be available in time.",
   "Kabir's father is not seriously ill.",
   "The engineers would be happier in Bengaluru.",
   "The investor's valuation is fair."], "A",
  "\"Such an offer may not return\" and the five-month cash window only force acceptance if the condition is fixed and alternatives are unavailable.", "c5", diff="H", mins=2)
q(DM, "Start-up dilemma: strongest argument",
  "Which is the best argument for Kabir to put to the investor?",
  ["His father's illness is a private matter and should not be discussed with the investor.",
   "The equity offered should rise to 40% to compensate for the delay.",
   "The core product risk stays covered if Kabir leads remotely with a senior engineer as deputy in Bengaluru, and he commits to relocate after a defined period.",
   "The investor should fund the Indore office instead."], "C",
  "It addresses the investor's concern (technology leadership in the new location) with a concrete, time-bound compromise. The others are unrelated or an unconnected demand.", "c5", diff="H", mins=2)

grp("c6", "Caselet 6: The heritage zone",
    "<p>The administration of a historic city plans to ban petrol two-wheelers from a 3 km² heritage zone from next month, citing air quality (PM2.5 averaging 2.4 times the national limit) and damage to monuments. About 9,000 delivery riders and 30,000 residents use two-wheelers in the zone every day. Public transport covers only 40% of the zone. Shopkeepers fear loss of footfall. A pilot on a single lane showed a 12% fall in local PM2.5.</p>")
q(DM, "Public policy: course of action",
  "What is the best course of action?",
  ["Implement the full ban next month, since the pilot has shown that it works.",
   "Drop the proposal because of the opposition.",
   "Phase it in: begin with the most polluted streets and peak hours, expand shuttle and electric options, allow electric delivery vehicles and resident permits, set measurable targets, and review at three and six months.",
   "Ban only delivery riders, since they are the largest group."], "C",
  "A phased, measured approach protects health and heritage while limiting the burden on livelihoods. Full immediate implementation generalises one lane's result; dropping it ignores the problem; targeting one group is arbitrary.", "c6", diff="H", mins=2.5)
q(DM, "Public policy: indicator",
  "Which indicator would best show whether the phased plan is working?",
  ["The number of fines issued", "The number of complaints received",
   "PM2.5 on the restricted streets compared with comparable unrestricted streets, together with footfall and rider incomes",
   "The number of vehicles registered in the city"], "C",
  "It measures the goal (air quality) against a control and also the cost (footfall, incomes). Fines and complaints measure activity or noise.", "c6", diff="M", mins=2)
q(DM, "Public policy: weakest argument",
  "Which is the weakest argument for an immediate zone-wide ban?",
  ["Monument damage is cumulative and cannot be reversed.",
   "A 12% fall in PM2.5 on one lane shows that the effect across the whole zone would be about the same.",
   "Air quality is 2.4 times the national limit.",
   "Studies of comparable zones show public-health savings that exceed the economic cost of such bans."], "B",
  "A one-lane pilot cannot be extrapolated to the whole zone, where traffic, geometry and substitution differ.", "c6", diff="H", mins=2)

grp("c7", "Caselet 7: Line 3",
    "<p>Imran, a night-shift supervisor at a chemical plant, notices that the pressure-relief valve on reactor line 3 has been sticking on and off for six weeks. Maintenance logged it twice as minor and fixed it by cleaning. A safety audit last month rated valve wear as medium risk on all three lines. Replacing the valves needs a 10-day shutdown and ₹40 lakh. The plant has a ₹9 crore order due in 12 days, with a penalty of ₹1 crore for delay. The production manager says, \"It has been like this for years and nothing has happened.\" Company policy says any repeated malfunction of a pressure-safety device requires a formal risk assessment before continued operation. The next shift starts in two hours.</p>")
q(DM, "Safety vs production: first step",
  "What should Imran do before the next shift?",
  ["Continue operating and raise the matter at the next safety meeting.",
   "Shut all three lines immediately and inform the CEO.",
   "Treat the repeated malfunction as triggering the formal assessment: hold line 3 until a qualified engineer completes it or gives an interim sign-off with compensating controls, and escalate to the plant head in writing with the maintenance log and the audit finding.",
   "Replace the valve himself overnight."], "C",
  "The policy trigger has been met; the proportionate response is to hold the affected line pending a qualified assessment and escalate with evidence. Shutting everything without assessment overreacts; continuing or a DIY repair breaches process.", "c7", diff="X", mins=3)
q(DM, "Safety vs production: interim control",
  "If line 3 is allowed to run on interim sign-off, which control is the most valuable?",
  ["Continuous pressure monitoring with a defined manual-shutdown trigger set by the engineer, and a trained operator stationed at the line",
   "Shortening the shift length",
   "Asking the operators to sign a waiver",
   "Informing the customer about a possible delay"], "A",
  "A monitored, pre-agreed shutdown threshold directly addresses the failure mode. Waivers do not reduce risk, shorter shifts do not touch the valve, and informing the customer is unrelated to safety.", "c7", diff="H", mins=2.5)
q(DM, "Safety vs production: combination of statements",
  "The plant head weighs these statements.<br>"
  "<b>I.</b> The ₹1 crore penalty is a bounded, quantifiable cost, whereas an overpressure failure could have unbounded consequences.<br>"
  "<b>II.</b> The valve has not failed in years, so the risk is low.<br>"
  "<b>III.</b> Policy requires assessment, and skipping it would expose the company to regulatory and legal liability.<br>"
  "<b>IV.</b> A 10-day shutdown cannot be afforded under any circumstances.<br>"
  "Which statements best support holding line 3 until it is assessed?",
  ["I and III", "II and IV", "I and IV", "II and III"], "A",
  "I (asymmetry of consequences) and III (policy and liability) are reasons to hold the line. II confuses absence of past failure with low risk; IV is an absolute that is not justified.", "c7", diff="H", mins=2.5)

# =================================================================== VALR (26)
VA = "VA"
grp("poem", "Poem (Questions 50 and 51)",
    "<div class=\"poem\"><b>Winter Triangulation</b><br><br>"
    "I measured the field with a borrowed chain,<br>its links a little long, as links will grow<br>from being asked to say what ground is worth.<br>"
    "My father paced the same field to the inch<br>and called the error mine, then called it weather.<br><br>"
    "Between us, boundary stones that neither set<br>but both consult, like old men's reasoned silence.<br>"
    "When snow comes down it settles every line<br>to one white argument. No title stands.<br>Spring brings the argument back, by degrees, as mud.<br><br>"
    "I keep the chain. Its length is what I owe<br>to someone's honest guess, and to the ground<br>that never once agreed to be a number.</div>")
q(VA, "Poem: image",
  "\"Its links a little long, as links will grow / from being asked to say what ground is worth.\" The speaker suggests that",
  ["measuring instruments absorb the distortions of the purposes for which they are used",
   "the speaker was careless in handling the chain",
   "the father was dishonest about the field's size",
   "surveying is too costly to be done well"], "A",
  "The chain's links \"grow\" from being asked to put a value on ground: the instrument is bent by the use made of it.", "poem", diff="H", mins=2.5)
q(VA, "Poem: closing stance",
  "The last three lines suggest that the speaker",
  ["rejects surveying as pointless",
   "blames the father for the inaccuracy",
   "believes the ground can eventually be given an exact value",
   "accepts measurement as an inherited, provisional human estimate that the land itself has never endorsed"], "D",
  "\"What I owe to someone's honest guess\" and the ground that \"never agreed to be a number\" together present measure as inherited, provisional and unconsented to by the land.", "poem", diff="X", mins=3)

grp("rc1", "Passage 1 (Questions 52 to 54)",
    "<p>Suppose you are asked to continue the sequence 2, 4, 6, 8 and you write 10, 12, 14. What fact about your past use of \"add two\" made that the correct continuation, rather than, say, a jump to 1000 after 8? Saul Kripke's famous reading of Wittgenstein presses this question until it becomes uncomfortable. Every finite stretch of your past behaviour is compatible with indefinitely many rules; mental images do not settle the matter either, since an image of a rule is itself open to interpretation. If nothing in the speaker's history fixes what she means, the very idea that a word has a determinate meaning seems to dissolve.</p>"
    "<p>Kripke's sceptic is not, importantly, asking for evidence that you will continue as you did. The challenge is constitutive: it asks whether there was ever a fact of the matter that your past use established. Straight solutions fail in familiar ways. Dispositionalists say that meaning is fixed by what you are disposed to say, yet dispositions are finite and error-prone, and cannot distinguish what you ought to say from what you would say. Platonists posit meanings as abstract objects, but then we must explain how a finite mind grasps them, which restates the problem rather than solving it.</p>"
    "<p>Kripke's own \"sceptical solution\" concedes that no individual fact fixes meaning and relocates the matter to community practice: we may assert that someone means addition when her responses agree with ours across a wide range of cases. Critics reply that this makes meaning hostage to the agreement of a group, which is itself only a collection of individuals, each lacking a determinate fact. Whether the circle is vicious or merely modest is the point on which the interpretation of Wittgenstein continues to divide.</p>")
q(VA, "RC: nature of the challenge",
  "According to the passage, the sceptic's challenge is",
  ["a prediction problem: nothing guarantees that a speaker will go on using a word as she has so far",
   "a constitutive problem: it asks whether any fact about a speaker's past use made it the case that she meant one rule rather than another",
   "an epistemic problem about how others can discover what a speaker means",
   "a psychological problem about why speakers sometimes make errors"], "B",
  "The passage says the sceptic is \"not asking for evidence that you will continue\" and that \"the challenge is constitutive\".", "rc1", diff="H", mins=3)
q(VA, "RC: reasoning",
  "The passage rejects the dispositional account because",
  ["dispositions are shared by communities rather than held by individuals",
   "dispositions are finite and fallible, so they cannot separate what a speaker should say from what she would say",
   "dispositions cannot be observed",
   "mental images of rules are open to interpretation"], "B",
  "The complaint that a rule's image is open to interpretation is made about mental images, not about dispositions.", "rc1", diff="X", mins=3)
q(VA, "RC: critics' point",
  "The critics of Kripke's sceptical solution argue that it",
  ["ignores the fact that communities disagree widely",
   "reintroduces abstract meanings that no finite mind could grasp",
   "grounds meaning in agreement among individuals none of whom, by hypothesis, has a determinate meaning-fact, so the explanation may be circular",
   "makes meaning depend on private mental images"], "C",
  "\"A collection of individuals, each lacking a determinate fact.\"", "rc1", diff="H", mins=2.5)

grp("rc2", "Passage 2 (Questions 55 to 57)",
    "<p>Public services have long been steered by indicators, on the plausible theory that what is measured can be improved. Hospitals report waiting times, schools report examination results, police forces report detection rates. The difficulty, noted in various forms by Donald Campbell and Charles Goodhart, is that an indicator is informative only so long as it is not itself pursued. Once a number carries consequences for the people being measured, they have reason to improve the number by whatever route is cheapest, and the cheapest route is rarely the one that improves the underlying service. Emergency departments that are penalised for patients waiting beyond four hours may discover that a patient can be \"admitted\" to a corridor trolley at minute 235; schools judged on the share of pupils reaching a threshold grade may concentrate effort on pupils just below the line and neglect those far above or below it.</p>"
    "<p>It would be easy to conclude that measurement should be abandoned, but the lesson is subtler. The distortion depends on how well the indicator tracks the goal, how easily it can be gamed, and how costly gaming is relative to genuine improvement. An indicator that is hard to manipulate and tied to an outcome that is itself difficult to fake, such as survival after a given procedure, degrades more slowly than one tied to a process that can be redefined. Moreover, the people measured are not merely adversaries: professional norms often restrain gaming, and heavy reliance on external targets can erode precisely those norms by suggesting that the number, not the craft, is what is valued. The managerial question is therefore not whether to measure but how to combine measures that are difficult to game with enough trust in practitioners that they do not need to be.</p>")
q(VA, "RC: argument",
  "The author suggests that heavy reliance on external targets can be counterproductive partly because it",
  ["makes professionals less willing to be measured",
   "may weaken the professional norms that otherwise restrain gaming",
   "forces services to choose between outcomes and processes",
   "raises the cost of collecting data"], "B",
  "The passage says external targets \"can erode precisely those norms\".", "rc2", diff="H", mins=2.5)
q(VA, "RC: application",
  "Which indicator would the author expect to degrade most slowly under pressure?",
  ["The proportion of referral letters answered within ten days",
   "The proportion of risk-assessment forms completed",
   "The five-year survival rate after a given cancer operation",
   "The number of patients seen by a specialist within two weeks of referral"], "C",
  "Survival is an outcome that is hard to fake; the others are processes that can be redefined or processed to hit the target.", "rc2", diff="H", mins=2)
q(VA, "RC: example",
  "The corridor-trolley example is used to illustrate that",
  ["hospitals lack the capacity to treat patients quickly",
   "waiting times cannot be measured accurately",
   "a process measure can be met by redefining the process without improving the service",
   "targets should be set more tightly"], "C",
  "A patient is \"admitted\" to a trolley at minute 235 so the number improves, not the care.", "rc2", diff="M", mins=2)

grp("rc3", "Passage 3 (Questions 58 to 60)",
    "<p>Readers of fiction are taught to distinguish a reliable narrator from an unreliable one, as though trustworthiness were a property that a narrator either has or lacks. But the distinction is cruder than the best novels it is applied to. In the first-person narration of a self-deceiving character, the reader is rarely invited to discount everything said; what the text invites instead is a double reading, in which the narrator's account is retained as testimony about what she wants to be true while the surrounding details are allowed to testify against it. The gap between these two readings is where the effect lives.</p>"
    "<p>Wayne Booth's influential account located unreliability in the distance between the narrator's values and those of the \"implied author\", the figure the reader infers as the novel's source of norms. The notion is useful but depends on a stable inference about the implied author, which many modern novels refuse to supply. When a narrator's judgement is mistaken in one respect and acute in another, or when the text withholds the norm against which the mistake might be measured, the reader cannot settle on a consistent discount. Some critics treat this as a failure of clarity. It is better seen as a change in what the reader is asked to do: not to correct the narrator, but to hold her self-understanding and the evidence against it in view at once, and to feel the cost of each. A novel that allows its narrator's self-deception to be recoverable by the reader gives the pleasure of detection; one that leaves it undecidable gives something closer to moral vertigo.</p>")
q(VA, "RC: main idea",
  "The main point of the passage is that",
  ["narrators in first-person fiction are usually dishonest",
   "the reliable/unreliable distinction oversimplifies novels in which a reader must hold a narrator's account and contrary evidence together",
   "Wayne Booth's notion of the implied author should be abandoned",
   "readers should always correct a narrator's mistakes"], "B",
  "The first paragraph says the distinction is \"cruder than the best novels\"; the second develops the \"hold in view at once\" idea.", "rc3", diff="H", mins=2.5)
q(VA, "RC: author's attitude",
  "The author's view of critics who see undecidable narration as a failure of clarity is that they",
  ["misjudge what such narration asks of the reader, treating a change in the reader's task as a failure",
   "are right that Booth's theory has been abandoned",
   "have never read modern novels",
   "overvalue the pleasure of detection"], "A",
  "\"It is better seen as a change in what the reader is asked to do.\"", "rc3", diff="H", mins=2.5)
q(VA, "RC: application",
  "Which of the following best illustrates the \"moral vertigo\" the author describes?",
  ["A narrator who lies throughout and is exposed in the final chapter",
   "A narrator whose account of her husband's illness is contradicted by details, but the text never settles which version is right, so that each reading is morally costly",
   "A third-person narrator who knows all of the characters' thoughts",
   "A narrator who is mistaken about the date of an event"], "B",
  "Vertigo arises when the self-deception is undecidable and each reading carries a moral cost; a narrator who is exposed at the end gives the pleasure of detection instead.", "rc3", diff="H", mins=2.5)

grp("rc4", "Passage 4 (Questions 61 to 63)",
    "<p>A crucial experiment, so the textbook story goes, decides between two rival theories: if the predicted result does not occur, one theory is refuted. Pierre Duhem observed that this story misdescribes physics. A theory never confronts an experiment alone; to derive a prediction we need auxiliary assumptions about the instruments, the background conditions and the behaviour of the materials involved. When a prediction fails, logic tells us only that the conjunction of the theory and these auxiliaries is false, not which conjunct is to blame. The physicist may revise the auxiliaries and keep the theory, or the reverse, and nothing in the failed prediction dictates the choice.</p>"
    "<p>Quine drew a more radical conclusion: since any belief can be preserved by adjusting others, the unit of empirical significance is not the single hypothesis but the whole web of belief. Critics reply that this overstates the point. In practice, scientists do not treat all adjustments as equally acceptable; some revisions disturb a vast number of well-supported results, others are local and cheap, and scientists prefer the cheap ones. This is not logic but judgement, and Duhem called it \"good sense\". The result is a modest holism: logic underdetermines theory choice, but a shared sense of which revisions are costly narrows the field in ways that can be defended and, occasionally, studied.</p>"
    "<p>The history of science offers cases on both sides. The anomaly in Uranus's orbit was resolved by positing an unseen planet, Neptune, which was then found; the anomaly in Mercury's perihelion was met by positing another unseen planet, Vulcan, which never was. The same strategy, saving the theory by adding an auxiliary, worked once and failed once, and nothing in the logic of the two situations distinguishes them in advance.</p>")
q(VA, "RC: function of example",
  "The Uranus and Mercury cases are used to show that",
  ["unseen planets are usually found",
   "adding an auxiliary hypothesis to save a theory cannot be judged sound or unsound on logical grounds alone",
   "Newtonian theory was refuted by Mercury",
   "astronomers prefer cheap revisions to costly ones"], "B",
  "\"Nothing in the logic of the two situations distinguishes them in advance.\"", "rc4", diff="H", mins=2.5)
q(VA, "RC: inference",
  "\"Modest holism\", as described in the passage, implies that",
  ["theory choice is arbitrary",
   "logic leaves theory choice open, but judgement about the cost of revisions narrows the options",
   "no belief can ever be revised",
   "experiments never bear on theories"], "B",
  "The \"modest\" version keeps underdetermination by logic but adds the defensible, partly studiable role of judgement.", "rc4", diff="H", mins=2)
q(VA, "RC: weaken",
  "Which of the following, if true, would most weaken the critics of Quine's position described in the passage?",
  ["Scientists generally prefer revisions that disturb few well-supported results.",
   "Failed predictions are rare in mature sciences.",
   "Historical studies show that scientists are as likely to accept revisions that disturb many well-supported results as to accept local, cheap ones.",
   "Auxiliary assumptions are seldom stated explicitly."], "C",
  "The critics rely on scientists preferring cheap revisions; if scientists show no such preference, that claim fails. A strengthens the critics; B and D are irrelevant.", "rc4", diff="X", mins=3)

grp("rc5", "Passage 5 (Questions 64 to 66)",
    "<p>Garrett Hardin's 1968 essay \"The Tragedy of the Commons\" gave a generation of policymakers a short argument: where a resource is open to all, each user gains the full benefit of taking more while the cost is shared, so rational users will overuse it and ruin it; the remedies are privatisation or state control. Elinor Ostrom spent her career showing that the premise is narrower than the conclusion suggests. Hardin's herders cannot communicate, cannot monitor one another and cannot sanction free-riders. Real commons, from Swiss alpine meadows to Japanese forests and Spanish irrigation districts, often do all three, and some have survived for centuries without either private titles or a central authority.</p>"
    "<p>Ostrom did not claim that commons always succeed. She distilled a set of design features that recur in the long-lived cases: clear boundaries on who may use the resource; rules matched to local conditions; arrangements allowing users to take part in changing the rules; monitoring by users or those accountable to them; graduated sanctions; cheap ways of resolving disputes; and recognition by outside authorities of the community's right to organise. Where these were missing, as when a central government imposed uniform quotas on local fisheries and displaced working local arrangements, outcomes were frequently worse than before.</p>"
    "<p>Sceptics note that these studies are mostly of small, stable communities with long histories, and doubt that they scale to problems such as the global atmosphere. Ostrom's reply was not that the lessons transfer unchanged, but that polycentric arrangements, in which many overlapping units each handle part of the problem, preserve what the small cases do well while allowing coordination across them. Whether that answer is enough for planetary problems remains the open question.</p>")
q(VA, "RC: argument",
  "According to the passage, Hardin's argument fails for many real commons because",
  ["real users are not rational",
   "its premise that users cannot communicate, monitor or sanction one another does not describe those commons",
   "private titles always protect resources better",
   "central authorities have always managed them well"], "B",
  "Ostrom showed the premise is narrower than the conclusion: real commons often do all three.", "rc5", diff="M", mins=2)
q(VA, "RC: application",
  "Which of the following would Ostrom most likely give as the reason for the worse outcomes after central quotas were imposed on local fisheries?",
  ["The quotas were set too low.",
   "The fishers lacked private titles.",
   "The quotas displaced working local arrangements, removing users' part in making and adapting the rules.",
   "Monitoring was carried out by the users themselves."], "C",
  "The passage names \"displaced working local arrangements\" and lists participation in changing the rules as a design feature.", "rc5", diff="H", mins=2.5)
q(VA, "RC: inference",
  "Taken together, the sceptics' objection and Ostrom's reply imply that Ostrom treats the small-scale cases as",
  ["a template to be copied unchanged at larger scales",
   "evidence that global problems cannot be solved",
   "a source of design principles that can inform a larger structure made of many overlapping units",
   "a refutation of the sceptics"], "C",
  "She does not say the lessons transfer unchanged; polycentric arrangements \"preserve what the small cases do well while allowing coordination\".", "rc5", diff="H", mins=2.5)

q(VA, "Critical reasoning: flaw",
  "Of the thirty fastest-growing firms in the country, twenty-four are led by founders who dropped out of college. A commentator concludes that dropping out improves a founder's chance of leading a fast-growing firm. The reasoning is most vulnerable to criticism because it",
  ["relies on a sample chosen for its success, without information about how dropouts fare among firms that did not grow fast",
   "assumes that every founder is also the leader of the firm",
   "mistakes an effect for its cause",
   "generalises from a sample that is too small to be meaningful"], "A",
  "Selecting on the outcome (fast growth) and counting dropouts says nothing about the base rate of dropouts among all founders, including failures.", diff="H", mins=2.5)
q(VA, "Critical reasoning: parallel flaw",
  "All the council's members attended the meeting. Some who attended the meeting voted against the proposal. So some council members voted against the proposal.<br>Which of the following arguments contains the most similar flaw?",
  ["Some of the firm's lawyers passed the bar. All who passed the bar are litigators. So some of the firm's lawyers are litigators.",
   "All of the firm's lawyers passed the bar. Some who passed the bar are litigators. So some of the firm's lawyers are litigators.",
   "No lawyer is a litigator. All litigators passed the bar. So no lawyer passed the bar.",
   "All litigators passed the bar. All who passed the bar are lawyers. So all litigators are lawyers."], "B",
  "Form: All A are B; some B are C; so some A are C (invalid, since the C's within B may lie outside A). Only the argument \"All of the firm's lawyers passed the bar. Some who passed the bar are litigators…\" has this form. The \"some … all\" version is valid, the chain ending \"all litigators are lawyers\" is valid, and the \"no lawyer\" argument is a different invalid form.", diff="X", mins=3)
q(VA, "Critical reasoning: evaluate",
  "A city plans to replace its diesel bus fleet with electric buses, arguing that this will lower the city's transport emissions. Which of the following would it be most important to know in order to evaluate the argument?",
  ["Whether the electricity that will charge the buses is generated in ways that emit less per kilometre of bus travel than the diesel they replace",
   "Whether electricity is cheaper per kilometre than diesel",
   "Whether other cities have made the same switch",
   "Whether the new buses will carry more passengers per trip"], "A",
  "The claim is about emissions, so what matters is the emissions of the electricity used. Cost and imitation are irrelevant; capacity affects service, not emissions per kilometre.", diff="M", mins=2)
q(VA, "Critical reasoning: weaken",
  "A study found that employees who worked from home at least three days a week were promoted less often than those who worked in the office. A manager concludes that remote work harms an employee's chances of promotion. Which of the following, if true, most weakens this conclusion?",
  ["The study covered only one company.",
   "Remote employees reported higher job satisfaction.",
   "Employees who chose remote work were disproportionately those who had told their managers that they did not want promotion.",
   "Office employees worked longer hours on average."], "C",
  "If remote workers were already less interested in promotion, the gap may be due to that preference, not remote work itself. A single-company study is a weak objection, job satisfaction is irrelevant, and longer office hours could even support the manager.", diff="H", mins=2.5)

q(VA, "Para jumbles",
  "Arrange the five sentences into a coherent paragraph.<br>"
  "<b>A.</b> The consequence is that a map, once drawn, begins to lend its simplifications to the land it describes.<br>"
  "<b>B.</b> Early cartographers knew their charts were provisional and annotated them with doubts.<br>"
  "<b>C.</b> With the spread of printing, those annotations were dropped as costly to engrave and unsettling to buyers.<br>"
  "<b>D.</b> What had been a record of uncertain knowledge hardened into an authority about the world.<br>"
  "<b>E.</b> Sovereigns, seeing this, began to commission maps to settle claims instead of merely depicting them.",
  ["BCDAE", "BDCAE", "CBDAE", "BCADE"], "A",
  "B states the starting position; C says what printing changed; D gives the result of that change; A (\"the consequence\") follows from D; E (\"seeing this\") uses the consequence.", diff="H", mins=2.5)
q(VA, "Para jumbles",
  "Arrange the five sentences into a coherent paragraph.<br>"
  "<b>P.</b> This is why a wage rise that lifts a worker above a benefits threshold can leave her poorer.<br>"
  "<b>Q.</b> Many welfare programmes withdraw support gradually as income rises, so the effective tax rate on earnings can exceed the statutory one.<br>"
  "<b>R.</b> At certain income bands, each extra pound earned can cost more than a pound in lost benefits.<br>"
  "<b>S.</b> Economists call the resulting barrier a poverty trap, though \"trap\" hides how often it is simply arithmetic.<br>"
  "<b>T.</b> The design question is therefore how to taper support without making work unprofitable.",
  ["QRPST", "QPRST", "RQPST", "QRSPT"], "A",
  "Q states the mechanism; R specifies the extreme case; P (\"this is why\") draws the consequence; S names it; T (\"therefore\") concludes with the design issue.", diff="H", mins=2.5)

q(VA, "Vocabulary: fill in the blank",
  "The negotiator's ______ refusal to concede even trivial points, long after the outcome was clear, turned a settlement into a siege.",
  ["magnanimous", "sanguine", "fastidious", "obdurate"], "D",
  "Obdurate means stubbornly refusing to change one's position; the other options do not fit \"refusal to concede\".", diff="M", mins=1)
q(VA, "Grammar: conditionals",
  "Which of the following sentences is grammatically correct?",
  ["If she would have known the risks, she would not have signed the contract.",
   "Had she known the risks, she would not have signed the contract.",
   "If she had known the risks, she wouldn't sign the contract.",
   "Had she known the risks, she will not have signed the contract."], "B",
  "The past counterfactual takes \"had + past participle\" (or \"if she had known\") with \"would not have + past participle\". The others mismatch tenses or use \"would have\" in the if-clause.", diff="M", mins=1)
q(VA, "Grammar: parallelism",
  "Which of the following sentences is free of error?",
  ["The programme aims to reduce costs, improving quality, and to increase access.",
   "The programme aims at reducing costs, improve quality and increasing access.",
   "The programme aims to reduce costs, improving quality and increase access.",
   "The programme aims to reduce costs, to improve quality and to increase access."], "D",
  "The three infinitive phrases must be parallel. Only the last sentence keeps \"to + verb\" throughout.", diff="M", mins=1)

# =================================================================== GK (20)
GK = "GK"
q(GK, "Current affairs: Nobel 2025", "The 2025 Nobel Peace Prize was awarded to",
  ["Narges Mohammadi", "María Corina Machado", "Alexei Navalny", "Yulia Navalnaya"], "B", "María Corina Machado of Venezuela, for her work promoting democratic rights.", diff="M", mins=0.4)
q(GK, "Current affairs: Nobel 2025", "The 2025 Nobel Prize in Physics recognised work on",
  ["gravitational waves", "quantum entanglement experiments", "macroscopic quantum tunnelling in an electric circuit", "attosecond pulses of light"], "C", "John Clarke, Michel Devoret and John Martinis, for macroscopic quantum tunnelling and energy quantisation in an electric circuit.", diff="M", mins=0.4)
q(GK, "Current affairs: Nobel 2025", "The 2025 Nobel Memorial Prize in Economic Sciences was awarded for work on innovation-driven economic growth to",
  ["Daron Acemoglu, Simon Johnson and James Robinson", "Joel Mokyr, Philippe Aghion and Peter Howitt", "Claudia Goldin", "Ben Bernanke, Douglas Diamond and Philip Dybvig"], "B", "Mokyr, Aghion and Howitt. Acemoglu, Johnson and Robinson won in 2024; Bernanke, Diamond and Dybvig in 2022.", diff="M", mins=0.4)
q(GK, "Current affairs: books", "The 2025 Booker Prize was won by",
  ["Orbital", "Flesh", "Prophet Song", "The Seven Moons of Maali Almeida"], "B", "Flesh by David Szalay (announced 10 November 2025). Orbital won in 2024 and Prophet Song in 2023.", diff="M", mins=0.4)
q(GK, "Current affairs: sport", "In November 2025, India won its first ICC Women's Cricket World Cup title by beating",
  ["Australia", "England", "South Africa", "New Zealand"], "C", "South Africa by 52 runs in the final at Navi Mumbai.", diff="M", mins=0.4)
q(GK, "Current affairs: sport", "India's win over New Zealand in the final of the 2026 men's T20 World Cup, played at Ahmedabad on 8 March 2026, made it the first team to win how many T20 World Cup titles?",
  ["Two", "Three", "Four", "Five"], "B", "Three (2007, 2024, 2026), and the first side to defend the title.", diff="M", mins=0.4)
q(GK, "Current affairs: sport", "Who won the 2026 FIFA World Cup, beating Argentina 1–0 after extra time in the final?",
  ["France", "Spain", "Brazil", "England"], "B", "Spain, at MetLife Stadium on 19 July 2026.", diff="M", mins=0.4)
q(GK, "Current affairs: economy", "The Union Budget 2026–27, presented on 1 February 2026, was unusual because it was",
  ["the first Union Budget presented on a Sunday", "the first presented on a digital tablet", "the first to include a separate Railway Budget", "the first presented in the evening"], "A", "It was the first on a Sunday and the ninth consecutive Budget by Nirmala Sitharaman.", diff="M", mins=0.4)
q(GK, "Current affairs: economy", "From 22 September 2025, India's GST was rationalised into principal slabs of",
  ["5% and 18%, with 40% for sin and luxury goods", "12% and 28%", "5%, 12% and 18%", "3% and 28%"], "A", "The 12% and 28% slabs were removed; 5% and 18% remain, with 40% for sin and luxury goods.", diff="M", mins=0.4)
q(GK, "Current affairs: polity", "Who was sworn in as the 53rd Chief Justice of India on 24 November 2025?",
  ["B. R. Gavai", "Surya Kant", "D. Y. Chandrachud", "Sanjiv Khanna"], "B", "Justice Surya Kant, succeeding Justice B. R. Gavai.", diff="M", mins=0.4)
q(GK, "Current affairs: space", "Shubhanshu Shukla, who flew on the Axiom-4 mission in June 2025, was the",
  ["first Indian to travel to the International Space Station", "first Indian in space", "commander of the mission", "first Indian woman in space"], "A", "First Indian on the ISS; Rakesh Sharma (1984) was the first Indian in space.", diff="M", mins=0.4)
q(GK, "Current affairs: economy", "In December 2026, the RBI's Monetary Policy Committee raised the policy repo rate by 50 basis points to",
  ["5.75%", "6.00%", "6.25%", "6.50%"], "B", "To 6.00%, from 5.50% (a 5–1 vote), citing inflation above the 6% upper tolerance limit.", diff="H", mins=0.5)
q(GK, "Static: polity", "The doctrine of the \"basic structure\" of the Constitution was laid down in",
  ["Golaknath v. State of Punjab", "Kesavananda Bharati v. State of Kerala", "Minerva Mills v. Union of India", "A. K. Gopalan v. State of Madras"], "B", "Kesavananda Bharati (1973).", diff="M", mins=0.4)
q(GK, "Static: polity", "Fundamental Duties were added to the Constitution by the",
  ["24th Amendment", "42nd Amendment", "44th Amendment", "73rd Amendment"], "B", "The 42nd Amendment (1976) inserted Part IVA, Article 51A.", diff="M", mins=0.4)
q(GK, "Static: polity", "The anti-defection law is contained in which Schedule of the Constitution?",
  ["Seventh", "Ninth", "Tenth", "Twelfth"], "C", "The Tenth Schedule, added by the 52nd Amendment (1985).", diff="M", mins=0.4)
q(GK, "Static: economy", "The Bretton Woods institutions are",
  ["the IMF and the World Bank", "the WTO and the IMF", "the World Bank and the BIS", "UNCTAD and the WTO"], "A", "The IMF and the World Bank.", diff="M", mins=0.4)
q(GK, "Static: economy", "NITI Aayog replaced the Planning Commission in",
  ["2012", "2014", "2015", "2017"], "C", "It was set up on 1 January 2015.", diff="M", mins=0.4)
q(GK, "Static: environment", "Which of these was among the first two Ramsar sites designated in India in 1981?",
  ["Loktak Lake", "Chilika Lake", "Sundarbans wetland", "Wular Lake"], "B", "Chilika Lake and Keoladeo National Park.", diff="H", mins=0.5)
q(GK, "Static: environment", "The Montreal Protocol (1987) seeks to phase out",
  ["carbon dioxide emissions", "ozone-depleting substances", "persistent organic pollutants", "trade in endangered species"], "B", "Ozone-depleting substances such as CFCs.", diff="M", mins=0.4)
q(GK, "Static: economy", "SEBI was set up in 1988 and given statutory powers through the SEBI Act of",
  ["1988", "1992", "1995", "2000"], "B", "The SEBI Act, 1992.", diff="M", mins=0.4)

# =================================================================== answer-position balancing
# Options are re-ordered (seeded, deterministic) so the correct letter is spread evenly. Items whose options
# refer to each other by position or numeral (data sufficiency, "I and II" combinations) are left as written.
import random as _random
import re as _re


def _fixed(x):
    o = x["opts"]
    return any(("Statement" in t) or _re.match(r"^(I{1,3}|IV)(,| and )", t) or _re.match(r"^[A-E] and [A-E]$", t) for t in o)


_rng = _random.Random(2027)
for _sec in ("QA", "DM", "VA", "GK"):
    _xs = [x for x in QS if x["sec"] == _sec]
    _elig = [x for x in _xs if not _fixed(x)]
    _have = {k: sum(1 for x in _xs if _fixed(x) and x["ans"] == k) for k in "ABCD"}
    _tot = len(_xs)
    _goal = {k: _tot // 4 + (1 if i < _tot % 4 else 0) for i, k in enumerate(_rng.sample("ABCD", 4))}
    _targets = [k for k in "ABCD" for _ in range(max(0, _goal[k] - _have[k]))]
    while len(_targets) < len(_elig):
        _targets.append(_rng.choice("ABCD"))
    _targets = _targets[:len(_elig)]
    _rng.shuffle(_targets)
    for _x, _t in zip(_elig, _targets):
        _correct = _x["opts"]["ABCD".index(_x["ans"])]
        _others = [o for i, o in enumerate(_x["opts"]) if "ABCD"[i] != _x["ans"]]
        _rng.shuffle(_others)
        _ti = "ABCD".index(_t)
        _x["opts"], _x["ans"] = _others[:_ti] + [_correct] + _others[_ti:], _t

# =================================================================== structure
SECTIONS = [("QA", "QA-DI", 1, 28), ("DM", "Decision Making", 29, 49), ("VA", "VALR", 50, 75), ("GK", "General Knowledge", 76, 95)]
assert len(QS) == 95, len(QS)
for key, _, a, b in SECTIONS:
    assert all(x["sec"] == key for x in QS[a - 1:b]), key
