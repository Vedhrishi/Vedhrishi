"""Audit of Mock 2 against the published pattern of XAT 2022-2026. All counts are computed from questions2.py."""
import re
from collections import Counter

from questions2 import QS, SECTIONS


def sec(k):
    return [x for x in QS if x["sec"] == k]


def qa_category(topic):
    t = topic.lower()
    if t.startswith("number theory"):
        return "Number theory"
    if t.startswith(("geometry", "mensuration", "trigonometry")):
        return "Geometry (incl. mensuration, trig)"
    if t.startswith("modern maths"):
        return "Modern maths"
    if t.startswith("arithmetic"):
        return "Arithmetic"
    if t.startswith("algebra"):
        return "Algebra"
    return None


def stats():
    s = {}
    qa = sec("QA")
    pure = [x for x in qa if not x["topic"].startswith("DI")]
    di = [x for x in qa if x["topic"].startswith("DI")]
    s["qa_n"], s["di_n"] = len(pure), len(di)
    s["qa_cat"] = Counter(qa_category(x["topic"]) for x in pure)
    assert None not in s["qa_cat"]
    s["di_sets"] = len({x["group"] for x in di})
    for k in ("QA", "DM", "VA", "GK"):
        xs = sec(k)
        s[k + "_diff"] = Counter(x["diff"] for x in xs)
        s[k + "_mins"] = round(sum(x["mins"] for x in xs), 1)
        s[k + "_n"] = len(xs)
    dm = sec("DM")
    s["dm_comb"] = sum(1 for x in dm if "<b>I.</b>" in x["text"])
    s["dm_least"] = sum(1 for x in dm if "<b>I.</b>" not in x["text"] and re.search(r"least|weakest", x["text"], re.I))
    s["dm_best"] = len(dm) - s["dm_comb"] - s["dm_least"]
    s["dm_groups"] = len({x["group"] for x in dm})
    va = sec("VA")
    s["va_rc"] = sum(1 for x in va if x["group"])
    s["va_poem"] = sum(1 for x in va if x["group"] == "poem")
    s["va_cr"] = sum(1 for x in va if x["topic"].startswith("Critical"))
    s["va_pj"] = sum(1 for x in va if x["topic"].startswith("Para"))
    s["va_other"] = len(va) - s["va_rc"] - s["va_cr"] - s["va_pj"]
    gk = sec("GK")
    s["gk_cur"] = sum(1 for x in gk if x["topic"].startswith("Current"))
    s["gk_static"] = len(gk) - s["gk_cur"]
    s["p1_mins"] = round(s["QA_mins"] + s["DM_mins"] + s["VA_mins"], 1)
    s["p1_hx"] = sum(1 for x in QS if x["sec"] != "GK" and x["diff"] in "HX")
    return s


if __name__ == "__main__":
    import json
    print(json.dumps(stats(), indent=1, default=dict))
