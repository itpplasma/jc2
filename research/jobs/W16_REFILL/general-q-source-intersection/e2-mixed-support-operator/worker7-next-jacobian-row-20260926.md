# e=2 mixed-support profile: next exact-J row

Disposition: **precise block at the next same-array elimination step**. This
advances one coefficient beyond the first lower row for the single candidate
chart `q=2,e=2,beta=w`. All statements are conditional on that chart being
admitted; no admission, q=1 transfer, or W16 exclusion is claimed.

Keep `x=u^(-2)`, `y=u^4 c-u^3`, and the unchanged source pair
`P=sum_j f_j(x)y^j`, `Q=sum_j g_j(x)y^j`. Its literal rows are

```text
A_l = sum_(j=l)^D binom(j,l) f_j(u^(-2)) (-u^(-1))^(j-l) u^(4j),
B_l = sum_(j=l)^E binom(j,l) g_j(u^(-2)) (-u^(-1))^(j-l) u^(4j),
```

with every `A_l,B_l` in `C[u]`. In particular, the newly involved rows are
not extra free chart polynomials:

```text
A_(D-2) = u^(4D-8) f_(D-2)(u^(-2))
          -(D-1)u^(4D-5) f_(D-1)(u^(-2))
          + binom(D,2)u^(4D-2) f_D(u^(-2)),
```
and `B_(E-2)` is the same expression with `D,f` replaced by `E,g`.

Since `J_(u,c)=-2*kappa*u` has no positive powers of `c`, its coefficient
of `c^(D+E-3)` vanishes when `D+E-3>0`. Expanding the actual determinant
`A_u B_c-A_c B_u` gives

```text
(E-2) A_D' B_(E-2) - D A_D B_(E-2)'
+ (E-1) A_(D-1)' B_(E-1) - (D-1) A_(D-1) B_(E-1)'
+ E A_(D-2)' B_E - (D-2) A_(D-2) B_E' = 0.
```

Terms with an index below zero are absent; in low-degree boundary cases use
the direct determinant expansion. This row genuinely couples the second-lower
source rows to both top rows and to the first-lower rows, which remain subject
to the preceding `c^(D+E-2)` equation. The top rows still obey
`A_D=alpha*S^h`, `B_E=gamma*S^k` with `D=m*h`, `E=m*k`, `gcd(h,k)=1`, and
`S` supported on even powers. These facts alone do not eliminate the new
row: the literal formulas leave `f_(D-2),g_(E-2)` available subject to all
lower membership rows, and no divisibility or rank argument here forces an
incompatibility.

The exact bottom endpoint also remains
`A_0' B_1-A_1 B_0'=-2*kappa*u`, `kappa!=0`; the intervening determinant
rows and every literal membership condition must hold for these same `f_j,g_j`.
I have neither derived a contradiction from this coupled system nor produced
a full compatible source pair. The first unresolved issue after writing this
row is whether the second-lower rows, constrained by their shared source
coefficients and the later rows, can satisfy it together with the retained
first-lower and bottom rows. Thus this is a narrowed equation checkpoint, not
a solved profile.

Scope: only `q=2,e=2,beta=w` and the unchanged source pair. It does not
assert actual chart admission, exclude other profiles, or establish source
coverage.
