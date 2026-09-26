# Leading-coefficient constraint for the actual collision pencil

**Result:** source-level narrowing; no promotion. 26 September 2026.
Consumer: `W16_SCOPE_ASSEMBLY`.

## Fixed hypotheses

Keep the same arbitrary, unchanged pair `P,Q in C[x,y]` with
`J=P_x Q_y-P_y Q_x=kappa in C*`. Put `c=x`; assume
`m=deg_y(P)>=1` and `n=deg_y(Q)>=1`. Write

```
P(c,y)=a(c)y^m + lower y-degree terms,
Q(c,y)=b(c)y^n + lower y-degree terms.
```

The exceptional set for the collision-pencil norm criterion is the actual
`Sigma=V(a*b)`. No covering field, alternate source, or truncated coefficient
array is used.

## Exact leading-coefficient constraint

The coefficient of `y^(m+n-1)` in `P_x Q_y-P_y Q_x` is

```
n*a'(c)*b(c) - m*a(c)*b'(c).
```

All other terms have lower `y`-degree, while `J=kappa` has no positive
`y`-degree terms. Therefore
`n*a'b-mab'=0`, equivalently `(a^n/b^m)'=0` in `C(c)`. Since the
characteristic is zero, `a^n=lambda*b^m` for some `lambda in C*`.

Let `d=gcd(m,n)`, `m=d*m0`, `n=d*n0`, with `gcd(m0,n0)=1`. For each
irreducible factor `rho` in `C[c]`, this identity gives
`n0*ord_rho(a)=m0*ord_rho(b)`. Coprimality implies that `m0` divides
`ord_rho(a)` and `n0` divides `ord_rho(b)`, with a common quotient.
Collecting these quotients yields a polynomial `r(c)` and constants
`alpha,beta in C*` such that

```
a=alpha*r^m0,        b=beta*r^n0.
```

Consequently `Sigma=V(r)`. At a zero `c0` of `r` of multiplicity `e`,
the leading coefficients vanish to orders `m0*e` and `n0*e` respectively.
This pins down the exceptional parameter set for the actual pair, but does
not determine the lower coefficients or the saturated endpoints there.

## Consequence away from Sigma and surviving gap

For the off-diagonal pencil
`D=Spec C[c,s,t]/(p,q)`, where `p=(P(c,s)-P(c,t))/(s-t)` and
`q=(Q(c,s)-Q(c,t))/(s-t)`, the exact nonzero Jacobian makes `s-t` a unit
on `D`. The existing norm criterion applies on `A1\Sigma`: any point of
the saturated projective closure at infinity over a parameter there must
have both `s,t` escape with equal pole order, and the ratio of their leading
terms lies in `mu_d\{1}`. Thus when `gcd(m,n)=1`, there are no such endpoints;
the pencil is proper over `A1\Sigma`.

If `r` is constant, `Sigma` is empty and the same criterion makes the
whole pencil proper. In that case, if `D` is nonempty, it is finite flat
over `C[c]` with positive even rank. Properness then supplies no empty
fiber. Whether `D` is empty, or whether exceptional endpoints over roots
of `r` force the generic rank to vanish, remains unresolved.

## Exact falsifier and next test

This does not infer injectivity from generic immersion or from a finite
collision search. The outstanding falsifier is the full saturated closure
over each actual root of `r`: lower terms may cancel the leading terms, and
all branches there must be retained. The next test is to use the full
same-pair coefficient arrays at each such `c0` to constrain those endpoints
and the generic separation determinant, then separately prove rank zero
(or exhibit a genuinely empty fiber). The constant-norm degree-drop control
remains mandatory. No `q=1` to `q>1` or source-to-cover transfer is made.

This coefficient constraint is valid for the unchanged actual Keller pair;
it is only a narrowing and does not establish universal source admission,
literal-ring integrality, an injective line, or the Jacobian conjecture.
