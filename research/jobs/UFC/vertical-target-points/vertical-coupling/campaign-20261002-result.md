# Vertical target-point coupling: complete branch-labelled incidence system

2 October 2026. **Exact source-valid relation; no new marked sign.**

## Source and notation

Fix one arbitrary polynomial Keller pair (F=(P,Q):\mathbb A^2\to\mathbb A^2),
(dP\wedge dQ=\kappa\,dx\wedge dy), (\kappa\ne0), and one smooth
projective model of the complete (P)-pencil that is an isomorphism over this
same affine source. Resolve the boundary incidences over a finite (P)-value
(p). Retain every affine-fibre closure (A\in\mathcal A_p), every vertical
component (V_i\in\mathcal V_p), every finite-valued horizontal boundary
(D), every horizontal (Q)-pole (E), and every branch of the marked
finite-valued divisor (D_0). A component with nonconstant (Q|_{V_i}) remains
in the complete vertical list; a both-polar component is vertical for this
pencil and is not inserted into the horizontal (E)-sum.

Write `r_i = ord_{V_i}(P-p)` for the multiplicity of `V_i` in the fibre over `p`.
For each normalized branch `b` of `D_0` over `p`, put `t_{b,i} = iota_b(V_i)`.
For each point `z` in `A ∩ V_i`, put `s_{z,i} = I_z(V_i,A)`. The branchwise contact equation is
\[
e_b=\sum_{A\in\mathcal A_p}\iota_b(A)+\sum_i r_i t_{b,i}.
\tag{1}
\]
In particular, the second summand includes contact carried by a vertical-only
branch. It cannot be assigned to an affine point of (Q|_A).

## Coupled equations before scalar projection

Let (M_{ij}=V_i\cdot V_j), (d_i=D_0\cdot V_i=\sum_b t_{b,i}), and retain
the full remaining horizontal row
\[
h_i=\sum_{D\ne D_0}k_D(D\cdot V_i)
      -\sum_E(q_E+1)(E\cdot V_i).
\]
Set (u_i=2p_a(V_i)-2-V_i^2), and let (c=(c_{V_i})) be the complete
relative-canonical vertical coefficient vector. The vertical rows of the
component adjunction identities and the fibre incidence equations are
\[
\boxed{Mc=u-k_{D_0}d-h,}\tag{2}
\]
\[
\boxed{r_iV_i^2+\sum_{j\ne i}r_j(V_j\cdot V_i)
                 +\sum_{A\in\mathcal A_p}(A\cdot V_i)=0.}\tag{3}
\]
These are rowwise identities on the same source. In particular, (2) keeps
all neighbouring vertical coefficients and every affine-fibre closure in
(h_i) or (3); it does not choose a preferred neighbour or discard a
vertical-only contact.

For each selected affine closure (A), the branchwise relative-differential
identity at (z\in A) is
\[
\boxed{\rho_A(z)=\sum_D k_D I_z(D,A)-\sum_E(q_E+1)I_z(E,A)
 +\sum_i c_{V_i}I_z(V_i,A)
 -\sum_{A'\ne A} I_z(A',A)-\sum_i r_i I_z(V_i,A).}\tag{4}
\]
Here (\rho_A(z)=\operatorname{ord}_z(d(Q|_A))); it is (e_z^Q-1) at a
finite value and (-(n_z+1)) at a pole of order (n_z). If (z\in A\cap
V_i), the net term from that component is exactly
\((c_{V_i}-r_i)I_z(V_i,A)). Equations (1)–(4) are the requested
branch-labelled coupling: (2) carries the marked branch's vertical contact
into its own vertical row; (4) carries the same source's adjacent vertical
coefficient into each affine branch differential order.

At a point-centred vertical prime `V_i` over `(p,q)`, the coefficient can also
be inserted without abbreviation. Its first order is the same fibre
multiplicity `r_i = ord_{V_i}(P-p)`. For finite `q`, with
`n_i = ord_{V_i}(Q-q)`,
\[
c_{V_i}=r_i+n_i-1+\epsilon_i^{\rm fin},\qquad\epsilon_i^{\rm fin}\ge0;
\tag{5a}
\]
for `q = infinity`, with `n_i = ord_{V_i}(1/Q)`,
\[
c_{V_i}=r_i-n_i-1+\epsilon_i^\infty,\qquad\epsilon_i^\infty\ge0.
\tag{5b}
\]
Thus (2)–(4) remain branch-labelled after substitution of the point-centre
profile. If the marked G10b Q-polar P-dicritical is in this source
profile, retain its separate condition `q_E = 3M - A_E` in the E-terms;
this condition does not turn a both-polar vertical component into a horizontal
(E).

## Exact limitation

The scalar projection is the known one: intersect all complete component
identities with their fibre multiplicities and sum. Every vertical contribution
vanishes by (V_i\cdot F_p=0), leaving generic RH-P. Equations (2)–(4)
therefore preserve componentwise data before that projection, but produce no
new inequality for (k_{D_0}), (c_{V_i}), or a marked affine branch. In (2),
(h_i) contains signed contributions from all other finite-valued branches
and all horizontal poles; (4) also retains other affine neighbours and the
((c_{V_i}-r_i)) correction. The local formulas (5a)–(5b) do not bound the
infinity excess. Removing any of these terms, or replacing (2) by its
multiplicity-weighted sum, loses the candidate gain.

This establishes a source-valid, branch-labelled incidence system, not a
source-uniform marked Gamma_A sign, positive-gradient example, UFC_SIGN
exclusion, or JC2 result. The first unsupported bridge is a source theorem
bounding the complete right-hand residual in (4), or bounding the full vector
of neighbouring terms in (2) on a specified source-invariant model while
retaining every horizontal and both-polar branch. The resolution-independent
infinity-excess route is already falsified by the allowed boundary-blowup
control; any continuation must add a model-invariant source input.

## Evidence and scope

The identities specialize the existing complete-fibre incidence calculation
in `research/coord-20260924/queue/ufc/vertical-divisor-incidence/result.md`
and the branchwise contact adapter in
`research/coord-20260924/queue/ufc/source-contact-ramification/result.md`.
Their scoped reviews establish the displayed formulas but explicitly do not
bound the marked residual. The infinity blowup no-go is recorded as
`UFC_POLAR_GAP_INFINITY_BLOWUP_NO_GO` in `docs/proof-graph.yaml`. No finite
solver checks were used. No graph, queue, rule, script, or prior was changed.
