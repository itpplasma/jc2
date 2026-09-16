# Predictions before the symmetric-trace branch-selector checker

Date: 2026-09-16. Status: frozen predictions only.

P1. With `H/D=H0/D0` reduced and `r=T^D R0(Z)`, the normalized eigenfunction
satisfies exactly

    Yhat^D0 = R0(Z)^H0 / r^H0.

Thus the minimal radial Kummer ambiguity disappears after the D0-th power;
what remains is purely the angular extension `C(Z)/C(psi)`.

P2. For every q>=1,

    Tr(Yhat^(q D0)) = r^(-q H0) Tr_ang(R0^(q H0)),

which lies in the target field.  Norms and all elementary symmetric functions
have the same branch-symmetric character.  They determine the minimal
polynomial, not the selected normalized root.

P3. In the actual contact `m=2,n=3,E=1`,
`h=z^2+1`, `k=z^3+3z/2`, `psi=k^2/h^3`, `R0=k/h`, multiplication by R0 in the
six-dimensional angular algebra has

    Tr(R0)=Tr(R0^2)=Tr(R0^3)=0,
    Tr(R0^4)=-3 psi^2/(psi-1),
    Norm(R0)=psi^3/(4(psi-1)).

Hence a nonzero algebraic branch can have several vanishing low power traces;
there is no universal `trace != 0` shortcut to globalization.

P4. The checker will not infer rationality from a nonzero later trace or norm.
The remaining producer must use genuinely nonsymmetric endpoint/image data to
select the normalized branch.
