# Actual-source \(Y_1\) Hurwitz control: the adapter is the gap

20 September 2026. **EXACT-COMPUTATION-SCOPED; actual source control with a
source-to-Hurwitz adapter still open.** This packet attacks the first gap after
the synthetic Y4 calculation without reusing its synthetic rank-three record.

## Exact source used

Use the literal \(a=1\) \(Y_1\) embedding already present in the reconstruction
lane:

\\[
q=x,\\qquad w=1+xy,\\qquad r=y(1+xy),\\qquad
s=y\\bigl(y(1+xy)-1\\bigr).
\\]

The actual source plane is \(X=\\operatorname{Spec}\\mathbb C[x,y]\). Its
boundary line is \(q=w=0,r=1\), with \(s\) free. The exact path

\\[
y=T,\\qquad x=-T^{-1}+T^{-2}+tT^{-3}
\\]

has limit \((q,w,r,s)=(0,0,1,t)\). Thus this is not the synthetic Y1
identity used by the common-record interface.

The regular target functions chosen for this bounded control are

\\[
P=q=x,\\qquad Q=s=xy^3+y^2-y.
\\]

Their Jacobian is \(J(P,Q)=3xy^2+2y-1\), so the pair is deliberately **not** a
Keller pair. This makes it a source-labelled behavioral control only.

## Four distinct branch values on an actual degree-three source fiber

Use the generic target line \(Q-2P=0\). (The line \(Q-P=0\) is special for
this \(Y_1\) source: its pullback has an extra \(y=1\) component.) The source
fiber is

\\[
x(y^3-2)+y^2-y=0,
\\qquad x=\\frac{y-y^2}{y^3-2}.
\\]

This is a degree-three rational map in the source parameter \(y\). Its finite
critical equation is

\\[
y^4-2y^3+4y-2=0,
\\]

and eliminating \(y\) gives

\\[
108x^4-36x^2-12x-1=0.
\\]

The point \(y=\\infty\) is unramified in this slice: with \(z=1/y\),

\\[
x=-\\frac{z(z-1)}{2z^3-1}=-z+O(z^2).
\\]

The quartic has discriminant \(-80621568\\ne0\). The actual source fiber
therefore has four distinct finite branch values.

## Exact source geometry and an admissible dependence control

Let \(d_0,d_1,d_2,d_3\) be the four roots of

\\[
108x^4-36x^2-12x-1.
\\]

For one admissible based degree-three transposition factorization, take

\\[
\\tau=((12),(23),(12),(13)).
\\]

Its product is the identity and it is transitive. The oriented root matrix is

\\[
Q_{\\rm src}=
\\begin{pmatrix}
1&0&1&1\\\\
-1&1&-1&0\\\\
0&-1&0&-1
\\end{pmatrix},
\\qquad \\operatorname{rank}Q_{\\rm src}=2.
\\]

The corresponding root-kernel control has two explicit witnesses:

\\[
Q_{\\rm src}(1,0,-1,0)^T=0,
\\qquad
Q_{\\rm src}(1,1,0,-1)^T=0.
\\]

Thus four distinct branch values do not, by themselves, force rank greater
than \(d-N+1=2\). The branch values are computed from the literal source; the
assignment of this particular tuple to named source paths is deliberately
left open below. This is an admissible source-cover control, not the synthetic
Y4 permutation inventory and not yet a complete source-labelled record.

There is a second exact four-value screen on the same literal source. The
critical image of \(J(P,Q)=0\) is parametrized by \(u\) as

\\[
P=\\frac{1-2u}{3u^2},\\qquad Q=\\frac{u(u-2)}3,
\\qquad \\tau=Q-2P.
\\]

Its critical equation and critical-value polynomial are

\\[
2(u-1)(u^3-2)=0,
\\qquad
(3\\tau-1)(\\tau^3+6\\tau-2)=0.
\\]

The four values are distinct. This is an exact different-value discriminant
screen attached to the same source, but it does not by itself supply the
Hurwitz transport rows.

## The decisive adapter gap

The finite-cover branch-root matrix and the critical-image projection basis
must not be silently identified. The exact control proves the useful negative
statement that distinct values and an admissible source-cover factorization do
not force an independence theorem: the root system already has the two kernel
witnesses above. It does not claim that this factorization has been assigned
to the literal source by a certified path system.

What remains is the source-faithful path adapter:

\\[
\\boxed{
\\text{literal }Y_1\\text{ source}
\\Longrightarrow
\\text{based target paths/Hurwitz matrices and actual transported relation rows}
}
\\]

Only after constructing those paths can one test whether the four-value
critical-image relations are independent or dependent in the common source
meridian basis. The branch-root kernel result prevents promoting “different
values” into an independence theorem, but it does not itself give the final
Y4 rows.

## Scope and replay

Replay with:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/161-y1-source-hurwitz-control/check_y1_source_hurwitz_control.py
```

The checker proves the literal \(Y_1\) boundary path, the non-Keller Jacobian,
the degree-three fiber and four distinct branch values, the exact critical-image
four-value polynomial, the transposition product/transitivity, and both exact
source-kernel witnesses.

It does **not** certify a complete Y1 common-source record, a Keller pair, an
actual source-path realization of the displayed based tuple, the
transported tangency rows, a source-uniform independence theorem, a filling
contradiction, or JC2.
