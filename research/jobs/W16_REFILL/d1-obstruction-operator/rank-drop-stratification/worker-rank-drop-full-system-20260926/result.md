# Fixed-profile rank strata do not eliminate the full array

26 September 2026. Consumer: `W16_INTEGRALITY`. Result: precise block on the
rank-drop route, with an exact fixed-profile specialization. This does not
exclude or construct a full array.

## Exact rank at the repeated-root profile

Use `d=3,h=2,k=3,r=s^6,S=s^4`, so `p=6,q=9,w=5,L=1`, and
`a=A0=s^12`, `b=B0=s^18`, `g=G0=s^10`, up to the required nonzero constants.
The repeated root at `s=0` has multiplicity six; no root difference is
localized. The complete second-layer polynomial solvability map from the
rank-stratification result is

```text
C[s]/(a) -> (C[s]/(a^2))^2,
y |-> ( (3/2)*a*b*y, (5/6)*a*g*y ).
```

In the target modulo `s^24`, the first component is zero (`s^30*y`), and the
second is `(5/6)*s^22*y`. Its image is exactly the span of `s^22,s^23`, hence
has rank 2. Its kernel is `(s^2)/(s^12)`. Equivalently the common modulus is
`M=lcm(a/gcd(a,b),a/gcd(a,g))=s^2`. This agrees with the exact local formula
`deg(M)=6*max(0,2-3,2-1-2/3)=2`.

The rank is independent of `A1`, `G1`, the first-row resonance values, and
`kappa`; in particular `A1=0` is not a rank-drop stratum. Required
`alpha,beta,gamma,kappa` are already nonzero, and setting any of them to zero
would leave the admissible localization. Thus this fixed profile has no
additional coefficient/rank strata for the R2/J2 congruence map to split.
The repeated root is included with its actual multiplicity.

## Why this is not a uniform full-array elimination

The rank computation controls only the common congruence for existence of
polynomial `A2,B2,G2`. Its two-dimensional image does not impose the actual
identity `G2=[z^15](B^2-A^3)`, later power and Jacobian rows, lower literal
membership rows, or either endpoint. The endpoint equations involve the high
array coefficients (`A6,A5,B9,G5,G4`) and the ordinary-`t` low coefficients;
none occurs in this congruence map. Saturating this map by `kappa` therefore
cannot certify that the full same-pair ideal is unit. Conversely, this rank
calculation gives no point satisfying those omitted rows and endpoints.

The zero-`A1` specialization cannot repair this gap: it is covered by the
same rank-2 formula, while the retained infinity rows can still constrain the
affine parameter `V` and the actual full-array equations remain to be imposed.
No zero leading coefficient or root-collision locus has been discarded in
this conclusion. No exceptional stratum is claimed empty.

**Precise block / next falsifier:** for this profile, compute the ideal with
all `R_m,J_m`, all literal `H^P_i,H^Q_i,H^W_i`, `G2=[z^15](B^2-A^3)`, the
low endpoint `a0'*b1-a1*b0'=kappa`, both actual high endpoints, and the
scalar-free `Phi/Psi` minors. Saturate by the required nonzero leading
scalars and `kappa`; certify unit ideal or provide an exact complex point
with `kappa!=0`. Any claimed decomposition must retain the `s=0` multiplicity
six stratum. A generic minor, this rank formula, or the top-three membership
rows alone is not that certificate.

Scope is only this repeated-root profile on the selected carrier. No source
transfer, universal chart claim, W16 closure, or JC2 conclusion follows.
