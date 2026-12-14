# eBOSS | Evidence and limits

[Reviewed preprint 2007.08993v2](https://arxiv.org/abs/2007.08993v2) · [Journal record](https://doi.org/10.1093/mnras/staa2800) · [Source versions, input URLs and checksums](SOURCES.json)

The transverse distance, radial distance and growth estimates are ordered as in Eqs. 56–57. A common mean should survive combination unchanged. In the equal-input example the printed inverse-covariance prefactor instead gives 0.75. This tests the printed expression only. The first reviewer had seen some systematic-error controls before the formal run. Exclude the exploratory diagonal reconstruction from the scientific verdict.

## Source comparisons and saved results

Equations (56) and (57) give the distance ratios 17.65 and 19.77 and the growth observable 0.473. Compare the ordered means and covariance in [the two release summaries](values.json). The equal-input counterexample above tests the expression after Eq. (42), also on journal page 746. Table 11 and Sections 4.3 and 5.3 connect the 1.09 pull width to the statistical growth error before systematic errors are added. In the paragraph after Eq. (57), the factor 1.09 could scale the growth standard deviation alone or also its cross terms through a row and column rescaling. The starting matrix for the 6%, 13% and 20% changes is unspecified. The two final products cannot distinguish these procedures.

## What the code checks

Compare the two releases and round the means and six distinct covariance entries. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. All other comparisons are documentary here.

[Original method excerpts](METHOD.md) · [Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Clustering fits, mock catalogues and the unreported intermediate covariance matrices remain outside the checked scope.
