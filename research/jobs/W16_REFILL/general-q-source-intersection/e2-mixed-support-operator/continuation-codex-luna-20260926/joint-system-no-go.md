# e=2 mixed support: full-system checkpoint

Disposition: **precise no-go at the requested elimination step**. The exact
finite operator system is recorded below; it has not been eliminated to a
contradiction or solved by a compatible pair. All statements are conditional
on the same already admitted q>1 chart and keep its actual source arrays.

For each unchanged source output
`F(x,y)=sum_{j=0}^D f_j(x)y^j`, define

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^q)
                 (-beta(w))^(j-ell) w^((q+2)(D-j)).
```

The full chart-membership operator is the finite family
`deg H_(ell,F) <= (q+2)D`, `0<=ell<=D`; beta is the complete admitted
series/polynomial, with `b_2=0`. For the two actual source arrays P and Q,
write their chart pullbacks as `A=sum_i A_i(u)c^i` and
`B=sum_j B_j(u)c^j`. Their complete exact-Jacobian tower is

```text
sum_(i+j=t+1) (j A_i' B_j - i A_i B_j') = 0,                         t>=1,
A_0' B_1 - A_1 B_0' = -q*kappa*u,                                    t=0.
```

Here `A_l(1/w)=w^(-(q+2)deg_y(P)) H_(l,P)(w)` and likewise for Q, by the
definition of `H` as the cleared coefficient row. Thus these are equations on
the same two source arrays as every H row. In particular both endpoint rows
are retained; the lower endpoint is not replaced by a
constant-Jacobian equation in cover coordinates.

This gives an exact compression of the required finite system, but not an
elimination: the arrays `f_j(x)` and those of Q remain unrestricted subject
to all rows, and no rank, resultant, or invariant has been shown to exclude
their nonzero-Jacobian solutions. The parent `result.md` first-lower-row
formula is inconsistent with its displayed H definition: that definition
gives `H_(D-1,F)=w^(q+2) f_(D-1)(w^q)-D beta(w) f_D(w^q)`. This checkpoint
uses the H definition and the exact pulled-back determinant, and does not
rely on the conflicting first-row residue calculation. No q=1 recurrence is
imported. The requested contradiction or full compatible pair therefore
remains open.
