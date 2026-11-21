"""Consistency checks on Table 6 that need no generator (except check 3, which reuses the seed).

Reads the transcribed table (*-belief-rule-base-weights.csv) and prints numbered observations.
"""
import csv
import math
import random
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("*-belief-rule-base-weights.csv")), encoding="utf-8")))
theta = np.array([float(r["θr"]) for r in rows])
beta = np.array([[float(r[f"βr,{g}"]) for g in "EGMP"] for r in rows])
print(f"Table 6: {len(rows)} rules, columns {list(rows[0])}\n")

# 1. range of the rule weights, against the paper's statement about initialisation
print("1. Rule weights theta_r in Table 6")
print(f"   min {theta.min():.4f} ({rows[int(theta.argmin())]['Rule']}), max {theta.max():.4f} ({rows[int(theta.argmax())]['Rule']}), "
      f"mean {theta.mean():.4f}, {len(set(theta.tolist()))} distinct values of {len(theta)}")
print(f"   values equal to 1: {int((theta == 1).sum())}; values above 1: {int((theta > 1).sum())}; "
      f"inside [0.82, 0.99]: {int(((theta >= 0.82) & (theta <= 0.99)).sum())} of {len(theta)}")
print('   Paper (5.2): "The rule weights and static attribute weights are uniformly initialized as 1"\n')

# 2. the affine map recovered from the published values alone, given the seeded draws
random.seed(2026)
u = np.array([random.random() for _ in range(len(rows))])
b, a = np.polyfit(u, theta, 1)
print("2. Least-squares fit theta = a + b*u on the first 36 draws of random.seed(2026)")
print(f"   a = {a:.4f}, b = {b:.4f}  (a, b  ->  interval [{a:.3f}, {a + b:.3f}])")
print(f"   largest |theta - (0.82 + 0.17*u)| = {np.abs(theta - (0.82 + 0.17 * u)).max():.2e} (half the printed step is 5.0e-05)\n")

# 3. how unlikely a chance match is
p = 1e-4 / 0.17
print("3. Chance of the match")
print(f"   one value lands within +-5e-5 of a printed four-decimal value with probability {p:.1e} if it is uniform on [0.82, 0.99];")
print(f"   36 independent values: 10^{36 * math.log10(p):.0f} for one fixed seed and map (not corrected for the search)\n")

# 4. the consequent beliefs are derived from Table 5 and the prior, theta does not enter
prior = np.array([0.33, 0.30, 0.18, 0.19])                       # 5.2: optimized prior
cpt = {"BGx": {"S": (.74, .38, .13, .09), "Me": (.21, .52, .42, .28), "L": (.05, .10, .45, .63)},   # Table 5, by grade E, G, M, P
       "KGx": {"S": (.68, .36, .20, .07), "Me": (.25, .52, .46, .22), "L": (.07, .12, .34, .71)},
       "D(MGx)": {"E": (.65, .21, .04, .01), "G": (.30, .46, .34, .07), "M": (.04, .30, .44, .25), "P": (.01, .03, .18, .67)}}
dev = 0.0
for r, bt in zip(rows, beta):
    w = prior * np.array(cpt["BGx"][r["BGx"]]) * np.array(cpt["KGx"][r["KGx"]]) * np.array(cpt["D(MGx)"][r["D(MGx)"]])
    dev = max(dev, np.abs(w / w.sum() - bt).max())
print("4. Consequent beliefs beta_r")
print(f"   row sums: min {beta.sum(1).min():.4f}, max {beta.sum(1).max():.4f}")
print(f"   Bayesian rule generation from Table 5 and the optimized prior: largest |beta - computed| = {dev:.2e}")
print("   (the beta columns agree with the paper's own Table 5 to its rounding; theta is not part of that rule)\n")

# 5. percentages reported in the text
print("5. Reductions quoted in the text (5.2)")
print(f"   MSE 0.1473 -> 0.0626: {100 * (0.1473 - 0.0626) / 0.1473:.1f}% (text: approximately 57.5%)")
print(f"   MAE 0.3254 -> 0.1410: {100 * (0.3254 - 0.1410) / 0.3254:.1f}% (text: approximately 56.7%)")
