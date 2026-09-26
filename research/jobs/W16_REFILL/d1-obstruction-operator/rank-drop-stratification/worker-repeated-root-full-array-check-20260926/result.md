# Repeated-root full-array check: exact rows, no separator

26 September 2026. Consumer `W16_INTEGRALITY`. This is a scoped block for
the fixed repeated-root profile; it does not exclude or construct a full pair.

## Specialization and complete coefficient ranges

On the unchanged selected carrier, specialize

```text
d=3, h=2, k=3, p=6, q=9, w=5, D=13, L=1,
r=s^6, S=s^4, A0=s^12, B0=s^18, G0=s^10, lambda=1.
```

The root at zero has multiplicity six and is retained. With the same arrays
`A=sum(i=0..6) A_i z^i`, `B=sum(i=0..9) B_i z^i`,
`G=sum(i=0..5) G_i z^i`, the full power system has rows

```text
[z^m](B^2-A^3)=0                 for 0<=m<=12,
[z^m](B^2-A^3)=G_(m-13)         for 13<=m<=18.
```

The full Jacobian system is, for every `0<=m<=11`,

```text
sum_(i+j=m) ((5-j) A_i' G_j - (6-i) A_i G_j')
    = 2*kappa*[z^(m-1)]B,
```

where out-of-range coefficients are zero. Thus the RHS is zero at `m=0`
and for `m=11`, and is `2*kappa*B_(m-1)` for `1<=m<=10`.
In particular the low endpoint retains
`A6'*B8-A5*B9'=kappa` in ordinary-`t` notation, and the high endpoints are
`B9^2-A6^3=G5` and `A6'*G4-A5*G5'=2*kappa*B9`.

All literal coefficient conditions remain simultaneous: `H^P_j` for
`0<=j<=6`, `H^Q_j` for `0<=j<=9`, and (if written) `H^W_j` for
`0<=j<=5`, with `W=Q^2-P^3` from these same arrays. The W rows follow from
P,Q membership because the chart ring is closed under subtraction and
products, but treating them as redundant does not drop any P or Q row.

## Scalar-free second layer and rank-drop boundary

The shifted power row fixes
`G2=S15=[z^15](B^2-A^3)` using these finite arrays. Substitution in the
uniform corrected J2 normal form yields

```text
Phi = 72*s^24*S15 - 60*s^22*A2 - 48*s^12*A1*G1 + 45*s^10*A1^2,
Psi = s^30.
```

Consequently eliminating the single scalar C is exactly
`[s^n]Phi=0` for every `n!=30`, including all coefficients above degree 30;
the `s^30` coefficient is unrestricted and determines C. This is valid on
the repeated-root locus without inverting a root difference or a coefficient
minor, and `kappa` stays nonzero. The previously established local R2/J2 map
has rank two on this specialization, including `A1=0`; it supplies no extra
rank stratum to remove.

These equations specify an exact full-array elimination problem, but I have
not obtained a unit-ideal certificate after saturation by the required
nonzero leading scalars and `kappa`, nor a complex solution with
`kappa!=0`. In particular, the coefficient conditions above have not been
combined into a certificate using all later power rows, all membership rows,
and both endpoints. The repeated-root profile therefore remains open. A
generic minor, the rank-two local map, or the scalar-free J2 rows alone is
not a full-array separator.

Scope is this fixed selected-carrier profile only. No chart-admission,
source-transfer, W16, or JC2 conclusion follows.
