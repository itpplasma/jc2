# Independent Luna review: leading roots produce actual missing primes

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in
Theorem R or its stated GI corollary, under the original-plane Keller and
first-free hypotheses recorded in the frozen proof.

## Frozen inputs

- Base commit: `7a64bc9b6f2e787069f13407053c52b011b05fa5`.
- Candidate patch SHA-256:
  `a9b11d22f03d67749255e64f7bdf2ebcbc1da0865076ee6263fff5bc41adc576`.
- Source-inputs patch SHA-256:
  `49812291249db02db8b26cf63ae62a2b8773b462b495d0dd4dc6f659a1c0d5a4`.
- The proof, checker, and every listed source dependency match the hashes
  in `freeze.json`.

## Reconstructed proof

In the local chart (t=xy, B=x^{m+1}y^m), direct differentiation gives

\[
dx\wedge dy=-dt\wedge dB/B.
\]

At (p=(0,d)), (d\ne0), this is a unit form. If
\(P=t^{-r}a(B)+\cdots\) and (d\) is a root of (a), the projective
triple \([t^hP:t^hQ:t^h]\), (h=\max(r,s)), is regular and vanishes
at (p) when (s<r). If (s\ge r), the coefficient of
\(t^{-r-s-1}\) in the full Keller identity is
\(s a'b-rab'=0\). Thus \((a^s/b^r)'=0\); comparing orders at (d\)
forces (b(d)=0), so the triple again vanishes. It has no common
codimension-one factor: any common prime would divide its third entry
\(t^h\), while an output of exact maximal pole is not divisible by
\(t\). In the regular local UFD, this proves that the base point is
genuine: an extending projective map would give a unit-entry triple,
and the scalar relating it to this primitive triple would be a common
nonunit factor.

For the local surface lemma, every component over a point blowup of a
unit 2-form has positive coefficient: the first coefficient is one,
and later coefficients are (k+1) or (k_1+k_2+1). If an exceptional
curve maps nonconstantly into the target line at infinity, the target
form has order
\(-3e+(e-1)=-2e-1\), contradicting positivity. If every exceptional
component maps to a point, connectedness gives one common target point;
properness puts the whole nearby exceptional fibre in an affine chart,
and \(\pi_*\mathcal O_V=\mathcal O_U\) descends its two coordinates
across (p), contradicting the genuine base point. Hence some
exceptional curve maps to an affine curve. At its generic point,
separability in characteristic zero gives pullback-form order (e-1).
Positivity therefore gives the actual transverse ramification index
\(e\ge2\).

Finally, the same boundary blowups can be included in a global resolution
of the original source map. In its Stein factorization, the finite middle
surface restricts over the target affine plane to the normalization
\(Y\) in the same field \(\mathbb C(x,y)\). The affine-image curve
cannot be contracted by the birational map to (Y), since the finite
map to the target would then contract its nonconstant image. It therefore
gives a prime divisor (Z\subset Y\). At its valuation, (v(t)>0) and
\(v(B)=0\), so \(v(x)=-m v(t)<0\); hence its generic point is outside
the original affine source (X\). Normality identifies this divisor's
valuation with the exceptional valuation, so the same index \(e\ge2\)
is the index over its target curve. Distinct (d\)'s have distinct
centers on the proper toric model and hence distinct valuations/primes.

## Scope, controls, and checks

The actual-source normalization interface applies to this dominant
quasi-finite etale map and preserves the original (X=\mathbb A^2).
The sibling \(\lambda\ne0\) family is not a counterexample to Theorem R:
its Jacobian is nonconstant, so its pulled-back target form is not a unit
at the root. The C3 control does not contradict the argument: the key
step uses that a curve mapping into the target infinity line must
dominate that line; in three dimensions an exceptional divisor can map
to a lower-dimensional subset of the infinity divisor. These controls
identify the actual hypotheses consumed here.

The candidate checker passed under `timeout 120`. I also ran the separate
exact SymPy oracle in `independent_oracle.py`; it verifies the monomial
volume formula, a unit-form base-point blowup with an affine index-two
exceptional curve, the (e-1) affine order, the (-2e-1) infinity
order, and the leading Jacobian coefficient. These are calibrations,
not evidence replacing the geometric proof.

**Exact scope:** every distinct nonzero root of the D0-leading
coefficient of an output with positive D0 pole yields a distinct actual
missing prime of index at least two for the same original plane Keller
pair. Corollary GI additionally uses the separately reviewed
visible-face primitive theorem. This does not bound the number of roots,
sum ramification contributions across different target curves, admit all
row-8c sources to a chart, exclude the currently allowed multi-prime
patterns, or prove JC2. No route retirement beyond this producer step is
supported.

**First bad bridge:** none found within the stated scope.
