# Independent audit: Chau common-frame source admission

Date: 24 September 2026.

VERDICT: **PASS WITH SCOPE** for the frozen application of Chau 2004,
Theorem 1, to actual components of one Keller nonproper value set. The
degree and coefficient conclusions are correct. The source applications
listed below are source-admission exclusions only where the curves are
actual components in one common target frame. No unrestricted JC2 conclusion
follows.

## Freeze and source

- Base/HEAD: `061ec7d2c27abf19288bc585be142a29ab13d451`.
- Candidate SHA-256: `5693b4758d6458d171de6fd32419ed643415fd2606a568154a05debcc43fb1d7`.
- Prescribed patch SHA-256: `2a25cc57a35718f189775592c428fac4665b042f058e440a0539b725a8c8cd76`.
- All 13 frozen source hashes match, including the canonical PDF
  `literature/chau-2004.pdf` (`68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`).
  Candidate and freeze were left unchanged.
- I read the canonical PDF directly, including Theorem 1 and equations (1),
  (2), (4), and the coefficient discussion on printed p. 204. The displayed
  coefficient formulas in Corollaries 1–2 and the last leading-form relation
  conflict with equation (2); details are below.

## Theorem 1 and normalization calculation

Theorem 1 assumes a dominant polynomial map `F=(P,Q)` with nonzero constant
Jacobian, `A_f != empty`, positive degrees
`deg P=deg_y P=K d`, `deg Q=deg_y Q=K e`, and coprime positive `d,e`. In
equation (2), **the same** leading coefficients `A,B` from equation (1) are
used for every component parameterization:
`gamma_i(xi)=(A xi^(m_i d)+lower, B xi^(m_i e)+lower)`.

A single invertible linear change of source variables suffices to reach
`deg_y=deg`: choose its y-direction outside the zero sets of both top
homogeneous forms. It preserves each total degree and `A_f` (the source map
is a proper automorphism), and multiplies the constant Jacobian by a
nonzero determinant. It leaves the target frame fixed. Thus `A,B` are
global coefficients of one transformed Keller pair, not componentwise
choices. The source shear/frame step is valid.

For a nonlinear polynomial source automorphism, total degrees need not stay
fixed, so the GL2 argument should not be silently extended to it. The
component degree ratio and `b_i^d/a_i^e` are nevertheless intrinsic to the
unchanged `A_f`; Chau also states their right-automorphism invariance on
p. 204. No target-coordinate change is covered by this invariance.

For an actual component with finite birational normalization
`nu_i(t)=(p_i(t),q_i(t))`, write degrees `(r_i,s_i)` and leading
coefficients `(a_i,b_i)`. The dominant polynomial parameter `gamma_i`
factors through normalization because `A1` is normal; its lift
`h_i:A1->A1` is a nonconstant polynomial. With `k_i=deg h_i` and
`c_i=lc(h_i)`, composition gives

```text
k_i r_i=m_i d,   k_i s_i=m_i e,
a_i c_i^r_i=A,    b_i c_i^s_i=B.
```

Hence `e r_i=d s_i`; coprimality gives `(r_i,s_i)=n_i(d,e)`. Also

```text
b_i^d/a_i^e = (B^d/A^e) c_i^(e r_i-d s_i) = B^d/A^e.
```

The exponent vanishes by the degree relation. This also shows directly that
the scalar is independent of affine reparameterization of the normalization.
For a fixed common degree pair `(r,s)`, `b_i^r/a_i^s` is common (in the
coprime case `d=r,e=s`; more generally it is the common scalar to power
`n`). These derivations match the candidate.

## Audit of the p. 204 coefficient formulas

Equation (2) gives a parameter with leading terms
`u=A xi^(m d)`, `v=B xi^(m e)`. Its weighted leading curve equation is

```text
B^d u^e - A^e v^d = 0.
```

Equivalently, for `u=c v^(d/e)`, `c^e=A^e/B^d`. This follows by direct
substitution and is consistent with the candidate's invariant
`b^d/a^e=B^d/A^e`.

The project transcriptions `CHAU04-C1`, `CHAU04-C2`, and `CHAU04-LEAD`
faithfully reproduce the corresponding p. 204 print, but that print has the
coefficient direction reversed relative to equation (2):

- C1 prints `(A^e u^e-B^d v^d)^M`; the binomial compatible with (2) is
  `(B^d u^e-A^e v^d)^M`, up to a nonzero scalar.
- C2 prints `c^d=B^d/A^e`; the compatible relation is
  `c^e=A^e/B^d`.
- LEAD prints `P_+^e=(B^d/A^e)Q_+^d`; the compatible relation is
  `P_+^e=(A^e/B^d)Q_+^d`. Indeed the Jacobian condition gives
  `J(P_+,Q_+)=0`; in the resulting common-power relation, evaluating at
  `(0,1)` fixes the scalar as `A^e/B^d` from equation (1).

Minimal literature addendum: retain the quoted p. 204 text for provenance,
but mark these three coefficient claims as printed-direction errors and add
the corrected formulas above as the equation-(2) convention. Consumers of
CHAU04-C1/C2/LEAD must not use their printed coefficient direction without
an independent correction. I did not edit literature documentation. This
does not affect the candidate, which derives its needed invariant from
Theorem 1 and equation (2), not from those corollaries or LEAD.

## Literal application scope

1. **Distinct `s` at common `r` (mixed trigonal and common-r packets).** Two
   actual components of one `A_f` with the same first normalization degree
   have the same degree ratio, so their second degrees agree. Thus the
   `k>=2`, pairwise-distinct-`s_i` actual-source carriers in the mixed
   trigonal/common-r packets are empty. The one-component case is not
   excluded. Their generic-translate marked complement products and
   conditional topology statements remain source-independent results.

2. **Same-type distinct weighted ends, including arbitrary contacts.** For
   actual components of one coprime type `(r,s)`, Chau forces
   `beta_i^r/alpha_i^s` to be common; taking its reciprocal convention also
   preserves equality. Hence the complete same-type source carrier with at
   least two pairwise distinct ends is empty, regardless of contacts or
   intrinsic singularities. The arbitrary-contact translations in the
   reviewed packet preserve the leading coefficients, but the translated
   union is a topology model, not a new Keller source. Its marked product
   and finite-action reduction retain their stated abstract/source-interface
   scopes; they do not create a Keller example.

3. **T04/G13 `(3,4)/(4,5)` pair.** In the displayed common target frame,
   the ratios differ (`3/4 != 4/5`, equivalently cross-products `15 != 16`),
   so these two curves cannot both be components of one Keller `A_f`.
   The exact reviewed T04 marked product is a theorem about the cone pair;
   G13 explicitly has no source-preserving map from an actual source to that
   pair. No source conclusion is inferred from the model product.

4. **R4 `r=5`, S12 carrier.** The exact reviewed carrier starts with one
   actual source and complete support `D union D'` in the fixed ordered
   output frame. The cusp `v^2=u^3` has birational normalization degrees
   `(2,3)`. Chau therefore forces the other component's degrees to be
   `(2n,3n)`. Since `deg(u|D'^nu)=5`, its other degree would have to be
   `15/2`, impossible. The actual prime map `(w^4,w^6)` is a degree-two
   cover of the cusp normalization and is consistent with `(2,3)` after
   factoring through it; it does not change the contradiction on `D'`.
   Both listed genus forks are empty as literal Keller-source hypotheses;
   the conditional surface/fibre implications are not an actual-source
   realization.

## Verdict scope and non-claims

The first unsupported bridge is none in the candidate's Theorem-1
application. The source exclusions apply only to the exact multiple-
component carriers listed above, with all curves actual components of one
source in a fixed common target frame. They do not exclude a single
component, same-ratio/common-constant unions, other source carriers, or any
abstract curve-complement product. They do not prove JC2.

For clarity, change the candidate's phrase “printed corollaries ... appear
to interchange coefficient powers” to the exact erratum above if the
candidate is unfrozen for revision: C1 swaps the coefficient positions, C2
reverses the ratio and uses the wrong root exponent, and LEAD uses the
reciprocal scalar. The mathematical application itself needs no repair.
