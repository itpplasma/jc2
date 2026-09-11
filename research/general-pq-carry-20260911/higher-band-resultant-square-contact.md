# Higher-band resultant-square contact identity

11 September 2026. AUTHOR PROOF; independent review pending. Original
unrestricted JC2 remains OPEN.

The resultant-square identity does not require a fixed or constant-coefficient
Euclidean remainder. In every primitive lambda-zero square core, including all
higher bands, the hatted polynomial identity

    Nhat^2=Hhat*Qhat+Rhat

gives modulo the monic polynomial `Hhat`

    Nhat^2 == Rhat.

Multiplicativity of the resultant therefore gives identically in `C[x]`

    **Res_w(Hhat,Rhat)=Res_w(Hhat,Nhat)^2.**              (1)

No nonzero-resultant assumption is used in (1), and the zero-resultant stratum
is retained.

Suppose an endpoint balance has

    Nhat=x^rho U,  Rhat=x^(3rho) V,

where `U,V` are polynomial and not divisible by `x`, and `deg_w Hhat=g`.
Scaling the second resultant argument gives

    **x^(rho*g) Res_w(Hhat,V)=Res_w(Hhat,U)^2.**          (2)

If these resultants are nonzero, their finite x-orders satisfy

    **rho*g + ord_x Res(Hhat,V)
       =2 ord_x Res(Hhat,U).**                           (3)

Thus `rho*g+ord_x Res(Hhat,V)` is even. This is a contact identity involving
the full deformations of the repeated endpoint roots; it is strictly beyond
the leading balanced bracket, which is saturated.

For beta5,s14, `g=20`, so every nonzero-resultant balance requires

    ord_x Res(Hhat,V) even.                              (4)

Since the saturated low-balance family has `G=Hhat(0,w)` sharing all roots of
the quadratic leading `r=V(0,w)`, this order is positive; determining its exact
parity or proving the resultant zero is the next discriminating calculation.

For odd `g`, equation (3) couples the parity to `rho`. None of these parity
conditions alone proves a branch empty. If either resultant in (2) vanishes
identically, both do, and `Hhat` has a common factor with `U` and `V` over
`C(x)[w]`; that fixed-factor stratum must be treated separately rather than
discarded by division.
