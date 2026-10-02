# REVIEW / RESULT — conductor cocycle (B1)

## Frozen inputs

- Required review base: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa` (checked out at review).
- Tracked worktree patch digest: `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` (empty tracked patch).
- Candidate: `research/jobs/VALUATIVE_DYNAMICS/normalized-curve-collision/conductor-cocycle-proof/astra-ultra-wave-20260926/result.md`, SHA-256 `e9812c7720404c041074c328df59210964979192fe35a062aa89cafe3aff6d86`.
- Candidate freeze: `freeze.json`, SHA-256 `6a9eb2a5050344a2347d41e314168c0dedacd335ad3da38b45662231294e5a8d`.
- Frozen evidence hashes: proposal `4b039cc4ae0f7f52e331ba9b447234ddb59ffa3fc3f20861ce8382ded0c6ed89`; proposal freeze `ec5a049d583b814e777fa132dba7ff622c6d83656d9f110316ec9538b49df748`; mathematical contract `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`.
- Representative controls: `controls.py` SHA-256 `2bd0b57bd574863c38ed4d9dc9ef42b676f0e30748be6d2751960020d8049649`; `controls-output.json` SHA-256 `a60d995a941d20cfd48b9d36ce968e11c64eccbee4bccb5bd7176ab467d317b0`.

## Quantified claim and verdict

**REVIEW: PASS, conditional on normalization rigidity A.** For every polynomial map (F:\mathbb A^2_{\mathbb C}\to\mathbb A^2_{\mathbb C}) étale at every point of a closed reduced irreducible affine curve (C), with reduced image (D), and with the induced normalization map (h:C^\nu\to D^\nu) an isomorphism (in particular when (C^\nu=\mathbb A^1)), the candidate proves

\[
\delta_{\rm aff}(D)-\delta_{\rm aff}(C)
=\sum_{z\in D}\sum_{\substack{i<j\\p(i)\ne p(j)}} I_z(i,j)\geq 0,
\]

where every analytic branch (i) over (z) is included, (p(i)\in C) is its source basepoint, and (I_z(i,j)) is full local intersection multiplicity. Equality holds exactly when the actual restriction (C\to D) is injective on closed points, and then it is an isomorphism.

I found no lost finite branch, gluing condition, intrinsic branch delta, or higher contact term. In particular the formula handles singular source germs with several branches: the block algebra for one source point retains all its internal branch gluing, including intrinsic unibranch delta and within-block contacts. The exact sequence for adjoining relatively prime branch blocks gives the quotient length as the sum of all cross-block pair contacts, once each. A cusp branch's intrinsic delta is retained in both source and target; smooth branches with arbitrary high contact contribute their full contact order. The mixed three-branch calculation in the candidate correctly gives cross-block length (3=I_{13}+I_{23}), while preserving the within-block contact (I_{12}=3) and cusp delta (1). The node/tacnode family also correctly shows why a derivative gcd or branch count cannot replace contact data.

The global algebra argument is sound: the normalization isomorphism identifies (B=\mathcal O(D)\subset A=\mathcal O(C)\subset T=\mathbb C[t]); (T) finite over (B) makes (A) finite over (B). The exact sequence (0\to A/B\to T/B\to T/A\to0) yields the affine delta increment. Completion at each target point splits the finite source algebra over all source points in that fiber. Étaleness identifies each completed ambient germ with the target germ, and the normalization bijection identifies precisely the subset of branches lying at each source point. Iterating the two-block exact sequence then gives the stated local and global formula. Positivity of each cross-block intersection and the global exact sequence justify both the zero criterion and the isomorphism conclusion; no invalid inference from finite bijectivity alone is used.

The componentwise conductor calculation is also valid. The supported (i)-branch ideal in a block is the product of the other branch equations times (B_i); multiplying its order by the intrinsic branch conductor gives exponent (c_i+\sum_{j\ne i}I(f_i,f_j)). Comparing the block conductor with the full target conductor gives the cross-block increment (d_i), whose sum is twice the delta increment. This is consistent with (and does not substitute for) the complete subalgebra and pair-contact calculation.

## First gap, valid suffix, and scope

**First gap: none in B1 under its stated hypotheses.** The hypotheses that (h) is an isomorphism and that (F) is étale along the entire curve are essential to the proof. The candidate correctly does not prove normalization rigidity A. Its non-Keller controls are appropriately scoped; the deliberate non-étale example demonstrates failure outside the hypotheses rather than being transferred to the Keller source.

**Valid conditional suffix:** along any actual orbit for which A and the stated étaleness hypotheses hold at each step, the affine delta increments telescope and are nonnegative; a zero increment makes that curve restriction an isomorphism. This does not bound the increments or force any positive one. A terminal consumer still needs a fixed-source finite bound together with collisions arbitrarily late on that same orbit, or a finite excess certificate. One collision is insufficient.

**Nonclaims:** no proof of A, no actual-source collision, no repeated collision on a fixed source orbit, no finite conductor bound, no orbit periodicity, no inverse theorem, and no source-wide inference from a conditional curve formula. No branch at infinity is part of this affine identity.

**Next distinct target:** for an actual Keller nonproper orbit, establish a point in the off-diagonal fiber product of one orbit curve with itself over its reduced image, or prove a source-specific obstruction to such a point. The cocycle and completed étale germs alone allow zero-increment steps and do not provide this discriminator.
