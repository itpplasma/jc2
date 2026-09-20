# Independent Luna Max review: hyperbolic weighted Jacobian-mate theorem

20 September 2026. **PASS WITH SCOPE.** Independent Luna Max review at
`239040fb911ece5c9317a40d5bb9e475faa4ce0a`; the note is unchanged on the
later synchronized main.

The proof is valid at its stated scope. Formula (1) differentiates correctly.
A constant Jacobian forces (r+u=s+v=1); the only numerical
(a=b=1,k=1) edge has both polynomials depending on (T=xy) and hence has
zero Jacobian. The same-coordinate allocations have a (T)-divisible
Jacobian, while the cross allocation reduces to

\[
F=xf(T),\qquad G=yg(T).
\]

The leading coefficient

\[
c_fc_g(1+an+bm)
\]

is nonzero in characteristic zero, so constancy forces (f,g) constant.
Weight decomposition of a polynomial mate correctly extracts the component
of weight (b-a-h), proving the corollary.

The note correctly rejects the retired general divisorial derivative bound and
retains the discrepancy correction. It also preserves the multiple-cross-term
possibility in the full first Jacobian layer. No mathematical repair is
required.

The first unsupported downstream bridge is:

```text
actual missing valuation -> reduction of the complete first Jacobian layer
to one homogeneous mate
```

The proper-power sector, source/valuation adapter, and unrestricted JC2 remain
open. This is safe for `INDEPENDENT-PASS-WITH-SCOPE` promotion.

Reviewed note SHA256:

```text
0947588f000eeef3a084dd411c7b4c98542f6b69e01e88c3a65aa737b144df0b
```
