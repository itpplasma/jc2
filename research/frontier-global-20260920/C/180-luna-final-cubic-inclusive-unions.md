# Final composition audit: cubic-inclusive ordinary unions

VERDICT: PASS, scoped and conditional.  The degree-three marked-core input
fits C173--176 after one essential bookkeeping distinction: at a cubic cusp
which collides with another component, use C164's actual component TEST
count, not the single-component source-fibre formula.  The candidate makes
that distinction.  No unrestricted JC2 conclusion follows.

## REVIEWED SCOPE

Frozen candidate `/tmp/codex-cubic-inclusive-ordinary-unions.md`, SHA-256
`4f9782ead68146128f665927ec69cf6c42e8281fa4ebcb6b6904993a4fa9042d`.
The consumed source files were read at source HEAD
`f1f01004b690dfbdda3fd1ada71b84a79ad0eec1`; unrelated shared-worktree dirt
was not part of the frozen inputs.
The supplied cubic adapter and independent review are respectively
`/tmp/sol-b3-cubic-core-adapter-v2.md`, SHA-256
`e4970875330b13add2ad34c28318afa577cee6a70a0f635a73c0d39387b78957`, and
`/tmp/luna-review-b3-cubic-core-v2.md`, SHA-256
`618d492d85ef2868d211513e9780f6d71c10b184fe3a7e7a98169be74f3070d3`.

The composition consumes C168--172 (branch action, local/global reviews,
and perturbation geometry), C164--165 (original-source arbitrary-contact
Euler ledger), and C31/C67/C126 (actual finite-normalization, cusp-label,
and missing-branch interfaces).  Their checked hashes are, in order,
`36ec1b7ce5fa160c7f6a0a94a2ebeb5a9fd11cbbc4491e4cfc5ca885eec20a4f`,
`0dfcaff456748fb88667b0c7808bb983f82b553bbb0e3cc1f42630e5dcdf4585`,
`b5c63a51379828cd3623c87731dbe9cfa8029ba51bfb9422bb56bbb432887374`,
`677438419c2b3fe15b64c7626b9a68e41a10ea5d1461e933d632a5ce071c06f2`,
`a1ad04eac6a74c1d4bc053eeee123e7f940258ad2a7858710b39f97a9f8ba92a`,
`e4c243b2b2ad8df281b2339b3b0efc1889a06d81945e646b2e12d3463acecf1a`,
`5e684206d6dad24b142f932f548c909c0e9984a15189d9ccf939eb76b9495e80`,
`426f1de9af3536a9cdb5ea81b90515ef72b4646d1503dcea19cd3b425bc6e5f0`,
`7dd045048a76b8180ea98131994ff719fc8b2807df9fc636aceeebd34ce27275`,
and `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
The C173--176 source blobs are frozen by SHA-256
`cc8e46dc94f954d7d4a3efc64ebf63bb9ce4d24c278ef72b209fdceb6fdfcc9e`,
`c4966281a95bacb2709492afd6d102f6ca25a0db7ef811fcf458354f8655daf9`,
`7313ca1048c8f21e05bd742be964fb69c6d15965feb6dd4f96a1766fe6b938d2`,
and `a27abe543e33cad082f2b8784700bb2721d6f05876ac247184492219f31bbd33`.

Scope: distinct ordinary graph-dual components, fixed degrees `n_i>=3`,
arbitrary nonzero leading coefficients, arbitrary finite mutual contacts,
and the actual plane Keller source with the recorded C31/C126/C164
hypotheses.  The `h=1` statement below is only for a nontrivial source
degree `mu>1`; the new union composition is primarily `h>=2`.

## FIRST BAD BRIDGE

None in the stated composition.  The dangerous unsupported bridge would be

    #f^(-1)(p) = |R_1 intersect R_2|

at a cubic cusp `p` lying on another component.  C31/C67's one-branch
single-component formula is not silently extended to that full union local
fibre.  The candidate instead feeds `t_(i,p)=|R_1 intersect R_2|` into the
C164 component ledger, exactly as its TEST definition permits.  The actual
source fibre `n_p` remains only in C164's mutual correction `C_p`.

## EVIDENCE

1. The cubic geometry has the required marked core.  The reviewed B3 packet
supplies the literal positive root marking, actual cusp slice paths, full
peripheral centralizer, retained-label invariance, and compact two-puncture
witness.  For a general cubic with leading coefficient `a!=0`, division by
`a`, translation to depressed form, and the corresponding target dilation /
affine shear preserve the literal root polynomial and positive marking.
These are individual witness changes only; no componentwise coordinate
changes are applied to the actual union.

2. No infinity or separation step needs an intrinsic node or `n>=4`.  In the
infinity chart a degree-three branch has
`V=A U^3+...`, and a vertical shift first changes it by a nonzero term of
order `U^6`; the unequal-degree, unequal-leading, equal-leading, and
polynomial-difference contact cases are the same cases used in C171/C175.
The residual finite schemes, bad tangency/triple loci, `T_0` resolution,
and small exterior/collar isotopy are degree-independent here.  At a
generic separated tuple the cubic discriminant has two `y`-punctures; after
scalar normalization the product of all component discriminants is monic
in `y`, so common-fibre lollipops jointly generate the total complement.
The B3 adapter supplies the cubic factor's actual core, while C168--172
supply the action/retained-system transport.  No source is constructed over
the generic perturbation.

3. The cubic Euler term is exactly the pair test.  For `n=3`,
`r=2`, `v=0`, and `beta=1`; there is one ordinary cusp and no intrinsic
node.  Thus C164's component term is

    E_i = t_(i,cusp) = |R_(i,1) intersect R_(i,2)| = |T_i|.

With `s_i(x)` the number of missing tests among the two tests,
`Q(s)=(s-1)(s-2)/2` gives `Q(0)=1` and `Q(1)=Q(2)=0`.  Hence
`E_i=sum_x Q(s_i(x))=|T_i|` tautologically; no node-based disjoint-pair
argument is being imported.  For `n_i>=4`, the reviewed intrinsic-node
argument remains the one used by C164.

4. Original-source collisions are handled by C164--165, not by generic
fibre counts.  The transported generic cores yield the `alpha_i` actions,
their equivariant retained families, and the actual common-frame intrinsic
TEST sets on the original `Omega`.  C164's orbit calculation gives
`C_p<=0` for arbitrary tangencies, multiple points, and intrinsic
node/cusp collisions; it counts distinct global components in `k_p` and
analytic branches only in the tests.  Therefore

    chi(X_0)=-mu*(h-1)+sum_i |T_i|+sum_p C_p <= 0,

because joint generation and transitivity with `mu>1` imply
`sum_i|T_i|<=mu*(h-1)`.  Every Euler quantity here is on the ORIGINAL
actual source `X_0=C^2`; no Euler value is assigned to the generic target.

5. The one-component cubic boundary is also sound.  If `h=1` and `mu>1`,
the two B3 tests generate the transitive core image, so a sheet in
`T_1=R_(1,1) intersect R_(1,2)` would be globally fixed; hence `T_1` is
empty.  There are no mutual corrections, and the original cubic ledger
gives `chi(X_0)=0`, contradicting `chi(C^2)=1`.  This uses the actual
single-cusp C31/C67 formula only where there is no additional component at
the cusp.  The `n>=4`, `h=1` cases remain the previously reviewed
single-component consumer.

## CONDITIONAL SUFFIX THAT SURVIVES

Subject to the actual C31/C126 finite-normalization and common-frame path
interface, C164's arbitrary-contact source ledger, and C168--172's marked
geometry, the exclusion extends to fixed ordinary graph-dual components
with `n_i>=3` and nonzero leading coefficients, including all finite mutual
contacts.  Cubic components use the B3 pair-test ledger; higher-degree
components use the intrinsic-node ledger.

## UNNECESSARY DEPENDENCIES AND NON-CLAIMS

No reproof of the reviewed B3 group presentation or centralizer is needed.
No global product decomposition, generic Keller source, source transport,
intersection-multiplicity term, or simultaneous componentwise affine
normalization is used.  The argument does not cover higher intrinsic
singularities, zero leading coefficients, arbitrary non-graph-dual curves,
special/nonprimitive infinity, or unrestricted JC2.

## REOPENING CONDITION

Reopen if a cubic cusp collision is evaluated with `n_p` replaced by its
two-slice test, if the C164 common-frame cusp paths are unavailable, if the
degree-three infinity/separation adapter uses a hidden node hypothesis, if
individual affine normalizations are applied to the union, or if a generic
perturbed source/Euler characteristic is introduced.  None occurs in the
reviewed composition.
