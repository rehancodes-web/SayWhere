"""Score only the masked, 30-report usability pilot. No audio, names or network.
Usage: python Pilot_Score.py <local-copy.csv>  or  python Pilot_Score.py --self-test
"""
import csv
import json
import sys
from collections import Counter
from math import isfinite
from pathlib import Path
from statistics import median

TEMPLATE = Path(__file__).resolve().parents[1] / "Pilot_Scores.csv"
PIN, PAPER, APP = METHODS = ("Pin only", "Paper script", "SayWhere")
ROADS = {
    "X": ("Depot Road", "Lake Flyover", "Lake Service Road"),
    "Y": ("Market Ramp", "Garden Flyover", "Canal Road"),
    "Z": ("Station Link", "River Road", "Park Road"),
}


def read(path):
    with open(path, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def score(rows):
    schedule = read(TEMPLATE)
    key = lambda row: tuple(row[k] for k in ("Code", "Turn", "Scene", "Method"))
    require(len(rows) == len(schedule) == 30 and Counter(map(key, rows)) == Counter(map(key, schedule)),
            "Use all 30 scheduled rows exactly once.")
    require(all(set(r) == set(schedule[0]) and None not in r.values() for r in rows), "Check the CSV columns.")
    if any(r["Stop reason"].strip() for r in rows):
        return {"decision": "Stop and review. Preserve all rows."}
    values = {m: [] for m in METHODS}
    review = set()
    for r in rows:
        code, turn, scene, method = key(r)
        road = r["First road"].strip()
        support = r["Words support choice"].strip().lower()
        masked = r["Method revealed"].strip().lower()
        if any(not r[k].strip() for k in r if k != "Stop reason"):
            review.add("Missing data, including any missing time. No imputation.")
            continue
        require(road in (*ROADS[scene], "unknown", "incomplete"), f"{code}/{turn} invalid road")
        require(support in ("yes", "no") and masked in ("yes", "no"), f"{code}/{turn} expected yes or no")
        if masked == "yes":
            review.add("Method disclosed. Review masking.")
        start, finish = (float(r[k]) for k in ("Start seconds", "Read-back seconds"))
        require(isfinite(start) and isfinite(finish) and 0 <= start <= finish, f"{code}/{turn} invalid timing")
        errors, prompts, extra = (int(r[k]) for k in ("Wrong details", "Tool prompts", "Listener follow-ups"))
        require(min(errors, prompts, extra) >= 0, f"{code}/{turn} negative count")
        result = road if road in ("unknown", "incomplete") else (
            "correct" if road == ROADS[scene][0] and support == "yes" else "wrong")
        require(r["First outcome"].strip().lower() == result, f"{code}/{turn} inconsistent credited outcome")
        values[method].append(dict(code=code, scene=scene, outcome=result, hit=int(result=="correct"),
                                   errors=errors, prompts=prompts, extra=extra, start=start, finish=finish))
    if review:
        return {"decision": "Inconclusive", "reasons": sorted(review)}
    report = {}
    for method, entries in values.items():
        require(len({x["code"] for x in entries}) == 10, "Need one report per witness per method")
        report[method] = {
            "counts": dict(Counter(x["outcome"] for x in entries)),
            "correct": sum(x["hit"] for x in entries),
            "median start": median(x["start"] for x in entries),
            "median finish": median(x["finish"] for x in entries),
            "by scene": {s: dict(Counter(x["outcome"] for x in entries if x["scene"] == s)) for s in ROADS},
            **{k: sum(x[k] for x in entries) for k in ("errors","prompts","extra")},
        }
    app, paper = report[APP], report[PAPER]
    paired = {}
    for m in (PAPER, PIN):
        baseline = {x["code"]: x for x in values[m]}
        differences = [x["hit"] - baseline[x["code"]]["hit"] for x in values[APP]]
        paired[m] = dict(wins=differences.count(1), losses=differences.count(-1),
                         ties=differences.count(0), later_starts=[
                             x["code"] for x in values[APP] if x["start"] > baseline[x["code"]]["start"]])
    gates = {"two additional correct": app["correct"] >= paper["correct"] + 2,
             "no additional errors": app["errors"] <= paper["errors"],
             "no later median start": app["median start"] <= paper["median start"]}
    return {"decision": "Review for a larger drill" if all(gates.values()) else "Keep paper",
            "gates": gates, "methods": report, "paired app vs": paired}


def test():
    # Synthetic decision boundaries in memory only. No pilot measurements are written.
    blank = read(TEMPLATE)
    require(score(blank)["decision"] == "Inconclusive", "blank template")
    def fixture():
        rows = [r.copy() for r in blank]
        for r in rows:
            hit = r["Method"] != PAPER or int(r["Code"][1:]) <= 8
            r.update({"First road": ROADS[r["Scene"]][0] if hit else "unknown",
                      "First outcome": "correct" if hit else "unknown",
                      "Words support choice": "yes" if hit else "no",
                      "Start seconds":"2", "Read-back seconds":"9", "Wrong details":"0",
                      "Tool prompts":"0", "Listener follow-ups":"0", "Method revealed":"no"})
        return rows
    def check(case, decision):
        require(score(case)["decision"]==decision, "Unexpected score in synthetic check")
    check(fixture(), "Review for a larger drill")
    for fields, expected in [
        ({"Words support choice":"no","First outcome":"wrong"}, "Keep paper"),
        ({"Wrong details":"1"}, "Keep paper"),
        ({"Method revealed":"yes"}, "Inconclusive"),
        ({"Start seconds":""}, "Inconclusive"),
        ({"Stop reason":"simulated stop"}, "Stop and review. Preserve all rows.")]:
        data = fixture()
        next(r for r in data if r["Method"]==APP).update(fields)
        check(data, expected)
    data = fixture()
    for r in data:
        if r["Method"]==APP:
            r["Start seconds"]="3"
    check(data, "Keep paper")
    data = fixture()
    for r in data:
        if r["Method"]==PAPER:
            r.update({"First outcome":"correct", "First road": ROADS[r["Scene"]][0], "Words support choice":"yes"})
    check(data, "Keep paper")
    for bad in ("support","time","duplicate"):
        data = fixture()
        if bad=="support": data[0]["Words support choice"]="no"
        if bad=="time": data[0]["Start seconds"]="nan"
        if bad=="duplicate": data[0]=data[1].copy()
        try:
            score(data)
        except ValueError:
            continue
        raise AssertionError(bad)
    print("12 synthetic scoring checks passed. No participant data.")


if __name__ == "__main__":
    if sys.argv[1:] == ["--self-test"]:
        test()
    elif len(sys.argv)==2:
        print(json.dumps(score(read(sys.argv[1])), indent=2))
    else:
        raise SystemExit(__doc__)
