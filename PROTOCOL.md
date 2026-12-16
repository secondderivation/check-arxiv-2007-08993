# Original check and offline replay

2007.08993v2 · 16 December 2026

The original plans below predate their respective checks. The short verification in this package was prepared later. Compare scalar and matrix combinations, including the effect of changing units. Run python3 reproduce.py from the extracted directory with assertions enabled.

## Initial plan

O, unblinded. Local test of review-2 only. v2 p.13 after Eq.42, journal p.746 and paper.tex 1105–1107. C is a covariance, x a location. Test the literal mean and the constant-vector preserving linear precision rule. Exact rational arithmetic for two identical values with variances 4, a unit change by 10, unequal variances with distinct estimates and a translation by 7. Check non-diagonal identical covariance diag(4,2) with off-diagonal 1. Include the exceptional scalar total precision of one. Reject a general averaging rule if any identity fails and normalized control passes. Expect failure, no inference about actual historical inputs, results or cross-correlations. One invocation under SCOPE.

Source SHA-256 4ee673e88c017b144abb56be688523d002c2239e8d64889ca14556d58c6f97aa
