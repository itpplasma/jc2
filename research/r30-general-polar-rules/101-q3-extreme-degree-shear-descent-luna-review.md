# Luna Max review — q=3 extreme degree rows and legal target-shear descent

19 September 2026. **PASS WITH SCOPE.** This independent review audits note
100 and its exact checker. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, the candidate, or the checker.

## Frozen packet

Review base:

```text
6393f616ff67678fb932804bb44df2ac41dbc2b0
```

The candidate and checker are present under these filenames. Their supplied
hashes were reproduced:

```text
8754314b08e46f34b3cdd9c84c0f3a7648752eac7b6b762fc2132c4e2b39d0c3  100-q3-extreme-degree-shear-descent.md
0b2ce539f459423549f004f1446db4490fe11353642ed466ac8df61e7e114c76  check_q3_extreme_degree_shear_descent.py
```

## Checker replay

Command:

```text
python3 research/r30-general-polar-rules/check_q3_extreme_degree_shear_descent.py
```

Output:

```text
PASS normalized P rectangle and attained corner
PASS exact x/y extreme Jacobian row extraction
PASS n=0/e=0 axis controls expose nonconstant Jacobian factors
PASS extreme inequalities force n=2s,e=3s in tested arithmetic range
PASS even-scale target shear preserves J/subalgebra identities and drops degrees
PASS s=1 compatible-face reverse shear and degree-sum edge
scope: exact degree/shear algebra; controls are not Keller pairs and no passport bridge
```

The finite arithmetic loop is only an executable control. The corresponding
all-integer implication is immediate from the displayed inequalities, so the
bounded loop does not carry the universal argument.

## Zero-degree branches and extreme rows

The hypotheses are exactly the stated polynomial ones: (J(P,Q)=\kappa\ne0),
support of (P) in `[0,4]x[0,6]`, and coefficient `[x^4y^6]P=1`.
Consequently (P_x) has (x)-degree three and (P_y) has (y)-degree five.
If (n=\deg_xQ=0), then (Q=q(y)) and

\[
 J(P,Q)=P_xq'(y)=\kappa.
\]

The UFD unit-product argument forces both factors to be units, contradicting
the (x)-degree of (P_x). The (e=0) case is the same after exchanging
the variables (the sign in (J(P,q(x))) is irrelevant). A zero polynomial
case is also excluded directly by (J=\kappa\ne0). Thus (n,e>0) is valid.

Write (P=x^4p_4(y)+P_{<4}) and (Q=x^nA(y)+Q_{<n}). Since the highest
possible (x)-power in (J(P,Q)) is (n+3), its coefficient receives only
the two displayed top-band contributions:

\[
[x^{n+3}]J(P,Q)=4p_4A'-np_4'A=0.
\]

The same bookkeeping in the (y)-direction gives

\[
[y^{e+5}]J(P,Q)=ep_6'B-6p_6B'=0.
\]

No lower (P)- or (Q)-band can reach either exponent, and the constant
Jacobian has zero coefficient there. In the fraction fields these equations
are respectively the derivative of (A^4/p_4^n) and, up to sign, the
derivative of (B^6/p_6^e). Because (p_4,p_6,A,B) are nonzero and the
ground field is ℚ,

\[
A^4=c_xp_4^n,
\qquad B^6=c_yp_6^e,
\qquad c_x,c_y\in\mathbb C^*.
\]

Degree comparison is therefore exact:

\[
\deg A=\frac{3n}{2}\le e,
\qquad
\deg B=\frac{2e}{3}\le n.
\]

## Equality and the actual northeast corner

The two inequalities imply (3n/2\le e\le3n/2). Hence equality holds,
(n) is even, (e) is divisible by three, and (n=2s,e=3s) for an
integer (s\ge1). Equality in the coefficient-degree bounds gives

\[
\deg A=e,
\qquad \deg B=n.
\]

The leading coefficient of (A) and the leading coefficient of (B) are
the same coefficient of (x^{2s}y^{3s}) in (Q). Each is nonzero by the
definition of the two actual degrees, so the actual northeast coefficient is
a common \(\beta\ne0\). This is an actual-degree result; it does not infer
an advertised rectangle scale or a q=3 face.

## Even-scale target shear

For (s=2r), the integrated equations give

\[
A=\beta p_4^r,
\qquad B=\beta p_6^r.
\]

Indeed (A/p_4^r) and (B/p_6^r) have constant fourth and sixth powers,
respectively, and the monic normalization plus the common corner fixes both
constants to \(\beta\). Since (P^r) has (x)-leading band (p_4^r) and
(y)-leading band (p_6^r),

\[
Q_{\rm new}=Q-\beta P^r
\]

has both actual degrees strictly below (2s) and (3s). It cannot vanish,
because then (J(P,Q)=J(P,\beta P^r)=0). The map

\[
(P,Q)\longmapsto(P,Q-\beta P^r)
\]

is a triangular target automorphism, with the displayed inverse. The chain
rule gives (J(P,Q_{\rm new})=J(P,Q)=\kappa), and the inverse identities give
\(\mathbb C[P,Q_{\rm new}]=\mathbb C[P,Q]\). The support of the new pair
stays in the actual rectangle. Reapplying the already-proved row lemma is
therefore legitimate and yields a strictly smaller positive scale. The
equivalent total-degree descent is also correct because, in the rectangle
`[0,2s]x[0,3s]`, the northeast monomial is the only monomial of total degree
(5s).

## The s=1 reverse shear and minimality edge

At (s=1), the row equations give

\[
A^2=\beta^2p_4,
\qquad B^2=\beta^2p_6,
\]

using the monic bands and the common coefficient \(\beta\). Thus the
reverse target shear

\[
P_{\rm new}=P-\beta^{-2}Q^2
\]

is polynomial, triangular, and preserves both the Jacobian and the generated
subalgebra. The coordinate bounds leave (x^4y^6) as the only total-degree
ten monomial in (P), and the top corner of (Q^2) is exactly
\(\beta^2x^4y^6\). Therefore (P_{\rm new}\ne0) and
\(\deg P_{\rm new}<10). If a zero polynomial is included in the degree-zero
wording, it is excluded even more directly by (J(P_{\rm new},Q)=\kappa\ne0).

The stated minimality corollary is valid with its explicit **global**
qualification. For a globally degree-sum-minimal nonautomorphic Keller pair,
degree (P_{\rm new}\ge2) gives a strictly smaller nonautomorphic pair,
since the target shear preserves the generated subalgebra. Degree zero is
impossible. If (P_{\rm new}) is affine linear, an affine source change makes
it one coordinate; the constant Jacobian then makes (Q) affine-linear in the
other coordinate with coefficients polynomial in the first, so the pair is
triangular and hence an automorphism. Thus a globally minimal nonautomorphic
pair in this slice cannot have (s=1). The note correctly does not claim
that every pair has a minimal representative in the normalized slice.

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: zero-degree exclusions; both extreme Jacobian rows; fraction-field
  integration and degree equality; nonzero actual Q corner; even-scale target
  shear, Jacobian and subalgebra preservation; and the globally qualified s=1
  reverse-shear/minimality corollary.
FIRST BAD BRIDGE: applying the normalized P-corner hypotheses to a literal
  passport/source sector, or identifying the actual scale s with an advertised
  q=3 rectangle or face. The note supplies neither implication.
CONDITIONAL SUFFIX THAT SURVIVES: under an attained normalized P-corner and
  constant nonzero Jacobian, the actual-degree arithmetic and target-side
  descent are exact; a globally degree-sum-minimal nonautomorphic pair in this
  slice, if one exists, has odd s>=3.
NON-CLAIMS: no passport-to-corner bridge, no advertised-scale identification,
  no maximal-face or lambda statement, no prefix-removal theorem, no exclusion
  of odd s>=3, no mate or nonautomorphism construction, and no JC2 conclusion.
REPAIR: none required. The checker is a bounded exact oracle for the displayed
  identities and deliberately uses non-Keller controls.
REOPENING CONDITION: prove the source/passport-to-attained-corner and actual-
  scale implication, or supply a different source-faithful interface.
```
