# Independent audit: common degree filtration obstruction

25 September 2026. Review-only audit of the exact scoped no-go in
`../result.md`; no graph, queue, PLAN, or status change is proposed.

## Verdict

**PASS, with scope.** The two-chart memberships, principal symbols, exact
source and chart Jacobians, nonconstancy, and unbounded degree gap all check.
The example disproves only the inference from vanishing of the principal
Jacobian symbol to an exact constant Jacobian, even for a pair in the exact
intersection. It does not refute a criterion using all lower rows, and it is
not an actual Keller-source example.

## Independent reconstruction

In the selected same-field chart,

```text
S=C[s,t], T=C[u,c], u=s^(-1), c=s^3*t+s,
t=u^3*c-u^2=u^2*(u*c-1).
```
Writing `x0=t, x1=s*t, x2=s^2*t, x3=s^3*t+s`, direct substitution gives
`x0=u^3*c-u^2`, `x1=u^2*c-u`, `x2=u*c-1`, and `x3=c`. The frozen
`beta=s, n=3` intersection proof gives

```text
I=S intersect T=C[t,s*t,s^2*t,s^3*t+s].
```
Thus `Z=x2`, `P_N=Z^N+x0`, and `Q_N=Z^N+x1` are literally in both rings.
For `N>=2`, each has source `t`-degree `N` and chart `c`-degree `N`:
`Z^N` has leading terms `s^(2N)*t^N` and `u^N*c^N`, while the added terms
have degree one in the respective variables.

The exact graded pieces of the source degree filtration have leading terms
`a(s)*t^d` with `deg_s(a)<=3d`. The bound follows from the coefficient of
`c^d`; every `s^j*t^d`, `0<=j<=3d`, is realized as a leading term using the
four displayed generators (or their products), giving the reverse inclusion.
For this pair the principal symbols agree: in the source they are both
`s^(2N)*t^N`, and in the chart both are `u^N*c^N`. Their top Jacobian symbol
is therefore zero in each ambient associated-graded polynomial ring.

For `{F,G}=F_s*G_t-F_t*G_s`, direct differentiation gives

```text
{x0,x1}=-x0, {x0,x2}=-2*x1, {x1,x2}=-x2,
{P_N,Q_N}=N*Z^N-2N*x1*Z^(N-1)-x0
                =N*s^(2N)*t^N-2N*s^(2N-1)*t^N-t.
```
The coefficient of `t^N` is `N*s^(2N-1)*(s-2)`, which is nonzero; since
`N>=2`, the final `-t` cannot cancel it. The source Jacobian is nonconstant
and has `t`-degree exactly `N`.

Set `z=u*c-1`. The transition determinant in the stated order is
`J_(c,u)(s,t)=u`. Substitution into the source formula and the chain rule
therefore give

```text
J_(c,u)(P_N,Q_N)=N*u*(1-2u)*z^N-u^3*z.
```
Its `c^N` coefficient is `N*u^(N+1)*(1-2u)`, nonzero, so its chart degree
is also exactly `N`. For either bracket operator, the degree drops by at most one, so the maximum
possible source `t`-degree and chart `c`-degree are `2N-1`. The exact degrees
are `N` in both charts. Thus the gap is `N-1`, unbounded as `N` grows.

## Scope and precision

The failed implication is precisely

```text
{in(P),in(Q)}_gr=0  =>  J(P,Q) is constant.
```
The example has zero top row and a nonzero lower exact determinant row; its
full determinant is explicitly nonconstant. Thus it blocks an automatic
one-step principal-symbol/tail lift. It says nothing against an argument
that controls every lower coefficient row on the same pair, nor does it
supply a counterexample satisfying the exact Keller hypothesis. It also
establishes no actual chart admission and gives no conclusion for `q>1` or
W16/JC2.

Precision note: the symbol bracket used here is computed in the ambient
associated-graded polynomial ring. No Poisson-closure claim for all of
`gr_F(I)` is needed. Indeed, for example, `{x1,x3}=-2*s^3*t-s` is not in
`T`; the reviewed theorem concerns this pair's symbol cancellation, not an
internal Poisson algebra structure on the full intersection.

The separate “closest hostile control” paragraph in the subject packet is
not needed for this theorem and was not independently re-audited here. The
review verdict is limited to the principal-symbol cancellation family and
the cited exact intersection theorem.

## First checkpoint

Exact membership in `I` and the chart determinant transfer are verified;
there is no bad bridge within the stated no-go. The first invalid step is
the proposed automatic lift from the principal-symbol equation to the exact
constant-Jacobian equation, which this family directly falsifies.
