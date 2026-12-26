# XAT 2027 mock paper: question bank (single source for the web page and the answer-key PDF).
# Pattern assumed: Part 1 = QA-DI (28) + Decision Making (21) + VALR (26) = 75, then Part 2 = GK (20).
# Text fields hold light HTML (b, i, sup, br). Explanations use reportlab-safe markup (b, i, br/).

QS = []
GROUPS = {}


def grp(gid, title, html):
    GROUPS[gid] = {"title": title, "html": html}


def q(sec, topic, text, opts, ans, expl, group=None):
    assert len(opts) == 4 and ans in "ABCD"
    QS.append({"id": len(QS) + 1, "sec": sec, "topic": topic, "text": text,
               "opts": opts, "ans": ans, "expl": expl, "group": group})


def table(head, rows, cls=""):
    h = "".join(f"<th>{c}</th>" for c in head)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows)
    return f'<div class="tw"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'


# ------------------------------------------------------------------ QA-DI (28)
QA = "QA"
q(QA, "Algebra: functional equation",
  "A function f satisfies f(x) + 2f(1/x) = 3x for every non-zero real x. The value of f(2) is",
  ["−1", "0", "1", "2"], "A",
  "Replace x by 1/x: f(1/x) + 2f(x) = 3/x. Eliminate f(1/x): f(x) + 2(3/x − 2f(x)) = 3x, so −3f(x) = 3x − 6/x and f(x) = 2/x − x. Hence f(2) = 1 − 2 = <b>−1</b>.")
q(QA, "Geometry: incircle",
  "In a right-angled triangle with sides 9, 12 and 15, the distance from the right-angle vertex to the centre of the inscribed circle is",
  ["3", "3√2", "4.5", "6"], "B",
  "Inradius r = (9 + 12 − 15)/2 = 3. The incentre is 3 units from each leg, so its distance from the right-angle vertex is 3√2.")
q(QA, "Number theory: remainders",
  "The remainder when 7<sup>100</sup> is divided by 1000 is",
  ["201", "401", "1", "601"], "C",
  "7<super>4</super> = 2401 ≡ 401 (mod 1000) is the trap. 7<super>20</super> = (1 + 2400)<super>5</super> ≡ 1 + 5·2400 ≡ 1 (mod 1000), because every later term is a multiple of 1000. So 7<super>100</super> = (7<super>20</super>)<super>5</super> ≡ <b>1</b>.")
q(QA, "Arithmetic: time and work",
  "A and B together can complete a job in 12 days, B and C together in 15 days, and C and A together in 20 days. Working alone, A will complete the job in",
  ["30 days", "36 days", "40 days", "45 days"], "A",
  "1/12 + 1/15 + 1/20 = 1/5 = 2(A + B + C), so A + B + C = 1/10 per day. A = 1/10 − (B + C) = 1/10 − 1/15 = 1/30, i.e. <b>30 days</b>.")
q(QA, "Geometry: common tangents",
  "Two circles of radii 11 and 4 have their centres 25 apart. The sum of the length of one direct common tangent and one transverse (internal) common tangent is",
  ["36", "40", "44", "48"], "C",
  "Direct = √(25² − (11 − 4)²) = 24. Transverse = √(25² − (11 + 4)²) = 20. Sum = <b>44</b>.")
q(QA, "Number theory: divisors",
  "How many positive divisors of 2<sup>5</sup> · 3<sup>4</sup> · 5<sup>2</sup> are perfect squares?",
  ["12", "18", "24", "30"], "B",
  "A divisor is a perfect square when every exponent is even. Exponent of 2: {0, 2, 4} = 3 ways; of 3: {0, 2, 4} = 3 ways; of 5: {0, 2} = 2 ways. 3 × 3 × 2 = <b>18</b>.")
q(QA, "Modern maths: permutations",
  "How many 4-digit numbers with all digits distinct, formed using only the digits 0 to 7, are divisible by 5?",
  ["330", "360", "375", "390"], "D",
  "Ends in 0: 7 · 6 · 5 = 210. Ends in 5: first digit cannot be 0 or 5 (6 ways), then the middle two digits come from the remaining 6 digits (6 · 5 = 30), giving 180. Total <b>390</b>.")
q(QA, "Number theory: Diophantine",
  "The number of ordered pairs (x, y) of positive integers satisfying 1/x + 1/y = 1/12 is",
  ["12", "13", "14", "15"], "D",
  "Rearranging: (x − 12)(y − 12) = 144. Both factors must be positive (two negative factors give a product of at most 121). 144 = 2<super>4</super>·3<super>2</super> has 15 divisors, so <b>15</b> ordered pairs.")
q(QA, "Geometry: solids",
  "A sphere is inscribed in a cube of side 6 cm, and a smaller cube is then inscribed in this sphere (all its vertices lie on the sphere). The ratio of the volume of the larger cube to that of the smaller cube is",
  ["9", "3", "6√3", "3√3"], "D",
  "The sphere's diameter 6 equals the smaller cube's space diagonal, so its side a satisfies a√3 = 6, a = 2√3. Volume ratio = (6/(2√3))³ = (√3)³ = <b>3√3</b>.")
q(QA, "Arithmetic: mixtures",
  "A trader mixes rice costing ₹40 per kg with rice costing ₹55 per kg and sells the mixture at ₹54 per kg, making a profit of 20%. The ratio of the cheaper rice to the costlier rice in the mixture is",
  ["2 : 1", "1 : 2", "3 : 2", "3 : 1"], "A",
  "Cost price of the mixture = 54/1.2 = ₹45. By alligation, cheaper : costlier = (55 − 45) : (45 − 40) = 10 : 5 = <b>2 : 1</b>.")
q(QA, "Modern maths: probability",
  "Two fair dice are rolled. Given that the sum exceeds 7, the probability that at least one die shows a 6 is",
  ["3/5", "1/2", "2/3", "3/4"], "A",
  "Sums of 8 to 12 can occur in 5 + 4 + 3 + 2 + 1 = 15 ways. Those containing a 6: (2,6), (3,6), (4,6), (5,6) and their mirror images, plus (6,6) = 9. Probability = 9/15 = <b>3/5</b>.")
q(QA, "Number theory: factorial powers",
  "The highest power of 12 that divides 50! is",
  ["19", "20", "21", "22"], "D",
  "12 = 2²·3. Power of 2 in 50! = 25 + 12 + 6 + 3 + 1 = 47, which supports ⌊47/2⌋ = 23 factors of 4. Power of 3 = 16 + 5 + 1 = 22. The binding constraint is 3, so the answer is <b>22</b>.")
q(QA, "Geometry: coordinate geometry / optimisation",
  "A rectangle with sides parallel to the axes has one vertex at the origin and the opposite vertex on the line 3x + 4y = 24, in the first quadrant. The maximum possible area of the rectangle is",
  ["9", "12", "14", "16"], "B",
  "With vertex (x, y) on the line, y = (24 − 3x)/4, so area = (3/4)·x(8 − x). This is largest at x = 4, giving (3/4)·16 = <b>12</b>.")
q(QA, "Number theory: last two digits",
  "The last two digits of 13<sup>2026</sup> are",
  ["09", "29", "49", "69"], "A",
  "13<super>20</super> ≡ 1 (mod 100). 2026 = 20·101 + 6, so we need 13<super>6</super>. 13² = 169 ≡ 69; 13<super>4</super> ≡ 69² = 4761 ≡ 61; 13<super>6</super> ≡ 61·69 = 4209 ≡ <b>09</b>.")
q(QA, "Modern maths: sets",
  "Every one of 100 people likes at least one of tea, coffee and juice. 80 like tea, 75 like coffee and 70 like juice. The minimum possible number of people who like all three is",
  ["10", "15", "20", "25"], "D",
  "People who dislike tea, coffee, juice: 20, 25, 30, a total of 75 'dislikes'. Each person dislikes at most 2 items (everyone likes at least one). To minimise those who like all three, make 75 different people each dislike exactly one item. Then 100 − 75 = <b>25</b> like all three.")
q(QA, "Arithmetic: trains",
  "Two trains of lengths 150 m and 100 m run on parallel tracks. Moving in the same direction, the faster train takes 50 seconds to completely overtake the slower one; moving in opposite directions, they take 10 seconds to completely cross each other. The speed of the faster train, in km/h, is",
  ["48", "54", "60", "72"], "B",
  "Combined length 250 m. Same direction: relative speed 250/50 = 5 m/s. Opposite: 250/10 = 25 m/s. Speeds are (25 + 5)/2 = 15 m/s and 10 m/s. 15 m/s = <b>54 km/h</b>.")
q(QA, "Geometry: heights and distances",
  "From the top of a 60 m tall tower, the angles of depression of two points on the ground, on opposite sides of the tower and in line with its foot, are 30° and 60°. The distance between the two points is",
  ["60√3 m", "70√3 m", "80√3 m", "100√3 m"], "C",
  "Distances from the foot: 60/tan 30° = 60√3 and 60/tan 60° = 20√3. Opposite sides, so the sum is <b>80√3 m</b>.")
q(QA, "Number theory: factors",
  "How many positive integers not exceeding 100 have exactly three positive divisors?",
  ["3", "4", "5", "6"], "B",
  "A number has exactly three divisors only if it is the square of a prime: 4, 9, 25, 49 (121 is above 100). So <b>4</b>.")
q(QA, "Number theory: data sufficiency",
  "Is the positive integer n divisible by 36?<br><b>Statement I:</b> n is divisible by 12.<br><b>Statement II:</b> n is divisible by 18.",
  ["Statement I alone is sufficient, but Statement II alone is not",
   "Statement II alone is sufficient, but Statement I alone is not",
   "Both statements together are sufficient, but neither alone is",
   "Even both statements together are not sufficient"], "C",
  "I alone allows n = 12 (no). II alone allows n = 18 (no). Together, n is a multiple of lcm(12, 18) = 36, so the answer is always yes: <b>both together</b>.")

# DI set 1: caselet
grp("di1", "DI set 1 (Questions 20 to 22)",
    "<p>Brijbhushan runs a small micro-finance business. He lent ₹10 lakh in all to farmers in three villages, each loan for exactly 2 years at simple interest: ₹4 lakh in Pindwara at 12% per annum, ₹3 lakh in Quilon at 10% per annum and ₹3 lakh in Rampur at 15% per annum.</p>"
    "<p>At the end of the two years, Pindwara and Rampur repaid in full (principal plus interest), but the farmers of Quilon paid only 75% of the amount due from them (principal plus interest). Brijbhushan had funded the entire ₹10 lakh by borrowing at 9% per annum simple interest for the same two years.</p>")
q(QA, "DI: caselet (lending)",
  "Had all three villages repaid in full, Brijbhushan's total interest income over the two years would have been",
  ["₹2,16,000", "₹2,34,000", "₹2,46,000", "₹2,64,000"], "C",
  "Pindwara: 4,00,000 × 12% × 2 = 96,000. Quilon: 3,00,000 × 10% × 2 = 60,000. Rampur: 3,00,000 × 15% × 2 = 90,000. Total <b>₹2,46,000</b>.", "di1")
q(QA, "DI: caselet (lending)",
  "Considering what was actually collected, Brijbhushan's gain on the ₹10 lakh he lent, averaged per year over the two years as a simple rate, is",
  ["6.8%", "7.8%", "8.4%", "9.6%"], "B",
  "Due: Pindwara 4,96,000; Quilon 3,60,000 (75% paid = 2,70,000); Rampur 3,90,000. Collected = 4,96,000 + 2,70,000 + 3,90,000 = 11,56,000. Gain = 1,56,000 on 10,00,000 over 2 years = <b>7.8%</b> per year.", "di1")
q(QA, "DI: caselet (lending)",
  "After paying the interest on his own borrowing (and returning the ₹10 lakh principal), Brijbhushan's net result over the two years is",
  ["Loss of ₹36,000", "Profit of ₹24,000", "Break-even", "Loss of ₹24,000"], "D",
  "Interest on his borrowing = 10,00,000 × 9% × 2 = 1,80,000. His gain from lending is 1,56,000. Net = 1,56,000 − 1,80,000 = <b>a loss of ₹24,000</b>.", "di1")

# DI set 2: table
grp("di2", "DI set 2 (Questions 23 to 25)",
    "<p>A company sells five products. The table gives sales (in ₹ crore) in 2023 and 2024 and each product's profit margin in 2024, expressed as a percentage of that product's 2024 sales.</p>" +
    table(["Product", "Sales 2023", "Sales 2024", "Profit margin 2024"],
          [["P1", "120", "150", "20%"], ["P2", "200", "180", "10%"], ["P3", "80", "120", "25%"],
           ["P4", "150", "210", "15%"], ["P5", "50", "40", "30%"]]))
q(QA, "DI: table",
  "Total sales of the five products grew from 2023 to 2024 by",
  ["16.67%", "15%", "18%", "20%"], "A",
  "2023 total = 600; 2024 total = 700. Growth = 100/600 = <b>16.67%</b>.", "di2")
q(QA, "DI: table",
  "The company's overall profit margin in 2024, on its total sales, was closest to",
  ["16.4%", "17.0%", "17.4%", "18.2%"], "C",
  "Profits (₹ crore): 30 + 18 + 30 + 31.5 + 12 = 121.5. 121.5/700 = 17.36%, closest to <b>17.4%</b>.", "di2")
q(QA, "DI: table",
  "Suppose that in 2025 each product's sales change over 2024 by the same percentage as they changed from 2023 to 2024. Total sales in 2025 (₹ crore) would be",
  ["821.5", "832.5", "843.5", "855.5"], "D",
  "Growth factors: P1 1.25, P2 0.9, P3 1.5, P4 1.4, P5 0.8. 2025 sales: 187.5 + 162 + 180 + 294 + 32 = <b>855.5</b>.", "di2")

# DI set 3: nested (sunburst-style) shares
grp("di3", "DI set 3 (Questions 26 to 28)",
    "<p>A company's 2024 revenue was ₹1,000 crore. The inner ring below splits revenue by region; the outer ring splits each region's revenue among products A, B and C. Profit margins (on revenue) are 10% for A, 20% for B and 15% for C, in every region.</p>" +
    table(["Region", "Share of total revenue", "A", "B", "C"],
          [["North", "40%", "50%", "30%", "20%"], ["South", "35%", "20%", "40%", "40%"],
           ["West", "25%", "40%", "20%", "40%"]]) +
    "<p class=\"note\">Columns A, B and C show each product's share of that region's revenue.</p>")
q(QA, "DI: nested shares",
  "Product C's revenue in the South, as a percentage of C's total revenue, is",
  ["43.75%", "45%", "46.5%", "48%"], "A",
  "South revenue = 350; C is 40% of it = 140. C's total = 80 + 140 + 100 = 320. 140/320 = <b>43.75%</b>.", "di3")
q(QA, "DI: nested shares",
  "The company's total profit, in ₹ crore, is",
  ["140", "144", "147", "150"], "C",
  "Revenue by product: A = 200 + 70 + 100 = 370; B = 120 + 140 + 50 = 310; C = 320. Profit = 37 + 62 + 48 = <b>147</b>.", "di3")
q(QA, "DI: nested shares",
  "Suppose West's revenue rises by 20%, with its product shares unchanged, while the other regions stay as they are. Product B's share in the company's new total revenue is about",
  ["29.5%", "30.5%", "31.0%", "32.0%"], "B",
  "West becomes 300, of which B is 20% = 60. B total = 120 + 140 + 60 = 320. New total = 1,050. 320/1050 = 30.48%, about <b>30.5%</b>.", "di3")

# ------------------------------------------------------------------ Decision Making (21)
DM = "DM"
grp("c1", "Caselet 1: The star analyst",
    "<p>Meera heads the 40-person analytics team at a fintech firm. Karan, her best analyst, produces nearly 30% of the team's client-facing insights. He also interrupts colleagues, takes credit for shared work in meetings, and two junior analysts have asked to be moved to other teams because of him. HR has heard informal grumbles but there is no formal complaint.</p>"
    "<p>A major client review is two weeks away and Karan's models are central to it. Meera's own manager has told her, \"Don't rock the boat before the review.\"</p>")
q(DM, "People management: confronting behaviour",
  "What should Meera do first?",
  ["Wait until the client review is over, since delivery matters most right now.",
   "Remove Karan from the client review to signal that his behaviour is unacceptable.",
   "Meet Karan privately, describe specific behaviours and their impact on the team with examples, agree on expectations, and keep the review plan unchanged.",
   "Ask the juniors to file formal complaints so that action can be justified."], "C",
  "The best first step is direct, specific, private feedback that leaves the client commitment intact. Waiting lets the damage grow; removing him punishes before feedback and risks the review; forcing formal complaints shifts the burden to the juniors.", "c1")
q(DM, "People management: combination of statements",
  "Meera is considering the following responses to the two juniors who asked for transfers.<br>"
  "<b>I.</b> Grant both transfers immediately to avoid further conflict.<br>"
  "<b>II.</b> Meet each junior separately, listen, and explain what she is doing about the behaviour.<br>"
  "<b>III.</b> For now, pair each junior with another senior as co-owner of their deliverables.<br>"
  "<b>IV.</b> Tell them this is just Karan's style and they should adapt.<br>"
  "Which combination is best?",
  ["I and IV", "II only", "I and III", "II and III"], "D",
  "II shows that concerns are heard and acted on; III gives interim protection and keeps the juniors productive. I rewards the problem by moving the victims, and IV dismisses the concern. II alone is sound but leaves the juniors exposed for two weeks.", "c1")
q(DM, "People management: reasoning",
  "Which is the strongest reason for NOT waiting until the review is over?",
  ["The behaviour is already creating attrition risk, and a private conversation does not endanger the review.",
   "HR will otherwise penalise Meera for the delay.",
   "Karan is likely to leave the firm after the review anyway.",
   "Her manager's instruction has no authority over how she manages her team."], "A",
  "The delay has a cost (attrition, morale) and the conversation has little downside for the deliverable. The other options rest on speculation or an overreach.", "c1")

grp("c2", "Caselet 2: The central kitchen",
    "<p>SnackSutra is a 12-outlet bakery chain. Management plans a central kitchen costing ₹4 crore. Outlets would then sell pre-baked items, and per-outlet costs would fall by 15%. But the \"fresh from the oven\" experience currently drives about 40% of sales. A competitor is also opening nearby.</p>"
    "<p>A two-month pilot at two outlets showed sales down by 6% and costs down by 15%. Before the pilot, costs at these outlets were 80% of sales.</p>")
q(DM, "Business: next step",
  "What should management do next?",
  ["Roll out the central kitchen to all 12 outlets now, since costs fall by 15%.",
   "Cancel the central kitchen, because sales fell in the pilot.",
   "Decide based on what the competitor does after opening next door.",
   "Extend the pilot to a few more outlets of different types, with a hybrid model that keeps signature items baked fresh, and decide on the numbers."], "D",
  "The pilot is short and covers only two outlets, so a wider, hybrid pilot reduces risk while preserving the fresh-baked draw. Full rollout or cancellation ignores the evidence; the competitor is a distraction.", "c2")
q(DM, "Business: numbers inside DM",
  "Based only on the pilot figures, profit per pilot outlet changed by",
  ["a rise of 30%", "a rise of 15%", "a rise of 9%", "a fall of 6%"], "A",
  "Before: sales 100, costs 80, profit 20. After: sales 94, costs 80 × 0.85 = 68, profit 26. Change = 6/20 = <b>+30%</b>.", "c2")
q(DM, "Business: limits of evidence",
  "Which risk of full rollout is a short pilot LEAST able to reveal?",
  ["Erosion, over a longer period, of the fresh-baked appeal that drives 40% of sales",
   "The ₹4 crore capital outlay",
   "The 15% fall in costs",
   "The 6% fall in sales at the pilot outlets"], "A",
  "The pilot already measured cost and sales effects, and the outlay is known. Slow brand erosion is the one effect a two-month window cannot show.", "c2")

grp("c3", "Caselet 3: The taxi claims",
    "<p>Ritu is a finance associate at a mid-sized firm. While reconciling expenses she notices that her manager, Anil, who recently backed her promotion, claimed taxi reimbursements of ₹18,000 over two months on days when leave records show he was off work. It could be an error, or he may have travelled for a client on a day he forgot to mark as work.</p>"
    "<p>Company policy requires employees to report suspected fraud to the compliance helpline and protects people who do so in good faith.</p>")
q(DM, "Ethics: what to do",
  "What is the best course of action for Ritu?",
  ["Ignore it, since it may be an innocent error and Anil has helped her career.",
   "Ask Anil to refund the amount within a week and drop the matter if he does.",
   "Report the factual discrepancy to the compliance helpline as something to be verified, without accusing Anil or discussing it with colleagues.",
   "Share the leave records with the team to see whether others noticed."], "C",
  "The policy requires reporting suspected irregularities. Stating facts without accusation leaves the investigation to compliance, protects Ritu, and is fair to Anil. Option B tips him off and turns her into the judge.", "c3")
q(DM, "Ethics: weighing factors",
  "Which consideration should carry the LEAST weight in Ritu's decision?",
  ["The company policy on reporting suspected fraud",
   "The protection the policy gives to good-faith reporters",
   "The amount involved and the repeated pattern over two months",
   "Anil's support for her promotion"], "D",
  "Personal obligation to a manager must not override a professional duty. The other three are directly relevant.", "c3")
q(DM, "Ethics: aftermath",
  "Compliance later finds it was a data-entry error and clears Anil. He turns cold and gives Ritu only low-priority work. What should Ritu do?",
  ["Complain to the CEO that Anil is retaliating.",
   "Speak to Anil once to clear the air, keep a record of what happens, and escalate to HR only if the treatment continues.",
   "Quit, since the working relationship is beyond repair.",
   "Slow down approvals on Anil's claims in return."], "B",
  "Direct communication first, with documentation as a safeguard, is proportionate. Escalating to the CEO is premature, quitting is extreme, and retaliating is unethical.", "c3")

grp("c4", "Caselet 4: The disputed commission",
    "<p>Divya and Imran, two sales executives, both claim credit for a ₹2 crore deal. CRM logs show Divya made the first call and built the lead. While she was on approved medical leave, HR reassigned the lead to Imran, who ran the final meetings and closed the deal.</p>"
    "<p>The commission policy gives 100% to the \"lead owner recorded in the CRM at closing\". The client says both of them were helpful. Both have appealed to the sales head.</p>")
q(DM, "People management: fair decision",
  "What should the sales head do?",
  ["Award the entire commission to Divya, since she originated the lead.",
   "Award the entire commission to Imran, since the policy credits the recorded CRM owner.",
   "Tell both to settle it between themselves.",
   "Decide an interim split based on documented contributions, explain the reasoning to both, and close the policy gap for future reassignments."], "D",
  "The policy did not anticipate reassignment during approved leave, so applying it literally would be unfair to Divya. An explained interim split plus a policy fix addresses both the case and the cause.", "c4")
q(DM, "People management: information needed",
  "Which information would help most before deciding?",
  ["A timeline of who did what at each stage, the reassignment record, and what the client says about each person's role",
   "Which of the two has more years in the company",
   "Which of the two argues more convincingly",
   "Which of the two the team prefers"], "A",
  "Facts about contribution and process matter. Seniority, persuasiveness and popularity are not valid grounds.", "c4")
q(DM, "People management: combination of statements",
  "To prevent a recurrence, the sales head considers these steps.<br>"
  "<b>I.</b> Add a rule for shared credit on leads reassigned during approved leave.<br>"
  "<b>II.</b> Make CRM ownership immutable once recorded.<br>"
  "<b>III.</b> Scrap commissions on large deals.<br>"
  "<b>IV.</b> Announce the change and apply it only from next quarter.<br>"
  "Which combination is best?",
  ["I and IV", "II and III", "I and III", "II and IV"], "A",
  "I fixes the actual gap; IV applies it prospectively so that no one is penalised retroactively. II makes the gap worse, and III is out of proportion to the problem.", "c4")

grp("c5", "Caselet 5: Two offers",
    "<p>Nisha, 23, has two options. The first is a consulting job at ₹14 lakh a year in a metro city with long hours; she must accept within 10 days. The second is joining her family's small textile business at ₹6 lakh a year in her home town, where she can lead its digitisation. Her father wants her to start within a month.</p>"
    "<p>Nisha has an education loan of ₹10 lakh with an EMI of ₹25,000 a month. She also plans to apply for an MBA next year.</p>")
q(DM, "Personal choice: best action",
  "What is the best course of action for Nisha?",
  ["Accept the consulting offer and tell her father the decision is final.",
   "Join the family business at once to respect her father's wish.",
   "Share her loan position and career plan with her father, explore a phased start for the digitisation project, then decide on the consulting offer before its deadline.",
   "Defer both decisions until the MBA results arrive."], "C",
  "Open discussion with the stakeholder who matters, a creative middle path, and a decision within the actual deadline. Unilateral choices in either direction damage the relationship or her finances; deferring means losing both offers.", "c5")
q(DM, "Personal choice: strongest fact",
  "Which fact most strongly supports taking the consulting job now?",
  ["Consulting hours are long and the city is expensive.",
   "The EMI would take 50% of her family-business pay but only about 21% of the consulting pay.",
   "Her father would be disappointed.",
   "The textile business is in a small town."], "B",
  "EMI per year = ₹3 lakh: 3/6 = 50% of ₹6 lakh against 3/14 ≈ 21% of ₹14 lakh. That is a concrete financial argument. The other options either argue against consulting or are irrelevant.", "c5")
q(DM, "Personal choice: weakest argument",
  "Which is the WEAKEST argument for joining the family business?",
  ["It offers early leadership responsibility.",
   "She can apply digital skills to modernise the firm.",
   "Her father's expectation should settle the matter by itself.",
   "She would be close to her family."], "C",
  "An expectation, without regard to her own finances and goals, is not a decision criterion. The others are genuine benefits.", "c5")

grp("c6", "Caselet 6: The one-time grant",
    "<p>The Municipal Commissioner of a mid-sized city has a one-time grant of ₹6 crore. The options are: (X) a flyover that saves 15 minutes a day for about 40,000 vehicles; (Y) upgrading 12 urban health clinics serving about 1.5 lakh residents, many on low incomes; or (Z) solar street lights in 30 wards.</p>"
    "<p>Local traders back X, NGOs back Y, and councillors are divided. Elections are eight months away.</p>")
q(DM, "Public policy: approach",
  "What should the Commissioner do?",
  ["Fund the flyover, since it is the most visible before the elections.",
   "Split the grant equally across the three projects.",
   "Put it to a council vote without further analysis.",
   "Set criteria such as reach, equity, urgency and recurring cost, consult stakeholders, and decide using the documented criteria."], "D",
  "A transparent, criteria-based decision is defensible and repeatable. An equal split dilutes every project and a bare vote invites politics.", "c6")
q(DM, "Public policy: criteria",
  "Which criterion is LEAST appropriate for the decision?",
  ["Which project councillors can claim credit for before the elections",
   "Number of residents who benefit",
   "Benefit to low-income residents",
   "Recurring maintenance cost to the corporation"], "A",
  "Electoral credit is a political interest, not a public-value criterion.", "c6")
q(DM, "Public policy: legitimacy",
  "Which step best reduces the perception that the decision is political?",
  ["Announce the choice only after the elections.",
   "Publish the criteria and the scoring of each option before announcing the decision.",
   "Keep deliberations confidential to avoid lobbying.",
   "Ask traders and NGOs to jointly nominate the winner."], "B",
  "Publishing the criteria and scores makes the process checkable. Delaying or hiding it increases suspicion.", "c6")

grp("c7", "Caselet 7: Falling orders",
    "<p>A 200-employee manufacturing firm faces a 20% drop in orders and must cut costs by ₹3 crore a year. The CEO's options are laying off 25 workers, a 10% pay cut for all managers, or a four-day week for shop-floor staff with proportionate pay. The union has threatened to strike if there are layoffs.</p>")
q(DM, "People management: crisis communication",
  "What should the CEO do first?",
  ["Announce 25 layoffs at once, since the cost target is clear.",
   "Share the financial position openly with employees and the union, and explore a package of measures with layoffs only as a last resort.",
   "Cut shop-floor wages by 10% without consultation.",
   "Wait for orders to recover before taking any step."], "B",
  "Transparent communication and a package that keeps layoffs as a last resort is the consulting-first, stakeholder-balanced answer. Acting unilaterally or doing nothing both increase risk.", "c7")
q(DM, "People management: fairness",
  "Which measure should come first for the sake of fairness?",
  ["Layoff of the 25 most recently hired workers",
   "Pay cuts for shop-floor workers only",
   "A hiring freeze and pay reductions starting with senior management",
   "Shutting the smaller plant"], "C",
  "Shared sacrifice that starts at the top is credible and reduces the need for layoffs.", "c7")
q(DM, "People management: strike",
  "If the union still goes on strike after a transparent proposal, what is the best response?",
  ["Replace the striking workers.",
   "Lock out the plant until the union relents.",
   "Withdraw all cost measures to end the strike.",
   "Keep talks open, seek conciliation from the labour authorities, and keep essential operations running where possible."], "D",
  "Escalating confrontation is costly and caving in abandons the cost target. Conciliation keeps both goals alive.", "c7")

# ------------------------------------------------------------------ VALR (26)
VA = "VA"
grp("poem", "Poem (Questions 50 and 51)",
    "<div class=\"poem\"><b>The Ledger of Rain</b><br><br>"
    "After the drought, the village kept a count—<br>each cloud a debt, each puddle a receipt.<br>"
    "The old men, who had trusted in the sky<br>as one trusts a cousin, now spoke of it<br>in the careful voice reserved for lenders.<br>"
    "Still, when the first drops struck the tin roofs,<br>no one wrote a thing. The children ran out<br>into the street, forgetting every sum,<br>"
    "and the ledger lay open on the table,<br>its columns slowly blurring in the damp—<br>"
    "as if the water, having come at last,<br>preferred to be forgiven than recorded.</div>")
q(VA, "Poem: attitude",
  "The phrase \"the careful voice reserved for lenders\" suggests that the old men now regard the sky with",
  ["reverent affection", "wary, transactional trust after having been let down", "open hostility", "complete indifference"], "B",
  "They once trusted it \"as one trusts a cousin\"; after the drought they speak as if to a lender, cautious and counting. That is wary, transactional trust.", "poem")
q(VA, "Poem: image",
  "The blurring of the ledger's columns in the last lines is best read as",
  ["a sign that the village's records are unreliable", "the villagers' neglect of their duties",
   "an image of accounting and grudge-keeping dissolving in the moment of relief",
   "a description of property damage caused by the rain"], "C",
  "No one writes anything; the children forget every sum; the water \"preferred to be forgiven than recorded\". The blurring is the end of keeping score.", "poem")

grp("rc1", "Passage 1 (Questions 52 to 54)",
    "<p>Philosophers who write about responsibility often begin with a simple intuition: we may be praised or blamed only for what lies within our control. Yet a moment's reflection unsettles this tidy rule. Two drivers, equally careless, glance at their phones at the same instant; one passes an empty crossing, the other kills a child who steps out. We judge them very differently, though the only difference between them is luck. The same pattern appears in character itself: whether a person ever faces a temptation severe enough to reveal cowardice depends on the era and place into which they happen to be born.</p>"
    "<p>The philosopher Bernard Williams called this \"moral luck\" and argued that it exposes an uncomfortable truth: our practice of moral judgement cannot be fully rescued by the control principle. Some thinkers respond by trimming our judgements to fit the principle, insisting that the two drivers deserve identical blame. But this revision, Williams suggested, asks us to abandon something we are unwilling to give up: the sense that agents are answerable for what their actions actually bring about. The driver who kills must live with that fact in a way the other does not, and regret of this kind, which Williams called agent-regret, is not a mistake to be corrected but a mark of taking one's life as one's own. The lesson is not that blame is arbitrary but that morality is more entangled with chance than the neat picture of a self-governing will allows.</p>")
q(VA, "RC: primary purpose",
  "The primary purpose of the passage is to",
  ["show that the control principle conflicts with ordinary moral judgement, a tension captured by the idea of moral luck",
   "argue that praise and blame should be abandoned",
   "defend the control principle against Bernard Williams",
   "prove that the two drivers deserve identical blame"], "A",
  "The passage sets up the control principle, shows cases that strain it, and introduces moral luck as the name for the strain.", "rc1")
q(VA, "RC: inference",
  "The author would most likely agree that",
  ["agent-regret is an error that moral education should remove",
   "giving both drivers identical blame is the correct resolution",
   "trimming our judgements to fit the control principle would cost us something we are unwilling to give up",
   "moral luck shows that morality is arbitrary"], "C",
  "The passage says this revision \"asks us to abandon something we are unwilling to give up\" and explicitly denies that blame is arbitrary.", "rc1")
q(VA, "RC: application",
  "Which of the following is the best illustration of agent-regret?",
  ["A shopper who regrets paying too much",
   "A surgeon whose careful operation ends in a rare fatal complication and who still feels responsible for the death",
   "A student embarrassed at being caught cheating",
   "A driver annoyed at a speeding fine"], "B",
  "Agent-regret is the regret an agent feels for an outcome they caused even without fault, as with the driver who kills in the passage.", "rc1")

grp("rc2", "Passage 2 (Questions 55 to 57)",
    "<p>In 1865 the economist William Stanley Jevons observed something that seemed to defy common sense: as steam engines became more efficient in their use of coal, Britain's total consumption of coal rose rather than fell. Efficiency, he argued, lowers the effective price of the service the engine provides, motive power, and cheaper power invites more uses, more factories and more journeys. The saving per unit is swamped by the growth in the number of units.</p>"
    "<p>Modern analysts call the effect \"rebound\", and its strength is contested. For some goods, such as household lighting in wealthy countries, demand is already saturated, so efficiency gains translate largely into lower consumption. For others, such as computing or air travel, demand is elastic and rebound may be large. The policy implication is therefore not that efficiency is futile, as popular accounts of the \"Jevons paradox\" sometimes suggest, but that efficiency alone is an unreliable instrument of conservation. When the goal is to reduce total resource use, efficiency standards work best when paired with a price or cap on the resource itself, so that savings are not spent on more of the same activity. Absent such a tether, the rational response of a household or firm to a cheaper service is to buy more of it.</p>")
q(VA, "RC: definition",
  "In the passage, \"rebound\" refers to",
  ["the fall in coal prices after engines improved", "the recovery of demand after a downturn", "the saturation of demand for a good",
   "the tendency for savings from efficiency to be partly or wholly offset by increased consumption"], "D",
  "Rebound is the offsetting growth in use that follows a fall in the effective price of a service.", "rc2")
q(VA, "RC: inference",
  "Which of the following can be inferred about household lighting in wealthy countries?",
  ["Rebound is likely to be small, since extra lighting adds little value for people who already have enough",
   "Rebound is likely to be large", "Efficiency raises total electricity use", "Efficiency gains are impossible"], "A",
  "The passage says demand is already saturated, so efficiency gains translate largely into lower consumption.", "rc2")
q(VA, "RC: policy",
  "The author would most likely recommend that",
  ["efficiency standards be abandoned", "households rely on their own restraint",
   "efficiency standards be paired with a price or cap on the resource",
   "inefficient engines be subsidised"], "C",
  "This is stated directly in the later part of the passage.", "rc2")

grp("rc3", "Passage 3 (Questions 58 to 60)",
    "<p>Maps are usually praised for what they show; historians of cartography have lately turned to what they leave out. A seventeenth-century estate map may render every hedge and mill-stream with devotion while omitting the cottages of tenants, not because the surveyor was careless but because the map's purpose, to display the owner's holdings, made those households irrelevant. J. B. Harley called such omissions \"cartographic silences\" and argued that they are as political as any inscription. Silence, in his reading, is rarely a mere gap; it is a decision made to look like a fact.</p>"
    "<p>The argument has been criticised for stretching a good insight too far. Critics note that any map must omit nearly everything, since a map as detailed as the territory would be useless, and that most omissions are the unremarkable result of scale and purpose. Yet the objection concedes more than it denies. If all maps omit, the interesting question is not whether but what, and who decided; and on this question the historical record is not neutral. Colonial surveys that left indigenous land use unmarked did not do so at random: their blank spaces later served as evidence that the land was empty. The lesson is not that maps lie, but that their truthfulness is always truth-for-a-purpose, and that to read a map well is to ask whose purposes the omissions serve.</p>")
q(VA, "RC: central idea",
  "Harley's central claim, as presented, is that",
  ["maps are deliberately falsified", "surveyors were generally careless", "maps become accurate as they become detailed",
   "omissions can be decisions that serve particular interests while looking like neutral facts"], "D",
  "\"It is a decision made to look like a fact.\"", "rc3")
q(VA, "RC: author's stance",
  "The author treats the critics' objection as",
  ["entirely mistaken",
   "correct, but one that only shifts the question to what is omitted and who decided",
   "proof that Harley was wrong",
   "an argument for making maps as detailed as the territory"], "B",
  "\"The objection concedes more than it denies\": if all maps omit, the real question becomes what and who.", "rc3")
q(VA, "RC: function of example",
  "The example of colonial surveys is used to show that",
  ["colonial surveyors lacked skill", "estate maps were more accurate than colonial ones",
   "omissions are not random and can later be turned into evidence for a claim",
   "land that is unmarked is always empty"], "C",
  "Blank spaces later served as evidence the land was empty: omission with consequences.", "rc3")

grp("rc4", "Passage 4 (Questions 61 and 62)",
    "<p>A finding is said to replicate when an independent team, following the original procedure, obtains a similar result. In psychology and medicine, large replication projects have found that a substantial share of published effects shrink or vanish. The easy explanation is fraud, but this is rare. A more common culprit is the statistical filter itself: journals favour \"significant\" results, so studies that happened to overstate an effect are more likely to be published than those that did not. Small samples worsen the problem, since noise produces larger apparent effects, and those inflated estimates are precisely what get printed.</p>"
    "<p>Reformers have proposed pre-registration, in which researchers declare hypotheses and analysis plans in advance, and the publication of null results. Sceptics reply that these measures treat the symptoms: so long as careers are built on novelty, incentives will favour the striking over the true. The deeper repair, they argue, is institutional rather than methodological.</p>")
q(VA, "RC: explanation",
  "According to the passage, published effects often shrink on replication because",
  ["a filter that favours significant results from small, noisy samples tends to select overstated effects",
   "fraud is widespread in research", "replicating teams are usually careless", "hypotheses are pre-registered"], "A",
  "The passage says fraud is rare and points to the significance filter plus small samples.", "rc4")
q(VA, "RC: implication",
  "The sceptics' position implies that",
  ["pre-registration is harmful", "null results should never be published", "replication is impossible",
   "methodological fixes will not be enough unless the incentives that reward novelty change"], "D",
  "They call the measures symptom treatment and say the deeper repair is institutional.", "rc4")

grp("rc5", "Passage 5 (Questions 63 and 64)",
    "<p>Public libraries are often defended with the language of efficiency: they stretch a household's budget by lending what would otherwise be bought. This defence is true but oddly thin, for it implies that a library's value collapses as books get cheaper and e-readers proliferate. A more durable defence rests on what sociologists call \"social infrastructure\": shared places that make casual encounters across class and age possible. A library offers warmth in winter, an hour of quiet, a child's story-time and a free internet connection; none of these is a book.</p>"
    "<p>When a council closes a branch to save the cost of its stock, it often discovers that it has saved little and removed a place where strangers learned to tolerate each other. The case for libraries, then, is less like the case for a cheap rental service and more like the case for a pavement: nobody notices it until it is gone, and nobody can sensibly price the sum of the small things it makes possible.</p>")
q(VA, "RC: author's view",
  "The author regards the efficiency defence of libraries as",
  ["true but thin, because it makes the library's value depend on falling book prices",
   "false, because libraries do not save households money", "the strongest available defence", "irrelevant to funding decisions"], "A",
  "\"True but oddly thin\", with the stated reason that value would collapse as books get cheaper.", "rc5")
q(VA, "RC: analogy",
  "The comparison of a library to a pavement suggests that",
  ["both are expensive to maintain", "libraries should be privatised",
   "its value is spread across many small things, is taken for granted, and is noticed mainly when it is lost",
   "libraries are mainly places to walk"], "C",
  "\"Nobody notices it until it is gone, and nobody can sensibly price the sum of the small things.\"", "rc5")

q(VA, "Critical reasoning: weaken",
  "After a city banned plastic carry-bags, the total plastic waste collected in the city fell by 12% over the next year. A councillor concludes that the ban reduced plastic waste. Which of the following, if true, most weakens the conclusion?",
  ["80% of residents supported the ban.",
   "Over the same year, the main waste-collection contractor stopped service in two districts, so less waste was recorded.",
   "A neighbouring city with no ban saw plastic waste collected rise by 1%.",
   "Use of paper bags in the city increased."], "B",
  "If collection itself dropped, the recorded fall may not mean less waste was produced. The neighbouring city's rise slightly supports the claim, and the other options are irrelevant.")
q(VA, "Critical reasoning: assumption",
  "A company says its training programme works: employees who completed it received higher performance ratings than those who did not. Which of the following is an assumption of this claim?",
  ["Those who completed the programme were not already the better performers before it.",
   "The programme is inexpensive to run.", "All employees want training.", "Performance ratings are published to all staff."], "A",
  "If stronger performers were the ones who completed the programme, the ratings gap would not show that the programme works.")
q(VA, "Critical reasoning: paradox",
  "After a city introduced a congestion charge, average traffic speeds in the charged zone rose, yet the number of people entering the zone barely changed. Which of the following best explains this?",
  ["The charge raised a lot of money.", "The charge was set very low.", "More pedestrians entered the zone.",
   "Many travellers switched from cars to buses, carrying the same number of people in fewer vehicles."], "D",
  "Fewer vehicles raises speeds while people counts stay the same. A very low charge would not change speeds either.")
q(VA, "Critical reasoning: best contradicts",
  "Every successful startup in a sample of 40 had a technical co-founder. A consultant concludes that a technical co-founder is necessary for startup success. Which of the following best contradicts the conclusion?",
  ["A successful startup, from outside the sample, had no technical co-founder.",
   "A startup with a technical co-founder failed.", "Technical co-founders are paid more than other founders.",
   "Most startups in the sample had two founders."], "A",
  "A necessary condition is refuted by one success without it. A failure with the co-founder only shows it is not sufficient.")
q(VA, "Logical reasoning: syllogism",
  "Some doctors are researchers. All researchers are teachers. No teacher is a lawyer. Which of the following must be true?",
  ["All doctors are teachers.", "Some lawyers are doctors.", "No researcher is a doctor.", "Some doctors are not lawyers."], "D",
  "The doctors who are researchers are teachers, and so are not lawyers. So at least some doctors are not lawyers.")

q(VA, "Para jumbles",
  "The four sentences below, labelled 1 to 4, form a paragraph in some order. Choose the correct order.<br>"
  "<b>1.</b> Print, by contrast, made it possible to compare copies, so that errors could be found and corrected.<br>"
  "<b>2.</b> Reading thus became less an act of reverence and more an act of checking.<br>"
  "<b>3.</b> The invention of the printing press did not merely multiply books; it changed what it meant to own an idea.<br>"
  "<b>4.</b> Before it, a text was a rare object copied by hand, and its errors were passed on as faithfully as its wisdom.",
  ["3142", "3412", "4312", "1342"], "B",
  "3 introduces the claim. 4 describes the world before print. 1 contrasts print with it. 2 draws the consequence for reading.")
q(VA, "Para jumbles",
  "Arrange the five sentences into a coherent paragraph.<br>"
  "<b>P.</b> Yet the same flexibility that makes remote work attractive can blur the boundary between home and office.<br>"
  "<b>Q.</b> Surveys suggest that most employees now prefer some form of remote work.<br>"
  "<b>R.</b> Companies therefore face a trade-off between employees' autonomy and their need to disconnect.<br>"
  "<b>S.</b> Employees who never \"leave\" the workplace report longer hours and faster burnout.<br>"
  "<b>T.</b> The appeal lies mainly in saved commuting time and control over schedule.",
  ["TQPSR", "QPTSR", "QTPSR", "QTPRS"], "C",
  "Q sets up the preference, T gives the reason, P introduces the 'yet', S gives the evidence, and R draws the conclusion.")

q(VA, "Fill in the blank",
  "The senator's speech was a masterpiece of ______: it spoke at length yet committed him to nothing.",
  ["candour", "brevity", "exhortation", "equivocation"], "D",
  "Speaking at length without committing means deliberately vague, evasive language, which is equivocation.")
q(VA, "Vocabulary in context",
  "In the sentence \"The documentary offered a tendentious account of the merger\", the word \"tendentious\" most nearly means",
  ["promoting a particular, one-sided view", "neutral and balanced", "tedious and drawn-out", "exhaustive"], "A",
  "Tendentious means written to promote a particular cause or point of view.")

q(VA, "Grammar: usage",
  "Which of the following sentences is grammatically correct?",
  ["The number of applicants have risen sharply this year.",
   "Hardly had he reached the station when the train had left.",
   "Neither of the candidates was prepared for the interview.",
   "He is one of those who believes in luck."], "C",
  "'Neither' takes a singular verb. In the others: 'the number ... has'; 'Hardly had he reached ... when the train left'; 'one of those who believe'.")
q(VA, "Grammar: modifiers",
  "Which of the following sentences is free of error?",
  ["Having completed the report, the deadline was extended by the client.",
   "Completing the report, the deadline extended.",
   "The report being completed, the client she was granted an extension.",
   "Having completed the report, she was granted an extension by the client."], "D",
  "In the others, the opening phrase wrongly modifies 'the deadline' (a dangling modifier) or the sentence is ungrammatical.")

# ------------------------------------------------------------------ GK (20)
GK = "GK"
q(GK, "Current affairs: Nobel 2024", "The 2024 Nobel Peace Prize was awarded to",
  ["Nihon Hidankyo", "Memorial", "Alexei Navalny", "UNHCR"], "A",
  "Nihon Hidankyo, the Japanese atomic-bomb survivors' organisation, for work towards a world free of nuclear weapons.")
q(GK, "Current affairs: Nobel 2024", "The 2024 Nobel Prize in Physics was awarded to",
  ["Pierre Agostini and Anne L'Huillier", "Roger Penrose and Reinhard Genzel", "John Hopfield and Geoffrey Hinton", "Alain Aspect and Anton Zeilinger"], "C",
  "John Hopfield and Geoffrey Hinton, for foundational work on machine learning with artificial neural networks.")
q(GK, "Current affairs: chess", "In December 2024, who became the youngest undisputed world chess champion, defeating Ding Liren?",
  ["Viswanathan Anand", "R. Praggnanandhaa", "Arjun Erigaisi", "D. Gukesh"], "D", "D. Gukesh won the World Championship match in Singapore.")
q(GK, "Current affairs: law", "From 1 July 2024, the Bharatiya Nyaya Sanhita replaced which law?",
  ["Code of Criminal Procedure", "Indian Penal Code", "Indian Evidence Act", "Police Act, 1861"], "B",
  "BNS replaced the IPC; the BNSS replaced the CrPC and the BSA replaced the Evidence Act.")
q(GK, "Current affairs: space", "The Chandrayaan-3 lander's touchdown site near the lunar south pole was named",
  ["Tiranga Point", "Vikram Point", "Shiv Shakti Point", "Aryabhata Point"], "C", "Shiv Shakti Point. Tiranga Point marks the Chandrayaan-2 impact site.")
q(GK, "Current affairs: diplomacy", "At the 2023 G20 Summit in New Delhi, which grouping was admitted as a permanent member?",
  ["ASEAN", "African Union", "BRICS", "SAARC"], "B", "The African Union joined the G20 as a permanent member.")
q(GK, "Current affairs: sport", "India won the 2025 ICC Champions Trophy final, which was played in",
  ["Lahore", "Karachi", "Dubai", "Colombo"], "C", "India beat New Zealand in the final in Dubai.")
q(GK, "Current affairs: events", "The Maha Kumbh Mela of 2025 was held at",
  ["Haridwar", "Ujjain", "Nashik", "Prayagraj"], "D", "Prayagraj, January to February 2025.")
q(GK, "Current affairs: economy", "Under the Union Budget 2025–26, individuals in the new tax regime pay no income tax, through a rebate, on annual income up to",
  ["₹12 lakh", "₹7 lakh", "₹10 lakh", "₹15 lakh"], "A", "The rebate limit was raised so that income up to ₹12 lakh attracts no tax in the new regime.")
q(GK, "Current affairs: polity", "Who was re-elected Speaker of the 18th Lok Sabha in June 2024?",
  ["Kodikunnil Suresh", "Om Birla", "Rahul Gandhi", "Jagdambika Pal"], "B", "Om Birla; Kodikunnil Suresh was the opposition's candidate.")
q(GK, "Current affairs: sport", "How many medals did India win at the Paris 2024 Olympics?",
  ["4", "5", "6", "7"], "C", "Six medals: one silver (Neeraj Chopra) and five bronze.")
q(GK, "Current affairs: books", "Samantha Harvey won the 2024 Booker Prize for",
  ["Held", "James", "Creation Lake", "Orbital"], "D", "Orbital, a novel set aboard the International Space Station.")
q(GK, "Static: polity", "Article 21 of the Constitution of India guarantees",
  ["Equality before law", "Protection of life and personal liberty", "Freedom of speech and expression", "The right to constitutional remedies"], "B",
  "Article 21: protection of life and personal liberty.")
q(GK, "Static: geography", "Which is the longest river of peninsular India?",
  ["Godavari", "Krishna", "Kaveri", "Narmada"], "A", "The Godavari.")
q(GK, "Static: international bodies", "The International Court of Justice is headquartered in",
  ["Geneva", "New York", "The Hague", "Vienna"], "C", "The Hague, Netherlands.")
q(GK, "Static: economy", "The Reserve Bank of India began operations in",
  ["1921", "1947", "1949", "1935"], "D", "1935 (nationalised in 1949).")
q(GK, "Static: geography", "The Tropic of Cancer does NOT pass through which of these states?",
  ["Rajasthan", "Jharkhand", "Odisha", "Mizoram"], "C", "It passes through eight states, not including Odisha.")
q(GK, "Static: literature", "'The Discovery of India' was written by",
  ["Jawaharlal Nehru", "Mahatma Gandhi", "B. R. Ambedkar", "Rabindranath Tagore"], "A", "Jawaharlal Nehru, in 1944.")
q(GK, "Static: environment", "The Paris Agreement on climate change was adopted at which Conference of the Parties?",
  ["COP3", "COP15", "COP26", "COP21"], "D", "COP21 in 2015. COP3 produced the Kyoto Protocol.")
q(GK, "Static: international bodies", "The World Trade Organization is headquartered in",
  ["Geneva", "Paris", "Washington DC", "Brussels"], "A", "Geneva.")

# ------------------------------------------------------------------ structure checks
SECTIONS = [("QA", "QA-DI", 1, 28), ("DM", "Decision Making", 29, 49), ("VA", "VALR", 50, 75), ("GK", "General Knowledge", 76, 95)]
assert len(QS) == 95, len(QS)
for key, _, a, b in SECTIONS:
    assert all(x["sec"] == key for x in QS[a - 1:b]), key
    assert len(QS[a - 1:b]) == b - a + 1
