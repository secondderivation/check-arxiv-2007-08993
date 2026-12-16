# The completed SDSS-IV extended Baryon Oscillation Spectroscopic Survey: measurement of the BAO and growth rate of structure of the luminous red galaxy sample from the anisotropic correlation function between redshifts 0.6 and 1

[2007.08993v2](https://arxiv.org/abs/2007.08993v2) · Review 0.3.0-rc1

**Technical finding — not externally confirmed.** The printed rule combines two equal measurements of 3, each with variance 4, into 0.75. Normalizing the weights returns 3.

**Limit:** The released means and covariance still reproduce. The historical implementation is unknown.

## Checked scope

- Page 13, after equation (42). Compare scalar and matrix combinations, including the effect of changing units.

Not checked: The general method and the downstream cosmological inference are outside this test.

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| local: Page 13, after equation (42) — The printed rule combines two equal measurements of 3, each with variance 4, into 0.75. Normalizing the weights returns 3. | independent\_derivation | held:discrepancy / pass | [reproduce.py](reproduce.py), [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Second Derivation used Codex for an informed follow-up to the earlier review. Prior results were visible. No new blind replication or author response is claimed.

Tools: OpenAI Codex; Python 3. Human involvement: The project owner selected this issue for a separate note.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later with assertions enabled, standard library only. Compare scalar and matrix combinations, including the effect of changing units.
