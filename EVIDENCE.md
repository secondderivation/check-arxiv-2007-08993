# A mean that changes identical inputs

Technical finding — not externally confirmed. No author response is recorded for this addendum.

[2007.08993v2](https://arxiv.org/pdf/2007.08993v2) · Page 13, after equation (42) · [Original review](https://github.com/secondderivation/check-arxiv-2007-08993/blob/62e62ac762c94a7a540cbd0890ee71cd57643c06/REPORT.md)

The CLPT-GS and TNS exception defines a combined precision equal to half the sum S of the two precisions. The printed mean multiplies the precision-weighted sum by S. For a common input x this gives S²x. A weighted mean must use the inverse of S, or half the combined covariance. The two forms coincide for S equal to the identity, which the paper does not require.

In units ten times as large numerically, the inputs become 30 with variance 400. The literal rule gives 3/4000 instead of 30. The matrix example uses a common covariance with diagonal (4, 2) and off-diagonal 1. Calling the output an information vector would conflict with its definition as the combined data vector. The same expression appears in the [journal version, p. 746](https://doi.org/10.1093/mnras/staa2800).

The released means and covariance still reproduce. The historical implementation is unknown. The general method and the downstream cosmological inference are outside this test.

## Offline check

Compare scalar and matrix combinations, including the effect of changing units. The script and derived tables, where included, are Second Derivation verification material. No paper, author software or underlying survey data are bundled.
