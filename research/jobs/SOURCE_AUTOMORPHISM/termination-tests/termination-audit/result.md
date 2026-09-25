# Audit: full-chart marks versus shear termination

25 September 2026. Independent scoped audit for `SOURCE_AUTOMORPHISM`.

## Verdict

**PASS** for the local high-tail shear calculation in
`research/lane-depth/SOURCE_AUTOMORPHISM/global-marks/full-chart/result.md`.
Its exact coefficient is correct, including the full-chart stabilizer and
finite-jet distinction. This is a useful no-go for shear-based termination
when the entire formal chart is a required pointwise mark. It is not a
termination theorem or an all-automorphism stabilizer result.

## Frozen input

- Candidate SHA-256: `2f60e5afb073a3eb36f24a594b02bc5a73819f4a71311b19394d69fcbef8be20`.
- Candidate patch SHA-256: `f6097f4a3d27da203383a6186ea947bf26218a26be6b0c83c6d4e63e07918d40`.
- Candidate freeze SHA-256: `7d7d946f66700bb0caa10188aa9a3664622e4ee96b01fa8db0d0145967460b28`.
- Exact candidate base: `99b75cc7fe0b3c1fa65f90432b37968971fa4a5c`.
- This audit was written at base `97207f9a8d9fd029b9d1f5f1b70e841fe49a3aba`.
- The neighboring full-chart/subgroup controls and their reviews are hashed in
  the candidate's `freeze.json`; the candidate's input manifest also matches.

## Reconstruction

In the chart \(x=B/t^m,\ y=t^{m+1}/B\), write
\(B=c+\ell t+w t^2\), with \(c\ne0\), and let
\(h(y)=a_Ny^N+O(y^{N+1})\), \(a_N\ne0\). Under the polynomial source
automorphism \(\phi_h(x,y)=(x+h(y),y)\), set
\(\epsilon=h(y)/x\). Direct substitution gives

\[
\epsilon=\sum_{n\ge N}a_n\frac{t^{(m+1)n+m}}{B^{n+1}},\qquad
t'=t(1+\epsilon),\qquad B'=B(1+\epsilon)^{m+1}.
\]

For \(L=(m+1)N+m\), the least \(t\)-order is unique and
\(\epsilon=a_Nc^{-N-1}t^L+O(t^{L+1})\). The exact difference identities are

\[
s'-s=\frac{B((1+\epsilon)^{m+1}-1)-ts\epsilon}{t(1+\epsilon)},
\qquad
w'-w=\frac{(s'-s)/t-w\epsilon}{1+\epsilon}.
\]

Since \(B=c+O(t)\), the linear binomial term is the unique term of order
\(L\) in the first numerator. The correction \(ts\epsilon\) has order
\(L+1\), and quadratic terms have order at least \(2L>L\). Thus

\[
\begin{aligned}
t'/t-1&=a_Nc^{-N-1}t^L+O(t^{L+1}),\\
B'-B&=(m+1)a_Nc^{-N}t^L+O(t^{L+1}),\\
s'-s&=(m+1)a_Nc^{-N}t^{L-1}+O(t^L),\\
w'-w&=(m+1)a_Nc^{-N}t^{L-2}+O(t^{L-1}).
\end{aligned}
\]

Every leading coefficient is nonzero. Higher terms of \(h\) have strictly
higher \(t\)-order, so they cannot cancel the defect from its least term.
Therefore a nonzero shear in \(y^{N_0}\mathbb C[y]\) changes the full formal
chart, while a monomial shear of sufficiently large \(N\) fixes any prescribed
finite \(K\)-jet: \(L-2\ge K+1\).

## Termination consequence and first gap

Precomposition of any polynomial pair \(F=(P,Q)\) by \(\phi_h\) is a
source-polynomial operation and preserves its Jacobian, since
\(\det D\phi_h=1\). The audit therefore supplies a concrete discriminator:
the full formal chart admits no nonidentity move from this shear subgroup;
every finite chart cutoff admits nonidentity high-tail moves. A proposed
coefficient-recentering descent cannot use those moves while claiming
pointwise preservation of the entire chart.

The first unsupported bridge to any broader termination conclusion is the
choice of mark package and legal move set. This calculation neither classifies
the stabilizer in all of \(\operatorname{Aut}(\mathbb C^2)\) nor proves that a
different legal move cannot decrease an invariant. Under finite-jet marks it
does not select a shear or establish a decreasing invariant. The assigned
termination question therefore remains open beyond this scoped shear no-go.

## Evidence and nonclaims

- Closest controls: reviewed
  `research/connector-20260924/marked-shear-normal-form/proof.md` and
  `research/coord-20260924/marked-shear-normal-form/review-luna-max/review.md`;
  reviewed joint-remainder result and review at
  `research/lane-depth/SOURCE_AUTOMORPHISM/coefficient-normalization/joint-remainders/`.
- The full-chart proof itself is pending independent review in its source
  packet; this audit reconstructed its algebra directly. No computation or
  test was needed.
- No all-word normalization, full polynomial-automorphism stabilizer,
  decreasing invariant, actual split-source existence/exclusion, or JC2 result
  is proved here.
- Reopen a broader termination claim after the required global coordinate
  marks and the subgroup preserving them are specified; then audit the actual
  selection rule and every decrease.
