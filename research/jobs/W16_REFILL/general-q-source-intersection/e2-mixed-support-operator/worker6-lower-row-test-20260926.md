# e=2 lower-row discriminator: exact equations, still open

Disposition: **precise block**. I tested the first lower exact-J row against
the literal source-membership rows on one fixed surviving chart profile. These
necessary equations do not yet eliminate the same-source arrays.

## Fixed chart and unchanged source pair

Use the candidate actual chart data

```text
q=2, e=2, n=4, beta(w)=w,
x=w^2=u^(-2), y=w^(-4)(c-w)=u^4 c-u^3, u=w^(-1).
```

This is a beta profile satisfying the reviewed necessary conditions: `b_e=b_2=0`,
`b_1 != 0`, and the nonzero interior condition holds. Keep a single unchanged
source pair `P=sum_j f_j(x)y^j`, `Q=sum_j g_j(x)y^j` throughout; no residue-specific
arrays are introduced. Write `D=deg_y(P)`, `E=deg_y(Q)`, and
`P(lambda)=sum_l A_l(u)c^l`, `Q(lambda)=sum_l B_l(u)c^l`. The literal rows are

```text
A_l(u) = sum_(j=l)^D binom(j,l) f_j(u^(-2)) (-u^(-1))^(j-l) u^(4j),
B_l(u) = sum_(j=l)^E binom(j,l) g_j(u^(-2)) (-u^(-1))^(j-l) u^(4j),
```

and every displayed `A_l,B_l` must lie in `C[u]`. Equivalently, in `w` the normalized coefficient rows are exactly
`H_(l,F)` with `beta=w`, `n=4`; the chart coefficients above equal
`u^(4D) H_(l,P)(1/u)` and `u^(4E) H_(l,Q)(1/u)`. The factor `u^(-1)` comes from `beta`; negative powers must cancel within
each one source polynomial's row before the result lies in `C[u]`.

The top exact-J row already established in the continuation gives

```text
E A_D' B_E - D A_D B_E' = 0,
A_D = alpha S^h,  B_E = gamma S^k,
D=m h, E=m k, gcd(h,k)=1,
supp(S) contained in one residue class 2m mod 2 (so S has even powers).
```

Here `m=gcd(D,E)`; it is not the chart exponent `e=2`.

## First lower exact-J row

The chart determinant is `J_(u,c)=-2 kappa u`. Its coefficient of `c^(D+E-2)`,
which is zero because `D+E-2>0`, is the first lower row:

```text
E A_(D-1)' B_E - (D-1) A_(D-1) B_E'
+ (E-1) A_D' B_(E-1) - D A_D B_(E-1)' = 0.
```

All four coefficient functions here come from the two literal rows above,
using the same `f_j,g_j`. Substituting the top powers reduces this to one
bilinear differential constraint on `A_(D-1),B_(E-1)` and `S`; it does not
separate beta residue classes or yield an immediate contradiction. The next
Jacobian row has additional lower coefficients, so this first row alone cannot
close the system.

The constant-in-`c` determinant row must also satisfy

```text
A_0' B_1 - A_1 B_0' = -2 kappa u.
```

I have not proved that the literal rows force either a contradiction with this
bottom row or a compatible full array. The hostile falsifier remains: replacing
the single `f_j,g_j` by independent arrays for different beta residues would
manufacture freedom and invalidate any claimed obstruction. Exceptional cases
are not removed: this chart is only a candidate admitted profile; actual
admission is open, and no assertion is made for other q or beta profiles.

Consumer: `W16_SCOPE_ASSEMBLY`. Scope: one unchanged e=2 pair on the specific
`q=2, beta=w` candidate chart. Suffix: `worker6-lower-row-test-20260926`.
