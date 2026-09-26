# Full-J active-word lane: no connector word is specified

24 September 2026. Independent bounded note for `ROW8C_CONNECTOR`.
**Disposition: DATA INSUFFICIENCY; no connector action evaluated.** This is
not a no-go for active-meridian connectors and does not change the frozen
projection-lasso result.

## Inputs and scope

I used the frozen projection-lasso result/review (base
`1bf19dc05989d338dc28c557f72a7259b8966e86`), the reviewed G18 full-fibre
packet, the split-image actual-source adapter/review, the current connector
frame, G18's subset continuation and braid audit, and the reviewed nodal
transport repair. I kept the common `b`, `Omega` labels and `X=P,Y=Q`
coordinates. I did not use the six-sheet model. The source packet and review
bytes read here are content-identified at the bottom.
The shared checkout was at `89ff1de7aa86db6d54fa4953728f41499f7f41cd` while
I wrote this note; concurrent worktree changes were preserved.

## What the definitions actually specify

In G18, choose one generic fibre `X=x0`, basepoint `b=(x0,y0)`, and a
noncrossing geometric arc system in that fibre from `b` to each puncture
`p_j` of every nonvertical component of the complete divisor. Let `m_j` be
the positive small meridian at `p_j`. The arc `alpha_j` is this chosen
fibre access path, and

```text
gamma_j = alpha_j m_j alpha_j^(-1).
```

Thus the full-J generating family retains every such `gamma_j` (including
inactive components) and each based vertical lasso
`lambda_a=delta_a m_a delta_a^(-1)`. The reviewed source action kills the
projection-base-lasso subgroup `J_X`; active generic-fibre meridians remain
the transitive source generators. This is a statement about their images,
not a relation killing active meridians.

The symbol `tau_j` is weaker. G18 says only: *if* `alpha_j` is compared with
“a separate component-tube connector `tau_j` to the same local meridian,”
then

```text
c_j = alpha_j tau_j^(-1),
gamma_j = c_j (tau_j m_j tau_j^(-1)) c_j^(-1).
```

No selected `j`, target endpoint on the meridian circle, tube, path from `b`,
isotopy class relative to endpoints, or actual-source lift for `tau_j` is
specified. The identity defines the comparison *once such a path is given*;
it does not define the path or its word.

## Candidate search and reduction

I could not identify a genuinely specified `c_j`. The split adapter fixes
the algebraic shapes of the two marked image cubics and proves the
distinct-image/third-active-component alternative. It supplies no `x0`,
generic-puncture labels in a common drawn fibre, access arcs, tube path, or
source sheet transport. Its free curve coefficients are not a marked
full-divisor braid diagram.

The reviewed nodal transport frame does not fill this slot: its positive
normal section and connectors end at deleted-parameter local balls for the
node/intersection argument. Its meridian/longitude statement is about the
component-knot peripheral class on the selected three-sheet cluster. It
does not give a path from the G18 basepoint to the same generic-fibre circle
`m_j`, so pairing one of those tube paths with `alpha_j` would change the
endpoint/local loop and would not be the requested `c_j`.

There is a precise normal-form obstruction. G18 proves that the family
`{gamma_j} union {lambda_a}` generates `Pi=pi_1(A^2\\D,b)`; it does not
give an ordered word for `alpha_j tau_j^(-1)` or a complete marked list of
the braid/van Kampen relators needed to reduce a proposed path. If `tau_j`
were fixed as a path to the same local meridian point, then `c_j` would be a
based element of `Pi`. Its action could be reduced by killing `J_X` (more
precisely, the normal closure of `J_X` lies in `ker(rho)`) and then retaining
the ordered active-`gamma` factors. With no `tau_j` class there is no element
to reduce and no ordered active-factor list to report.

Endpoint data alone cannot repair this: for any one access path `tau`,
prepending a based loop `sigma` gives another path `tau'=sigma tau` to the
same endpoint and

```text
alpha (tau')^(-1) = (alpha tau^(-1)) sigma^(-1).
```

This illustrates the missing relative homotopy class; it does not assert
that every such modification remains an embedded tube. Requiring “tube”
without specifying its actual geometry or isotopy class still selects no
word. Consequently the projection-lasso theorem only yields the
conditional: **if** a specified reduction puts `c_j` in `J_X` (or its
source-action kernel), then `rho(c_j)=1`. It gives no such membership for
any current `c_j`.

## First missing datum and cheapest falsifier

First supply one marked instance: a selected active puncture `p_j`, the
same positive local meridian `m_j`, and an actual component-tube path
`tau_j` from the fixed `b` to the same access point/circle as `alpha_j`,
specified up to homotopy relative to endpoints in the complement of the
**complete** divisor. To compute its word, the cheapest required geometric
record is the marked `P`-braid transport of all punctures along that path,
including every active and inactive component and its distinguished arcs.
Then write the resulting van Kampen word, remove base-lasso letters under
`rho`, and list the remaining active `gamma` factors in order. For each
conjugate factor `a gamma_k^epsilon a^(-1)`, test its meridian on
`rho(a)^(-1)(A_*)` in the same source labeling.

The cheapest falsifier of a proposed projection-only reduction is one such
completed trace whose reduced class is nontrivial in
`Pi/<<J_X>>`; at the action level, a verified `rho(c_j) != 1` immediately
shows that this connector is not killed by the projection-base lasso
argument. A factor moving the inverse-transported `A_*` also falsifies a
claimed factorwise fixed-core certificate. Without the marked path and braid
trace neither falsifier, nor a positive reduction, is currently
well-posed.

## Content provenance

The following SHA-256 digests identify the packet bytes read in this shared
checkout; their own reviews/freeze records give their pinned bases.

```text
projection-lasso result       8ef64d8bee9b2b9ec186486f3842e65e6c9eaf05d9c3422b9c8b9649e409f23f
projection-lasso review       72b36df62dd86493e7a80029b7a2aaf26cd572916c9ded57367a45bd5ec546f0
G18 full-fibre result         884c550906c41d8bf4e43714bb81ef985469257588cf395498756dbe548e500f
G18 full-fibre review         c075928f68240e2dd0b4f5a2437881b3fcea4f4db48885c0724e3c3075889fca
G18 subset continuation       f022bbda26ca9dd490e411b996eb7bfbbd7802bc6407543bce90f806d9e2d2b4
G18 marked braid audit        2e45f7483726d33532dd56c8e1e44a29ab19efed4766bf43ceaf13e4ef6913f5
connector-frame result        f976de35b473b77d77813db63590fecd8747df9ac8a6006ab4bea9adc6d63a6a
split adapter proof           b73bff236fad6c62a93b28368d78ee54ba7eb2a7c21c1582d0e7aed609e7a87e
split adapter review          0fc210037311da43f2505cc3accc870965087ab8567ccb7cb41fc56d0be538aa
nodal transport proof         f540e1c9d860b3f881e3bf353ed67fc0e4a489c848a39c876de6db264e807596
nodal transport review        5804e04ee2ce7f57d988dcec2858700aaaa60f867a278bb92d0f1f0185428d09
```
