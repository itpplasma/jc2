# Independent audit: marked H3 quintic source composition v3

VERDICT: PASS (scoped repaired explicit model; source and normal-form inputs
remain explicitly conditional)

## Frozen inputs and scope

Primary packet:
`/home/ert/proj/jc2-scratch.WuqWEE/sol-h3-quintic-marked-source-v3.md`,
SHA-256
`9d47d314a907131bd70407666725ba49a06d0aa8ffa322524f6b3114d4f5ba04`.
The previous repair review is frozen at
`luna-review-h3-quintic-marked-source-v2.md`, SHA-256
`017f30b97b26eb84436f5fb7bf01e93664c8d5198446cf0a786269935a7bb68a`.

Imported actual-source interface:
`codex-keller-source-boundary-interface.md`, SHA-256
`1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be`,
with my scoped PASS report SHA-256
`ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236`.
The separately repaired finite-affine normal-form input is
`codex-quintic-cusp-a4-normal-form-v2.md`, SHA-256
`1d365bc0a68fd98084537eed88d5f6c3b70d1cfee9bb227b9ab290e30e18db27`;
its prior review is SHA-256
`dd8066c45325842ee8541876d3b8de9e6dbbfd9dfadd1d8e1e804c26ddd968df`.
I audit the explicit affine model and its actual-source composition, not the
whole rigidity/exhaustion computation or any group fingerprint.

## Exact affine geometry

For

    p=t^3/3-t^2/2,
    q=t^5-(15/4)t^4-(2/3)t^3+6t^2-2,

direct exact algebra gives the stated cusp expansion at `t=0`, the A4
expansion at `t=1`, and the relation `q=q_0-12p-2`. The other roots of
`p(t)=p(0)` and `p(t)=p(1)` are `3/2` and `-1/2`, with q-values
`-137/64` and `-131/192`, respectively, so neither finite singular image has
an omitted normalization branch.

After dividing the double-parameter equations by `t-w`, exact elimination
gives, up to `1/1296`,

    t^2*(t-1)^4*(16*t^2-20*t-5).

The remaining pair is
`alpha=(5+3*sqrt(5))/8`, `beta=(5-3*sqrt(5))/8`, with common image
`(-5/192,-5309/3072)`. Their tangent slopes are
`(-409-45*sqrt(5))/32` and `(-409+45*sqrt(5))/32`, hence distinct. The
third parameter over the node abscissa is `1/4`, and its q-value
`-2533/1536` differs from the node value. Thus the curve has exactly the
finite cusp, A4 point, and ordinary node claimed in the packet.

## Vertical projection and complete braid relations

At `u_*=-1/10`, exact real root isolation gives

    t_- in (-2/5,-39/100),
    t_0 in (56/100,58/100),
    t_+ in (133/100,134/100),

and interval evaluation gives `q(t_-)<q(t_+)<q(t_0)`. The geometric
increasing-v meridians are therefore `D,C,B`. The critical abscissae are

    -1/6 < -1/10 < -5/192 < 0.

The west path to the A4 has colliding strands `B,C`, the east path to the
node has colliding strands `D,C`, and the cusp path has colliding strands
`D,B` after the node detour. The positive local orders are 5, 2, and 3,
respectively, so the displayed relations

    BCBCB=CBCBC,         DC=CD,       DBD=BDB

are the correct alternating Artin relations (spacing only separates words).

The new node transport is sufficient: choose the node braid in a disk
containing only the `D,C` points and fix the `B` point and its access stem
pointwise. The transported D-meridian is `C^(-1)DC` or `CDC^(-1)` according
to the side of the upper detour. The node relation makes either word exactly
`D`, with no B-conjugator. Thus the actual local subgroups are

    K_cusp=<D,B>,  K_A4=<B,C>,  K_node=<D,C>.

The no-escape repair is also valid. Clearing the scalar in `p(t)=u` gives
the monic equation

    t^3-(3/2)t^2-3u=0.

Hence the normalization projection is finite, roots and q-values are bounded
over finite u-compacts, and no affine vertical puncture enters from infinity.
The resultant above and the two ramification values show that the only finite
braid values are `0,-1/6,-5/192`. The common projective point at infinity is
outside affine vertical fibres; over the finite base the moving-puncture
configuration is locally trivial. Ordinary affine Zariski--van Kampen thus
gives the complete presentation

    G=<D,B,C | DBD=BDB, BCBCB=CBCBC, DC=CD>.

No additional finite-base relation is hidden in the common point at infinity.

## Actual retained path and Euler contradiction

The normalization path `gamma(t)=(p(t),q(t))`, `0<t<1`, stays in `C_reg`.
Its only possible extra projection collision is at `t=1/4`, whose image is
not the node. It joins the t0-side of the cusp to the below-one side of the
A4 without crossing a normalization singular point. The fixed node disk and
B stem make its positive normal meridian one actual retained test `R_B` at
both ends, so C31's constant smooth-stratum interface gives `|R_B|=d`.

C31's local fixed-sheet formula then gives, with the actual marked subgroups,

    n_cusp=|Fix(K_cusp) intersect R_B|,
    n_A4  =|Fix(K_A4)   intersect R_B|.

The first two subgroups generate G. In a transitive actual complement action
of degree `mu>1`, `Fix(K_cusp)` and `Fix(K_A4)` are disjoint, so
`n_cusp+n_A4 <= d`. C126's actual node interface gives
`n_node=2d-mu`.

The normalization is A1 with one point over each cusp/A4 and two over the
node. Therefore

    chi(C_reg)=-3,  chi(C)=0,  chi(A2\C)=1,

and the original-source C31 Euler equation is

    1=mu-3d+n_cusp+n_A4+n_node.

Substitution of the node count gives `1=n_cusp+n_A4-d`, contradicting the
upper bound. This is an actual-source argument, not an abstract H3 action or
export-basis argument.

## Normal-form composition and degree-one scope

The v2 normal-form repair adds exactly the needed “two distinct finite affine
singularities” qualifier. Its derivative factorization and local A4 test
put every affine degree-(3,5) curve with a finite A2 and finite A4 in the
explicit affine/shear orbit. The target transformation preserves a Keller
condition and the complete nonproper set, so the explicit exclusion composes
to that stated finite-affine stratum, conditional on the marked-source model.

The source conclusion here is deliberately only for generic degree `mu>1`.
No degree-one edge is silently included: if a final theorem claims exclusion
of all Keller maps, it must separately dispose of `mu=1` (or state the usual
degree-one automorphism/properness input). No such claim is made in this
report.

## Audit conclusion

FIRST BAD BRIDGE: none in the repaired explicit-model scope. The added
third-preimage checks, exact node third-point check, finite projection/no-
escape lemma, upper-node-disk transport, common retained path, and Euler
substitution close both gaps identified in the v2 review.

CONDITIONAL SUFFIX: the result remains conditional on the separately audited
actual Keller boundary interface, C31/C126, and (for whole-stratum use) the
finite-affine normal-form lemma. It does not certify the independent rigidity
or exhaustion computation.

NON-CLAIMS: no unrestricted JC2 result, no reconstructed source converse, no
degree-one conclusion, no enumeration/fingerprint certification, and no
promotion of concurrent repository state. No repository or Git state was
edited.

REOPENING CONDITION: reopen if the node detour cannot fix the B stem, if the
normalization path is changed through a singular preimage, if the finite
projection/no-escape hypothesis is dropped, or if the finite-affine qualifier
is removed from the normal-form input.
