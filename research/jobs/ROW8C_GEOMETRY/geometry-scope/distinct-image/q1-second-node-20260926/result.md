# Second nodal level: exact source ledger and remaining gap

26 September 2026. Consumer `ROW8C_GEOM_CONSUMPTION`; result: **narrowing**.
This continuation keeps the same polynomial Keller map `F=(P,Q)`, exact
`J(P,Q)=1`, common frame, and all actual primes. It uses the reviewed
critical-level classification and the own-node packet in this capsule. It
does not invoke the elliptic/Heisenberg infinity pivot or assume that the
atypical set has only two values.

## Target normalization and the q1 fibre

Write `Gamma_1=(H=kappa)`, `kappa=4 lambda^2 rho^3/27`, with `rho != 0`.
The reviewed parametrization
\[
 s=z^2-4rho/3,\qquad V=lambda z(z^2-rho)
\]
normalizes its projective cubic. Its node `q_1=(-rho/3,0)` has two distinct
normalization points `z=+sqrt(rho),-sqrt(rho)`. The sole point at infinity is
smooth. Thus `Gamma_1` has normalization `P1`, and the base obtained by
removing the two node parameters and infinity has `chi_c=2-3=-1`.

Set `N_1=#F^{-1}(q_1)`, which is finite (possibly zero), since the Keller map
is quasi-finite. At every such affine point, `F` is étale. Consequently
`H-kappa` has an ordinary node there, and its two normalization branches
map to the two q1 parameters with index one. This determines exactly `N_1`
retained index-one contributions on **each separate** normalization fibre.
It does not transfer either `M_i` chart or its order-three transverse
contribution from `q_0`.

Let `C` range over every actual prime of the finite normalization `Y` above
`Gamma_1`, and retain the source definitions
`epsilon_C=ord_C((H-kappa) o pi)`,
`delta_C=[kappa(C):kappa(Gamma_1)]`, and `a_C=ord_C(xy)`. Let
\[
 D_1=\sum_{C\,missing}epsilon_C delta_C,\qquad
 r_1=\sum_{B\,retained}delta_B=mu-D_1.
\]
For each of the two q1 normalization parameters, let `E_+`, `E_-` be the
sum of curve-map indices at all other points in the complete retained
normalization fibres; these are points outside `X`. Completeness of the
degree ledger, with no primes suppressed, gives
\[
 r_1=N_1+E_+=N_1+E_- ,\qquad
 \boxed{mu=D_1+N_1+E_1,\quad E_1:=E_+=E_-\ge0.}
\]
The source level is nonempty and has a curve component, so `r_1>=1`; beyond
this, the frozen q0 data give no positive lower bound on `D_1` or `N_1`,
and no upper bound on `E_1`. In particular this ledger supplies no new
numerical lower bound for `mu` beyond the own-node `mu>=12+N_0`.

The complete RH/Euler ledger over this level is
\[
 \boxed{chi_c(H^{-1}(kappa))=-r_1-M_1^{extra}+N_1
       =-E_1-M_1^{extra}\le0,}
\]
where `M_1^{extra}` is the full omitted-place weight over smooth finite
points of `Gamma_1`. All retained normalization genera, ramification, and
all infinity branches remain in the completion/RH calculation; the single
target infinity puncture is already included in `chi_c=-1`. The `+N_1`
term glues the two branches at the actual affine nodes. Missing primes over
`Gamma_1`, their `(epsilon,delta,a)` data, and the finite omitted-place
weight are not specified by the `M_i` data over `Gamma_0`.

The signed divisor identity remains complete and separate:
`mu=sum_C epsilon_C delta_C` and
`ord_{Gamma_1} N_{L/K}(xy)=sum_{C|Gamma_1}delta_C a_C`, over every retained
and missing prime. Neither the scalar fibre calculation nor target
intersection multiplicity nine at the common infinity point sets any of
these source terms to zero. The infinity branches and their contact,
ramification, and missing/retained assignments are still needed from the
same `P,Q`.

## Generic fibre and global Euler equation

The prior primitive-pullback argument supplies connectedness of the smooth
generic fibre, but no genus or puncture count. If its smooth projective
completion has genus `g` and the affine fibre has `n` punctures, then
\[
 tau=chi_c(H^{-1}(a_{reg}))=2-2g-n\le0,
\]
with `g,n` undetermined. In particular neither the generic infinity ends
nor the actual atypical set `A` follows from primitivity.

Keep `A` as the complete finite atypical set, including every infinity
fibration change, and `a=|A|`. The exact global equation plus the own-node
and q1 formulas is
\[
 \sum_{c\in A\setminus\{0,kappa\}}chi_c(H^{-1}(c))
 =7+E_0+M_0^{extra}+E_1+M_1^{extra}+(a-1)tau.
\]
This is compatible data, not an exclusion: `tau` is unknown and nonpositive;
`a` and the other atypical fibres are unknown; and the left side has no
source-derived sign or bound in the frozen packet. Even imposing the extra
unsupported trial `A={0,kappa}` would only require
`tau=-7-E_0-M_0^{extra}-E_1-M_1^{extra}`, which is compatible with
`tau=2-2g-n` for sufficiently many punctures. Therefore Euler integration
cannot eliminate the surviving `mu>=12+N_0`, `chi_c(H^-1(0))<=-6` profiles
from these data.

## Exact missing input and falsifier

To advance this same-source discriminator, supply the actual decomposition
over `Gamma_1` (all missing and retained primes with `(epsilon,delta,a)`),
the q1 normalization-fibre boundary indices `E_+`,`E_-`, the complete
finite omitted-place weights, and all source infinity branches/contact and
ramification data. Separately determine the regular fibre's `(g,n)` and the
full infinity atypical set or an actual source theorem bounding it. A
falsifier of any claimed q1 exclusion is a complete source ledger satisfying
the displayed degree, norm, RH, and Euler equations with
`mu>=12+N_0`; the equations above leave such profiles admissible. No
constructed Keller example or unrestricted JC2 conclusion is asserted.
