# Own-node capacity and the complete Euler coupling

26 September 2026. Consumer `ROW8C_GEOM_CONSUMPTION`; result: **narrowing**.
This packet keeps the original polynomial Keller map `F=(P,Q): A^2 -> A^2`,
`J(P,Q)=1`, the common target/source frame, and the full actual boundary.
It does not promote the d=0 complement to either the historical gate or JC2.

## Own-node calculation

Use the reviewed nodal scalar pencil
\[
 H=V^2-\lambda^2s(s+\rho)^2,\qquad \lambda\rho\ne0,
\]
and its node `q_0=(s,V)=(-rho,0)` on `Gamma=(H=0)`. Keep the two actual
missing primes `M_0,M_1` and their complete reviewed charts: each has
`(epsilon,delta,a)=(3,1,1)`, contains both normalization points over the
node, and has source volume form a unit times `t^2 dt wedge dw`.
No other prime, finite place, or infinity branch is deleted.

At either chart point, take analytic target coordinates `u,v` for the two
node branches, with `M_i` following `u=0`. Since the node is ordinary,
`v|M_i` vanishes simply. The chart and the exact Jacobian identity give
`u o pi=t^3 a(t,v)` and
\[
 d(u\circ\pi)\wedge d(v\circ\pi)
   =t^2(3a+t a_t)dt\wedge dv=t^2\,\mathrm{unit}\,dt\wedge dv.
\]
Thus `a(0,0) != 0`: the transverse germ `v=0` maps to the opposite branch
with index three and is an actual retained prime, since the chart's only
complement of `X` is `M_i`. This applies at all four chart points. It does
not require those four germs to belong to four distinct global primes.

Let `N_0=#F^{-1}(q_0)`, `D_0=sum_{C missing over Gamma} epsilon_C delta_C`,
and `r_0=mu-D_0`, using every actual missing prime. For either normalization
parameter over the node, the complete retained fibre-degree ledger contains
two forced index-three points (one from each `M_i`) and one index-one
contribution from each of the `N_0` affine points. Every other point in that
normalization fibre is outside `X`; call the sum of its positive indices
`E_+` or `E_-`. The full degree is the same `r_0` in either fibre, so
\[
 r_0=6+N_0+E_+=6+N_0+E_-,\qquad E_+=E_-=:E_0\ge0.
\]
The six are counted in each separate fibre, not added across the two fibres.
With `D_0>=6` from the two actual missing primes, this yields
\[
 \boxed{\mu=D_0+N_0+6+E_0\ge12+N_0.}
\]
In particular, any profile with `mu<12+N_0` is impossible under these
charts. This uses the two branches of the same global nodal image and does
not use a crossing with another active image.

For the complete retained normalization covers over the smooth locus of
`Gamma`, the reviewed boundary Riemann--Hurwitz ledger gives
\[
 \boxed{\chi_c(H^{-1}(0))=-r_0-M_0^{extra}+N_0
        =-6-E_0-M_0^{extra}\le-6,}
\]
where `M_0^{extra}` is the full omitted-place weight over smooth finite
points of `Gamma`. The `N_0` term glues the two branches at each affine
node; node-fibre points are not counted again in `M_0^{extra}`. The RH
completion retains all infinity points and ramification. Hence a proposed
source with `chi_c(H^{-1}(0))>-6` is also impossible. No genus-zero
assumption on retained primes is used.

## Coupling to the rest of the source

Let `A` be the **actual complete finite set** of atypical values of `H`,
including all affine critical values and every value where the infinity
fibration changes. Write `tau=chi_c(H^{-1}(a))` for a regular value `a`.
Euler integration for this constructible fibration gives the exact global
identity
\[
 1=(1-|A|)\,\tau+\sum_{c\in A}\chi_c(H^{-1}(c)).
\]
Since `0` and `kappa=4 lambda^2 rho^3/27` are the two affine critical
values, this is
\[
 \chi_c(H^{-1}(kappa))+
 \sum_{c\in A\setminus\{0,kappa\}}\chi_c(H^{-1}(c))
 =7+E_0+M_0^{extra}+(|A|-1)\tau.
\]
This is the exact coupling imposed on every own-node survivor. It leaves
the other nodal level, further active components, and all infinity terms
visible. In particular it does not assume `A={0,kappa}` or set any
remaining boundary contribution to zero. The generic fibre is connected
under the reviewed primitive-pullback argument, but its genus and number
of punctures (hence `tau`) are not determined by connectedness.

For the other nodal level, the point `q_1=(s,V)=(-rho/3,0)` has
`H(q_1)=kappa`. Its actual normalization fibres, finite points of
`F^{-1}(q_1)`, missing and retained primes, and all infinity branches must
be entered independently in the `chi_c(H^{-1}(kappa))` term. The `M_i`
orders over `Gamma` do not supply those data. Likewise the complete
divisor and signed norm ledgers remain
`mu=sum_C epsilon_C delta_C` and
`ord_Gamma N_{L/K}(xy)=sum_C delta_C a_C`, with every actual prime and
signed `a_C`; neither ledger is replaced by `D_0` or by the own-node
inequality.

## Scope and handoff

The own-node identities give a genuine source-level lower bound and a
global Euler constraint, but do not bound `mu` above, determine `tau`, or
exclude surviving profiles. The next useful discriminator is the complete
normalization-fibre and boundary ledger at `q_1` together with the actual
infinity atypical set and regular-fibre genus/punctures. Until those are
computed from the same unchanged polynomial source, the global consumer
`ROW8C_GEOM_CONSUMPTION` remains open. The elliptic/Heisenberg
rational-infinity-end obstruction applies only to its reviewed family
scope; no bound of two on `A` is inferred here.
