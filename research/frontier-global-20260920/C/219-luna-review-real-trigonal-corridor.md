# Independent audit: real trigonal corridor with arbitrary outer nodes

Date: 2026-09-21.  Scratch proof audit.

## Frozen packet and verdict

Reviewed
`sol-real-trigonal-corridor.md`, SHA-256
`1796e56789aa29155d3d5b22b00514b0d67849ced0371803650ddc508578684a`.
The C201 actual-source adapter, C31, and C126 are imported only at their
already reviewed immutable versions; this audit concerns the new real
corridor/frame argument.

**VERDICT: PASS, at the stated scope.** The hypothesis that no node preimage
lies in the normalization interval `(0,1)` is sufficient even when there are
arbitrarily many nodes whose projection values lie in `(-1/6,0)`, because all
such nodes are outer-sheet collisions and their supported half-detours are
trivialized by the actual node relation. The packet's conclusion remains
conditional on the imported actual-Keller C201/C31/C126 interfaces and on
degree `mu>1`, exactly as stated.

## Real-sheet geometry

For `u` in `I=(-1/6,0)`, the roots of

    t^3 - (3/2)t^2 - 3u = 0

are real and ordered `t_-<0<t_m<1<t_+`.  If a node over `I` involved the
middle sheet, one of its normalization preimages would be `t_m` in `(0,1)`,
contrary to the hypothesis.  Thus every node in the corridor is an outer
collision `D=C`, with `B` distinct.

The functions `Q_B-Q_D` and `Q_B-Q_C` cannot vanish in `I`: a zero would be
a node involving the middle preimage.  They therefore have constant signs.
At an outer node the two signs agree, since `Q_D=Q_C`.  If there is at least
one such node, `B` is globally above both outer points or globally below both
throughout the corridor.  A basepoint on that extreme side admits one
continuous B-stem disjoint from every outer collision disk.  If there are no
outer nodes, the three points never collide in `I`, and an ordinary continuous
stem system suffices; extremality is not needed.

This uses only the real order and the stated no-middle-preimage condition;
nodes outside `I` do not affect the endpoint paths or this corridor frame.

## The half-detour and its actual relation

At an outer node choose a small vertical-fibre disk containing exactly the two
outer points and disjoint from the extreme B point and its fixed access stem.
Detour the node value by a small upper semicircle in the `u`-plane.  The
resulting half twist is supported in that disk, so it fixes B and its stem.
Using normalization labels for the two moving punctures, the standard
left/right Hurwitz descriptions have only the outer conjugations, e.g.

    D -> C^(-1) D C,  C -> C,

or the symmetric version and inverse-conjugation variants.  There is no B
conjugator because the support disk and the B-stem are disjoint.

The required point is not merely that a closed monodromy acts trivially.  At
the actual ordinary node, the two positive local branch meridians commute:

    D C = C D.

Therefore every displayed outer conjugation equals the original
normalization-labelled word in the actual complement group.  The detour fixes
`D,B,C` as group elements.  This is the correct replacement for an unsupported
“van Kampen monodromy is identity” assertion.

There are finitely many corridor node values.  Disjoint detour disks and the
same extreme B-stem allow induction: after each detour the same normalization
labels remain the same elements, and the next node has the same actual
commutation relation.  Hence all outer-node detours preserve one frame.

## Endpoint groups and generation

After the detours, a sufficiently small endpoint disk at `u=0` sees the
coalescing `D,B` sheets, while one at `u=-1/6` sees `B,C`.  Thus in the same
based frame

    K_0=<D,B>,       K_1=<B,C>.

The argument does not require nodes outside `I` to be detoured: they only add
relations to the global group.  Since `p` is monic cubic in the normalization
parameter, bounded `u` bounds all normalization parameters and hence `q(t)`;
there is no finite-base escape.  Affine Zariski–van Kampen then gives

    G=pi_1(C^2 minus C)=<D,B,C>=<K_0,K_1>.

This is a generation statement, not a claim that the group is free or an
abstract monodromy fingerprint.

## Common retained test

The open normalization interval `(0,1)` contains no node preimage, and the
endpoint singularities have no additional preimages.  Hence

    gamma(t)=(p(t),q(t)),  0<t<1,

lies in the smooth locus.  A positive normal disk transported along gamma is
the B-side disk at both endpoints.  The fixed extreme stem used in the
detour construction makes these endpoint identifications simultaneous with
the frame above.  C31's actual retained-label transport therefore gives one
set `R_B`, with

    |R_B|=d,
    n_0=|Fix(K_0) intersect R_B|,
    n_1=|Fix(K_1) intersect R_B|.

This is geometric transport along the same smooth normalization branch, not
equality inferred from the repeated symbol B in two presentations.

## Euler contradiction

Let `N` be the total number of nodes, including nodes whose projection lies
outside the real corridor.  The normalization is A1; the two endpoint
singularities have one preimage each and each node has two.  Thus

    chi(C_reg) = -1-2N,
    chi(C)     = 1-N,
    chi(C^2 minus C) = N.

For a complete nonproper divisor of an actual Keller map, C31's
original-source Euler identity is

    1 = N*mu -(1+2N)*d + n_0+n_1
        + sum_j n_node,j.

C126 gives at every ordinary node the actual count
`n_node,j=2d-mu`.  All node terms cancel, leaving

    1=n_0+n_1-d.                                      (E)

The complement action is transitive on `mu>1` sheets.  Since `K_0,K_1`
jointly generate `G`,

    Fix(K_0) intersect Fix(K_1)=Fix(G)=empty.

The two fixed subsets in the definitions of `n_0,n_1` are therefore disjoint
subsets of the same `R_B`, so `n_0+n_1<=d`, contradicting (E).

## First bad bridge, scope, and non-claims

**FIRST BAD BRIDGE: none** within the packet's real theorem and imported
source interfaces. The proof uses the actual outer-node relation `DC=CD`,
not a bare Zariski–van Kampen monodromy assertion, and the common retained
test is transported on the actual interval `(0,1)`.

The result does not extend here to arbitrary complex `q`, where no global
extreme B-stem is supplied. It also makes no claim for node preimages in
`(0,1)`, extra nonproper components, a non-complete divisor, `mu=1`, group
classification, or unrestricted JC2. If the headline is intended to include
`mu=1`, the previously audited degree-one open-immersion argument must be
added; the packet itself states `mu>1`.

Reopen if an outer-node half-detour has a hidden B-conjugator, if the local
node relation is not imposed on the tracked positive branch meridians, if the
normalization path leaves the smooth locus, or if C31/C126 are consumed
without their actual-source boundary hypotheses.
