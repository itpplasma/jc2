# Independent Luna review: global leading-integral obstruction

**Verdict: INDEPENDENT-PASS-WITH-SCOPE (IPWS).** I find no invalid bridge in Theorem GI, Corollary V, or the stated original-coordinate degree bounds, under the hypotheses written in the frozen proof.

## Frozen inputs

- Exact base commit: `ab7c900d49af031a96a600557ce0d3b48d78a8e6`
- Candidate patch SHA-256: `974525fe6ab9faebe200c07506dd014fd947b360e0e950fe0ee11108ed465597`
- Proof SHA-256: `8ef56944104b3bcd7ea63129ab71ab360b5b903a76292dd51e502ee4f380997f`
- Checker SHA-256: `2370f253301c179e98c72333f7feddcb42c527386c72768743dd870ed5b2c695`
- Source inputs patch SHA-256: `40401884bbc09f6979ee51999cc2bb27dcd922a5e87f87abd77a45d1eadf63a5`

The source files and their hashes are recorded in the adjacent `freeze.json`. The review concerns the exact candidate patch above, not later modifications.

## Reconstructed decisive bridge

For the original monomial substitution

\[
x=B/t^m,\qquad y=t^{m+1}/B,
\]
direct differentiation gives
\[
dx\wedge dy=-dt\wedge dB/B.
\]
Thus an actual polynomial Keller pair, written as `A(t,B), C(t,B)` in the original Laurent subring, satisfies the full rational-function identity
\[
A_t C_B-A_B C_t=-\kappa/B.
\]
This is the global source equation; the proof does not replace it with a line restriction or a finite jet.

If `A=t^{-r}a(B)(1+O(t))` and `u^r=a`, then `Z=A^{1/r}=u t^{-1}(1+O(t))` is a valid formal parameter at infinity over `K=C(B,u)`, and `Z_t=-Z^2/u(1+O(Z^{-1}))`. Applying the chain rule in `(Z,B)` to the exact identity gives
\[
\partial_B C|_Z=(\kappa/r)(u/B)Z^{-r-1}+O(Z^{-r-2}).
\]
Since `C` has a Laurent expansion bounded above in `Z` with coefficients in `K`, its `Z^{-r-1}` coefficient is a primitive of `(\kappa/r)u/B` in `K`. This coefficient argument is unaffected by lower terms of either original polynomial: those terms can change the coefficient itself, but the exact Jacobian equation still forces its derivative to be the displayed value.

The extension `K/C(B)` is cyclic because the constants contain all roots of unity. Character averaging projects the primitive to the eigenspace of `u`; that eigenspace is `u C(B)`, including the degree-one case. Hence the primitive has form `uR(B)`, and differentiation gives exactly
\[
R'+\frac{a'}{ra}R=1/B.
\]
This establishes GI for all mate degrees and all lower terms, provided `P,Q` are original polynomials and the stated positive D0-pole hypothesis holds.

## Pole analysis and visible-face consequences

At a finite root of `a` of multiplicity `n`, a pole of `R` of order `k` has leading coefficient proportional to `-k+n/r` at order `-(k+1)`. The right side has at most a simple pole, so such a pole must have `k=n/r`; thus `r|n`. Away from roots, any pole has an uncancelled derivative term. At a nonzero root with no pole, the equation forces `R` to vanish simply. At zero, when `R` is regular, it gives `R(0)=r/n_0`. At infinity, a polynomial part of positive degree has uncancellable leading coefficient `d+N/r>0`, while a decaying `R` makes the left side `O(B^{-2})`; therefore `R(\infty)=r/N`. These facts justify the finite ansatz and the no-pole argument used in V.

For a visible `y=0` face, the monomial exponent conversion gives `r=mD`, `ord_0(a)=D`, and the nonzero line term cannot cancel. With `m>=2`, `r` does not divide `D`. If the chosen nonzero root `c` also has multiplicity not divisible by `r`, the forced simple zero at `c` and nonzero limit at infinity require a finite pole. The only allowable pole must therefore lie at a *different* nonzero root whose multiplicity is a positive multiple of `r`. This proves the single-root exclusion without a degree cutoff or a restriction on lower t-layers.

The degree bounds follow from `N>=D+(r-p)+r` under the stated leading-layer condition and from the actual monomial at the top B-exponent, with `i=(m+1)N-r`, `j=mN-r`. The resulting inequalities are in the original `(x,y)` degrees; no rational-coordinate degree transfer is used.

## Scope and qualifications

1. The relation `n_c=r-p` and subsequent E-pole degree bounds require that the D0-leading layer itself realize the exact E pole `p`. The proof's cross-layer distinct-s-power argument prevents cancellation of that layer as a polynomial in `s`; it does not say that lower D0 t-layers cannot produce a more negative E-order. Do not apply these bounds to an arbitrary full-polynomial E pole absent the stated leading-layer hypothesis.
2. The theorem applies to the specified first free extraction from a toric predecessor and its original polynomial subring. It does not classify arbitrary row-8c source boundaries, later key-polynomial stages, or prove universal admission to the NQ/TD charts.
3. The surviving example is only a non-Keller control. It calibrates the limits of the necessary leading-integral test and is not a counterexample to the theorem.
4. The argument uses the original two-variable Jacobian identity and proves no three-dimensional inverse statement. It therefore does not contradict the listed 3D control.
5. The exact checker passes (`timeout 120 python3 research/autonomous-20260923/row8c-nonmonomial-poleone-max/check.py`), including the displayed residual certificate `1/2`. The checker verifies examples and identities; it is not the proof of GI or V.

No authority-file promotion is part of this review. The universal nonmonomial row-8c admission problem remains OPEN.
