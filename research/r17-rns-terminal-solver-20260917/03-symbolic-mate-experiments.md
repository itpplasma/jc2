# Symbolic mate-module experiments

Mode: DISCOVER. Terminal target remains OPEN. Frozen before the module runs.

The pattern sought is a polynomial left-kernel obstruction that survives a
second interacting lower direction, and whose row coefficients can then be
written with symbolic exponents. Compute over Q[c], not at sampled values of c.

Use `P=x^(ru)*y^(rv)+x+y+c*x^i*y^j`. The three displayed lower monomials
are distinct in each chosen case. Q has its COMPLETE closed rectangle
`[0,su] x [0,sv]`; only its irrelevant constant is removed. Normalize the
Jacobian to 1 by scaling Q by the original kappa. Its northeast coefficient
is unrestricted in the linear relaxation; proving this larger mate space
empty is sufficient. A surviving solution needs its northeast coefficient
nonzero before it is an RNS solution. No simultaneous family outside this
displayed P is represented by these experiments.

Cases use `(u,v;r,s)=(2,3;2,3)` and correction exponents `(1,1),(2,3),
(3,2),(1,4),(4,5),(3,6)`. These exercise resonant, positive/negative and
rectangle-edge corrections. Their constant/special parameter strata remain.
All have coordinate degrees above the inherited quadratic/cubic first-
coordinate tests. This is not a claim that they evade every known small
total-degree theorem; the purpose is the coefficient identity, not new
low-degree coverage.

Let M(c) be the exact Jacobian map on this complete Q basis and e the constant
source column. Compute syzygies w(c) of its transpose over Q[c]. Their values
w^t e generate a univariate ideal. If it is the unit ideal, lift 1 through
these generators to obtain one polynomial vector with

    w(c)^t M(c)=0, w(c)^t e=1.                        (1)

This excludes every complex c, with no exceptional values silently divided
out. Reconstruct (1) independently from native differentiation over Q[c].
If the ideal has a nonconstant generator, retain its exact roots as possible
rank strata and solve each specialized linear system before any exclusion.
If the ideal is zero, no parameter obstruction was produced. Neither case is
reported as emptiness.

Prediction: the selected mate spaces are inconsistent, and a polynomial
left-kernel certificate will be obtainable. A failure of that prediction is
preserved. The universal proof does not follow from the six module runs.
Inspect their row supports and polynomial factors before choosing any further
support; do not simply increase the degree.

All Q variables are handled by module linear algebra before nonlinear
elimination. There are no free kappa or saturation variables in this relaxed
fixed-P experiment. The unreduced complete simultaneous RNS census remains
in `results/native-checks.json` and is not submitted to a global Groebner run.
