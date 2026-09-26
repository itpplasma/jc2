# d=4 repair test: the free eighth coefficient cannot repair the slice

26 September 2026. I tested the reviewed `d=4,h=2,k=3,a=0,b=1` control
with all its earlier coefficients retained, and released its still-free
coefficient `b_8`. The prescribed top coefficient fixes `a_8=rho^2`.
Already the power row `g_8=0` has no polynomial `b_8`; hence the simultaneous
`g_8=0`, `J[t^7]=0` system has no repair on this fixed slice. This is a
parameter-slice certificate, not a universal implication for the [3,1] branch.

## Exact slice and earlier parameters

Use the notation of `support-cut-continuation-20260925/result.md`:

```text
c=-3s^2+2s+2, rho=s^6(s-1)^2,
A=-s^13+u*s+v,
U=(-2A+(2/7)(s+1)A')/c, V=U-A'/7,
chi=s+s^3*t, y=s^2*t, L=chi*(1-y+y^2-y^3+y^4-y^5).
```

The earlier power/J rows through `n=7` and polynomiality of `U,V` impose
`c | -2A+(2/7)(s+1)A'`. In the two-dimensional earlier family `(u,v)`, exact
remainder reduction by `c` gives the unique solution

```text
u=-10571456/531441, v=-45371264/3720087.
```

I retain that solution, so `U,V` are the polynomials in the cited control.
The other coefficients remain exactly those of that control, including the
literal endpoint data and `c2=-s-3 != 0`. The full polynomials are now

```text
P=L+(A+s^13)t^6+U*t^7+rho^2*t^8,
Q=L+1+t+(A+s^13)t^6+V*t^7+b_8(s)t^8+rho^3*t^12.
```

Here `a_8` is not free: it is the prescribed leading coefficient `rho^2`.
`b_8` is free subject to being a polynomial and to the literal `H_j^Q` rows.
For this coefficient, the `H` row gives `deg b_8 <= q+2*8=28`; the other
membership rows and all endpoint identities are inherited from the checked
control, and adding a legal pure term `b_8(s)t^8` must still satisfy its own
membership rows. In particular, polynomiality is necessary regardless of
that additional degree bound.

## Coupled elimination and degenerate stratum

Let `F=2V-3s^2*rho^2`, the already checked `g_8` at `b_8=0`, and let `K` be
the already checked `J[t^7]` there. Direct coefficient extraction on these
same arrays gives the complete two-row system

```text
g_8 = F + 2(s+1)b_8 = 0,
J[t^7] = K + 8b_8 = 0.
```

Thus eliminating `b_8` gives the exact relation

```text
K - 4F/(s+1) = 0.
```

More strongly, `F(-1)=-100471778/3720087`, so `g_8=0` alone would require
`b_8=-F/(2(s+1))`, which has a pole at `s=-1`. No polynomial `b_8` exists;
therefore neither the full membership system nor the second row can repair
this fixed slice. The simultaneous-row eliminated relation is recorded above
to show exactly how the two failures couple, but the stronger polynomiality
obstruction is sufficient here.

For completeness, if one temporarily releases both `a_8=x(s)` and
`b_8=y(s)`, their row coefficient matrix is

```text
[-3s^2, 2(s+1)]
[-8,       8   ],       determinant = 8c.
```

The Jacobian-degenerate stratum is `c(s)=0`; it cannot be discarded by
division. At a root `alpha` of `c`, the undivided rows require their two
right-hand sides to satisfy the left-null compatibility (equivalently the
determinant-combination equation) at `alpha`. This observation does not
produce a new solution or a universal exclusion. In the actual slice,
however, `x=a_8=rho^2` is fixed by the top profile, and the undivided power
row at `s=-1` already contradicts polynomial `b_8`; no division by `c` or
assumption about its roots occurs in that certificate.

## Scope and remaining bridge

This excludes only repairs of this particular finite control while its
earlier coefficients are held fixed. I did not eliminate the full finite
arrays with all lower coefficients varying, nor prove that their other
membership rows force the same specialization. Consequently this is not a
universal [3,1], `c2!=0` implication and does not advance W16 promotion. A
universal result would need to retain every lower coefficient as a parameter,
all ordinary/reversed power rows, every Jacobian row, the complete `H` rows,
and both endpoint identities in one elimination.

## Exact arithmetic check

`check_eliminant.py` reconstructs the same pair, verifies the earlier `u,v`
remainder condition, extracts the two rows with symbolic `b_8`, checks the
determinant and the pole value, and confirms the inherited literal membership
of the fixed terms. This check certifies the scoped slice calculation only.
