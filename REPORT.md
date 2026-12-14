# The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1

[2007.08993v2](https://arxiv.org/abs/2007.08993v2) · Review 0.1.0-rc2

**Reproduced in scope.** The two releases agree on all three measurements and their covariance at redshift 0.698. The printed averaging rule fails a simple consistency test.

**Limit:** The actual averaging code and intermediate covariances are unknown. The final numbers alone cannot identify the procedure.

## Checked scope

- eBOSS · Use the decimal precision in each printed entry for the final consensus. Inspect statistical versus total uncertainty conventions separately.

Not checked: Clustering fits, mock catalogues and the unreported intermediate covariance matrices

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Equations 56 and 57 — Both data products give transverse and radial distance ratios of 17.65 and 19.77 and a growth measurement of 0.473. The symmetric covariance agrees at printed precision. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Following Eq. 42 — Combining identical inputs of 3 with variance 4 gives 0.75 under the printed rule. A normalized mean should return 3. This issue also appears in the journal on page 746. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-3: Systematic errors — The cross-covariance convention and the starting uncertainty for the growth adjustment are unclear. Their effect on the published result is unknown. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Compare the two releases and round the means and six distinct covariance entries. The full analysis and documentary observations are outside this replay.
