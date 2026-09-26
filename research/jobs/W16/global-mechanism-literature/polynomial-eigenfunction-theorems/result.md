# Literature test: polynomial eigenfunctions on the repeated-root field

26 September 2026. Scoped literature result for W16_INTEGRALITY. No source
admission or W16 status conclusion is made.

## Result

The literature search found no source-faithful global theorem that rules out
the actual pair of polynomial eigenfunctions with constant nonzero Jacobian
on the surviving repeated-root fields. The useful statements found either
require genericity / many invariant curves, classify a particular normalized
derivation, or provide only local analytic normal forms. They do not supply a
uniform polynomial extension, equilibrium, or leading-derivation theorem for
the whole repeated-root fibre.

The adapter to test is the same-pair field

```text
V = (h P Q_t - k Q P_t)/kappa * d_s
  + (k Q P_s - h P Q_s)/kappa * d_t,
V(P)=hP, V(Q)=kQ, div(V)=h+k, J(P,Q)=kappa in C*.
```

In the selected q=1,n=3,beta=s carrier, both P and Q must lie in
`I=C[s,t] intersect C[u,c]`, with `u=1/s`, `c=s^3*t+s`. The two chart
memberships are simultaneous conditions on the same source polynomials. Any
theorem allowing an arbitrary polynomial vector field or independently chosen
eigenfunctions omits these conditions; any transfer from a cover field must
also preserve the source/cover distinction for q>1.

## Closest literature candidates and first failed assumptions

1. Pereira, *Vector fields, invariant varieties and linear systems* (Ann. Inst. Fourier 51 (2001), version in `literature/pereira-vector-fields-invariant-varieties-linear-systems-2001-v1.pdf`), Theorem 2, printed pp. 1390–1391: for a projective vector field, every possible invariant curve of degree at most d divides its d-th extactic curve; if that extactic curve vanishes identically, the field has a meromorphic first integral of degree at most d. Read depth: Theorem 2 and its proof. This detects curves once d is specified but gives neither a uniform source degree bound nor an obstruction to the exact pair. The cited theorem's source-to-JC2 adapter is the same polynomial V above after projective homogenization; it does not encode the two-chart intersection or exact constant-J condition.

   El Kahoui, *On plane polynomial vector fields and the Poincaré problem* (EJDE 2002(37), version in `literature/elkahoui-poincare-problem-2002-v1.pdf`), Theorems 4.2, 4.3 and 4.5, printed pp. 18–20: degree bounds for invariant curves respectively require nonsingularity, only ordinary double points, or bounded projective Tjurina numbers. Read depth: those theorem statements and proofs, plus §1 pp. 1–2 for the recalled Darboux/Jouanolou invariant-curve counts. The repeated-root leading fibre does not establish any of the needed singularity hypotheses or a bounded projective Tjurina number. These bounds therefore supply no uniform degree cutoff for our actual pair.

2. El Kahoui §1, printed pp. 1–2, recalls the classical sufficient curve counts: at least `m(m+1)/2+1` invariant curves for a Darboux first integral and `m(m+1)/2+2` for a rational first integral by Jouanolou. Here only the two designated curves `P=0`, `Q=0` and their fixed cofactors are available; no abundance or cofactor-dependence hypothesis follows. The recalled criterion could give a first integral if its count premise held, but no such premise follows from this pair; even a first integral would not itself exclude the pair.

3. The local literature on repeated eigenvalues / resonant normal forms is
   analytic or formal near a singular point. The actual requirement is a
   global pair in the polynomial intersection of two affine chart rings;
   local normal-form coefficients neither impose polynomial termination nor
   both chart membership systems. No legal polynomial-coordinate conjugacy
   from the source to a classified normal form is known.

Before web search, `literature/` was searched. It contained local primary PDFs for Gwozdziewicz (1993) and Gasull–Giacomini (2013), neither addressing this eigenpair problem. The two additional primary PDFs named above were then downloaded after confirming no local copy/version existed. Pereira: 22 pages, SHA-256 `5acbc42a2b36a36fa1f04b835b3d45bed9f3b9e049ffa909f58b693f5287f87f`. El Kahoui: 23 pages, SHA-256 `9026684ce445eab34ea10d191e6af2994cd2e4ef7b002975a58c05028d23fd9c`. The actual-source adapters and failed hypotheses are stated with each candidate; neither paper yields an importable obstruction.

## Controls and boundary

The positive Keller control prevents a universal claim that polynomial
eigenpairs with constant Jacobian cannot occur. The zero-J full-power
controls and the all-target-moment/arbitrary-jet control show why power
identities, chart membership, or any fixed finite boundary-jet agreement do
not replace the exact `kappa != 0` hypothesis and all coefficient rows. The
arbitrary-jet control has a nonconstant full determinant, so it is not a
counterexample to a theorem whose hypothesis includes exact constant J.

No new theorem, proof, or exclusion results. The first missing implication is
a uniform all-degree result for the two actual polynomial eigenfunctions that
uses exact nonzero Jacobian and both chart memberships, with the repeated-root
leading derivation retained. Next falsifier: test any proposed leading-
derivation/equilibrium criterion on the positive Keller control and on the
zero-J/arbitrary-jet controls before applying it to the actual field; a
criterion passing either negative control is insufficient.
