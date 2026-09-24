# Independent review: exact prime-extension certificate

24 September 2026. **VERDICT: PASS WITH SCOPE.** I reviewed only the frozen
`realization-certificate/result.md`; I did not use the neighboring conductor
calculation as evidence or modify candidate/authority files.

## Freeze and scope

The declared base commit `570518ba1380042ca20d526f0702443abc0bb823` exists.
The candidate SHA-256 is
`ffa72c4f31773bffd6d44070ea0b7951d8ad263a706b23a76ffc2f1e1e0fe646`, matching
the review freeze. All six review-freeze inputs and all fourteen working-tree
source pins in the package `source-pins.json` match their declared hashes.

I audited the correspondence between extensions of the generic target DVR and
height-one primes in the finite normalizer; the DVR degree formula; the
conditional use of the source-boundary index bound; the distinction between
the two ramification indices; and whether the proposed source certificate
specifies enough data to transfer the curve ledger. This is a conditional
admission test, not an existence proof for a source or a normalizer prime.

## DVR degree formula and prime correspondence

Let \(R=\mathcal O_{\mathbb A^2,\eta_{\Gamma_3}}\), a DVR with fraction field
\(K=\mathbb C(P,Q)\), and let \(S\) be the integral closure of \(R\) in the
finite separable extension \(L=\mathbb C(x,y)\). The finite-normalizer
hypothesis makes \(S\) finite over \(R\); as a finite torsion-free module
over a DVR it is free of rank \([L:K]=\mu\). If \(\pi\) is a uniformizer
of \(R\), the length of \(S/\pi S\) is therefore \(\mu\). Decomposing this
length at the maximal ideals \(\mathfrak q_w\) of \(S\) gives
\[
 \mu=\sum_{w\mid v_3} e(w/v_3)\,[\kappa(w):\kappa(v_3)].
\]
These maximal ideals are exactly the height-one normalizer primes over the
generic point of \(\Gamma_3\). Thus the candidate's \(\epsilon_w\) and
\(\delta_w\) are the valuation ramification index and residue degree in this
formula. For a prime \(B_w\), the latter is also the degree of the map from
its normalization to the normalization of \(\Gamma_3\). No extension or
prime is omitted from the sum.

## Conditional \(\mu\ge24\) implication

The source-boundary adapter is conditional on the same actual source, its
stated point-blowup completion, and an actual boundary prime meeting one of
the marked \(M_i\). Under those hypotheses it proves
\(\epsilon_{w_j}\ge4\). If the two abstract slots are identified with two
distinct actual primes \(w_0,w_1\), retain their marked boundary incidences,
and have \(\delta_{w_0}=\delta_{w_1}=3\), then their separate terms in the
DVR sum are at least
\[
 \epsilon_{w_0}\delta_{w_0}+\epsilon_{w_1}\delta_{w_1}
 \ge 4\cdot3+4\cdot3=24.
\]
Every other term is nonnegative, proving \(\mu\ge24\). The primes must be
distinct as stipulated; no source-tree conclusion is used to prohibit
different primes from carrying the two marks. The residue-map index
\(e_b(q_B)\), which is three at the selected curve branch, is distinct from
the generic valuation index \(\epsilon_w\); the candidate keeps them
separate.

The conclusion is conditional on actual admission of both slots. The pinned
inputs provide no source-valid upper bound \(\mu<24\), so the degree formula
does not exclude the split profile by itself.

## Certificate requirements and first gap

The proposed certificate has the necessary components for this test: one
actual Keller field extension and its finite normalizer; the complete list
of primes over \(v_3\) with \((\epsilon_w,\delta_w)\); residue-field
identifications for the two distinct degree-three maps; their incidences on
the same source completion; and per-prime, all-root local data retaining
\(k,\rho,\beta\), signed terms, and every weighted pullback intersection.
Together these would both identify the actual valuations used in the degree
sum and verify transfer of the entire split ledger without pooling
components across primes. They are a specification only; no such certificate
is exhibited in the candidate.

**FIRST BAD BRIDGE:** None in the claimed conditional degree implication.
The first unsupported bridge to an unconditional source conclusion is the
replacement of the two independent curve maps by two distinct actual
finite-normalizer primes with the stated residue extensions, marked
incidences, and full local tables. The exact missing datum is the common
source's complete DVR decomposition over \(v_3\), together with the
component-resolved root-fiber tables for the primes that carry the marks.

**CONDITIONAL SUFFIX THAT SURVIVES:** If those two actual primes and all
stated incidences exist, then \((\delta,\epsilon)=(3,\ge4)\) on each and
\(\mu\ge24\). The curve-level pointwise, contact, and Riemann--Hurwitz
identities remain constraints on any realization.

**LIMITS:** No actual prime admission, split-prime realization, \(\mu<24\)
bound, \(m=9\) exclusion, or JC2 conclusion is established. The source
adapter's \(\epsilon\ge4\) applies only after an actual marked boundary
incidence is supplied.
