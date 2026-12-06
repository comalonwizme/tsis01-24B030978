"""Generate the AC -> test -> result traceability table from the CSV files.

Usage (from the repository root): python3 docs/evidence/scripts/traceability.py
Rewrites the block between the traceability markers in docs/04_testing.md.
"""
import csv
from pathlib import Path

reqs = list(csv.DictReader(open("docs/requirements.csv", encoding="utf-8")))
tests = list(csv.DictReader(open("docs/tests.csv", encoding="utf-8")))
parent = {r["id"]: r["parent"] for r in reqs}

lines = ["| AC | User story | FR | Tests (in run order) | Results | Current status (latest test) |", "| --- | --- | --- | --- | --- | --- |"]
for ac in (r for r in reqs if r["type"] == "AC"):
    ts = [t for t in tests if t["ac_id"] == ac["id"]]
    results = [t["result"] for t in ts]
    status = "not tested" if not ts else results[-1]  # re-tests are appended after the original row
    us = ac["parent"]
    lines.append(f"| {ac['id']} | {us} | {parent.get(us, '')} | {', '.join(t['test_id'] for t in ts)} | "
                 f"{', '.join(results)} | {status} |")
extra = [t for t in tests if not t["ac_id"]]
lines.append("")
lines.append("Tests without an AC: " + ", ".join(f"{t['test_id']} ({t['category']}, {t['result']})" for t in extra) + ".")
total = len(tests)
passed = sum(t["result"] == "PASS" for t in tests)
lines.append(f"Totals: {total} tests, {passed} PASS, {total - passed} FAIL.")

doc = Path("docs/04_testing.md")
text = doc.read_text(encoding="utf-8")
start, end = "<!-- traceability:start -->", "<!-- traceability:end -->"
head, rest = text.split(start, 1)
_, tail = rest.split(end, 1)
doc.write_text(head + start + "\n" + "\n".join(lines) + "\n" + end + tail, encoding="utf-8")
print("\n".join(lines))
