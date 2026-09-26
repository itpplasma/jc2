# e=2 mixed support: top exact-J row narrowing

Disposition: **genuine narrowing; full requested elimination remains open**.
This uses the same source arrays and the exact chart determinant, with no
independent residue arrays and no q=1 recurrence.

Let `D=deg_y(P)` and `E=deg_y(Q)`. Their chart pullbacks have respective
`c`-degrees `D,E`, since the coefficient of `c^D` (respectively `c^E`) is
nonzero. Write these coefficients as `A_D(u)` and `B_E(u)`. The endpoint
membership rows give

```text
A_D(u) = u^((q+2)D) f_D(u^(-q)),
B_E(u) = u^((q+2)E) g_E(u^(-q)),
```

so every exponent in `A_D` is congruent to `2D mod q`, and every exponent
in `B_E` is congruent to `2E mod q`.

Both degrees are positive. If, for example, `D=0`, then `P=f(x)` and
`P_x Q_y=kappa` forces `f` to be linear with nonzero slope, while its chart
pullback contains the nonpolynomial term `u^(-q)`. This contradicts chart
membership. The case `E=0` makes the source Jacobian zero. In the highest
exact-J row,
`t=D+E-1`, only the pair `(i,j)=(D,E)` occurs. It yields

```text
E A_D' B_E - D A_D B_E' = 0,
```

and hence `A_D^E/B_E^D` is a nonzero constant. Put `g=gcd(D,E)`,
`D=g d`, `E=g e`, with `gcd(d,e)=1`. Unique factorization in `C[u]`
then gives nonzero constants `alpha,beta` and a polynomial `S(u)` such
that

```text
A_D = alpha S^d,      B_E = beta S^e.
```

Because `S^d` has support in one residue class modulo `q`, substitution
`u -> zeta*u` for a primitive q-th root `zeta` shows `S(zeta*u)/S(u)` is
constant: its d-th power is constant, and a rational function over `C`
whose d-th power is constant is itself constant. Thus `S` also has support
in one residue class, say `s mod q`. The two endpoint support conditions
give

```text
d*s == 2D == 2g*d (mod q),
e*s == 2E == 2g*e (mod q).
```

Since `gcd(d,e)=1`, these imply `s == 2g (mod q)`. Therefore both leading
chart coefficients are powers of a common polynomial supported in residue
`2g mod q`.

This is only the highest-row consequence. It is compatible with the
common-leading-factor shape already present in terminal-profile reductions;
it supplies no contradiction with the lower H rows or with the bottom
Jacobian equation `A_0' B_1-A_1 B_0'=-q*kappa*u`. I have not eliminated
those rows or produced a complete compatible source pair. The full
same-array joint-system next test remains open.
