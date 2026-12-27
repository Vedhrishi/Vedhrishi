# Hard set pack: 2 English (VALR) sets and 2 Decision Making sets. Five options per question (A to E), like the real XAT.
# In the source below the CORRECT option is always listed first; build_sets.py shuffles positions with a fixed seed.
# All text is original.

SETS = []


def S(sid, title, section, mins, blurb, blocks):
    SETS.append({"id": sid, "title": title, "section": section, "mins": mins, "blurb": blurb, "blocks": blocks})


def B(title, stim, qs):
    return {"title": title, "stim": stim, "qs": qs}


def Q(text, opts, expl):
    assert len(opts) == 5, text[:40]
    return {"text": text, "opts": opts, "expl": expl}


# ======================================================================= ENGLISH SET 1
rcA = """<p>Original works are often said to be permanent and translations ephemeral, yet the evidence from publishing points the other way. Constance Garnett's Russian novels remained, for English readers, simply "Tolstoy" and "Dostoevsky" for the better part of sixty years. The paradox dissolves once one notices that a translation does two jobs at once: it carries a text across a language, and it carries it across a time. The first job can be finished; the second cannot. A translation that is faithful to the idiom of 1910 will, by 2010, be faithful to a vanished idiom and therefore, in a precise sense, unfaithful to the experience of reading the original, which sounded contemporary to its first audience.</p>
<p>This is the "retranslation hypothesis": first translations domesticate, smoothing strangeness so that the work can enter a literature; later ones, no longer needing to introduce the work, are free to restore its difficulty. Critics who read this as a story of progress are mistaken, however. Retranslations are not better in the sense of being nearer a fixed original; they are answers to different questions. A Garnett that reads as fluent English and a recent version that preserves Dostoevsky's stuttering syntax are not rivals on a single scale, since the fluency and the stutter are each defensible as the equivalent of an effect, and what counts as the same effect depends on what the reader already expects of prose.</p>
<p>The corollary is uncomfortable for anyone who treats the original as a standard against which a translation can simply be checked: the original is itself ageing, and the reader who approaches Dante in modern Italian is, in a small way, already reading a translation.</p>"""

rcB = """<p>Markets for ordinary goods discipline sellers by letting buyers learn: a poor loaf is not bought twice. Credence goods, such as surgery, legal advice and car repair, break this mechanism, because the buyer cannot tell, even after consumption, whether the service was needed or well done. The seller is both diagnostician and supplier, and the standard prediction is overtreatment: a mechanic who finds a fault you cannot verify is paid more if there is one. Experiments confirm overtreatment, but they also show something the theory does not predict: a large share of sellers, perhaps a third, provide exactly what the buyer needs even when cheating is undetectable and profitable.</p>
<p>Two explanations compete. "Intrinsic honesty" treats this as a preference: some sellers simply dislike deceiving. The "reputational shadow" account holds that honesty is a habit installed by repeated dealings in which cheating was sometimes detected, and that it carries over, imperfectly, to cases where detection is impossible. The two diverge for a seller operating in a one-off market, such as a taxi in a tourist district: intrinsic honesty predicts the same honesty rates as in a home market, the reputational shadow predicts lower rates. Field studies, in which drivers in cities with high tourist turnover take longer routes more often than drivers elsewhere, favour the second account, though not decisively, since high-turnover cities may also select for the kind of driver who works there.</p>
<p>Policy follows the diagnosis. If honesty is intrinsic, selection through licensing and screening is the lever. If it is a habit of reputation, even imperfect auditing may preserve it, because a small chance of detection keeps the habit alive.</p>"""

S("E1", "English set 1", "English (VALR)", 26,
  "Two reading passages (3 questions each) and four verbal items: a critical-reasoning weakener, an assumption question, a five-sentence jumble and a grammar set.",
  [
      B("Passage 1 (Questions 1 to 3)", rcA, [
          Q("According to the passage, why does a faithful first translation eventually become “unfaithful”?",
            ["The idiom it was faithful to ages, so it stops producing for modern readers the contemporary effect the original had on its first audience.",
             "First translations smooth over strangeness on purpose, and later readers come to prefer texts that preserve the original's difficulty and syntax.",
             "The original itself is revised by later editors, so the translation drifts away from the text that it was first made from.",
             "Translators of different generations disagree about which features of the original are worth carrying across into another language.",
             "A translation can only carry a text across a language, and it cannot carry the text across the passage of time at all."],
            "The passage says a translation also carries a text across time, and the idiom it was faithful to vanishes, so it ceases to give the effect the original gave its first audience. The last option wrongly says a translation does not do the second job; the passage says that job can never be finished."),
          Q("The author rejects the view that retranslations are a story of progress because they",
            ["answer different questions, so they cannot be ranked on a single scale of closeness to an original.",
             "are written for readers who already know the work and therefore no longer need strangeness to be restored to them.",
             "tend to be less fluent than first translations, and fluency is the only feature on which readers are able to judge.",
             "keep a fixed original in view, and all translations fall away from it by roughly the same distance in the end.",
             "are judged by critics who have not read both the original and the translations, and so cannot compare them reliably."],
            "“Not rivals on a single scale” and “answers to different questions” carry the rejection. The second option restates the hypothesis, which the author accepts; the fourth contradicts the claim that the original is not a fixed standard."),
          Q("The remark about reading Dante in modern Italian is meant to suggest that",
            ["even a native reader meets an old original through changed language, so reading and translating differ in degree.",
             "modern Italian editions of Dante are inferior to editions that keep the medieval idiom of the poem as it was first written.",
             "all readers of old texts must in practice rely on translations, since nobody is able to read an original at all.",
             "translations of Dante into Italian are a model that translators into other languages ought to try to imitate.",
             "an original can serve as a standard only for readers who share the period and language in which it was written."],
            "The original is ageing, so even modern Italian readers meet a changed language: reading and translating are points on a scale. The third option overstates (“nobody”)."),
      ]),
      B("Passage 2 (Questions 4 to 6)", rcB, [
          Q("Which finding does the passage present as unexplained by the standard theory of credence goods?",
            ["Many sellers give buyers exactly what they need even when cheating would pay and could never be detected.",
             "Sellers who diagnose faults that only they can verify tend to find more faults than are in fact present in the goods.",
             "Buyers cannot judge whether a service was needed or well done, even after they have consumed the service.",
             "Taxi drivers in cities with high tourist turnover take longer routes more often than drivers do in other cities.",
             "Repeated dealings make sellers behave more honestly than they would behave in a market of one-off sales."],
            "Overtreatment is what the theory predicts; the unexplained result is the large share of honest sellers when cheating cannot be detected."),
          Q("Which of the following, if true, most weakens the claim that the taxi evidence favours the reputational-shadow account?",
            ["Drivers who choose high-turnover cities were already less honest than other drivers before any experience of detection.",
             "Passengers in high-turnover cities rarely complain about the fare, even when they suspect that the route taken was longer.",
             "Drivers in high-turnover cities report feeling little guilt about longer routes when the passenger is plainly a tourist.",
             "Surveys show that tourists rate drivers in high-turnover cities as less friendly than drivers in cities with few visitors.",
             "Tourists in high-turnover cities find it harder to judge route length than residents do in cities with few visitors."],
            "The author's own caveat is selection: if less honest drivers choose these cities, the gap is not caused by the loss of a reputational shadow. The other options are neutral or support the account."),
          Q("If honesty is a habit installed by reputation, the passage implies that",
            ["occasional audits with modest penalties could keep honest habits alive even where transactions cannot be checked.",
             "strict licensing tests that screen out dishonest sellers at entry would be the most effective policy available.",
             "monitoring every single transaction would be necessary if honest behaviour is to be preserved in a market.",
             "an unregulated market would be sufficient, because reputation works on its own in markets of one-off sales.",
             "separating the roles of diagnostician and supplier would be the only way to remove the incentive to overtreat."],
            "“Even imperfect auditing may preserve it, because a small chance of detection keeps the habit alive.” Licensing is the lever for the intrinsic-honesty account."),
      ]),
      B("Verbal items (Questions 7 to 10)", "", [
          Q("Since the city opened its protected bike lanes in 2022, annual cycling injuries have risen from 500 to 700. Opponents conclude that the lanes have made cycling more dangerous. Which of the following, if true, most seriously weakens that conclusion?",
            ["Cycling trips have more than doubled since the lanes opened, so the injury rate per trip has fallen.",
             "Surveys show that cyclists feel safer on the new lanes than they feel on roads that have no lane of their own.",
             "Injuries to pedestrians who walk beside the new lanes have also risen since the lanes were opened to cyclists.",
             "Severe injuries among cyclists have risen faster than minor ones in the years after the new lanes opened.",
             "Most of the opponents of the lanes belong to associations that campaign on behalf of drivers in the city."],
            "Injuries rose in number, but if trips more than doubled the risk per trip fell. Perceived safety does not address injuries; the pedestrian and severity facts support the opponents; the last option attacks the opponents' motives, not the claim."),
          Q("A publisher plans to raise e-book prices by 25% and predicts that revenue will rise, because earlier price rises were followed by only small falls in e-book sales. The prediction depends on assuming that",
            ["readers will respond to a 25% rise as they did to earlier rises, and will not switch in large numbers to print or piracy.",
             "the cost of producing e-books will fall as sales volumes rise, which will leave a higher margin on each copy that is sold.",
             "e-book readers are more sensitive to price than readers of print books, and this will limit the effect of the increase.",
             "competing publishers will raise their own e-book prices by a similar percentage in the months after this publisher does.",
             "the earlier price rises were all smaller than ten per cent, which made it easy for readers to accept them without complaint."],
            "The forecast extrapolates the earlier small response to a much larger rise, so it needs the response to stay small, with no large switch to substitutes. The other options are not required for revenue to rise."),
          Q("Arrange the five sentences into a coherent paragraph.<br>"
            "<b>A.</b> Before the railways, each town kept its own local noon, set by the sun.<br>"
            "<b>B.</b> The timetable exposed the problem: a train leaving “at noon” left at different moments on different clocks.<br>"
            "<b>C.</b> Companies first solved it internally, by running every station on the time of their headquarters.<br>"
            "<b>D.</b> Governments later legislated a standard time, turning a corporate convenience into a civic obligation.<br>"
            "<b>E.</b> Such local noons caused little confusion while journeys were short, since travellers rarely noticed a few minutes of difference between neighbouring towns.",
            ["AEBCD", "ABECD", "AEBDC", "EABCD", "ACBED"],
            "A sets the scene, E says why local noons did not matter then, B shows the railway timetable breaking that, C is the first fix and D the later, official one."),
          Q("Which of the following options contains only grammatically CORRECT sentences?<br>"
            "<b>A.</b> Neither the manager nor her assistants was informed of the change.<br>"
            "<b>B.</b> The committee has submitted its report, and the findings are due to be discussed next week.<br>"
            "<b>C.</b> Hardly had the meeting begun when the power went out.<br>"
            "<b>D.</b> She is one of those teachers who is always willing to stay late.<br>"
            "<b>E.</b> Had I known about the delay, I would have taken an earlier train.",
            ["B, C and E", "A, C and E", "B, D and E", "A, B and C", "C, D and E"],
            "A needs “were” (the verb agrees with the nearer subject, “assistants”). D needs “who are” (the antecedent is “teachers”). B, C and E are correct."),
      ]),
  ])

# ======================================================================= ENGLISH SET 2
rcC = """<p>We trust introspection the way we trust a window: we assume that when we report why we chose, what we saw or how we feel, we are reading off an inner state. Since the work of Nisbett and Wilson, psychologists have suspected that the window is partly a mirror. In one celebrated study, shoppers shown identical stockings arranged in a row overwhelmingly chose the rightmost pair, and then denied that position had mattered, citing texture and sheen. The standard reading is that people confabulate: they produce reasons that sound plausible, not the reasons that were operative.</p>
<p>That reading proves less than it appears to. That the shoppers could not report the cause of their choice does not show that they could not report their experience: the same shoppers could have said accurately how the stockings looked and how the choice felt. The error lies in an attribution, not in a perception. A more careful divide separates introspective access to contents (what is in my experience) from access to processes (why that experience led to this action). The evidence of failure concerns the second. The first remains contested, because any test of a report of experience must itself rely on a report of experience, and so cannot rule out that the reporting has shaped the experience.</p>
<p>The distinction is not merely sceptical. If it holds, much of what we call self-knowledge is theory: we infer our reasons as we infer other people's, with one advantage, that we have more data about ourselves, and sometimes those data include the experience itself. Self-knowledge would then differ from knowledge of others in the quantity of evidence, not in the kind of access.</p>"""

rcD = """<p>States prefer what they can read. A medieval town of crooked lanes and overlapping tenures is hard to tax or police; a grid of numbered blocks is easy. This is the sense of James Scott's term "legibility": the simplification of a society into categories that an administration can see and count. Planning for legibility is not, however, merely authoritarian whim. The legible city also delivers sewers, addresses and titles, which let ordinary people claim rights against powerful neighbours.</p>
<p>The objection to legibility is therefore not that it simplifies, since all knowledge simplifies, but that it simplifies using categories that discard what residents themselves rely on: informal credit, kinship obligations, the habit of watching a street. When the simplified map is used not merely to describe the city but to rebuild it, what the map omitted is destroyed along with the arrangements that depended on it, and a planner who finds the rebuilt neighbourhood less lively concludes that the residents have changed.</p>
<p>The lesson is often misstated as "do not plan". A better statement is that a plan should be treated as a hypothesis, whose test is what residents do next, with the cost of being wrong borne by the plan's authors and not by its subjects. Where that feedback exists, as in cities that trial a street layout in cheap temporary materials before building it, legibility becomes a tool rather than a creed.</p>"""

S("E2", "English set 2", "English (VALR)", 26,
  "Two reading passages (3 questions each) and four verbal items: a paradox, a parallel-reasoning item, a five-sentence jumble and a three-blank fill-in.",
  [
      B("Passage 3 (Questions 1 to 3)", rcC, [
          Q("According to the author, what does the stockings study show?",
            ["Subjects can be wrong about what caused their choice, without that showing they misreport the experience itself.",
             "Subjects invent explanations deliberately when they are asked to justify a choice in front of other people in a shop.",
             "Introspection is unreliable for every kind of mental report, including reports of what an object looks like to us.",
             "Position effects are stronger than effects of texture or sheen in all of the choices that consumers make.",
             "People choose the rightmost item because they have been taught to scan a display of goods from left to right."],
            "The author separates attribution (why I chose) from perception (what I experienced); the study shows only an error in the first."),
          Q("The author says that access to the contents of experience is contested because",
            ["any test of a report of experience has to rely on a report of experience, which may have shaped the experience.",
             "subjects in such tests have strong reasons to appear consistent in what they say about what they have seen.",
             "no experiment has examined reports of experience as carefully as it has examined reports of what caused choices.",
             "the stockings study has not been repeated outside the laboratory with ordinary shoppers in everyday settings.",
             "reports of experience are regularly contradicted by independent measures of what the subjects were actually shown."],
            "The circularity of testing reports with reports is the stated reason."),
          Q("Which statement would the author be most likely to accept?",
            ["A person's explanation of her own motive deserves the scrutiny given to a stranger's, though she may have more evidence.",
             "A person can never know her own reasons, because every explanation of a choice is a confabulation that follows it.",
             "Knowledge of one's own reasons differs in kind from knowledge of others' reasons, because we have direct access to processes.",
             "Other people who observe us for long enough will usually know our reasons better than we do ourselves.",
             "Reports of what an experience was like should be set aside, since they cannot be checked by any independent test."],
            "Self-knowledge differs in “quantity of evidence, not in the kind of access”; the author does not deny self-knowledge outright."),
      ]),
      B("Passage 4 (Questions 4 to 6)", rcD, [
          Q("According to the author, the main problem with legibility is that",
            ["its categories discard the informal arrangements residents rely on, and rebuilding from the map destroys them too.",
             "it makes cities easier for governments to tax and police, which weakens the bargaining position of residents against the state.",
             "it simplifies, while other forms of knowledge about cities do not, and simplification of any kind distorts what is known.",
             "it replaces informal credit with formal credit, which tends to be more expensive for the ordinary people who use it.",
             "it assumes that residents will not change their behaviour after the neighbourhood has been rebuilt around the new plan."],
            "The author says simplification as such is not the objection; the objection is what the categories omit and the destruction that follows from rebuilding."),
          Q("The planner who concludes that the residents have changed is an example of someone who",
            ["treats what the map omitted as a fact about the city, and blames residents for a cost the plan created.",
             "ignores the results of a pilot project before going ahead with the rebuilding of an entire neighbourhood.",
             "believes that planning can never succeed, and so refuses to learn from the way the neighbourhood is used.",
             "has made a map that is too detailed, so that the officials who read it cannot tell the important features apart.",
             "acts to benefit powerful neighbours at the expense of ordinary residents who hold no formal titles to land."],
            "The planner reads the loss of liveliness as a change in the people, when it is the destruction of arrangements the map never recorded."),
          Q("Which of the following best exemplifies the approach the author recommends?",
            ["A council marks a trial bus lane in temporary paint, measures what residents do, and holds planners answerable for failure.",
             "A council abandons planning altogether and lets residents build and arrange their streets as they please, without any central rules.",
             "A council redraws every land title in the district first, so that planning can then proceed with complete and uniform information.",
             "A council consults residents once, before the plan is drawn, and then carries out the finished plan in full as approved.",
             "A council maps the informal credit networks in a district and then rebuilds around them in a single large project."],
            "A trial in cheap materials, a test by what residents do next, and costs borne by the authors: the three features named in the final paragraph."),
      ]),
      B("Verbal items (Questions 7 to 10)", "", [
          Q("A coffee chain installed self-service ordering kiosks in half of its stores. In those stores order errors fell by a third, yet customer satisfaction scores fell by ten points. Which of the following, if true, best resolves the apparent paradox?",
            ["Customers now do the ordering work themselves, and scores reflect that effort more than the accuracy.",
             "Order errors in the other half of the stores also fell by a third after staff there were given extra training.",
             "The kiosks cost the chain less per order than it costs to pay staff to take the same order at a counter.",
             "Only a small share of customers complete the satisfaction survey that the chain sends out after a visit.",
             "The kiosks were installed first in stores that were already the busiest in the chain at lunchtime."],
            "Accuracy rose but the experience required more effort from the customer; only that explains why better results come with lower satisfaction."),
          Q("“No employee who completed the safety course has been injured. Some of the temporary workers have been injured. So some temporary workers have not completed the safety course.” Which of the following arguments is most similar in its reasoning?",
            ["No plant treated with the compound wilted. Some of the older plants wilted. So some of the older plants were not treated.",
             "Some plants treated with the compound did not wilt. Some of the older plants wilted. So some of the older plants were not treated.",
             "All plants treated with the compound survived. Some of the older plants survived. So some of the older plants were treated.",
             "No plant treated with the compound wilted. Some of the older plants were not treated. So some of the older plants wilted.",
             "Some plants treated with the compound wilted. All of the older plants were treated. So some of the older plants wilted."],
            "The stem has the form No C are I; some T are I; so some T are not C, which is valid. Only the first option has this form; the others commit invalid inferences (undistributed middle or illicit conclusions)."),
          Q("Arrange the five sentences into a coherent paragraph.<br>"
            "<b>A.</b> Linguists long held that a word's sound and its meaning are unrelated, a view associated with Saussure's “arbitrariness of the sign”.<br>"
            "<b>B.</b> Experiments with invented words, however, complicate this picture.<br>"
            "<b>C.</b> Asked which of two shapes is called “bouba” and which “kiki”, speakers of many languages assign the rounded name to the rounded shape and the sharp name to the spiky one.<br>"
            "<b>D.</b> Such results do not overturn arbitrariness, since the effects are small and only loosely tied to the vocabulary that languages actually contain.<br>"
            "<b>E.</b> They suggest, nonetheless, that sound and meaning are not wholly independent: the shape of the mouth may bias which meanings feel natural.",
            ["ABCDE", "ABCED", "ACBDE", "ABDCE", "BACDE"],
            "A states the received view, B introduces the complication, C gives the experiment, D qualifies it (“do not overturn”) and E draws the residual lesson (“nonetheless”)."),
          Q("Choose the option that fills the three blanks most appropriately.<br>"
            "Because the evidence was ______, the jury, although ______ by the prosecutor's eloquence, returned a verdict ______ to the defence.",
            ["equivocal; impressed; favourable", "conclusive; impressed; favourable", "equivocal; repelled; favourable", "equivocal; impressed; hostile", "damning; unmoved; harmful"],
            "Ambiguous evidence lets the jury favour the defence; “although impressed” sets up the contrast with that verdict. “Conclusive” evidence would not favour the defence, “although repelled” has no contrast, and “hostile” would follow from being impressed, which contradicts “although”."),
      ]),
  ])

# ======================================================================= DM SET 1
c1 = """<p>Dr. Mehra heads radiology at a 300-bed hospital. Fatima, a senior radiographer with 22 years of service, is loved by patients and trusted by surgeons, but her reports routinely reach clinicians 8 to 10 hours after the scan, against a new hospital rule of 6 hours. Karan, 28, joined two years ago. His reports arrive within 3 hours and contain fewer errors, but several colleagues find him abrupt and say he “does not understand the culture”.</p>
<p>Last week an emergency surgery was delayed by two hours while the surgeon waited for Fatima's report, and the surgeon filed a complaint without naming her. The administrator wants a “visible fix” by the end of the month. Fatima retires in 14 months.</p>"""
c2 = """<p>Nandini is procurement manager at a mid-sized electric-scooter maker. VoltEdge, a new battery supplier, has bid 6% below the incumbent CellPro, with a 12-month warranty against CellPro's 24 months. A VoltEdge representative mentions that its CEO would like to host Nandini's family at a Goa resort after the contract is signed. Company policy bans gifts above ₹2,000.</p>
<p>The CFO, Ravi, is keen on the saving because the company's margin is 3%. In Nandini's tests VoltEdge cells show 4% higher thermal variance than CellPro cells, though still within specification. The COO notes that a field failure would cost about ₹15 crore in recalls.</p>"""
c3 = """<p>Mrs. Iyer is principal of a trust-run school with 1,100 families. The trust wants a 12% fee increase to fund a science block. About 200 families receive partial fee waivers, and the parents' association opposes the increase. The state regulator caps annual increases at 8% unless the school shows “justified need”. The teachers' union supports the increase, since it is linked to pay revisions.</p>
<p>A donor has offered ₹2 crore if the new block carries his name. His company has been publicly criticised for pollution.</p>"""

S("D1", "Decision Making set 1", "Decision Making", 17,
  "Three caselets of three questions: a hospital department, a procurement dilemma and a school fee dispute.",
  [
      B("Caselet 1: Radiology (Questions 1 to 3)", c1, [
          Q("What should Dr. Mehra do first?",
            ["Route emergency scans to whoever on shift can meet the six-hour limit for now, and separately ask Fatima what is causing her delays.",
             "Reassign all emergency reporting to Karan permanently, since patient safety outweighs seniority and the rule applies equally to everybody.",
             "Send a department-wide memo restating the six-hour rule, so that nobody feels singled out and the administrator sees a visible response.",
             "Ask the administrator to relax the rule for senior radiographers until Fatima retires, since the friction costs more than the delay does.",
             "Pair Fatima with Karan for a month so that he learns the culture of the department and she picks up his faster reporting methods."],
            "Emergency delays are a patient-safety risk that cannot wait, so interim routing is needed; the cause of Fatima's delays is unknown, so ask her rather than assume. A permanent reassignment and a blanket memo both skip the diagnosis; relaxing the rule ignores safety; pairing is too slow for an emergency problem."),
          Q("Karan says he has another job offer and asks to be made lead reporter at once. Which response is LEAST appropriate?",
            ["Promise him the lead role informally, without telling Fatima or HR, so that he stays while the matter is settled quietly.",
             "Tell him the role will follow a proper process that he can apply for through HR, and recognise his turnaround in writing now.",
             "Ask him what else would make him stay, such as a raise or a formal role in the new reporting process, before deciding.",
             "Explain that his speed and accuracy are valued, and ask him to hold the offer decision for two weeks while she consults HR.",
             "Tell him she cannot accept an ultimatum, and begin recruiting a replacement while keeping the door open for a later conversation."],
            "A secret promise is deceptive and unfair to Fatima and to others who may be eligible, and it pre-empts HR. The other responses are defensible, though some are risky."),
          Q("Which piece of information would most help decide whether Fatima's delays are about the person or about the system?",
            ["Whether the delays cluster around particular scan types, shifts or machines, or are spread evenly across her reports.",
             "How patients and surgeons rate her, compared with Karan, on trust and on manner at the bedside over several years.",
             "How many reports Karan completes each day, compared with the number that Fatima completes, over the last six months.",
             "Whether Karan's faster reports have been reviewed for errors by an independent senior radiologist in the past quarter.",
             "What the administrator believes would count as a visible and acceptable fix before the end of the current month."],
            "A pattern tied to particular scan types, shifts or machines points to workflow; an even spread points to the person. The other items do not bear on the cause of her delays."),
      ]),
      B("Caselet 2: Battery supplier (Questions 4 to 6)", c2, [
          Q("How should Nandini respond to the hospitality offer?",
            ["Decline the Goa offer in writing, report it to compliance, and tell the supplier that the evaluation rests on merit alone.",
             "Accept for herself only after the contract is signed, since the policy concerns gifts during the evaluation and not hospitality afterwards.",
             "Politely deflect the representative in conversation and say nothing further, to avoid souring a relationship that may become valuable.",
             "Accept the invitation but pay for her family's travel herself, so that the benefit she receives stays under the ₹2,000 limit.",
             "Tell the CFO about the offer and let him decide, since he is the person most affected by the cost saving."],
            "An offer tied to a contract decision is a conflict of interest, whatever its timing; declining and reporting protects the process. Accepting after signing, partial payment and informal handling leave the problem in place; the CFO is interested in the saving and is not the right authority."),
          Q("Which course is best for the battery contract?",
            ["Keep CellPro as main supplier, and give VoltEdge a pilot share conditional on thermal testing and a 24-month warranty.",
             "Switch fully to VoltEdge, because its cells are within specification and the 6% saving is large against a margin of 3%.",
             "Stay entirely with CellPro, since the shorter warranty and the higher thermal variance make any VoltEdge order too risky to consider.",
             "Ask VoltEdge to cut its price by a further 6% to make up for the shorter warranty, and then award it the full contract.",
             "Give VoltEdge half the volume at once so that it can be tested in the field, since laboratory data cannot show real failure rates."],
            "A limited, conditional trial captures part of the benefit and keeps the downside small against a ₹15 crore recall risk. A full switch, an immediate half-volume award and a price-only fix expose the firm; refusing to consider VoltEdge forgoes the saving and leaves a single supplier."),
          Q("Which of the following is the WEAKEST argument for switching fully to VoltEdge?",
            ["The batteries meet specification, so the higher thermal variance cannot cause failures in the field.",
             "The 6% saving is large relative to a margin of only 3%, so it changes the profitability of every scooter sold.",
             "A 12-month warranty is partly a pricing choice, and many buyers in the market accept that level of cover.",
             "CellPro may become more willing to lower its prices if it sees that a credible rival has entered the contest.",
             "Depending on one supplier is risky, and a second source would reduce the dependence of the firm on CellPro."],
            "“Within specification” does not mean that variance cannot cause failures; specification limits and field behaviour are different things. The others are reasons, if incomplete ones."),
      ]),
      B("Caselet 3: Fee increase (Questions 7 to 9)", c3, [
          Q("How should Mrs. Iyer respond to the parents' association?",
            ["Open the budget and waiver numbers to parents, and propose an increase within the 8% cap with the rest funded in phases.",
             "Proceed with the full 12% and cite the regulator's “justified need” clause, since the trust has already approved the increase.",
             "Postpone the increase to the next academic year and fund the block through donations alone, to avoid any conflict with parents.",
             "Exempt the 200 waiver families and raise fees by 15% for everybody else, so that the trust's total target is still met.",
             "Ask the teachers' union leaders to address the parents, since their support ties the increase directly to the pay of teachers."],
            "Transparency plus a proposal inside the legal cap addresses both the dispute and the regulator. The full 12% needs “justified need” that has not been shown; 15% breaches the cap; postponing avoids the problem; asking the union to speak turns the matter into a contest between groups."),
          Q("What should Mrs. Iyer do about the donor's offer?",
            ["Refer the offer to the trust's governing body, disclose the pollution criticism, and hold naming rights until a gift policy is applied.",
             "Accept the ₹2 crore and the naming rights, since the money funds a facility that benefits children and the donor's record is not the school's concern.",
             "Reject the offer outright, because a link with a company criticised for pollution would damage the school's reputation with parents.",
             "Accept the money but ask the donor to give it anonymously, so that the school's reputation is not tied to the donor's name.",
             "Accept the offer now and decide on the naming question later, since the donor may withdraw if the school takes too long."],
            "A decision about naming rights belongs to the governing body and should follow a stated policy, with the facts disclosed. Acceptance and rejection both pre-empt that process."),
          Q("Which of the following, if true, would most strengthen the case for a 12% increase?",
            ["The 8% cap would leave a shortfall in the science block that donations or phased spending cannot cover.",
             "The teachers' union has said that it will support the increase if the school agrees to link it to pay revisions.",
             "A survey shows that most families who pay full fees could afford the increase without any change to their spending.",
             "Other schools in the district charge more than this school does, even after the current round of increases.",
             "The donor has promised to give further sums to the school in the following years if the block is built."],
            "The regulator's test is “justified need”; evidence that the cap leaves an unavoidable funding gap speaks to that test. Affordability, other schools' fees and union support do not show need."),
      ]),
  ])

# ======================================================================= DM SET 2
c4 = """<p>Ms. Kapoor must choose a team of 4 from 7 consultants (Anita, Bhaskar, Charu, Dev, Esha, Farid and Gita) for a client pitch. The following rules apply.</p>
<ol>
<li>Anita and Bhaskar have clashed in the past and cannot both be chosen.</li>
<li>Charu can be chosen only if Dev is also chosen.</li>
<li>Esha can be chosen only if Gita is also chosen.</li>
<li>Dev and Farid cannot both be chosen.</li>
<li>At least one of Anita and Gita must be chosen.</li>
</ol>"""
c5 = """<p>Meera edits a regional daily. A single source has given her a document suggesting that a firm owned by a minister's brother won a road contract after its bid was accepted two days after the deadline. The firm accounts for 18% of the paper's advertising revenue. The owner has phoned to say that she should “be careful”. A competitor's reporter has also been seen asking about the tender, so the story may appear elsewhere tomorrow.</p>"""
c6 = """<p>Arjun manages a 40-member customer-support team whose annual attrition is 28%. Senior leadership has asked him to install software that records agents' screens throughout their shifts, after a past incident in which an agent leaked customer details. Two of his best performers have said that they will leave if the software is installed. The company has no clear data on how common such leaks are. Leadership expects a decision within a week.</p>"""

S("D2", "Decision Making set 2", "Decision Making", 17,
  "Three caselets of three questions: a rule-based team selection (answers are computed from the rules), a newsroom dilemma and a monitoring dispute.",
  [
      B("Caselet 4: Team selection (Questions 1 to 3)", c4, [
          Q("How many different teams are possible under the five rules?",
            ["7", "5", "6", "8", "9"],
            "Gita is in every team: without Gita, rule 5 forces Anita in, rules 1 and 3 remove Bhaskar and Esha, and the other three places would have to come from Charu, Dev and Farid, which breaks rule 2 or rule 4. With Gita in, the valid teams are {A, C, D, G}, {A, D, E, G}, {A, E, F, G}, {B, C, D, G}, {B, D, E, G}, {B, E, F, G} and {C, D, E, G}. Total <b>7</b>."),
          Q("If Farid is chosen, which of the following must also be chosen?",
            ["Esha and Gita", "Anita and Gita", "Charu and Esha", "Dev and Gita", "Bhaskar and Esha"],
            "Farid excludes Dev, so Charu is also out (Charu needs Dev). The remaining pool is Anita, Bhaskar, Esha, Farid, Gita; only one of Anita and Bhaskar can be chosen, so Esha and Gita must be. The teams are {A, E, F, G} and {B, E, F, G}."),
          Q("Anita is on leave and Dev is unavailable. The team is then",
            ["Bhaskar, Esha, Farid and Gita", "Bhaskar, Charu, Esha and Gita", "Bhaskar, Charu, Farid and Gita", "Charu, Esha, Farid and Gita", "Bhaskar, Esha, Farid and Charu"],
            "Without Dev, Charu is out. Gita is needed (Anita is absent). The pool is Bhaskar, Esha, Farid, Gita: exactly four people, and they satisfy every rule."),
      ]),
      B("Caselet 5: The leaked contract (Questions 4 to 6)", c5, [
          Q("What should Meera do?",
            ["Seek a second independent source, put written questions to the firm, and publish once the late-bid date is corroborated.",
             "Publish tomorrow with the document and a note that the firm has been asked to respond, so that the paper is not scooped.",
             "Show the document to the owner first, since an advertiser providing 18% of revenue means the business consequences must be weighed.",
             "Drop the story, since a single source and a major advertiser make the legal risk greater than the public benefit.",
             "Pass the document to the competitor and to the anti-corruption agency, so scrutiny happens without commercial risk to the paper."],
            "The public interest is strong, but one source is not enough to accuse a named firm. Corroborating and putting questions to the firm is the responsible path, while still moving fast. Racing to publish or abandoning the story are both worse; showing the owner first, or handing it over, gives up editorial independence or the paper's responsibility."),
          Q("Which of the following would be the MOST useful piece of information for Meera right now?",
            ["Whether the bid-opening records on the public tender portal match the dates in the leaked document's account.",
             "How much of the paper's advertising revenue would be lost if the firm withdrew all of its advertising.",
             "Whether the competitor's reporter has more than one source for the story and where that source works.",
             "What the minister's office has said about the firm in earlier statements to the press about road contracts.",
             "Whether the owner has personally met the minister or the minister's brother during the last financial year."],
            "A public record can independently confirm or refute the central claim quickly. The others concern business pressure, the competition or background, and do not test the claim."),
          Q("Which action is LEAST appropriate for Meera?",
            ["Telling the firm that the paper will hold the story if the firm agrees to renew its advertising contract for the next year.",
             "Informing the owner that a story may be coming and that the decision to publish will rest with the editor on journalistic grounds.",
             "Asking the paper's lawyer to read the draft and to assess the defamation risk before the final decision is taken.",
             "Giving the firm a fixed time to respond to specific written questions before the story goes to press that evening.",
             "Recording the owner's call and the steps taken in a note for the file, in case the decision is questioned later."],
            "Trading silence for advertising is improper: it sells editorial judgement. The other steps are ordinary good practice."),
      ]),
      B("Caselet 6: Screen monitoring (Questions 7 to 9)", c6, [
          Q("What should Arjun do?",
            ["Ask for the evidence, propose a narrower control such as access logging, and consult the team before deciding.",
             "Install the software as asked, since leadership has the final say and an earlier leak shows that the company is exposed.",
             "Refuse to install it and tell leadership that the monitoring would breach his team's trust and increase attrition even further.",
             "Install it only for new joiners, who have not yet built trust with customers or with the rest of the team.",
             "Let the two best performers opt out of monitoring, and monitor everybody else, to keep the people who matter most."],
            "The goal is to protect customer data; screen recording is only one means. Asking for the evidence and offering a narrower control addresses the goal with less damage to trust. Compliance, refusal, targeting new staff and exemptions for favourites each fail on fairness or on the goal."),
          Q("Which of the following is the WEAKEST argument against full screen recording?",
            ["Two of the best performers have said that they would leave, and the team's attrition is already high this year.",
             "Recording screens captures customer data that is not needed for monitoring, and this creates a new risk of exposure.",
             "Narrower controls, such as access logs and masking of sensitive fields, address the leak risk with less intrusion.",
             "Recordings are rarely watched in full, so they are of limited use in finding problems before damage is done.",
             "Agents may stop discussing problems openly if they feel watched, which could weaken the quality of support."],
            "The first argument rests on the stated intention of two people; it is real but it is personal and speculative, and it does not engage the leak risk. The others address the quality or the risk of the control itself."),
          Q("The data on how often leaks occur is missing. What is the best way for Arjun to use this gap?",
            ["Propose a four-week trial of access logging and audit, track leaks and attrition, and report the numbers back.",
             "Wait until a second leak happens so that the evidence for monitoring is clear and nobody can accuse him of acting too soon.",
             "Estimate the leak rate from the one past incident and present it to leadership as the likely annual frequency of such events.",
             "Ask leadership to decide without data, since a decision on security cannot wait for the collection of better evidence.",
             "Run the software for a week without telling the team, to measure behaviour that is not affected by being observed."],
            "A short, measurable trial produces the missing evidence at low cost. Waiting for a leak, extrapolating from one case, deciding blind and covert monitoring are poorer or unethical."),
      ]),
  ])
