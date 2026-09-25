# Degree filtration: a scoped obstruction to associated-graded tail lifting

25 September 2026. Author proof only; no independent review is claimed. This
is a scoped no-go for the one-step associated-graded implication in the
selected `q=1, n=3, beta=s` carrier. It does not exclude a method that controls
every lower coefficient row, construct an exact Keller pair, establish actual
chart admission, or promote either W16 parent.

## First checkpoint

Set

```text
S = C[s,t],  T = C[u,c],  u=s^(-1),  c=s^3*t+s,
I = S intersect T = C[x0,x1,x2,x3],
x0=t, x1=s*t, x2=s^2*t, x3=s^3*t+s.
```

The reviewed intersection theorem gives `deg_t(F)=deg_c(F)` for every
nonzero `F in I`. The actual-source Jacobian transfer is exact:

```text
J_(c,u)(F(1/u,u^3*c-u^2),G(1/u,u^3*c-u^2))
    = u * J_(s,t)(F,G).
```

Thus the degree filtration `F_d I={F:deg_t(F)<=d}` is compatible with both
charts, and its chart expression has the same degree when filtered by `c`.
The first unresolved step is whether vanishing of the top graded determinant
row lifts to vanishing of the lower rows. The theorem below shows that it
does not lift automatically: cancellation at the top can leave a nonzero
Jacobian arbitrarily far down this filtration.

## Exact theorem

**Theorem (the common degree filtration is not a one-step Jacobian lifting
criterion).** For every integer `N>=2`, define

```text
Z = x2 = s^2*t,
P_N = Z^N + x0,
Q_N = Z^N + x1.
```

Then `P_N,Q_N` lie in the exact two-chart intersection `I`; both have
`t`-degree and chart `c`-degree `N`, and their principal symbols agree in
both chart filtrations. Their associated-graded Jacobian is zero, as is
required of the top row of any pair with constant source Jacobian. But the
exact source and chart Jacobians are

```text
J_(s,t)(P_N,Q_N)
    = N*s^(2N)*t^N - 2N*s^(2N-1)*t^N - t,

J_(c,u)(P_N(1/u,u^3*c-u^2),Q_N(1/u,u^3*c-u^2))
    = N*u*(1-2u)*(u*c-1)^N - u^3*(u*c-1).
```

The source Jacobian is nonconstant and has `t`-degree `N`; the chart
Jacobian has `c`-degree `N`. The top possible bracket degree is `2N-1`, so
the cancellation gap is `N-1` and is unbounded. Consequently, the
associated-graded equation `{in(P),in(Q)}=0` does not lift to the exact
constant-Jacobian equation, even with exact membership in both charts.

This is a no-go for deriving an all-degree tail criterion from the principal
symbol equation alone. Any valid criterion must control the lower Jacobian
rows on the same pair. The theorem does not rule out such an all-row
criterion.

### Proof

For `p,q>=0` with `p+q>=1`, the source bracket lowers the `t`-degree by at
most one. On leading terms it induces

```text
{a(s)*t^p,b(s)*t^q}_gr
    = (q*a'(s)*b(s) - p*a(s)*b'(s))*t^(p+q-1).
```

The degree-`d` leading coefficients in `I` are exactly the polynomials
`a(s)` with `deg_s(a)<=3d`: the chart coefficient of `c^d` is
`u^(3d)*a(1/u)`, and every monomial `s^j*t^d`, `0<=j<=3d`, is the leading
term of a product of `d` elements from `x0,x1,x2,x3`. Hence

```text
gr_F(I) = direct_sum_(d>=0) {a(s)*t^d : deg_s(a)<=3d}.
```

The induced graded bracket of the common symbol `in(Z)^N` with itself is
zero. This establishes the exact first graded checkpoint, not the lower rows.

For the exact calculation, direct differentiation gives

```text
{x0,x1}=-x0,   {x0,x2}=-2*x1,   {x1,x2}=-x2.
```

Therefore

```text
{Z^N+x0,Z^N+x1}
 = N*Z^(N-1)*{Z,x1} + N*Z^(N-1)*{x0,Z} + {x0,x1}
 = N*Z^N - 2*N*x1*Z^(N-1) - x0,
```

which is the displayed source Jacobian. On the chart, put `z=u*c-1`. Then
`x2=z`, `x1=u*z`, and `x0=u^2*z`, so the source Jacobian becomes
`N*(1-2*u)*z^N-u^2*z`. Multiplying by the exact chart determinant
`J_(c,u)(s,t)=u` gives the displayed chart formula. It is nonconstant for
every `N>=2`, since its terms of `t`-degree `N` have nonzero, distinct
`s`-powers. The degree gap is `2N-1-N=N-1`.

Both outputs are literal polynomials in the four generators of `I`. Their
top terms are `Z^N` in the source and `(u*c)^N` in the chart (equivalently,
the top homogeneous part of `(u*c-1)^N`), so the principal symbols coincide.
This completes the counterexample to one-step graded lifting. Since the
Jacobian is nonzero, `P_N,Q_N` are algebraically independent over `C`; write
`R_N=C[P_N,Q_N]` for their literal target subring. The retained valuation
`v_(s=0)(u)=-1` while `R_N subset S` has nonnegative valuation also shows
that `u` is not integral over `R_N`. These pairs are non-Keller controls,
not actual source pairs.

## Closest hostile control

The reviewed all-target-moment/arbitrary-jet family is a distinct control.
In the same selected carrier, put `z=1+s^2*t`, `v=z^2*(z-1)`,
`a0=-4/27`,

```text
S_m(z)=(3*z+1)/4 * sum_(i=0)^(m-1) (v/a0)^i,
P_m=(s^3*t+s)*(3*z-2),  Q_m=t*S_m(z).
```

It satisfies every membership row, while

```text
J_(s,t)(P_m,Q_m)=1-(m+1)*(v/a0)^m,
J_(c,u)(P_m(1/u,u^3*c-u^2),Q_m(1/u,u^3*c-u^2))
    =u*[1-(m+1)*(v(u*c)/a0)^m].
```

The full determinant is nonconstant, but the chart determinant agrees with
`u` to any prescribed finite `u`-order by taking `m` large. The retained
valuation shows `u` is not integral over its literal target ring. This
control rules out membership, boundary jets, and weakened finite-row tests as
integrality producers; it does not satisfy the exact constant-Jacobian
hypothesis. The new `P_N,Q_N` control addresses a different failure: even
the top row of the common `t`/`c` degree filtration can cancel while a lower
exact determinant row survives.

## Graph dependencies and source scope

- `W16_Q1_TWO_CHART_INTERSECTION` is `INDEPENDENT-PASS-WITH-SCOPE` for the
  exact same-field intersection and source/chart Jacobian transfer used
  above. Its selected target-relative conclusions remain conditional on the
  actual `q=1, n=3, beta=s` admission.
- `W16_GENERAL_N_EXACT_J_REDUCTION` is `INDEPENDENT-PASS-WITH-SCOPE` only for its stated
  same-field `q=1` scope. Exact Jacobian and intersection membership force
  common-power leading forms and legal divisible-degree shears; the remaining
  coprime nondividing key form is not excluded. Evidence: `research/jobs/W16/chart-coverage/general-n/result.md`
  and `research/jobs/W16/chart-coverage/general-n/review-independent-luna/review.md`.
- `W16_ALL_CHARTS_NORMALIZATION_IDENTITY` is `INDEPENDENT-PASS-WITH-SCOPE` and
  says that, for an actual source and
  its reviewed common Kummer normalization, simultaneous source-polynomial
  membership in all actual charts is exactly `A=\bar R^K`, the integral
  closure of literal `R=C[P,Q]` in the source field `K`. It gives `A` rather
  than `S`; the source coordinate `x` has a pole `t_i^(-L)` on every admitted
  chart. Thus all-chart regularity alone does not imply `A=S`, source
  finiteness, or reciprocal integrality. Evidence: `research/jobs/W16/inverse-consumer/multichart-gluing-20260925/result.md`
  and `research/jobs/W16/inverse-consumer/multichart-gluing-20260925/review-independent-luna-low/review.md`.
- `W16_INTRINSIC_INTERSECTION_SYZYGIES_NOGO` records that the selected
  presentation syzygies reproduce the full Jacobian rows but add no
  independent cross-tail equation. `W16_RESULTANT_FIXED_PREFIX_NOGO` and
  `W16_RESULTANT_DIRECT_MONICITY_NOGO` separately retire fixed-prefix and
  direct-eliminant shortcuts. This packet supplies the explicit
  degree-filtration cancellation above; it does not replace the full
  same-pair coefficient system. Evidence: `research/jobs/W16/all-row-algebra/intersection-syzygies/result.md`,
  `research/jobs/W16/all-row-algebra/resultant-integrality/result.md`, and
  `research/coord-20260924/queue/w16/two-chart-algebra-pilot/result.md`.
- The exact source ring is `S=C[s,t]`; `T=C[u,c]` is the second chart ring in
  the same field for this `q=1` carrier; the target subring is
  `R=C[P,Q]`. None is identified with another. The calculations are
  conditional on this selected carrier. Actual chart admission, other
  `q,e,beta` cases, and transfer to `q>1` (where only `u^q=1/x` is in the
  source field) are separate. The all-chart statement above is used only at
  its reviewed actual-source scope.

## Disposition

Scoped no-go/control: the common source/chart degree filtration is exact and
useful for extracting leading forms, but its principal-symbol equation does
not carry an automatic tail lift. The first failed implication is
`{in(P),in(Q)}_gr=0` => `J(P,Q)` is constant; the family `P_N,Q_N` disproves
that implication with unbounded cancellation depth while satisfying both
chart memberships. A proof still needs a theorem controlling every lower
coefficient of the exact Jacobian and the same-pair membership rows, or a
different all-order invariant. No finite prefix is proposed as a substitute.
