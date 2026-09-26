# Nonconstant common factor: low-beta profile (2,3)

25 September 2026. Scoped exact-J obstruction extending the reviewed
constant-common-factor result. It is conditional on the fixed q=1 chart
class and does not select a chart for every source.

## Theorem and scope

Let

```text
S=C[s,t], T=C[u,c], u=s^(-1), c=s^3*t+beta(s),
beta(s)=s+lambda*s^2, lambda in C*, I=S intersect T.
```
Suppose `P,Q in I` have exact `t`-degrees 2 and 3 and
`J_(s,t)(P,Q)=kappa in C*`. The reviewed exact-J leading-form reduction
first gives, with independent scalars `alpha,delta in C*`,

```text
P = a(s)*t^2 + b(s)*t + c0(s),   Q = d(s)*t^3 + e(s)*t^2 + f(s)*t + g(s),
a(s)=alpha*r(s)^2,               d(s)=delta*r(s)^3,
deg_s(r)<=3.
```
No equality of the raw leading coefficients `a` and `d` is assumed. The
nonconstant case is impossible: if `r` is nonconstant, then no such pair can
have `kappa!=0`. Together with the reviewed constant-`r` theorem, this
excludes the entire common-leading-factor `(2,3)` profile for every
`lambda!=0` in this fixed class.

The theorem is conditional on `q=1,n=3`, source/chart membership, and the
specified degrees. It neither proves actual chart admission for a
hypothetical source nor implies W16 or JC2.

## Exact membership and Jacobian rows

For `F=sum_(j=0)^m f_j(s)t^j`, the chart substitution
`t=s^(-3)(c-beta(s))` gives the exact criterion

```text
H_(ell,F)=sum_(j=ell)^m binom(j,ell)*f_j(s)*(-beta(s))^(j-ell)*s^(3*(m-j)),
deg_s(H_(ell,F))<=3*m for every 0<=ell<=m.
```
For this same pair all seven rows are retained:

```text
P: H_2=a,  H_1=s^3*b-2*beta*a,
   H_0=s^6*c0-s^3*beta*b+beta^2*a,                  each degree <= 6;
Q: H_3=d,  H_2=s^3*e-3*beta*d,
   H_1=s^6*f-2*s^3*beta*e+3*beta^2*d,
   H_0=s^9*g-s^6*beta*f+s^3*beta^2*e-beta^3*d,    each degree <= 9.
```
These are the full coefficientwise `S intersect T` conditions, not a
prefix. In particular, chart membership and the leading-coefficient
identity for `I` give `deg_s(r)<=3`.

With `{F,G}=F_s*G_t-F_t*G_s`, the complete Jacobian equation has rows

```text
t^4: 3*a'*d-2*a*d' = 0;
t^3: 2*a'*e+3*d*b'-2*a*e'-b*d' = 0;
t^2: a'*f+2*b'*e+3*d*c0'-2*a*f'-b*e' = 0;
t^1: b'*f+2*e*c0'-2*a*g'-b*f' = 0;
t^0: c0'*f-b*g' = kappa.
```
All identities are exact polynomial identities in `s`.

## Exact coefficient envelopes: the bounded checkpoint

The full membership rows give finite coefficient bounds in each possible
nonconstant degree `m=deg_s(r)`. Using `deg(beta)=2`, the P `H_1` row gives
`deg(b)<=max(3,2*m-1)`. The `t^3` first integral then bounds `e`; P `H_0`
bounds `c0`; Q `H_1` bounds `f`; and Q `H_0` bounds `g`. The resulting
safe envelopes are

```text
m=1: (deg b,deg e,deg c0,deg f,deg g) <= (3,4,2,3,2),
m=2: (deg b,deg e,deg c0,deg f,deg g) <= (3,5,2,4,3),
m=3: (deg b,deg e,deg c0,deg f,deg g) <= (5,8,4,7,6).
```

For example, these follow successively from
`deg(e)<=max(m+deg(b),2*m)`,
`deg(c0)<=max(0,deg(b)-1,2*m-2)`,
`deg(f)<=max(3,deg(e)-1,3*m-2)`, and
`deg(g)<=max(0,deg(f)-1,deg(e)-2,3*m-3)`. They are exact envelopes, not
a truncation of the equations: the seven H rows and all five Jacobian rows
above remain imposed. The root-order argument below symbolically closes all
three bounded strata: `m=1` has a simple root; for `m=2`, only a double root
can pass the `t^2` local test and it fails the `t^1` identity; for `m=3`, a
simple or triple root is unavoidable and fails the local test. No CAS cutoff
or bounded numerical search is used.

## Proof for nonconstant `r`

Scale the outputs by `alpha^(-1)` and `delta^(-1)`; this preserves `I`,
the degree profile, and nonvanishing of the constant Jacobian. Rename the
coefficients, so `a=r^2` and `d=r^3`. The `t^3` row gives

```text
(3*b/r-2*e/r^2)'=0,
3*r*b-2*e=C1*r^2,
e=(3/2)*r*b+E*r^2,                              C1,E in C.
```
The derivative is taken in `C(s)`; characteristic zero makes its kernel
exactly `C`. Replace `Q` by `Q-E*P`. This determinant-one target shear
preserves `C[P,Q]`, `I`, both `t`-degrees, and the exact Jacobian. Thus we
may assume `e=(3/2)*r*b` while keeping the same fixed source and chart.

The `t^2` row now is

```text
2*r*r'*f-2*r^2*f' +(3/2)*(r*b*b'-r'*b^2)+3*r^3*c0'=0.
```
Put `v=b/r` in `C(s)`. Dividing this exact identity by `r^3` and integrating
in `C(s)` gives

```text
-2*(f/r)' +(3/2)*v*v' +3*c0'=0,
f/r=(3/8)*v^2+(3/2)*c0+C2,                       C2 in C.
```

Let `sigma` be any root of the nonconstant `r`, of multiplicity `ell`.
First `b(sigma)=0`: if `b(sigma)!=0`, in the `t^2` row the term
`-(3/2)r'*b^2` has order `ell-1` at `sigma`, while every other term has
order at least `ell`, a contradiction. The `t^0` row therefore gives
`kappa=c0'(sigma)f(sigma)`, so `f(sigma)!=0`.

The case `b identically 0` is already impossible: then the `t^2` row's
`2*r*r'*f-2*r^2*f'` term has leading order `2*ell-1` with nonzero
coefficient `2*ell*R^2*F`, while `3*r^3*c0'` has order at least `3*ell`.
Thus `b` is nonzero, and its local order `k` below is finite.

Write locally, with `x=s-sigma`,

```text
r=R*x^ell+O(x^(ell+1)),  b=B*x^k+O(x^(k+1)),
f=F+O(x),
```
where `R,B,F` are nonzero and `k>=1`. In the `t^2` row the first two
terms have lowest term
`2*ell*R^2*F*x^(2*ell-1)`. The grouped `b` terms have lowest term
`(3/2)*R*B^2*(k-ell)*x^(ell+2*k-1)` when `k!=ell`; the final
`3*r^3*c0'` term has order at least `3*ell`. The lower order terms can
cancel only if `2*k=ell`. If `k=ell`, the grouped `b` term starts later and
the nonzero `f` term is uncancelled. Thus every root must have even
multiplicity `ell=2*k`, with `b` vanishing to order `k=ell/2` there. This
argument allows arbitrary root multiplicity; the source membership bound
`deg(r)<=3` specializes it to multiplicity 2 and leaves only

```text
r=R*(s-sigma)^2,   b=(s-sigma)*B(s),   B(sigma)!=0.
```

It remains to rule out this local pattern. The exact `t^1` row, using
`e=(3/2)rb`, becomes

```text
b'*f-b*f' +3*r*b*c0'-2*r^2*g'=0.
```
Set `w=f/r=(3/8)v^2+(3/2)c0+C2`. Dividing by `r^2` yields

```text
v'*w-v*w'+3*v*c0'-2*g'=0,
2*g'=W',   W=-(1/8)*v^3+((3/2)*c0+C2)*v.
```
At any root, `v=b/r` has a pole of order `k=ell/2>=1`. Since `c0` is a
polynomial, the second term of `W` has pole order at most `k`, while
`-v^3/8` has a nonzero pole of order `3*k`. Hence `W'` has a pole of order
`3*k+1`. But `g'` is polynomial. This contradicts the exact `t^1` row,
for arbitrary multiplicity and without a degree cutoff. Therefore every
nonconstant `r` is excluded.

The proof uses the exact leading coefficient bound from `I` to identify the
common factor, and the full same-pair membership hypothesis. After listing
all seven membership rows, the pole contradiction needs only polynomiality
of the coefficient functions; the `deg_s(r)<=3` bound merely identifies
the sole source-admissible root pattern. No omitted row or finite
truncation is used to produce a candidate. The lambda terms are not
normalized away: the argument does not need their values after exact
membership is imposed.

## Comparison and first checkpoint

The previously reviewed constant-`r` result uses the low-beta `H_0(P)` end
rows, `t^2` Jacobian row, and the final `t^0` row to force a contradiction.
The nonconstant proof starts with the exact general leading form
`(alpha*r^2,delta*r^3)` and never identifies these raw coefficients. Its
first checkpoint is the `t^3` first integral, followed by the local
multiplicity test at a root of `r`; arbitrary multiplicity is then destroyed
by the exact `t^1` row. Under the source bound `deg(r)<=3`, the only local
pattern to inspect is the double-root/simple-zero one.

The closest hostile controls remain outside this exact nonzero-J system.
The reviewed `beta=s` arbitrary-jet polynomial family satisfies the complete
intersection membership and matches any fixed finite boundary-Jacobian
prefix, but its full source Jacobian is nonconstant. The strict-delay
`beta=s` controls satisfy the full power and membership rows with
`kappa=0`. The rational retained-pole model has nonzero constant Jacobian
but fails source membership on a retained curve. None is a counterexample
or a formal survivor of the fixed low-beta hypotheses.

**Decisive falsifier:** a pair in this fixed carrier with degrees `(2,3)`,
all seven displayed membership rows, and `kappa!=0` would refute the result.
The exact rows force any nonconstant common factor into the double-root /
simple-zero pattern above, after which the `t^1` identity would have to
make a polynomial equal a rational function with a fourth-order pole.

## Nonclaims

No other degree profile, higher beta term, `q>1` extension, universal chart
selector, actual source construction, literal-target integrality result,
W16 closure, or JC2 proof is established. This is a fixed-profile exact
obstruction only; no finite-row conclusion is extrapolated to arbitrary
degrees.
