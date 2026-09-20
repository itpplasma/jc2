# Luna review 170 — target-slice missing-intersection defect

Frozen base: 39b5af03. Fresh review of the Astra packet; no files were
edited by the reviewer.

## Verdict

**PASS WITH SCOPE for (S1)--(S4); FAIL WITH SCOPE for the terminal beta-zero
claim.**

## Checks

- If \(\bar B\) is the finite normal normalizer over the regular surface
  \(A=\mathbf C[U,V]\), miracle flatness gives finite flat rank \(N\), hence
  \(\ell_{\mathbf C}(\bar B/(h,d)\bar B)=N\ell_{\mathbf C}(A/(h,d))\).
- For coprime \(h,d\), the target quotient is finite. Under the Keller
  hypothesis the source map is etale and quasi-finite, so
  \(B/(h(P,Q),d(P,Q))\) has finite length and its length is the sum of the
  local fiber counts weighted by \(\ell(A_p/(h,d))\). Deleting missing
  normalizer points gives \(\beta_h(d)\ge0\).
- Factorization of \(h(P,Q)\) and intersection-length additivity give (S4)
  with multiplicities \(a_j\), at the stated coprime zero-dimensional scope.
- The sharper intrinsic identity is
  \[
  \beta_h(d)=\sum_{q\in E\cap g^{-1}(V(h,d))}
  \length_{\bar B_q}\bar B_q/(h,d).
  \]
  It is valid for nontransverse slices. Conductor/different terms appear only
  after replacing these local scheme lengths by normalized boundary-curve
  intersections; projective infinity remains separate.
- The claim that beta has a target-independent leading affine degree is not
  established. Infinity and conductor corrections can contribute, so only
  the local-length definition is unconditional.

## Exact first failure

\[
\boxed{X=\mathbf A^2,\ B^\times=\mathbf C^\times,\ J=1
\Longrightarrow\beta_h(d)=0\text{ for every generic }d.}
\]

This is precisely the missing-boundary elimination problem in codimension
two. Section-algebra saturation and HK identities do not prove it. The
localized Jacobian-one control can have positive beta, and non-Keller maps
can have infinite source quotients, so those controls cannot be promoted to
the terminal claim.

## Finite follow-up

1. Compute beta from the normalized/conductor/infinity boundary record for a
   literal source, not from affine degree counts.
2. Test whether any generic \(d\)-family forces positive beta growth or a
   source-labelled filling class.
3. Separately test saturation only under explicitly stronger divisor-class
   hypotheses; do not infer it from units or (S1)--(S4).
