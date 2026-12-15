"""Audit TWO-WAY practice items only. No GPS, recognition, routing or human trials.
Run anywhere with Python 3.10+. Reads the bundled crossing table.
"""
import csv
from collections import Counter
from pathlib import Path

folder = Path(__file__).resolve().parent
with (folder.parent / "Crossings.csv").open(encoding="utf-8-sig") as source:
    pairs = list(csv.DictReader(source))

def norm(text):
    return " ".join(text.casefold().split())

def contrast(pair):
    a, b = norm(pair["A"]), norm(pair["B"])
    by_name = bool(a and b and a != b)
    tags = [pair["Layer A"], pair["Layer B"]]
    ground_assumption = "assumed 0" in tags
    # Coarse training prompt only, no inference of physical heights.
    classes = [int(tag.replace("assumed ", "")) > 0 for tag in tags]
    by_level = classes[0] != classes[1]
    mode = {(True, True): "either", (False, True): "level only",
            (True, False): "name only", (False, False): "neither"}[by_name, by_level]
    return mode, ground_assumption, by_name or (by_level and not ground_assumption)

rows = []
for number, pair in enumerate(pairs, 1):
    mode, assumed, strict = contrast(pair)
    rows.append([number, pair["DIGIPIN"], pair["A"], pair["B"], mode, int(assumed), int(strict)])
with (folder / "Drill_Audit.csv").open("w", newline="", encoding="utf-8") as target:
    out = csv.writer(target)
    out.writerow(["pair", "cell", "road_a", "road_b", "contrast", "assumed_ground", "contrast_without_assumption"])
    out.writerows(rows)
print(len(rows), Counter(r[4] for r in rows), "without assumed ground", sum(r[6] for r in rows))
assert contrast({"A":"", "B":"b", "Layer A":"1", "Layer B":"2"}) == ("neither",False,False)
assert contrast({"A":"ROAD", "B":" road ", "Layer A":"1", "Layer B":"assumed 0"}) == ("level only",True,False)
