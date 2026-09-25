# Exact source/chart intersection for beta = w^2 + lambda w^4

25 September 2026. Exact algebra for the fixed q=2, e=1, n=3 profile
`beta(w)=w^2+lambda*w^4`, `lambda != 0`. This is a conditional chart
consumer: it neither proves that such a chart is admitted by a Keller source
nor constructs one.

## Set-up and fields

Embed `S=C[X,Y]` in the cover field `L=C(w,Y)=C(u,c)` by

```text
X=w^2=u^-2,
Y=w^-3(c-w^2-lambda*w^4)=u^3*c-u-lambda*u^-1,
u=1/w,
c=w^3*Y+w^2+lambda*w^4.
```
Let `T=C[u,c]` in this same field and let `I= image(S) intersect T`.
The fields are distinct: `K_source=C(w^2,Y)` is a proper degree-two
subfield of `K_cover=C(w,Y)`. Neither `u` nor the cover field is treated as
a source coordinate/ring.

Define the source polynomial

```text
F=Y^2-lambda^2*X-2*lambda.
```
Its pullback is exactly

```text
F = u^2*(1-2*lambda*c) - 2*u^4*c + u^6*c^2.
```
Writing `A0=1-2*lambda*c-2*u^2*c+u^4*c^2` and
`B0=u^4*c-u^2-lambda`, the same substitution gives

```text
F=u^2*A0,       Y=u^-1*B0,
F*Y=u*A0*B0 in T,       F*Y^2=A0*B0^2 in T.
```
Therefore `C[F,FY,FY^2]` is contained in `I`.

## Exact intersection theorem

```text
                         I = C[F, F*Y, F*Y^2].        (1)
```

Proof. Since `lambda != 0`, `(X,Y) <-> (F,Y)` is a polynomial coordinate
change, with `X=(Y^2-F-2*lambda)/lambda^2`. Hence every source polynomial
has a unique expansion

```text
G(F,Y)=sum_(a,b>=0) c_(a,b) F^a Y^b.
```
Use Laurent expansion at `u=0` with coefficient ring `C[c]`. There,

```text
F=u^2*(A(c)+O(u^2)),   A(c)=1-2*lambda*c,
Y=u^-1*(-lambda+O(u^2)).
```
If any nonzero coefficient has `b-2a>0`, let
`L=max{b-2a:c_(a,b)!=0}>0`. The coefficient of `u^-L` in the pullback
of `G` is exactly

```text
(-lambda)^L * sum_(a>=0) c_(a,2a+L)
                                      * lambda^(2a)*A(c)^a,
```
(The sum ranges over the nonzero terms with `b-2a=L`.) Distinct `a` give
distinct powers of the indeterminate `A(c)=1-2*lambda*c`; since
`lambda!=0`, this coefficient is a nonzero polynomial in `c`. Terms with
smaller `b-2a` have strictly larger leading `u`-exponent and cannot
contribute to `u^-L`. Thus the pullback has a negative power of `u` and is
not in `T`.

It follows that membership in `T` forces `b<=2a` for every monomial of the
unique `(F,Y)` expansion. Conversely, when `b<=2a`, write `b=2r+epsilon`
with `epsilon in {0,1}`. Then `r+epsilon<=a` and

```text
F^a Y^b = F^(a-r-epsilon) * (F*Y)^epsilon * (F*Y^2)^r,
```
so every such monomial belongs to `C[F,FY,FY^2] subset T`. This proves (1)
using the complete Laurent support; no finite truncation, stabilizer
invariants, or replacement by `T intersect K_source` is used.

## Keller consequence on this chart

Modulo the ideal `(F)` in the intersection ring (1), both `FY` and `FY^2`
vanish, so every element of `I` restricts to a constant on the source curve
`F=0`. This curve is smooth because `F_X=-lambda^2 !=0`. If two source
outputs `P,Q` lie in `I`, their differentials both annihilate the tangent
line of `F=0` at every point. Their gradients are therefore proportional
there, and `J(P,Q)` vanishes along `F=0`. A constant Jacobian must then be
zero. Hence this exact chart profile is incompatible with a source pair
having `J(P,Q) in C*`.

This conclusion is conditional: if a single actual admitted chart of an
original Keller pair has exactly `q=2,e=1,beta=w^2+lambda*w^4` with
`lambda!=0`, then its two outputs lie in `I`, contradicting nonzero constant
Jacobian. The algebra does not show that any such chart is admitted or
realized. In particular, the q>1 Kummer/source fields remain distinct, and
no assertion that `u` belongs to `K_source` is made.

No graph, queue, PLAN, or proof status is changed.
