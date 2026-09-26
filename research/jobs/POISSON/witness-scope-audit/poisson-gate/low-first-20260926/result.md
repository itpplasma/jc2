# Seven scope audits of the asymmetric B2 family

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Candidate input: `research/jobs/POISSON/native-candidate-admission/chart-asymmetric/low-first-20260926/result.md`
SHA-256: `7f013de1659f61a926e85f29a8a270c019c1305baa1cba5c2a2f01e0f7d81c21`.

## Audits and dispositions

- **source-integrity — passed for the supplied first coordinate.** The relation
  \(q^2r=w(w-1)\) is respected by φ₂, and \(P=(F\circ\phi_2)/2\) is the
  displayed polynomial in \(\mathbb C[x,y]\); no localization enters its
  whole-plane definition.
- **plane-dimension — passed, scoped.** The source is exactly \(\mathbb A^2\),
  while \(B_2\) is a smooth surface. Only one decoded coordinate is supplied,
  so no two-coordinate map is yet defined. The decoder is étale: on the
  \((q,w)\) chart its Jacobian is \(2q^2\); on the \((q,r)\) chart it is
  \(2(2w-1)\), which equals \(2\) or \(-2\) on \(q=0\) since there \(w=1\)
  or \(w=0\).
  Its image is \(\{w\ne0\}\cup\{(0,0,r):r\ne0\}\), hence it omits the
  \(q\)-axis \(\{(q,0,0)\}\).
- **characteristic-zero — passed, scoped.** The coefficients lie in \(\mathbb C\)
  and the displayed first coordinate lies in \(\mathbb C[x,y]\).
- **family-novelty-scope — narrowed.** The weights \(\{-2,1,3\}\) and
  \((u-v)^2\ne0\) distinguish this family from the reviewed equal-center
  \(\{-2,1,2\}\) family under the recorded shears/reflection within the same
  sparse-profile class. This does not establish invariance under all
  \(\operatorname{Aut}(B_2)\) or survival of all exclusions.
- **poisson-gate — blocked on a mate and exclusion survival.** No native \(G\)
  with \(\{F,G\}=1\) is supplied. The candidate is therefore not admitted.
- **nonzero-constant and full-jacobian — pending \(G\).** Once such \(G\) is
  given, with \(Q=G\circ\phi_2\), the exact chain rule gives
  \(J(P,Q)=\{F,G\}\): the chart determinants are twice the corresponding
  native brackets. The missing object is the identity, not a separate
  nonvanishing argument.

There is already an unconditional collision certificate for any chosen native
pair \(F,G\):
\[
 \phi_2(1,0)=\phi_2(-1,-2)=(1,1,0).
\]
Thus its decoded pair \((P,Q)\) is noninjective, whether or not it is Keller.
If a native bracket-one mate is found, this collision proves that the decoded
Keller map is noninvertible.

## First gap and next test

Per-job proposed disposition and next test:

- **source-integrity: passed.** On adding \(G\), verify its pullback is also
  polynomial; a native polynomial \(G\in B_2\) suffices.
- **poisson-gate: blocked.** Solve the complete Laurent coefficient system for
  a native \(G\) with \(\{F,G\}=1\), or prove a candidate-specific obstruction.
- **plane-dimension: passed for \(P\).** The next two-coordinate check is
  exactly the same missing \(G\) and \(Q=G\circ\phi_2\).
- **nonzero-constant: pending \(G\).** Verify the bracket identity uniformly
  on the stated parameter stratum; bracket one gives the nonzero constant 1.
- **full-jacobian: pending \(G\).** Expand \(J(P,Q)-1\) exactly and check
  every coefficient, equivalently verify \(\{F,G\}=1\) in \(B_2\).
- **family-novelty-scope: narrowed.** Check whether any remaining recorded
  exclusion contains this exact profile; the separate unresolved issue is
  arbitrary \(\operatorname{Aut}(B_2)\), which the sparse-orbit invariant
  does not settle.
- **characteristic-zero: passed.** No field-transfer test remains; any mate
  must be constructed over the same \(\mathbb C\)-algebra.

In parallel, complete the whole-family critical/exclusion audit. Do not
reinterpret the rejected equal-center family as this candidate.
