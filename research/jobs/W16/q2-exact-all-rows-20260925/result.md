# Exact q=2, e=1, beta=w^2 profile: all-row obstruction

25 September 2026. Conditional exact exclusion for one admitted chart and one
terminal source-degree profile. This is not an actual-source admission theorem
or a W16/JC2 closure.

## Scope and admission boundary

The candidate scalar tuple is

```text
q=2, e=1, n=3, beta(w)=w^2,
d=3, R=3, h=2, k=3,
deg_y(P)=6, deg_y(Q)=9,
lc_y(P)=alpha*rho(X)^2, lc_y(Q)=gamma*rho(X)^3,
deg(rho)=3, alpha*gamma != 0.
```

It passes the previously checked scalar restrictions: `b_e=b_1=0`, the
interior support contains `b_2!=0`, the stabilizer gcd is `g=1`,
`qR=6<=nd=9`, and the two off-residue bounds are `14<=18` and `20<=27`.
Those checks do **not** establish an actual admitted chart. The conditional
statement below applies only if one unchanged noninvertible polynomial Keller
pair has an actual missing prime whose admitted chart is exactly
`x=w^2`, `c=w^3*y+w^2`, under the BGV source hypotheses: the corresponding
`V=X union M` is connected, affine, normal, `M_red=A^1`, and the reviewed
Kummer chart theorem supplies the whole retained chart. No such source or
chart realization is constructed here.

Throughout, the source and cover fields remain distinct:
`C(w^2,y) subsetneq C(w,y)` and `u=w^{-1}` is not declared a source
coordinate. All calculations use the actual pullback of source polynomials.

## Complete source/chart membership rows

Write the unchanged source polynomials as

```text
P(X,Y)=sum_(j=0)^6 p_j(X)Y^j,
Q(X,Y)=sum_(j=0)^9 q_j(X)Y^j.
```

For any `F=sum_(j=0)^D f_j(X)Y^j`, its chart pullback is

```text
F(w^2, w^(-3)(c-w^2))
 = sum_(ell=0)^D c^ell * w^(-3D) H_(ell,F)(w),
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^2)
                  (-w^2)^(j-ell) w^(3*(D-j)).
```

Thus the **complete** exact predicates are

```text
H_(ell,P)=sum_(j=ell)^6 binom(j,ell)(-1)^(j-ell)
                 p_j(w^2) w^(18-j-2*ell),  deg_w H_(ell,P)<=18,
                 ell=0,...,6;
H_(ell,Q)=sum_(j=ell)^9 binom(j,ell)(-1)^(j-ell)
                 q_j(w^2) w^(27-j-2*ell),  deg_w H_(ell,Q)<=27,
                 ell=0,...,9.
```

A zero row is allowed. These all-row bounds are necessary and sufficient for
both pullbacks to lie in `C[u,c]` while descending from the source ring. They
are not replaced by `T intersect K_source`, nor by stabilizer invariance.

### Equivalent weight-by-weight form

For `F=sum c_(a,j) X^a Y^j` and each integer weight `nu`, define

```text
C_(nu,F)(z)=sum_(2a-j=nu) c_(a,j) z^j.
```

In the pullback, the contribution of weight `nu` to the coefficient of
`c^ell` is

```text
[w^(nu-2*ell)] * sum_(2a-j=nu) c_(a,j) binom(j,ell)(-1)^(j-ell)
 = [z^ell] C_(nu,F)(z-1).
```

Different weights give different powers of `w` in each fixed `ell` row, so
there is no cancellation between them. The degree bound on `H_(ell,F)` says
that every coefficient with `nu-2*ell>0` vanishes. Equivalently, for every
positive `nu`,

```text
(z+1)^ceil(nu/2) divides C_(nu,F)(z).                 (W_nu)
```

This is an exact reformulation of all rows, not a truncation: `ell=0,...,
ceil(nu/2)-1` are precisely the required vanishing Taylor coefficients of
`C_(nu,F)(z-1)`. If there is no monomial of weight `nu`, the polynomial is
zero and the condition is vacuous.

## Contradiction for the fixed profile

For `Q`, the terminal leading form has degree `9` in `X` and degree `9` in
`Y`; hence the coefficient

```text
c_(9,9) = [X^9]q_9(X) = gamma * lc(rho)^3 != 0.
```

It contributes to weight `nu=2*9-9=9`. Since `deg_Y(Q)=9`, every monomial
in `C_(9,Q)` has odd `Y`-degree `j in {1,3,5,7,9}`. Therefore `C_(9,Q)` is
an odd polynomial of degree at most `9`, and its coefficient of `z^9` is
nonzero.

The exact source/chart membership rows require `(W_9)`, namely
`(z+1)^5 | C_(9,Q)(z)`. Oddness then forces a zero of multiplicity at least
`5` at `z=+1` as well: `C(-z)=-C(z)`. Thus `(z^2-1)^5` divides
`C_(9,Q)`. A nonzero polynomial with this divisor has degree at least `10`,
contradicting `deg C_(9,Q)<=9` and `c_(9,9)!=0`.

Consequently no polynomial `Q` with the stipulated leading form and
`Y`-degree can satisfy all exact q=2 chart membership rows. This already
excludes the entire fixed profile conditionally on actual chart admission;
there is no need for a finite CAS calculation or a source-coordinate change.
It does not exclude profiles with other `beta`, other `q,e`, or higher
`Y`-degrees, and it does not show the candidate scalar tuple is realized by
an actual source.

## Same-pair exact Jacobian system

For completeness, the source Jacobian is imposed on these same coefficient
arrays, not on a chart surrogate. For every `m=0,...,14`,

```text
J_m(X)=sum_(r+s=m+1) (s*p_r'(X)*q_s(X)-r*p_r(X)*q_s'(X)),
J_0(X)=kappa in C*,       J_m(X)=0 for 1<=m<=14.
```

These are exactly all coefficients of `Y^m` in
`P_X Q_Y-P_Y Q_X=kappa`; the chart pullback is then
`Jac_(u,c)=-2*kappa` because `e=1`. The top row `m=14` is
`9*p_6'*q_9-6*p_6*q_9'=0`, satisfied by the common-power leading forms.
The next row, included to make the same-array coupling explicit, is

```text
m=13:
8*p_6'*q_8 + 9*p_5'*q_9 - 6*p_6*q_8' - 5*p_5*q_9' = 0.
```

The exact system above is the full Jacobian condition. The membership
contradiction occurs before any choice of its lower coefficients, so no
solution of the full conjunction can exist; this does not use or import a
q=1 recurrence.

## Conclusion and exact scope

The fixed scalar terminal profile `(2,1,3,3,2,3,w^2)` is impossible **if**
it is supplied by an actual admitted chart of one original Keller source.
The decisive implication uses all q>1 source-intersection rows for `Q`,
not merely the scalar degree inequalities. It preserves `K_source != K_cover`
and does not identify `u` with a source coordinate. Actual BGV source
hypotheses and the existence of such a chart remain a separate admission
question. No graph, queue, PLAN, or evidence status is changed.
