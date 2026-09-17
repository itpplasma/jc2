# Predictions before the straightening/eigenfunction bridge checks

Date: 2026-09-16. Status: frozen predictions only.

P1. In the unique formal straightening `F=T^alpha h(Z), G=T^beta k(Z)`, the
intrinsic target invariants satisfy exactly

    zeta=G^m/F^n = psi(Z),
    r=F^a G^b = T^D R0(Z)

for `am+bn=1`, `alpha=mD`, `beta=nD`, `psi=k^m/h^n`, `R0=h^a k^b`.

P2. The target Euler derivation `V=mF partial_F+nG partial_G` extends uniquely
to the straightening field as `(T/D) partial_T`, hence `T^-H` satisfies
`V(T^-H)=-(H/D)T^-H` and has leading term `t^-H`.  Therefore it is exactly the
normalized terminal eigenfunction of R12-04.

P3. Writing `Theta=T^-1` reproduces R12-04's algebraic equations
`Theta^D=R0(Z)/r` and `Yhat=Theta^H`.  Thus the finite eigenfunction cover is
not an unrelated auxiliary construction: it is the algebraization of the
formal contact-straightening coordinate.

P4. For the actual source cover `x=A(t)+z t^R, y=t^-H`, a deck element
`t->xi*t` fixes x only after

    z -> xi^-R z + xi^-R (A(t)-A(xi t)) t^-R.

If A has a noncongruent exponent above R this contains a positive t-power and
moves the selected terminal valuation.  Therefore local uniqueness of Yhat
cannot be used to claim source-deck invariance at that one terminal place.

P5. Even on a deck-stable completion, an algebraic formal series fixed by the
local deck need not be rational in the global field.  The bridge will not
claim globalization from deck invariance alone.
