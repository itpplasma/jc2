# First checker run: failure retained

Status: OPEN/AUTHOR PROOF; no PASS claimed.
Checker frozen at commit 007c527cdd2e488e2e53b2158c49ab0abd4368dc.
The local first run reached the first algebraic quadratic contact and failed
its `first binomial differential identity` equality assertion. The rational
and unequal-scale contacts had completed their audit calls.

The assertion compared polynomial expressions using direct object equality.
The cause is not yet established at this checkpoint; no theorem formula is
changed and no failed assertion is removed. Next diagnostic will inspect the
exact coefficient-domain residual of both sides, their types and domains.
Prediction: the symbolic identity follows directly from differentiating
B=k^m-Lambda*h^n and C=D(nh'k-mhk'), so its coefficient-domain residual should
be zero. A nonzero exact residual must be treated as a mathematical/formula
failure, not papered over by changing a tolerance. No floating tolerance will
be used. The complete checker will be rerun after any diagnosed repair.
