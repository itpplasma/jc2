# m=7 resultant versus exceptional residual contacts

**Disposition:** the two-cubic resultant controls common incidence, including
the common part of exceptional valuations. It does not control the excess
valuation of either individual cubic, hence it gives no bound for the full
`T_{i,B}` or for off-line zeros on an actual `B`.

## Exact elimination

Keep the packet's common-frame cubics and put
\[
 U=Y-\theta X-\zeta,\qquad
 A_i(X)=\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
Then `g_i=U^2-A_i(X)`. As both are monic quadratics in `U`,
\[
 \operatorname{Res}_Y(g_0,g_1)=(A_1-A_0)^2
   =c^2(X-x_*)^2,
 \quad c=\lambda^2(\beta_1-\beta_0)A\ne0.
\]
The sign of `A_1-A_0` is immaterial after squaring. Thus their finite common
zero scheme lies on `X=x_*`. More precisely, with
\[
 R(Y)=g_0(x_*,Y),\qquad \Delta=X-x_*,
\]
the exact affine target ideal is
\[
 (g_0,g_1)=(\Delta,R(Y)).
\]
Indeed `g_1-g_0=c\Delta`, and reducing `g_0` modulo `\Delta` gives `R`.
The resultant's order two records total finite intersection length two,
counted with multiplicity: simple roots of `R` contribute one each; a double
root contributes length two at that point. It does not say either cubic
vanishes at a point with `X\ne x_*`.

Substitute the actual normalization and then `q_B`. The packet's identities
give the same pulled-back common ideal
\[
 (h_0,h_1)=(\Delta_B,R(Q_B)),\qquad \Delta_B=P_B-x_*.
\]
On the open set `\Delta_B\ne0`, this ideal is the unit ideal. Therefore no
point there is a common zero of `h_0,h_1`; at a zero of `h_0`, for example,
`h_1=c\Delta_B` is nonzero. This excludes *common* cubic contact away from
the line, but places no restriction on the zeros or multiplicities of either
single `h_i` there.

## What survives on a resolution

Let `\rho:S\to Y` be any common smooth resolution used to compute the full
pullback divisors, and let `E` be one of its prime divisors. Write
\[
 m_{i,E}=\operatorname{ord}_E(g_i\circ\pi\circ\rho),\quad
 e_E=\min(m_{0,E},m_{1,E}).
\]
Because the target ideal is exactly `(\Delta,R)`, valuation of its pullback
gives the precise common-part identity
\[
 e_E=\min\{\operatorname{ord}_E(\Delta\circ\pi\circ\rho),
                    \operatorname{ord}_E(R(Y)\circ\pi\circ\rho)\}.
\]
So the resultant/ideal does track the shared exceptional multiplicity,
including multiplicity above the finite intersection scheme on `\Delta=0`.
If the center is off that scheme, the common part is zero. In particular, over
`\Delta\ne0`, one of `m_{0,E},m_{1,E}` is zero whenever the center is a point
where the pullback ideal is a unit.

The individual excesses
\[
 m_{0,E}-e_E,\qquad m_{1,E}-e_E
\]
are not determined by the resultant. Locally, blowing up a smooth point of
`g_0=0` away from `\Delta=0` gives positive order for `g_0` and order zero for
`g_1`; the resultant records only that their minimum is zero. The same local
calculation applies with the indices exchanged. This illustrates the
algebraic limitation only; it is not asserted to be an exceptional divisor
of an actual Keller source. Pulling back or resolving does not turn the
common-ideal identity into a bound on these single-divisor orders.

Consequently, in the complete source ledger
\[
 \delta_Bd_i=3I_{iB}+T_{iB},
\]
the resultant can identify common support/multiplicity but cannot estimate
the terms in `T_{i,B}` arising from single `g_i` contacts: strict transforms,
other missing primes, or exceptional components with `m_{i,E}>e_E`. Their
intersections with `B` still enter with their full multiplicities. No
source-valid upper bound for `T_{i,B}` follows, and this does not settle
whether a stronger estimate uses additional Keller-source information.

## Verification and scope

SymPy independently computes the resultant as
`lambda^4*(beta_0-beta_1)^2*(4*A*X+4*K)^2/16`, which equals
`c^2*(X-x_*)^2` using `x_*=-K/A`; direct subtraction of the factored forms is
zero. The valuation statement uses only the exact ideal identity above and
the definition of divisorial valuation. No source equations beyond the frozen
packet were added, and no target-only example is promoted to an actual Keller
source.
