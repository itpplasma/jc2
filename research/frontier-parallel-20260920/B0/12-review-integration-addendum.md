# B0 — Arriving reviews and exact final scope

20 September 2026. This is an integration addendum, not a new independent review.

Immediately pre-write main: `5b3ade6a4c51750fed9e1cf408166b041890559a`. The author refreshed and compared main after committing note 10. Actual independent reviews arrived concurrently, were read, and are recorded below. Shared dashboards and reviewer files are not edited.

## 1. Actual independent evidence now available

All paths in this section are relative to this B0 directory.

### Potential membership and finite-orbit source adapter

- Mathematical file: `07-potential-membership-and-spectral-source-adapter.md`.
- Corrected mathematical blob: `323e8f655c116bc8022f47f75964a8afd85354ec` at `91662c538a062a749747aa0a548cb24d7e459967`.
- Independent review: `08-luna-review.md`.
- Review blob: `f835cd27cc4369c1cb9d377101939c9c7f8f7403`, read at `bd97494aaccfab5645367f86e6c9a0bdb5bde9fa`.
- Recorded reviewer: Luna Max `luna_review_coprime_power_bridge`.
- Recorded verdict: **INDEPENDENT-PASS-WITH-SCOPE**.

The review accepts the coefficient-content/gcd inverse construction with all four identities, its converse, and the centered positive-spectrum equivalence between actual target membership and finite X-orbit. It explicitly checks the corrected polynomial shear control. It does NOT prove that the native RNS equations force the finite orbit.

### Canonical potential as a primitive field element

- Mathematical file: `08-canonical-potential-primitive-element.md`.
- Mathematical blob: `e602832d2688a5d919011b02513b631db7c9cea6` at `64d33aaa40b2cec1c32ce92a9f84aa428a031df7`.
- Independent review: `09-luna-review-primitive-element.md`.
- Review blob: `1afae1c3011d2b06bbcb9d118d19b75025c73d9c`, read at `bd97494aaccfab5645367f86e6c9a0bdb5bde9fa`.
- Recorded reviewer: Luna Max `luna_review_coprime_power_bridge`.
- Recorded verdict: **INDEPENDENT-PASS-WITH-SCOPE**.

The review accepts C(P,Q,S)=C(x,y), the source-Euler intermediate-field argument, the literal axis row and one-variable derivative-coprime argument, and the polynomial/target-field intersection identity. It explicitly retains all rational reconstruction denominators and does not assert integrality or degree one.

### Exact finite spectral criterion

- Mathematical continuation: note 09's criterion and note 10's centered finite-gap formulation.
- Independent review: `11-luna-review-continuation.md`.
- Review blob: `3497fec3a46705c3021a9cfe219f099f82e6ae7b`, read at `5b3ade6a4c51750fed9e1cf408166b041890559a`.
- Recorded verdict: **INDEPENDENT-PASS-WITH-SCOPE**.

The review accepts the centered criterion product_(j=0)^(sDe)(X-j)S=0 iff target membership iff automorphism, with r<s (otherwise max(r,s) in the cutoff), the stated finite degree cutoff, and the source-field/right-inverse consumers. Its wording retains the cited plane-kernel input; this addendum does not enlarge that review's stated dependency scope. The author proof in notes 07/09 gives the local spectral reconstruction explicitly. In every formulation the native implication forcing annihilation remains OPEN.

The review does not expressly review every theorem of note 09. Its potential-period restriction and the all-degree normal-form exclusion therefore remain AUTHOR-PROOF for integration purposes, as does note 06's strengthened source/target degree barrier. A pass on the spectral criterion is not blanket promotion of the entire packet.

The current PLAN was read at `5b3ade6a4c51750fed9e1cf408166b041890559a`, blob `dcd20611092fbfb76ef8239c107889c53cea735c`; it records these scoped Euler consumers and preserves B0 as open.

## 2. Superseded historical status sentences

Note 10 was authored before the above concurrent reviews were discovered. Its blanket statements that all new mathematics awaited review describe that pre-review checkpoint. They are superseded ONLY at the accepted scopes listed here. They are not evidence that the author performed an independent review.

No CAS checker, repository gate, Lean build, or reviewer was executed by the author in this continuation. The review results above are actual remotely read repository evidence, not invented execution receipts. Their existence changes evidence status, not the unproved final implication.

## 3. Exact remaining red parent

Use the same actual centered polynomial pair P0=P-P(0,0), Q0=Q-Q(0,0), and define

    dS=r P0 dQ0-s Q0 dP0-(r+s)x dy,
    X=r P0 J(-,Q0)+s Q0 J(P0,-),
    D=max(deg P0,deg Q0), e=deg S,
    O=product_(j=0)^(s D e) (X-j) S.

The reviewed consumers give

    O=0 iff S in C[P0,Q0] iff polynomial invertibility,
    C(P0,Q0,S)=C(x,y).

The red step is still

    complete native RNS equations and literal support => O=0.

Neither field primitivity, finite dimensionality of any bounded prefix, existence of the displayed polynomial O, nor scoped symmetry restrictions supplies this implication. All aperiodic and permitted resonant potential strata remain in the problem. No terminal red parent is removed.

## 4. Small control-label erratum in note 10

In note 10 section 6, the sentence beginning “The shear above has f=x ... Z-T^N” accidentally refers to the preceding shear in the opposite orientation. The sharp DEGREE-BOUND control is

    P=x+y^N, Q=y, f=x,
    f=(Z-T^N)(P,Q), D=N, deg f=1, deg(Z-T^N)=N.

The explicit ONE-FORM-INVERSE control earlier in the same section is instead

    P=x, Q=y+x^N,
    inverse=(Z,T-Z^N),
    S=-sxy+(rN-s)x^(N+1)/(N+1).

Both are valid polynomial automorphisms, and both are already correctly stated in their original mathematical packets. Only the phrase “the shear above” in the integration summary conflated them. This erratum changes no theorem, cutoff, review, or remaining gap. It is a written correction, not a claim of a new CAS run.

## 5. Last synchronization comparison

After the note-10 commit, main advanced through

    bd97494aaccfab5645367f86e6c9a0bdb5bde9fa
    a33366bfbadf4702cc4ad25a535e3544552613f8
    5b3ade6a4c51750fed9e1cf408166b041890559a.

The relevant new B0 files were the three reviews listed above. Other changes were coordinator dashboard integrations and other lanes. No author B0 mathematical file was overwritten concurrently. All writes by this author remained inside the B0 scope, including this addendum.

**Final mathematical verdict: reviewed source and inverse adapters, reviewed finite spectral criterion at its stated scope, and an unproved native annihilation implication. B0 remains OPEN.**
