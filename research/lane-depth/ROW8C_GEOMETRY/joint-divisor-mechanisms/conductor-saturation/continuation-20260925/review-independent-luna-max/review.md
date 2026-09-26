# Independent audit: marked conductor saturation

**VERDICT: PASS, within the frozen local-algebra and m=7/m=9 scopes.**
The requested OpenCode Luna Max invocation returned
provider.no-route: Model unavailable: openai/gpt-5.6-luna. That is a
tool failure, not mathematical evidence. This review records the independent
derivation completed in this reviewer context; it does not claim a
model-generated Luna response.

**REVIEWED SCOPE:** saturation of a finite-colength marked ideal in a
one-dimensional local domain with finite normalization; the normalization
length sequence; the frozen m=7 common-ideal/minimum statement; and the m=9
target-curve conductor calculation and its transfer through the actual
residue maps. No actual Keller realization or parent closure is reviewed.

**FIRST BAD BRIDGE:** none in those claims. One scope boundary must remain
explicit: the m=9 computation locates the conductor of the target curve
normalization. It does not prove that an actual prime \(B\) is smooth at a
marked point, or that the conductor of \(\mathcal O_{B,y}\) misses that point.
The candidate's general local dichotomy covers either possibility, so this
does not invalidate its scoped no-go.

## Evidence and reconstruction

- **Freeze check:** base commit fa05a2d86e2c48285ea1786edc3142394d5947f4
  exists (tree 30c7bac88c40851662a1e334ea70a4c300eb1924). The candidate
  result.md hash is
  a8ef9daf936733b4589b11bfe14a3c2aec34664606c79168105915330795e7ef,
  equal to sha256_artifact. The author freeze.json hash is
  243d84f80f8b3d35ecd50212c27551ce152982757c5f242f6f21b84e9e22dcd3.
  All eight input-file hashes match the manifest; see the accompanying
  review freeze.
- Let \(A\) be the one-dimensional local domain and \(\overline A\) its finite
  birational normalization. Its conductor
  \(\mathfrak c=(A:\overline A)=\operatorname{Ann}_A(\overline A/A)\) is
  nonzero: a common denominator for finite module generators of \(\overline A\)
  lies in it. At a normal point \(\mathfrak c=A\), so
  \(J:\mathfrak c^\infty=J\). At a singular point it is proper and localizes
  to the unit ideal at the generic point; hence
  \(\sqrt{\mathfrak c}=\mathfrak m\). If \(A/J\) has finite length, \(J\) is
  \(\mathfrak m\)-primary and for some \(N\), \(\mathfrak m^N\subset J\).
  Thus \(\mathfrak c^N\subset J\), whence \(J:\mathfrak c^N=A\) and
  \(J:\mathfrak c^\infty=A\). Saturation sets the conductor-supported
  local quotient to zero and erases its full finite intersection length.
- The displayed sequence is exact: the kernel is
  \(K=(J\overline A\cap A)/J\), and its cokernel is
  \(\overline A/(A+J\overline A)=C/JC\). Therefore
  \[
  \ell(A/J)=\sum_{b\mapsto y}\ell(\overline A_b/J\overline A_b)
             +\ell(K)-\ell(C/JC).
  \]
  The sign and finite-length corrections are correct. In a DVR branch,
  \(\ell(\overline A_b/J\overline A_b)\) is the order of the extended ideal.
- **m=7:** the frozen polynomial identities give
  \((g_0,g_1)=(P-x_*,R(Q))\) after pullback to the full finite normalizer
  and restriction to each normalized branch. There the ideal has order
  \(\min(s_b,m_\omega e_b)\), equivalently
  \(\min(\operatorname{ord}_b h_0,\operatorname{ord}_b h_1)\). This is a
  common minimum only; it does not identify either individual cubic-zero
  order or bound the complete residual ledger. The candidate retains the
  \(K\) and \(C/JC\) terms at singular \(B\), as required.
- **m=9:** direct substitution in
  \(\varphi_0=\tfrac7{16}z^2(8z^2+1)\) and
  \(\varphi_1=\varphi_0+\tfrac1{16}\) gives values \(49/16\) and \(50/16\)
  at \(z=\pm i\), the conductor support of the target curve
  \(Y^2=X(X+1)^2\) under \(\nu_3(z)=(z^2,z^3+z)\). Hence neither target
  marked zero divisor meets that conductor; the target-normalization
  saturation is a no-op at the marked support. The frozen source-boundary
  result supplies finite maps \(q_B\) from actual normalized primes to this
  target normalization, so preimages of \(\pm i\) lie outside the selected
  marked root fibers. It supplies no assertion that each \(B\) itself is
  normal there.
- The exact m=9 Cartier-length argument in the frozen continuation also
  checks out: for reduced curve local ring \(R\subset S\) with finite
  normalization quotient \(Q=S/R\), multiplication by a nonzerodivisor
  \(h\) on finite-length \(Q\) has equal kernel and cokernel lengths. The
  snake sequence gives \(\ell(R/hR)=\ell(S/hS)\). This says normalized
  branch orders already sum to the local Cartier intersection; it does not
  compute the conductor of an actual \(B\).

**REPLACEMENT ARGUMENT:** none needed for the scoped claims.

**CONDITIONAL SUFFIX THAT SURVIVES:** the exact m=7 common scheme/minimum,
the m=9 target-conductor disjointness and complete divisor identities, and
the local saturation dichotomy all survive at their stated carriers.

**UNNECESSARY DEPENDENCIES:** none of the unbounded different, duality, or
first-coefficient routes is needed to prove the local saturation dichotomy.
Their frozen records leave actual conductor and residual terms uncontrolled,
consistent with the candidate's boundary.

**NON-CLAIMS:** no actual-source counterexample or realization; no proof
that an actual \(B\) is smooth at an m=9 mark; no bound on \(T_{i,B}\),
\(\delta_B\), or \(\mu\); no m=7/m=9 exclusion or JC2 conclusion.

**REOPENING CONDITION:** provide source-derived data for each actual marked
prime \(B\) controlling its local conductor and the correction
\(\ell(K)-\ell(C/JC)\), together with the component-resolved individual
contact ledger. The target-curve conductor calculation alone cannot supply
that adapter.
