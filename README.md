# Reproducing data in "An Interpretable Hierarchical Belief Rule Base for the Performance Evaluation of Laser Inertial Measurement Units" with a random number generator

**Summary**

- The 36 rule weights θ<sub>r</sub> (rules R1–R36) printed in **Table 6** (page 18) are reproduced, **36 of 36** at the printed four decimals, by Python's `random` module: `random.seed(2026)`, then 36 draws of `random.uniform(0.82, 0.99)` taken in rule order.
- The paper presents Table 6 as the "Complete optimized rule base" of a gyroscope model fitted to its data. It does not say that the weights were drawn from a generator.
- The Methods sentence on initialisation says the opposite starting point: "The rule weights and static attribute weights are uniformly initialized as 1". Every printed θ<sub>r</sub> lies between 0.833 and 0.9899; none equals 1.
- The other columns of Table 6, the consequent beliefs β<sub>r</sub>, are not reproduced by any generator. They do follow from the paper's own Table 5 and prior by the Bayesian rule-generation step, to within rounding, and θ<sub>r</sub> plays no part in that step.

## Paper

Gao Y., Liu J., Li S., Li C., Shen Q., Wang Z. "An Interpretable Hierarchical Belief Rule Base for the Performance Evaluation of Laser Inertial Measurement Units." *Entropy* 2026; 28(10): 1048.
[doi:10.3390/e28101048](https://doi.org/10.3390/e28101048) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13702903).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 6**, caption: "Complete optimized rule base" of the G<sub>x</sub>-axis laser gyroscope performance BRB. It has 36 rows (R1–R36, every combination of B<sub>Gx</sub>, K<sub>Gx</sub> ∈ {S, Me, L} and D(M<sub>Gx</sub>) ∈ {E, G, M, P}), a rule weight θ<sub>r</sub> and a consequent belief distribution (β<sub>r,E</sub>, β<sub>r,G</sub>, β<sub>r,M</sub>, β<sub>r,P</sub>). `Entropy-2026-PMC13702903-10.3390--e28101048-belief-rule-base-weights.csv` is the whole table, transcribed from the article XML; its θ<sub>r</sub> column equals the values the screen read from the PDF page.

What the paper says about the values (section 5.2, Initial IH-BRB Model and Optimization):

- "The model parameters are initialized based on expert knowledge. The rule weights and static attribute weights are uniformly initialized as 1".
- "The complete optimized rule base is presented in Table 6 and the LOUO evaluation results of the optimized IH-BRB model are shown in Figure 7."
- Section 4.2 names the optimiser, the projection covariance matrix adaptation evolution strategy (P-CMA-ES). No sentence of the Methods, the captions or the Results mentions simulated or randomly generated rule weights.
- Data Availability Statement: "The datasets presented in this article are not readily available because they are subject to confidentiality restrictions. Requests to access the datasets should be directed to the corresponding author." The training data cannot be checked here.

## Finding

The 36 weights are the first 36 draws of Python's Mersenne Twister after seeding with 2026, scaled to [0.82, 0.99]:

```python
import random

random.seed(2026)
for r in range(1, 37):
    theta = random.uniform(0.82, 0.99)        # rule weight of rule R<r>, in Table 6 order
    print(f"R{r}: {theta:.4f}")
```

- **Range and distribution:** uniform on [0.82, 0.99], that is `0.82 + 0.17 * random.random()`. A least-squares fit of the published values on the draws returns a = 0.8200, b = 0.1700 (`checks.py`, observation 2).
- **Stream positions:** draws 0–35 of the generator after `random.seed(2026)`, no offset; draw k gives rule R(k+1), in the order the rules are printed.
- **Rounding:** every value equals the generated value rounded to four decimals. The largest difference between printed and unrounded value is 4.96e-05 (R1), inside half a unit of the last printed digit (5e-05).
- **No derived columns:** the β columns are not functions of these draws (see *Not explained*).
- **Not stated in the paper:** nowhere is it said that the weights were simulated or drawn at random.

Replay (the last line is its exit summary):

    36 of 36 claimed values reproduced.

## Published vs generated values

Built from `compare.csv` (all 36 rows there). Published values are the printed four-decimal text; generated values are rounded to four decimals for display, the last column is published minus the unrounded generated value.

<table>
<tr><th rowspan="2">Rule</th><th rowspan="2">B<sub>Gx</sub></th><th rowspan="2">K<sub>Gx</sub></th><th rowspan="2">D(M<sub>Gx</sub>)</th><th colspan="3">θ<sub>r</sub></th></tr>
<tr><th>published</th><th>generated, rounded</th><th>published &minus; generated (unrounded)</th></tr>
<tr><td>R1</td><td>S</td><td>S</td><td>E</td><td>0.8403</td><td>0.8403</td><td>4.96e-05</td></tr><tr><td>R2</td><td>S</td><td>S</td><td>G</td><td>0.9054</td><td>0.9054</td><td>-2.77e-05</td></tr><tr><td>R3</td><td>S</td><td>S</td><td>M</td><td>0.9070</td><td>0.9070</td><td>-9.86e-06</td></tr><tr><td>R4</td><td>S</td><td>S</td><td>P</td><td>0.9662</td><td>0.9662</td><td>-9.99e-08</td></tr><tr><td>R5</td><td>S</td><td>Me</td><td>E</td><td>0.8374</td><td>0.8374</td><td>-4.83e-05</td></tr><tr><td>R6</td><td>S</td><td>Me</td><td>G</td><td>0.8580</td><td>0.8580</td><td>4.16e-05</td></tr><tr><td colspan="7">&hellip; R7&ndash;R30 in <code>compare.csv</code> &hellip;</td></tr><tr><td>R31</td><td>L</td><td>Me</td><td>M</td><td>0.8779</td><td>0.8779</td><td>3.29e-05</td></tr><tr><td>R32</td><td>L</td><td>Me</td><td>P</td><td>0.9148</td><td>0.9148</td><td>3.34e-05</td></tr><tr><td>R33</td><td>L</td><td>L</td><td>E</td><td>0.8697</td><td>0.8697</td><td>3.93e-05</td></tr><tr><td>R34</td><td>L</td><td>L</td><td>G</td><td>0.8978</td><td>0.8978</td><td>3.39e-05</td></tr><tr><td>R35</td><td>L</td><td>L</td><td>M</td><td>0.9690</td><td>0.9690</td><td>-7.18e-07</td></tr><tr><td>R36</td><td>L</td><td>L</td><td>P</td><td>0.9397</td><td>0.9397</td><td>2.42e-05</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Range.** θ<sub>r</sub> runs from 0.8330 (R30) to 0.9899 (R28), mean 0.9147; all 36 values are distinct and all lie inside [0.82, 0.99]. None equals 1 and none is above 1, although the paper says they start at 1.
2. **Recovered map.** A least-squares line through the published values against the 36 draws gives a = 0.8200 and b = 0.1700, i.e. the interval 0.82–0.99, with a largest residual of 4.96e-05.
3. **Chance.** For one fixed seed and map, 36 independent uniform values would each land within ±5e-05 of the printed value with probability 5.9e-04, about 10<sup>−116</sup> together. This is not corrected for the number of seeds and generators searched; the screen's own figure, which is, was about 10<sup>−88</sup> for this table.
4. **The β columns follow Table 5.** Recomputing β<sub>r</sub> from the optimized prior (0.33, 0.30, 0.18, 0.19) and the Table 5 conditional probabilities by Bayes' rule gives rows within 1.08e-04 of the printed ones, and each printed row sums to 1.0000. The consequent beliefs therefore look like model output consistent with Table 5, while the θ<sub>r</sub> column matches a generator's output.
5. **Quoted reductions** (MSE 0.1473 → 0.0626, MAE 0.3254 → 0.1410) recompute to 57.5% and 56.7%, as in the text.

## Not explained

- **β<sub>r</sub> (4 columns, 144 values) of Table 6** were screened against every generator and seed of the main index, column-wise and row-wise (`screen/`, no hit); they are not reproduced. The original table screen of the article XML (6 tables) also reported no other hit.
- **How θ<sub>r</sub> reached the table.** If the weights were produced by P-CMA-ES, they would not be expected to equal consecutive seeded uniform draws. Possible neutral explanations: a placeholder column written into the table, or random weights used for an illustration and described as optimized, or an undisclosed step in the model code. The repository cannot tell which.
- **Attribute weights and the rule bases of the other BRB nodes** are not published, so nothing can be checked against later draws of the same stream.
- **Figures.** The PDF screen tested 69 sequences from the article PDF and only Table 6 matched. Whether θ<sub>r</sub> was used to produce Figure 7 is not known.

## Open checks

- Whether the authors' optimizer output, with its random seed, can reproduce θ<sub>r</sub>; the data are confidential.
- Whether an earlier version of this work (a thesis, preprint or conference paper of the same authors) contains a different Table 6. This was not searched for.
- Whether the other five LOUO folds produce different rule bases. The paper prints only one rule base.

## Technical notes

`random.uniform(a, b)` is `a + (b - a) * random.random()`; the only difference from `0.82 + 0.17 * random.random()` is floating-point rounding (largest difference 1.1e-16, 3 of 36 values differ in the last bit). `random.random()` consumes two 32-bit Mersenne Twister words each, with no stream offset here.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access PDF figure screen, 2026-11-21).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

This repository documents one paper. A short script reproduces values that the paper presents as data or results exactly from a standard random-number generator with a well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the authors probably used that language), so you do not need to trust any detection tool: run them and compare the output with the published values.

The match was replayed independently and reviewed against the paper's text. The scripts and this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every cell it reports as reproduced equals the published value, and any published cell that does not reproduce is listed under "Not explained".

**Reading it.** A reproduced column shows that the published numbers equal a generator's output. It does not show how they got there. There can be innocent explanations, such as a placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed anonymisation. The sections above state what the paper says about the values and what is still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | https://pmc-oa-opendata.s3.amazonaws.com/PMC13702903.1/PMC13702903.1.pdf [page 18], column 'p18 col@x391 y117' | `random.seed(2026)`, then 36 × `0.82 + 0.17 * random.random()` | — | 0–35 | 36 of 36 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Entropy-2026-PMC13702903-10.3390--e28101048-belief-rule-base-weights.csv` | Table 6, transcribed with the paper's column names |
| `replay.py` | regenerates θ<sub>r</sub> with Python's `random` module, compares all 36 values, writes `compare.csv`; exits non-zero on any mismatch |
| `compare.csv` | rule, published, generated (exact), difference |
| `checks.py` | the supporting observations above |
| `screen/` | inputs and saved output of the `rngdetect screen` runs on the β columns |
| `requirements.txt` | `numpy` (for `checks.py`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding). "This research was funded by the National Natural Science Foundation of China, grant number 62573424, and the Key Projects of the Shaanxi Province Natural Science Foundation, grant number 2025JC-QYXQ-038."
