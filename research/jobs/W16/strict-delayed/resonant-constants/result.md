# Resonant constants when the leading coefficient is a pth power

## Result and scope

In the selected strict coefficient setup, if `A_0=U^p` in `C[s]`, then the exact homogeneous delayed recurrence has precisely the formal prefix

```text
ell(s,z(s,xi)) = c_1 xi + ... + c_(delta-1) xi^(delta-1) + O(xi^delta),
xi=z*A^(-1/p),  c_i in C.
```

There is no rationality obstruction on any of these constants: the formal `p`th root of `A` has coefficients in `C(s)[[z]]` because its constant term is the polynomial `U`, so changing from `xi` to `z` preserves rational coefficients. This classifies solutions of the delayed homogeneous equation only; it does not say every tuple extends to finite `A,B,G` satisfying the exact power and Jacobian identities.

A full polynomial control shows that the complete power identity and every literal membership row can allow an arbitrary value of a resonant constant. In that control the Jacobian is zero. Thus these constraints without the nonzero-Jacobian forcing do not eliminate the resonance. The compatibility of arbitrary resonant data with the forced nonzero-Jacobian row remains open.

## Formal classification

Use the same-pair notation and equation (2) from the strict-residual source, and suppose `delta>=2`. In the moving coordinate `xi=z*A^(-1/p)`, the vector field is

```text
V=(p-z*A_z/A) partial_s|_xi,
V(ell)=-h*kappa*z^delta*B^(h-1)/(A G).
```

The coefficient of `partial_s|_xi` is a unit with constant term `p`. At each order `r<delta`, comparison gives successively `c_r'=0`, since all earlier `c_i` are constants. Hence each `c_r` lies in `C`.

If `A_0=U^p`, then `A^{-1/p}` exists in `C(s)[[z]]` with leading coefficient `U^{-1}` (up to a constant choice of root). Therefore every prefix tuple above has rational `z`-coefficients. Conversely the moving-coordinate expansion uniquely determines these constants from any rational homogeneous prefix. The recurrence itself imposes no further condition on them. This conclusion concerns the delayed homogeneous rows; at order `delta`, the forced equation contributes a nonzero right side when `kappa!=0`.

## Full power and membership control

Take

```text
d=2, h=2, k=3, p=4, q=6, w=6, D=6, delta=3,
A_0=B_0=1,
P=t^4+eta,  Q=t^6+(3/2)*eta*t^2+1/2,  eta in C.
```

Here `A_0=1` is a fourth power. Direct expansion, with `z=t^(-1)`, gives the full identity

```text
Q^2-P^3 = t^6 G,
G=1-(3/4)*eta^2*z^2+(3/2)*eta*z^4+(1/4-eta^3)*z^6.
```

Thus `ell=log(G)-(3/2)log(A)` has `c_1=0` and `c_2=-(3/4)*eta^2`, because `A=1+eta*z^4` and `xi=z*A^(-1/4)=z+O(z^5)`. As `eta` ranges over `C`, `c_2` ranges over all of `C`. The full coefficient identity (2) holds at every order: all coefficients are independent of `s`, so its left side vanishes identically, and its right side vanishes for `kappa=0`. Thus the whole coefficient sequence is retained, not only the delayed rows.

For completeness every membership row is polynomial. For `P`, for each `0<=j<=4`,

```text
H_j(P;u)=(-1)^(4-j)*binom(4,j)*u^(8+j) + [j=0]*eta.
```

For `Q`, for each `0<=j<=6`,

```text
H_j(Q;u)=(-1)^(6-j)*binom(6,j)*u^(12+j)
          + [j<=2]*(-1)^(2-j)*binom(2,j)*(3/2)*eta*u^(4+j)
          + [j=0]/2.
```

Every term has a nonnegative integral power of `u`, so all rows hold, not merely a finite subset. The full power identity was checked above for this same pair.

The control has

```text
J_(s,t)(P,Q)=P_s Q_t-P_t Q_s=0.
```
It is not a Keller pair and does not satisfy the nonzero-constant-Jacobian premise. Its role is limited: exact power identity plus every membership row do not by themselves force this resonant constant to vanish.

## First gap and next discriminator

The first unresolved implication is extending or excluding the resonant formal prefix under the forced order-`delta` equation with `kappa!=0`, while retaining the finite degree bounds on the same `A,B,G`. The example does not address that forcing and cannot be promoted to a pair.

Next, fix `A_0=U^p` and a candidate tuple `(c_1,...,c_(delta-1))`; use formal inversion to compute all `z`-coefficients through the first power-identity truncation boundary `D+delta=p+q-1`, then impose the full polynomial supports of `A,B,G`, equation (1), equation (2) including the forced row, and every `H_j(P),H_j(Q)` row on the same coefficient array. The first incompatible coefficient or membership row would give a scoped no-go; a surviving finite array must still pass the full Jacobian before it can represent a Keller pair.

## Non-claims

No tuple other than the displayed family is asserted to extend to polynomial data. No nonzero-Jacobian pair is constructed or excluded. No universal strict-profile result, chart admission, `q>1` transfer, literal `C[P,Q]` integrality, or W16/JC2 conclusion is claimed.
