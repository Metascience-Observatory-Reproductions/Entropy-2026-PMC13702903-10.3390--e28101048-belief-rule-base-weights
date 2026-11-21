"""Regenerate the rule weights (theta_r) of Table 6 and compare them with the published values.

Python's own `random` module, seeded once with 2026; 36 draws, one per rule R1-R36 in table
order, mapped to the interval [0.82, 0.99] with random.uniform(0.82, 0.99). A value counts as
reproduced when the printed four-decimal text equals the generated value rounded to four decimals
(the difference is at most half a unit of the last printed digit, 5e-5).
Writes compare.csv; exits non-zero unless all 36 values are reproduced.
"""
import csv
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TABLE = next(HERE.glob("*-belief-rule-base-weights.csv"))
SEED, LO, HI = 2026, 0.82, 0.99

rows = list(csv.DictReader(open(TABLE, encoding="utf-8")))
random.seed(SEED)
generated = [random.uniform(LO, HI) for _ in rows]

out, n_ok = [], 0
for r, g in zip(rows, generated):
    text = r["θr"]
    pub = float(text)
    tol = 0.5 * 10 ** -len(text.split(".")[1])        # half the printed rounding step
    d = pub - g
    ok = abs(d) <= tol and f"{g:.4f}" == text
    n_ok += ok
    out.append({"Rule": r["Rule"], "BGx": r["BGx"], "KGx": r["KGx"], "D(MGx)": r["D(MGx)"],
                "published": text, "generated": repr(g),
                "diff": "0" if d == 0 else f"{d:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

print(f"theta_r (Table 6, rules R1-R36): {n_ok} of {len(rows)} values reproduced at four decimals")
print(f"\n{n_ok} of {len(rows)} claimed values reproduced.")
sys.exit(0 if n_ok == len(rows) else 1)
