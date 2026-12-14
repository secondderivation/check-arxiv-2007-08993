# Review protocol for 2007.08993v2

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Use the decimal precision in each printed entry for the final consensus. Inspect statistical versus total uncertainty conventions separately.

## PROTOCOL.md (2026-12-08)

SHA-256 `e1d8803c86a3e8f94e025016bf183fb315c6deba990d3fae4824576a9117bb15`

~~~text
- **C1.** Every main row overlaps its printed interval and the table/text strings agree: `reproduced`. A miss: S0 if isolated (presentation), S1 if the printed error or correlation of Eq. 56/57 itself is wrong.
- **C2.** Values, errors and six covariance entries overlap Eq. 56-57: `reproduced`. A miss in any entry: S1 (the released likelihood and the paper differ for a quantity used downstream); the release values are recorded at full precision either way. Name map incomplete or block not found: `not_checked` with the native names recorded; resolved by addendum.
- **C3.** (a) At least one reading I1-I3 allows Delta_ii >= 0 for all three parameters: the printed percentages are consistent with the stated procedure, and the readings that are consistent are listed. None consistent: S0 (text and matrix disagree; no number in a conclusion moves). (b) R1 versus R2: if the stat-only off-diagonals are not published (expected), the reading is recorded as `not determinable from published products` and the under-specified procedure is an S0 presentation note, unless C4 shows an impact (then the severity follows C4). (c) Implied sigma_stat and sigma_syst are compared with the per-method ranges of Table rsd_total_systematic as context only; a consensus sigma_stat below every single-method sigma_stat is recorded, not graded (BAO correlations can legitimately reduce it).
- **C4.** max |Delta chi^2| between R1 and R2 over the proxy and the positive-definite bound grid < 0.5 (3 parameters): no downstream impact; C3 severity capped at S0. >= 0.5: S1 candidate on the covariance, with the grid case that drives it. The no-factor scenario is reported as context (size of the correction), not graded.
~~~

## PROTOCOL-AMENDMENT-1.md (2026-12-08)

SHA-256 `518d207c4cb66889de5f27a71f3b0c4f2a44db83769ab12118d59f038b47e097`

~~~text
- C4 is an illustrative sensitivity of one reference residual (the printed Planck 2018 LCDM prediction) under inflation reading I1. The proxy point and the 5 x 5 grid of assumed statistical correlations neither bound the continuous space nor measure cosmological impact.
- New per point: joint feasibility. C_stat (sigma_stat from I1, rho_12 fixed at the final DM-DH correlation, rho_13 and rho_23 assumed) must be positive definite and Delta = F - T_true(C_stat) positive semidefinite. Pairs (true, alternative): (R1, R2), (R2, R1), (R1, no factor).
- Output: the largest |Delta chi^2| sampled, overall and among jointly feasible points, each with its assumed correlations.
- Removed: the S0 cap, the S1 trigger at 0.5, and any conclusion of no effect. With C5 inputs unavailable, the actual effect of the R1/R2 choice stays **undetermined**.
- C3 (r2): the I1-I3 diagonal tests are conditional feasibility only; they do not identify the rule the authors implemented. The R1/R2 outcome remains `not determinable from published products`; C3's severity is not set by C4.
- These control rows are marked `previously_seen` in `c1.json` and summarised as `controls_previously_seen_all_pass`, outside prospective A evidence; they are not a preregistered result.
- A also saw the four release files with every digit replaced by 9 (layout and name strings only) to make the parser match both formats.
- C1: the 1.09 factor is reported with its sample: 747 retained realisations in the two combined rows of Table ezmock_stats_errors, out of 1000 EZmock parents.
- C2 now compares Eqs. 56-57 with both representations of the final product: Cobaya bao_data bb0c1c9 (9 x 9, 0.38/0.51/0.698) and the official SDSS DR16cosmo v1_0_1 BAO-plus pair pinned by the coordinator (3 x 3). It records the printed decimals of each file, the native order, symmetry and definiteness, and the two representations against each other.
- C2 decision rule (replaces PROTOCOL §3 C2): agreement with the rounded print in both representations: `reproduced` (final-product agreement only). A mismatch to the rounded print, or a failed symmetry, definiteness or order control: `investigate` before any severity; S1 only after the investigation shows a real difference in a quantity used downstream.
- Final-product agreement (C1, C2) is reported separately from the unpublished intermediate operation (C3, C5).
~~~

## PROTOCOL-AMENDMENT-2.md (2026-12-08)

SHA-256 `328d3ed0db3e61da66902625c86c11b5e296dd59ac5442de9a50a8ba612cbc76`

See the original revision fingerprint in SOURCES.json. No additional decision rule is quoted here.
