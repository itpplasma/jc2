# Terminal leading-form reduction of the first source lower row

Disposition: **genuine source-array narrowing; generic-q exclusion remains open**.
This is conditional on an unchanged source pair with nonzero constant
Jacobian and an actually admitted q>1 chart. The chart conditions stay in that
chart's own cover coordinates and are not used to alter the source frame.

## New reduction

After the reviewed terminal target shears, write the same source pair as

```text
P = a(x)y^p + A(x)y^(p-1) + ...,    Q = b(x)y^s + B(x)y^(s-1) + ...,
p=d*h, s=d*k, gcd(h,k)=1,
a=alpha*rho^h, b=gamma*rho^k,
alpha*gamma!=0.
```
The first lower source Jacobian row, forced by J(P,Q)=kappa in C*, is

```text
(s-1)a'B + s A'b - p a B' - (p-1)A b' = 0.             (L)
```
Primes denote d/dx. This is the already known source row, but it has a
stronger exact form once the terminal leading coefficients are substituted.
Set C=A/a, D=B/b in C(x), and W=kC-hD. Dividing (L) by ab and collecting
terms gives

```text
s C' - p D' + (rho'/rho)(k C-h D) = 0.
```
Indeed, the C coefficient is
`s*(a'/a)-(p-1)*(b'/b) = k*rho'/rho`, while the D coefficient is
`(s-1)*(a'/a)-p*(b'/b) = -h*rho'/rho`. Since p=dh and s=dk, this reduces
to

```text
W' + (rho'/(d*rho))*W = 0.                              (L_red)
```
In a finite algebraic extension containing z with z^d=rho, one has
`(zW)'=0`, hence `zW=c0` for c0 in C. Because W is already in C(x), this
has the following dichotomy:

```text
W=0, or rho is a d-th power in C(x).
```
For the second implication, if c0!=0 then z=c0/W belongs to C(x), so rho
is a d-th power there. If rho is a polynomial, its rational d-th root is a
polynomial up to a nonzero scalar. Thus whenever rho is not a d-th power,

```text
k*A/(alpha*rho^h) = h*B/(gamma*rho^k).                 (L_zero)
```
This is an identity of rational source functions, not an identity inferred
from cover coordinates. It constrains the same two next-to-leading source
coefficients A,B. In the exceptional branch rho=theta^d, the existing
terminal condition G=gcd(d,deg rho)>=3 permits G=d; that branch is not
excluded by this reduction.

## Relation to the actual q>1 chart system

For an actual chart `(q,e,beta)`, the unchanged P,Q must still satisfy every
source-membership row

```text
H_(ell,F)(w) = sum_(j=ell)^D binom(j,ell) f_j(w^q)
               (-beta(w))^(j-ell) w^((q+e)(D-j)),
deg H_(ell,F) <= (q+e)D,   F=P,Q, 0<=ell<=D,
```
and the full determinant tower for their actual pullbacks. In particular,
with the previously defined full-array coefficients
`U_ell=w^(-(q+e)deg_y(P))H_(ell,P)` and
`V_ell=w^(-(q+e)deg_y(Q))H_(ell,Q)`, its lowest row is

```text
U_0' V_1 - U_1 V_0' = q*kappa*w^(-(e+1)),
```
with the higher determinant rows zero. (The equivalent `(u,c)` row has
right side `-q*kappa*u^(e-1)`.) The new dichotomy is a source consequence to
combine with those rows; it does not replace them, set their determinant to a
constant in cover coordinates, or identify K_source with K_cover.

No incompatibility between `L_zero` and the full H/tower system has been
proved, and the d-th-power branch remains live. There is no full compatible
source array witness either. The result therefore narrows one necessary
source coefficient relation but does not establish q=1 admission or a q>1
chart exclusion.

## Scope, overlaps, and next discriminator

This reuses the exact first lower source row and generic-q H/Jacobian tower in
the parent capsule `generic-q-lower-jacobian/result.md`; it does not claim a
new derivation of those identities. The genuinely additional step is reducing
that source row under the reviewed common terminal leading forms to `L_red`
and its d-th-power dichotomy. It is distinct from the e=2 mixed-support
operator, which tests the H_(D-1) residue convolution and explicitly leaves
its full-system elimination open. The reviewed source-degree terminal adapter
supplies p,s and rho, but neither q=1 admission nor rho=theta^d.

For W16_SCOPE_ASSEMBLY, this is only a conditional refinement of one actual
q>1 record in the chart-exclusion branch of the source-complete OR. The next
local discriminator is to combine `L_zero` (when rho is not a d-th power),
all H rows including both endpoints, the complete actual determinant tower,
and the next source Jacobian coefficient row on the same P,Q arrays; handle
rho=theta^d with those same full conditions. A proof must exclude one actual
record or supply a different whole-source contradiction. For W16_INTEGRALITY,
this supplies no literal-C[P,Q] integrality of a chart coordinate or of 1/x,
so the reciprocal producer and its retained-pole contradiction are
unchanged and open. Across multiple actual primes, rho and the source arrays
are common, while each prime keeps its own q_i,e_i,beta_i and H rows; no
profile may be selected from necessary arithmetic alone.

The source-complete global alternatives remain: force at least one actual
chart into a reviewed exclusion, prove a direct whole-source invariant, or
exclude r=1 and r>=2 separately (retaining mixed q_i). This lower-row
narrowing completes none of those alternatives. Next global test: decide
whether the shared source next-to-leading coefficients forced by `L_zero`
are incompatible with one actual chart's full H/J system, or whether a direct
source invariant handles the d-th-power branch, without adding reciprocal
integrality as an unnecessary AND obligation to direct chart exclusion.
