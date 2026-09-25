# All-row eliminant recurrence: scoped no-go for bounded coefficient tests

25 September 2026. This continues the frozen resultant calculation at
`research/lane-depth/W16/all-row-algebra/resultant-integrality/result.md`.
The claim remains restricted to the selected `q_chart=1, n=3, beta=s`
carrier and one fixed pair `P,Q in I=C[t,st,s^2*t,s^3*t+s]` with
`J_(s,t)(P,Q)=kappa in C*`. No actual-chart admission is asserted.

## Result

The complete coefficient comparison gives an exact recurrence for every
coefficient `d_i` of the primitive source-image equation `Phi`. Its first
nontrivial row is already forced by the zeroth exact-Jacobian row and yields
no additional divisibility beyond `g_Gamma | d_0`. The arbitrary-jet family
realizes arbitrarily long prefixes in which both the Jacobian rows agree
with a nonzero constant and the restrictions `d_i|_Gamma` vanish. Therefore
no criterion using a fixed finite prefix of those rows and coefficients
separates the selected exact-J class from that control. This does not rule
out a genuinely all-order/global invariant.

## Full coefficient recurrences

Write

```text
Phi(s,X,Y) = sum_(i=0)^n d_i(X,Y) s^i,
P(s,t) = sum_(a>=0) P_a(t) s^a,
Q(s,t) = sum_(b>=0) Q_b(t) s^b,
gamma(t) = (P_0(t),Q_0(t)).
```

For any polynomial `f(X,Y)`, put
`T_r(f)=[s^r] f(P(s,t),Q(s,t))`. Expanding the identity
`Phi(s,P,Q)=0` gives, for every `r>=0`,

```text
sum_(i=0)^min(r,n) T_(r-i)(d_i) = 0.                 (Phi-r)
```

In particular, `d_0(gamma)=0`; for `1<=r<=n`,
`d_r(gamma)=-sum_(i<r)T_(r-i)(d_i)`. For `r>n`, the same displayed
identity is the tail compatibility equation with no new `d_r`. These are
the complete coefficient rows along the retained source line; their higher
terms depend on the normal Taylor coefficients `P_a,Q_a` and derivatives
of the earlier `d_i`.

The full exact-Jacobian rows in the same `s` expansion are, for every
`N>=0`,

```text
sum_(a+b=N+1) (a P_a Q_b' - b P_a' Q_b) = kappa * [N=0]. (J-N)
```

Equivalently, if `P=sum_i p_i(s)t^i` and `Q=sum_j q_j(s)t^j`, every
`t`-coefficient row is

```text
sum_(i+j=N+1) (j p_i'(s)q_j(s)-i p_i(s)q_j'(s))
    = kappa * [N=0]  for every N>=0.
```

The two displays are coefficient expansions of the same full identity; no
truncation is made. Isolating the newest `s`-jet in `(J-N)` gives

```text
(N+1) det((P_(N+1),Q_(N+1)), gamma')
 + sum_(a,b>=1, a+b=N+1) (a P_a Q_b' - b P_a' Q_b)
 = kappa * [N=0].                                      (J-N')
```

Thus each new source jet enters through one scalar transverse equation.
Where `gamma'` is nonzero, this leaves one local formal component free;
global polynomial divisibility can still add constraints.

There is a useful exact cancellation at the first `Phi` row. Differentiating
`Phi(s,P,Q)=0` in `s` and `t`, then solving with `J_(s,t)=kappa`, gives

```text
d_0,X(gamma) = -Q_0' d_1(gamma)/kappa,
d_0,Y(gamma) =  P_0' d_1(gamma)/kappa.                (normal)
```

The `r=1` row of `(Phi-r)` is
`d_1(gamma)+grad(d_0)(gamma) dot (P_1,Q_1)=0`. Substitution of `(normal)`
reduces its left side to
`d_1(gamma) * (1-det((P_1,Q_1),gamma')/kappa)`, which is zero by `(J-0)`.
So this row supplies no new condition. If `d_0` vanishes to order at least
two along the reduced curve `Gamma`, `(normal)` forces `g_Gamma | d_1`;
this is conditional on that multiplicity and is not a uniform exclusion.

## Exact arbitrary-jet control of every bounded prefix

For `m>=2`, use the reviewed control in source coordinates:

```text
k = 1+s^2*t,   v(k)=k^2*(k-1),   a=-4/27,
p(k)=k*(3k-2),
S_m(k)=(3k+1)/4 * sum_(r=0)^(m-1) (v(k)/a)^r,
q_m(k)=(k-1)S_m(k),
P_m=s*p(k),   Q_m=t*S_m(k)=q_m(k)/s^2.
```

These are polynomials in `I`: `P_m=(s^3*t+s)(3s^2*t+1)` and
`Q_m=t*S_m(1+s^2*t)`. On `s=0` their retained-line map is
`gamma_m(t)=(0,t)`, so `g_Gamma=X` and the boundary Jacobian is `1`.
Their full determinant is

```text
J_(s,t)(P_m,Q_m) = 1-(m+1)*(v(k)/a)^m.
```

Since `v(1+s^2*t)` has `s`-order two, this is `1+O(s^(2m))`, but it is
nonconstant for every `m`. It therefore agrees with the exact nonzero
constant-J rows through every fixed order once `m` is large enough, while
remaining a non-Keller control.

The control's primitive `Phi_m` can be determined exactly. Set

```text
H_m(A,B) = primitive factor of Res_k(A-p(k), B-q_m(k)).
```

The degree of `q_m` is `D=3m-1`. Also `q_m(0)=-1/4` and
`q_m(2/3)=-m/4`; these differ for `m>=2`, whereas `p(0)=p(2/3)=0`.
Because `[C(k):C(p)]=2`, this proves `C(p,q_m)=C(k)`, so the image equation
`H_m` is irreducible (up to scalar). Writing the two roots of `p(k)=A` as
`rho_1,rho_2`, its resultant is, up to scalar,
`(B-q_m(rho_1))(B-q_m(rho_2))`. The product's leading `A` term comes from
the leading term of `q_m(rho_1)q_m(rho_2)` and has degree `D`, with nonzero
constant coefficient; the term involving `B` has smaller `A` degree.
Hence `deg_A H_m=D` and its leading `A^D` coefficient is constant. At
`A=0`,

```text
H_m(0,B) = c_m*(B+1/4)*(B+m/4),   c_m in C*.
```

It follows that the primitive equation for `(s,P_m,Q_m)` is

```text
Phi_m(s,X,Y) = s^D H_m(X/s, s^2*Y).
```

Every monomial `A^i B^j` in `H_m` has `i<=D`, so this expression is a
polynomial. The birationality `C(p,q_m)=C(k)` shows it generates the image
kernel after clearing powers of `s`; its `s=0` term is the nonzero leading
`A^D` coefficient times `X^D`. Moreover,

```text
Phi_m(s,0,Y) = s^D H_m(0,s^2*Y),
```

and `H_m(0,0)=c_m*m/16 != 0`. Thus, writing
`Phi_m=sum_i d_(i,m)(X,Y)s^i`,

```text
d_(i,m)(0,Y)=0 for every i<D,       d_(D,m)(0,Y)=c_m*m/16 != 0,
d_(0,m)(X,Y)=c'_m X^D,             c'_m in C*.
```

In particular the first coefficient not divisible by the retained curve
equation `X` occurs at index `D=3m-1`, which is unbounded. Exact symbolic
resultants for `m=2,3` give respectively first indices `5,8`, agreeing with
the general formula.

Given any fixed cutoff `L`, choose `m>=2` with both `2m>L` and `3m-1>L`.
Then the non-Keller control has `J_m=1+O(s^(L+1))` and
`X | d_(i,m)` for every `i<=L`. Therefore no proposed criterion depending
only on a fixed finite prefix of the Jacobian rows and the divisibility or
nondivisibility of `d_0,...,d_L` along `Gamma` can separate exact Keller
sources from this control. The control does not falsify a theorem that uses
the entire exact Jacobian and the unbounded eliminant tail together.

## Disposition and next gap

This is a **scoped no-go for bounded-prefix all-row tests**, beyond the
already reviewed `d_0` nonunit result. The exact recurrences `(Phi-r)` and
`(J-N)` are recorded for all orders, and the first coupled row is redundant.
The complete control defeats every fixed finite cutoff while preserving
`kappa=1` at the retained line. It does not satisfy constant Jacobian
globally, construct an exact-J source pair, establish chart admission, or
exclude any pair with `kappa in C*`.

The remaining discriminating target is an all-order statement that couples
the entire `d_i` tail to the full polynomial `J=kappa` and has content not
visible in any fixed truncation—for example, a degree/valuation bound on the
whole coefficient sequence or a global syzygy between the eliminated image
equation and all Jacobian rows. The existing control is the falsifier for
any weakened fixed-order version. No JC2 or W16 parent is promoted here.
