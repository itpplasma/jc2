# Final composition audit: balanced trigonal source exclusion

Date: 2026-09-21.  Independent composition audit; scratch only.

## Frozen input

Reviewed
`codex-balanced-trigonal-source-composition.md`, SHA-256
`952c3fc5eb5afd945b7a599f533d9d313327c05af90f79ece488bc78fbd2041e`.
Its imported corridor packet and review are frozen at SHA-256
`1796e56789aa29155d3d5b22b00514b0d67849ced0371803650ddc508578684a` and
`e20f0bb4348e7032461a99ef4037266d7d6899a17a415ee0adbd43c08c9d7af8`.
The normal-form and iterated-cubic ODE packets are frozen at
`4ca6e5c25f3a243cb3bca9bfe6e9400cd346ccf208354a2817e75ebd8bf39fc8` and
`431ee9863a9e571b23f23ef9ad768a9d8a627f8e2e6dd5a3bf13bfdd8f9cedb3`.
Their independent reviews were not yet present at this audit, so they remain
explicit external dependencies rather than silently promoted premises.

## Verdict

**PASS for the composition, conditional on independent PASS reviews of the
normal-form and iterated-cubic ODE packets.** No additional composition gap
appears. Once those two geometric inputs are certified, the result covers
every `k>=1` in the stated balanced `(3,3k+1)` two-finite-`A_(2k)` family.

The statement is only for one complete irreducible nonproper divisor, with a
polynomial normalization parametrization, and does not assert a universal
JC conclusion.

## Exact transport and complete-divisor scope

Assume an actual polynomial Keller map has complete reduced nonproper support
equal to one irreducible curve with a polynomial parametrization of degrees
`(3,3k+1)` and two distinct finite unibranch `A_(2k)` points.  The normal-form
input uses an affine normalization-parameter change and a triangular target
automorphism to send the curve to

    p=t^3/3-t^2/2,   q=F_k,

where `F_0=t` and `F_(j+1)'=p'F_j`.  The parameter change only relabels the
normalization.  The target map is polynomial with polynomial inverse and
nonzero constant Jacobian, even when the original coefficients are complex.
The resulting `F_k` has real coefficients, so the real corridor theorem is
legally applicable after this complex target transport; no reality condition
is imposed on the original curve.

Postcomposition changes neither the original affine source nor its finite
normalization and retained sheet object.  A polynomial target automorphism is
a proper homeomorphism, hence transports the complete nonproper set by exact
equality, not containment.  No additional divisor is allowed in this
composition.  The C201/C31/C126 actual-source prerequisites imported by the
corridor review therefore remain the same source hypotheses after the target
change.

## What the two geometric inputs supply

The normal-form packet supplies, uniformly in `k`, the following facts needed
by the corridor consumer:

* finite birational normalization by `A1`, after the coprime-degree argument;
* endpoint parameters `0,1` and the exact polynomial `p`;
* no collision of the middle inverse branch with an outer branch for real
  `u in (-1/6,0)`, via the exact integral-difference signs;
* no extra normalization preimage at either endpoint.

The iterated-cubic ODE packet supplies the facts not assumed by the corridor:

* the endpoint germs are exactly `A_(2k)`;
* every other finite collision is an ordinary node;
* there are no triple collisions;
* the total number of nodes is `N=k` (although the final cancellation only
  needs finiteness and ordinary-node status).

Thus the initial family hypothesis does not assume nodes.  Nodes are derived
for the normalized member.  The only unreviewed load-bearing issue is whether
those two packets' proofs survive their own fresh independent audits.

## Corridor frame and common retained object

The imported real corridor theorem applies because the middle branch has no
collision on the normalization interval `(0,1)`.  Any node projecting into
`(-1/6,0)` is therefore an outer-sheet collision.  If such nodes exist, the
middle value is globally above or globally below both outer values, giving a
single extreme stem.  Each supported half-detour then affects only the two
outer meridians.  The actual node relation `D C=C D`, rather than a bare
claim that monodromy is trivial, kills those outer conjugations.  Repeating
the finitely many detours leaves one frame with

    K_0=<D,B>,       K_1=<B,C>,
    <K_0,K_1>=pi_1(C^2 minus C).

The same normalization interval `0<t<1` is smooth and transports one actual
positive B-normal disk between the endpoint groups.  C31 therefore supplies
one retained set `R_B`, with `|R_B|=d`, and

    n_0=|Fix(K_0) intersect R_B|,
    n_1=|Fix(K_1) intersect R_B|.

This is transport on the same source object, not equality of two abstract
letters or two separately chosen retained tests.

## Original-source Euler cancellation for every k

Let `N` be the finite node count (the ODE input gives `N=k`).  A normalized
`A1` has Euler characteristic 1.  Removing the two unibranch endpoint
preimages and the `2N` node preimages gives

    chi(C_reg)=-1-2N,
    chi(C)=1-N,
    chi(C^2 minus C)=N.

C31's original-source identity for a complete divisor is

    1=N*mu-(1+2N)*d+n_0+n_1+sum_j n_node,j.

C126 gives the actual ordinary-node count
`n_node,j=2d-mu` for every node, including nodes whose projection lies
outside the real corridor.  Therefore all terms containing `N` cancel:

    1=n_0+n_1-d.                                      (E)

The corridor generation gives `K_0,K_1` generating the global complement
group.  A transitive nontrivial degree-`mu>1` action then has

    Fix(K_0) intersect Fix(K_1)=Fix(G)=empty.

The two subsets counted by `n_0,n_1` are disjoint subsets of the same
`R_B`; hence `n_0+n_1<=d`, contradicting (E).  The argument is independent
of the exact node count and therefore uniform in all `k>=1`.

If the theorem headline is broadened from the packet's `mu>1` scope to all
Keller maps, the already audited actual-source degree-one open-immersion
argument must be appended: a nonempty complete nonproper curve is impossible
at generic degree one.

## First bad bridge, conditional suffix, and non-claims

**FIRST BAD BRIDGE:** none in the composition itself.  The only pending
certification is the independent review of the two explicitly frozen
normal-form/ODE inputs.  Until those arrive, this report cannot promote the
full family theorem beyond a conditional PASS.

The result does not cover asymmetric cusp orders, A4/A_(2k) points at
infinity, reducible or multi-component nonproper sets, arbitrary complex `q`
without the lawful real target transport, curves without the stated
polynomial parametrization, or unrestricted JC2.  It uses no enumeration,
finite-action classification, or complex corridor extension.

Reopen if either geometric input changes the real middle-branch condition,
introduces a nonordinary/triple finite collision, fails exact complete-divisor
transport, or if the C201/C31/C126 source interfaces are consumed without
their actual-source hypotheses.
