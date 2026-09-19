# Independent review 162: actual-source Y1 Hurwitz control

20 September 2026. Fresh Luna Max review of
`161-y1-source-hurwitz-control` at observed main `3a81d972`. The audit
reconstructs the literal source formulas, the degree-three fiber calculation,
the critical-image projection, the displayed (S_3) factorization, and the
kernel witnesses. It keeps the source-path/Hurwitz identification explicitly
open.

## Verdict

**PASS WITH SCOPE.** The exact control is correct at its stated scope. The
literal source pair is deliberately non-Keller, the transposition tuple is
only an admissible degree-three factorization, and no claim is made that its
branches have been assigned to the literal source by a certified path system.
No repair was required.

## Frozen packet hashes

```text
161-y1-source-hurwitz-control.md
  00808f91d773d378aa186fb11ad3535d97db87449562d9bb68f62543553178de
check_y1_source_hurwitz_control.py
  ebb98efc41c0b746912002e7dd51d2598a83d70d256f03f992caf280abe0294c
y1-source-hurwitz-control.json
  7a28f51a8ffb12be4b69b9505015750f2e57c2c6ca59f812224f5615a54b53fc
```

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/161-y1-source-hurwitz-control/check_y1_source_hurwitz_control.py
```

Observed result:

```text
PASS_SCOPED_ACTUAL_Y1_SOURCE_CONTROL_ADAPTER_OPEN
```

Independent exact recomputation gives:

```text
derivative numerator: y^4 - 2*y^3 + 4*y - 2
fiber resultant: 2*(108*x^4 - 36*x^2 - 12*x - 1)
branch-value discriminant: -80621568
critical projection numerator: 2*(u - 1)*(u^3 - 2)
critical-value resultant: 1728*(3*tau - 1)*(tau^3 + 6*tau - 2)
critical-value discriminant: -972
```

## Formula audit

### Literal Y1 source and boundary

For

\[
q=x,\quad w=1+xy,\quad r=y(1+xy),\quad
s=y\bigl(y(1+xy)-1\bigr),
\]

the path (y=T, x=-T^{-1}+T^{-2}+tT^{-3}) gives exactly

\[
(q,w,r,s)=
\left(-T^{-1}+T^{-2}+tT^{-3},
 T^{-1}+tT^{-2},
 1+tT^{-1},t\right),
\]

and hence the boundary limit ((0,0,1,t)). The selected regular pair is
(P=q=x, Q=s=xy^3+y^2-y), with

\[
J(P,Q)=3xy^2+2y-1,
\]

so the packet is an actual-source control but not a Keller pair.

### Degree-three fiber and finite branch values

On (Q-2P=0), the fiber equation is

\[
x(y^3-2)+y^2-y=0,
\qquad x=\frac{y-y^2}{y^3-2}.
\]

The derivative numerator is (y^4-2y^3+4y-2), coprime to (y^3-2), and
the resultant with the fiber equation is

\[
2(108x^4-36x^2-12x-1).
\]

Its nonzero discriminant (-80621568) proves four distinct finite critical
values. At (y=\infty), (z=1/y) gives

\[
x=-\frac{z(z-1)}{2z^3-1}=-z+O(z^2),
\]

so the infinity point is unramified in this slice. This establishes the
degree-three/four-simple-branch-value control without numerical root
ordering.

### Critical-image projection

Solving (J(P,Q)=0) with (u=y) gives

\[
P=\frac{1-2u}{3u^2},\qquad Q=\frac{u(u-2)}3.
\]

For (	au=Q-2P), differentiation gives numerator

\[
2(u-1)(u^3-2),
\]

and elimination gives

\[
1728(3\tau-1)(\tau^3+6\tau-2).
\]

The latter has discriminant (-972\), so the four critical-image projection
values are distinct. The note correctly keeps these values separate from the
finite branch values of the degree-three fiber.

### Factorization and kernel

The tuple

\[
((12),(23),(12),(13))
\]

has product (1) in (S_3) and generates a transitive subgroup. Its oriented
root columns form

\[
Q_{\rm src}=\begin{pmatrix}
1&0&1&1\\
-1&1&-1&0\\
0&-1&0&-1
\end{pmatrix},
\]

of rank (2). Direct multiplication verifies

\[
Q_{\rm src}(1,0,-1,0)^T=0,
\qquad
Q_{\rm src}(1,1,0,-1)^T=0.
\]

Thus four distinct values plus an admissible transposition factorization do
not yield a rank-(3) conclusion. The factorization mutation in the checker
also fails the product identity as intended.

## First unsupported bridge

The first unresolved implication is exactly the source adapter:

\[
\text{literal Y1 source}
\Longrightarrow
\text{based target paths, actual Hurwitz transport, and transported relation rows}.
\]

The displayed tuple is a valid abstract degree-three Hurwitz factorization,
not a certified assignment to the four roots of the literal rational map.
Likewise, the root matrix is not silently identified with the critical-image
projection basis. A source-path system and its transport matrices must be
constructed before any independence or filling conclusion is drawn.

## Nonclaims

- ((P,Q)=(q,s)) is not Keller and is not a JC2 counterexample.
- Four distinct branch or critical-image values do not prove independence.
- No complete Y1 common-source record, source-uniform Hurwitz theorem,
  filling contradiction, or JC2 conclusion follows.

Reopen only with a certified path-level realization for the same literal
source, including the relation between the two meridian bases.

PLAN, proof graph, and frozen files were not modified.
