# Explicit Poisson trace and the unresolved unit-Jacobian bridge

Source revision read: `9f978f7a148acc15d3d644db056768df38f4ac76`.
Astra Low derivation, 22 September 2026. AUTHOR-PROOF only; no independent
review or endpoint claim. Carrier and charts are those of the reviewed
`../danielewski-bracket/proof.md`; write `a=-4/27`.

Let `B=C[P,v,W]/(P²W-v(v-a))` and `Ω=dP∧dv/P²`.
Every element has a unique Laurent expression in `C[P,P⁻¹,v]`.
Define the linear functional

    τ(h) = integral from 0 to a of [P¹]h(P,v,v(v-a)/P²) dv.

The integral is polynomial antiderivative evaluation, not a chosen real
positivity functional. This is the coefficient of `[PΩ]` in algebraic
de Rham cohomology, up to the fixed normalization `τ(P)=a`.

Here is an explicit reconstruction. Give `P,v,W` weights `1,0,-2`.
The Euler vector field has `L_E Ω=-Ω`. Thus for a homogeneous h of weight
k different from 1, Cartan's identity gives
`hΩ=d(i_E(hΩ))/(k-1)`. For weight one, h is `P b(v)` with b polynomial:
every weight-one monomial becomes `P v^j[v(v-a)]^l`. Choose an
antiderivative A of b. The rational one-form `-A(v)dP/P` differentiates
to `b(v)dP∧dv/P`. On the chart containing the line v=0, replace A by
`A-A(0)`; on the chart containing v=a, replace it by `A-A(a)`.
These are regular because respectively `v=P²u` and `v-a=P²q`.
Their overlap difference is `(A(0)-A(a))dP/P`. The reviewed two-chart
Mayer--Vietoris computation identifies the sole obstruction with this
constant times `dP/P`. Hence `[hΩ]=0` precisely when τ(h)=0.

Consequently τ annihilates every Poisson bracket: `{r,s}Ω=dr∧ds=d(r ds)`.
If `{F,G}=1`, then for every polynomial R in two variables,

    τ(R(F,G))=0.

Indeed choose a polynomial T with `∂T/∂F=R`; then
`R(F,G)Ω=d(T(F,G)dG)`. This statement covers arbitrary degrees and arbitrary
mixed pairs. It uses no local nilpotence, flow completeness, finite
normalization, or boundary hypothesis.

## Cheapest decisive control

The subalgebra `C[v,W]` has transcendence degree two and τ vanishes on all
of it: all its weights are nonpositive. Independence follows because the
surface equation makes P algebraic over `C(v,W)` and B has dimension two.
Yet `{v,W}=2PW`, which is nonconstant and vanishes. Thus even simultaneous
vanishing of every joint polynomial moment does not force algebraic
dependence, and does not supply a bracket-one pair. This is an exact
all-degree control, not a finite search.

## Precise escalation packet

The attempted universal implication was that the nonzero Poisson trace
prevents an exact global Hamiltonian coordinate frame. The first missing
bridge is a theorem that, on this particular B, a two-generator subalgebra
annihilated by τ cannot have an everywhere nonzero Jacobian. The control
above defeats the weaker implication without the Jacobian assumption.
No positivity is available over C; τ(1)=0, so ordinary exactness of Ω is
consistent with all displayed identities. Smoothness and a canonical
frame alone were already insufficient in the reviewed affine extension.

A Max continuation should decide whether the two-chart gluing imposes
extra module structure on this moment-null subalgebra that forces a zero
of its Jacobian, or give an exact control for that stronger implication.
Do not repeat bounded moments, fixed-coordinate cases, or assume that
Hamiltonian derivations are locally nilpotent. The surviving hypothetical
pair still has unrestricted degree δ≥4; composition with the reviewed
cubic decoder would have exact plane degree 3δ≥12. No arbitrary-pair
exclusion, construction, collision, or unrestricted JC2 result is obtained.
