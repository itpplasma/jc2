# R7 H10: source compatibility of the exact two-endpoint systems

15 September 2026. GPT-6 Astra Pro. **OPEN** (initial working packet).
Branch: `worker/r7-h10-endpoint-finite-systems-gpt-6-astra-pro-20260915`.
Base: main `62278980268ee769e6295d32f57037064457132f`; max identical.
No existing note, PLAN, graph, main or max is modified.

## Working packet

TERMINAL CLAIM: the reviewed H10 exact system (18) is empty for every
coprime 2<=m<n in EACH family n=4m-1, 2n=5m-1, n=3m-1.
The fixed calibrations are (2,5), (2,7), (3,7), not a universal proof.
ESTABLISHED: R6 Theorems 1--3, including descent and the equivalence of
both homogeneous windows plus one source scalar to the complete Keller
identity; conditional scope (H1)--(H3) of the R6 H10 Opus review.
H9 Theorem 7 / (R4.9) at its reviewed fixed H5-shape scope.
FIRST GAP: nonzero-source incompatibility of the shared global
coefficient vector; no emptiness certificate has yet been obtained.
FALSIFIER: a full supported pair with c*kappa!=0, a omitted zero stratum,
or an invalid identification of two independently chosen local germs.
FORBIDDEN: deleting n=3m-1 by the failed H10 inner-recursion assertion;
finite computations imply all m; generic coefficient inversion; sparse
local models exhaust full lifts; roots of H are assumed simple; formal
regularity equals source descent; a window is truncated without R6's bound.
CHECK: exact characteristic-zero reductions, independent derivative
oracles and supported controls; no computational result is claimed here.

## Frozen specification and provenance

Read AGENTS.md, PLAN.md, packets/preamble.md; H9 sections 9--12 with
controller-uniform/reviews/r3-h9-universal-pole-lemma-astra-opus-3.md;
R6 H10 main, global-source and first-source-jets notes and
controller-uniform/reviews/r6-h10-two-endpoints-astra-opus.md;
the failed H10 review r3-h10-universal-endgame-astra-opus-5-FAIL.md;
H5's exact marked system and its independent H9 emptiness proof.

The current R6/R7 branches were inspected against the pinned main.
R6 H10 Astra tip 4644493 contains a further normalization/family-label
note; R6 H10 Sol tip 81c24d5 contains exact local models and a SPARSE
obstruction, explicitly not a full exclusion. Those results are not
silently promoted. R7 H9 tip 4a61636 supplies a contact-index theorem;
its full local sourced controls demonstrate the need for global descent.
Other R6/R7 tips inspected: 65468c3, ea604a7, 438ea65, 72b3751,
fa57824, 9feb6ed, 917cd1f, 09237c9, 5428875. No competing file is edited.

For h=m,n, use x=u*t^2, y=t^-1, R=u^3(u-1)^15 and
K_c(z)=(z-c)^6(z-4c)^3/z^3. Every row is

    P_(h,l)=u^q(u-1)^v sum_(r=0)^D a_(h,l,r)(u-1)^r,
    q=max(0,ceil(l/2)), v=max(0,3l-3h),
    D=6h+2l-q-v, -3h<=l<=6h.

Fix the full top face, a_D=[z^l]K_c^h, and, for l>=h,
a_0=[z^l]H^h, using the SAME H and c for both h.
Every other coefficient may be zero. Let s=m+n, E=3s-2, I=6s+1.
Keep all z coefficients of the two homogeneous windows r<E and r<I,
one source scalar [delta^E z^0]O_delta=kappa, and c*kappa!=0.
This is exactly the reviewed minimal equivalent version of (18), not an
extra sparse restriction. The complete F and G and negative block stay.

## First gap

No fixed-system decision or uniform family exclusion is claimed at this
status checkpoint. Next: exact low-row elimination and source-sensitive
obstructions, followed by the residual nonlinear system, not only inputs.

## Controls

All three families, both quadratic face roots, and every zero coefficient
stratum remain. Composition pairs with source zero are controls, not
counterexamples. The H5 (2,3) exclusion is calibration only. The R6
rational hidden-defect control cannot be substituted for a descended pair.
