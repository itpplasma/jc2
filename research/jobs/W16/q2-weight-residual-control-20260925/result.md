# q=2 residual: subleading-J rigidity and a scoped compatibility control

25 September 2026. This packet studies only the residual degree profiles left
by the reviewed q=2 weight-divisibility theorem: `R<d`, or `R=d` with even
d, subject to `gcd(d,R)>=3` and `2R<=3d`. The chart remains conditional and
fixed at `q=2,e=1,beta(w)=w^2`.

## Exact first-subleading Jacobian consequence

Let `p=dh`, `s=dk`, `gcd(h,k)=1`, `h,k>=2`, and write the first two
coefficients of the same source polynomials as

```text
P=a(X)Y^p+A(X)Y^(p-1)+...,       a=alpha*rho^h,
Q=b(X)Y^s+B(X)Y^(s-1)+...,       b=gamma*rho^k.
```

The coefficient of `Y^(p+s-1)` in `P_X Q_Y-P_Y Q_X` is
`s a'b-pab'`; it vanishes because the Jacobian is constant. The next exact
coefficient equation, at `Y^(p+s-2)`, is

```text
(s-1)a'B + s b A' - p a B' - (p-1)A b' = 0.         (J_1)
```

Set `U=A/a`, `V=B/b`, and `Z=kU-hV`, rational functions in `X`. Using
`p=dh`, `s=dk`, and `a'/a=h rho'/rho`, `b'/b=k rho'/rho`, equation
(J_1) simplifies exactly to

```text
d Z' + (rho'/rho) Z = 0.                             (3)
```

If `rho` is nonconstant, any nonzero rational solution has, at every root
`xi` of `rho` of multiplicity `m_xi`,
`ord_xi(Z)=-m_xi/d`. Since this order is integral, `d` divides every
`m_xi`. Therefore `Z!=0` is possible only if `rho` is a constant times a
`d`th power in `C[X]`.

Consequences on the requested residual:

* If `0<R<d`, this is impossible by degree, so `Z=0` and
  `B=(k*gamma/(h*alpha))*rho^(k-h) A`. If `k>h`, this forces
  `rho^(k-h) | B`; if `h>k`, it forces `rho^(h-k) | A`.
* If `R=d` and `d` is even, either the same relation holds, or
  `rho=c(X-xi)^d` for some `c!=0, xi in C`. This is the only possible
  nonzero-Z exception on the diagonal.
* If `R=0`, then `rho` is constant and (3) says only that `Z` is constant.

This is an exact same-pair Jacobian implication. It is not itself a
contradiction: `A=B=0` satisfies (J_1), and the divisibility it forces when
`Z=0` is compatible with the individual degree ceilings below.

## What lower membership weights say about A and B

For every positive weight `nu`, exact membership of an output of
Y-degree `D` requires

```text
(z+1)^ceil(nu/2) | C_(nu,F)(z),
C_(nu,F)(-z)=(-1)^nu C_(nu,F)(z).
```
Thus a nonzero weight polynomial has degree at least
`2*ceil(nu/2)`. Applying this to terms of `A`, whose Y-degree is `p-1`,
and to `B`, whose Y-degree is `s-1`, gives the sharp individual bounds

```text
deg A <= p-2 if p is even;  deg A <= p-1 if p is odd;
deg B <= s-2 if s is even;  deg B <= s-1 if s is odd.
```
For example, if `p` is even, a term `X^aY^(p-1)` of maximum possible
weight `nu=2a-(p-1)` has odd weight. At weight `nu=p-1`, the required
root divisor has degree `p`, larger than the available Y-degree `p-1`;
parity then rules out the next candidate weight as well, yielding
`a<=p-2`. The odd-degree case permits weight `p-1` and gives `a<=p-1`.
The same argument applies to `B`.

For `0<R<d`, these bounds do not contradict the relation from (3). If
`k>h`, the degree increase in `B=rho^(k-h)*constant*A` is only
`(k-h)R`, strictly less than the available increase `(k-h)d`; if `h>k`,
the forced factor in `A` similarly costs `(h-k)R<(h-k)d`. Parity ceilings
above are also respected. The first subleading equation therefore narrows
the arrays but does not close this residual.

## Exact control for the first two high Jacobian rows

There is a simple all-row membership control showing why the preceding
rows alone cannot exclude any arithmetic profile in the residual. For
`(D,nu)=(dh,h(2R-d))`, define a polynomial with one weight by

```text
F_(D,nu)(X,Y) = sum_j [z^j] C(z) * X^((nu+j)/2) Y^j,
```

where `C(z)=z^D` if `nu<=0`, and, if `nu>0`,

```text
C(z)=z^(D-2M)(z^2-1)^M,    M=ceil(nu/2).
```
The exponents are nonnegative integers in the residual `R<=d`, and
`D>=2M`. This polynomial has `Y`-degree `D`, leading coefficient `X^(hR)`,
and satisfies **every** q=2 chart membership row: its only weight is `nu`,
which is either nonpositive or has the required factor `(z+1)^M`. Define
`P_0=F_(dh,h(2R-d))` and
`Q_0=F_(dk,k(2R-d))`. They have the stipulated terminal leading data with
`rho=X^R` (and constants `alpha=gamma=1`) and both belong to the actual
chart polynomial ring after pullback.

Every exponent `j` in each constructed polynomial has the parity of its
Y-degree, so the coefficients of `Y^(p-1)` in `P_0` and `Y^(s-1)` in
`Q_0` are zero. Their top Jacobian row vanishes by the common-power
identity `s a'b-pab'=0`; their next row vanishes because `A=B=0`. Thus all
membership rows and the two highest exact-J coefficient equations coexist
for every residual arithmetic profile.

This is deliberately only a coefficient-array control for the top two
Jacobian rows. `J(P_0,Q_0)` has not been shown to be a nonzero constant; the
remaining exact-J rows, including the constant row, are not asserted. It is
not an actual Keller pair, not an admitted chart realization, and not a
counterexample to a full-array implication. It proves that the leading
weight and first subleading-J interface alone cannot close the residual.

## Precise next obligation and scope

Any contradiction for this fixed chart must use later same-array Jacobian
rows (or additional actual-chart/source data) beyond the top two equations.
For `0<R<d`, those rows must overcome the forced relation between A and B;
on `R=d` even d, they must also handle the possible `rho=c(X-xi)^d` branch.
The control above identifies these as live alternatives rather than claiming
they are realized by an actual source.

The source and cover fields remain distinct:
`K_source=C(w^2,y) subsetneq K_cover=C(w,y)`. The variable `w` only
parametrizes the chart; the constructed coefficient polynomials are source
polynomials and their membership is checked by the q=2 all-row criterion.
No chart-admission theorem, q=1 consumer, graph/queue/PLAN update, or
W16/JC2 closure is claimed.
