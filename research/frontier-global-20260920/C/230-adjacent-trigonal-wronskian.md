# Asymmetric iterated cubic: uniform Wronskian and corridor theorem

Date: 2026-09-21. Mode: **REPAIR / PROVE**. Author packet requiring fresh
review.

This packet repairs 'sol-asymmetric-iterated-cubic.md'. The earlier statement
that the relevant scalar annihilator is minimally fourth order is withdrawn:
a fourth-order annihilator exists, but the three branch values span the
two-dimensional standard \(S_3\)-representation, permitting the Wronskian
argument below.

## Theorem

Let
\[
 p(t)=\frac{t^3}{3}-\frac{t^2}{2},\qquad Q_0(t)=(t-1)^2,\qquad
 Q_{m+1}(t)=\int_0^t p'(z)Q_m(z)\,dz.                  \tag{1}
\]
For every \(m\ge1\), the finite singularities of
\[
 t\longmapsto(p(t),Q_m(t))                              \tag{2}
\]
are exactly:

* an \(A_{2m}\) point at \(t=0\);
* an \(A_{2(m+1)}\) point at \(t=1\);
* exactly \(m\) ordinary nodes.

There are no triple collisions or additional endpoint branches. If the
coefficients are viewed over \(\mathbf R\), every real node over
\((-1/6,0)\) involves only the two outer normalization roots; the middle
root \(0<t<1\) never enters a node. Thus the real corridor hypothesis needed
by the marked source adapter holds for all \(m\).

## 1. Endpoint data and delta budget

For \(p(a)=p(b)=u\), repeated integration by parts gives
\[
 Q_m(b)-Q_m(a)
 =\frac{(-1)^m}{m!}\int_a^b(p(t)-u)^m\,2(t-1)\,dt.       \tag{3}
\]
At \(u=-1/6\), on the interval from the third root \(-1/2\) to the critical
root \(1\), both \(p+1/6\) and \(t-1\) have fixed sign. Hence the third branch
does not meet the critical image.

At \(u=0\), substitute \(t=3x/2\). The absolute weight is proportional to
\[
 x^{2m}(1-x)^m\,dx,
\]
whose mean satisfies
\[
 \mathbf E[t]=\frac{3(2m+1)}{2(3m+2)}<1.
\]
Thus the weighted integral of \(t-1\) is nonzero, excluding the third branch
there as well.

For each coalescing pair, (3) has leading order \(2m+1\) at \(t=0\), and
\(2m+3\) at \(t=1\), while the first coordinate has order two. The endpoint
germs are therefore
\[
 A_{2m},\qquad A_{2(m+1)},                              \tag{4}
\]
with delta invariants \(m,m+1\).

Put \(n=3m+2=\deg Q_m\). The projective curve has degree \(n\), rational
normalization, and one infinity branch with coprime valuations
\[
 n-3=3m-1,\qquad n=3m+2.
\]
Its infinity delta is \((n-4)(n-1)/2\); subtracting this from the arithmetic
genus gives total finite delta
\[
 n-1=3m+1.                                              \tag{5}
\]
After (4), the residual finite delta is exactly \(m\).

## 2. Branch differences

Set
\[
 x=12u+1,\qquad z=t-\frac12,
\]
so the three inverse branches satisfy \(4z^3-3z=x\). On a simply connected
domain away from \(x=\pm1\), write them \(t_1,t_2,t_3\), and put
\[
 A_i(x)=Q_m(t_i(x)),\qquad Y_{ij}=A_i-A_j.
\]
Analytic continuation permutes the three \(A_i\). Their pair differences
span the two-dimensional standard representation, with
\[
 Y_{12}+Y_{23}=Y_{13}.                                  \tag{6}
\]

Choose two independent differences and form
\[
 W=Y_{12}Y_{13}'-Y_{12}'Y_{13},                         \tag{7}
\]
where prime means \(d/dx\). Under a permutation of the inverse branches,
\(W\) is multiplied by the sign of that permutation. Consequently
\[
 W^2
\]
is single-valued and rational on the \(x\)-sphere.

Away from \(x=\pm1,\infty\), every \(t_i\), hence every \(A_i\), is analytic;
ordinary image collisions do not branch the normalization roots. Thus
\(W^2\) has no finite pole away from the two cubic branch values.

## 3. Endpoint orders exhaust the Wronskian

Use the affine base coordinate \(u\); replacing it by \(x=12u+1\) only
multiplies \(W\) by a nonzero constant.

At \(u=0\), take \(t_1,t_2\) to be the coalescing pair. By (4),
\[
 Y_{12}=c\,u^{m+1/2}+\cdots,\qquad c\ne0,
\]
while the difference from the third branch has a nonzero limit by Section 1.
The dominant determinant term in (7) gives
\[
 \operatorname{ord}_{u=0}W=m-\frac12.                  \tag{8}
\]

At \(v=u+1/6=0\), take \(t_2,t_3\) to be the coalescing pair. Then
\[
 Y_{23}=c'\,v^{m+3/2}+\cdots,\qquad c'\ne0,
\]
and either difference to the third branch has a nonzero limit. Rewriting
(7) using (6) gives
\[
 \operatorname{ord}_{u=-1/6}W=m+\frac12.                \tag{9}
\]
Therefore \(W^2\) has endpoint zeros of orders
\[
 2m-1,\qquad2m+1,                                       \tag{10}
\]
whose sum is \(4m\).

At infinity,
\[
 A_i=O(u^{m+2/3}),\qquad A_i'=O(u^{m-1/3}),
\]
so
\[
 W^2=O(u^{4m+2/3}).
\]
A rational function with no finite poles is a polynomial; its integer degree
is therefore at most \(4m\). The endpoint zeros (10) already have total
degree \(4m\), and their leading coefficients are nonzero. Hence
\[
 W^2=C\,u^{2m-1}(u+1/6)^{2m+1},\qquad C\ne0.           \tag{11}
\]
In particular,
\[
 W(u)\ne0\qquad(u\ne0,-1/6,\infty).                    \tag{12}
\]

## 4. No tangent or triple collisions

Suppose two distinct normalization branches collide at a finite ordinary
base value, say \(Y_{12}=0\). If their tangent slopes also agreed, then
\[
 Y_{12}'=0,
\]
and (7) would give \(W=0\), contradicting (12). Every double collision away
from the endpoints is therefore transverse, hence an ordinary node.

If all three image values coincided, then
\[
 Y_{12}=Y_{13}=0,
\]
again forcing \(W=0\). Thus no triple collision exists.

Independently, the finite map (2) is generically one-to-one: its generic
degree divides the prime degree
\([\mathbf C(t):\mathbf C(p)]=3\).  Degree three would force
\(Q_m\in\mathbf C(p)\), impossible because
\(\deg Q_m=3m+2\not\equiv0\pmod3\).  Hence it is birational.
Every residual singularity is an ordinary node. By the residual delta count
in Section 1, their number is exactly
\[
 m.                                                      \tag{13}
\]

## 5. Uniform real corridor

For real \(u\in I=(-1/6,0)\), label the normalization roots
\[
 t_-<0<t_0<1<t_+,
\]
and define the real adjacent differences
\[
 L=Q_m(t_0)-Q_m(t_-),\qquad
 R=Q_m(t_+)-Q_m(t_0).                                   \tag{14}
\]
For the left pair \(t_-<t_0<1\), formula (3) has integrand with fixed sign:
\(t-1<0\), and \(p(t)-u\) has fixed sign between these adjacent roots.
Therefore
\[
 L(u)\ne0\quad\hbox{on }I.                              \tag{15}
\]

The determinant \(LR'-L'R\) is, up to a fixed nonzero sign, the Wronskian
\(W\). By (12) it is continuous and nowhere zero on \(I\), hence has constant
sign. Therefore
\[
 \left(\frac RL\right)'
 =\frac{LR'-L'R}{L^2}                                   \tag{16}
\]
has constant nonzero sign throughout \(I\).

At \(u=-1/6\), the middle and right roots coalesce at \(t=1\), so
\[
 R/L\longrightarrow0,
\]
while \(L\) has a nonzero endpoint limit by the third-branch exclusion.
Strict monotonicity in (16) implies
\[
 R(u)\ne0\quad\hbox{for every }u\in I.                  \tag{17}
\]
Thus neither adjacent pair involving the middle normalization sheet ever
collides. Every real node in the corridor is an outer \(t_-,t_+\) collision,
which is precisely the real corridor condition.

## 6. Frozen result

**RESULT:** for all \(m\ge1\), the asymmetric curve \((p,Q_m)\) has the two
stated \(A\)-singularities and exactly \(m\) ordinary nodes, with no triple
collision; its middle real normalization branch is node-free.

**REPAIR:** the earlier “minimal fourth-order” assertion is retracted. The
proof uses the two-dimensional \(S_3\) branch-value representation and its
sign Wronskian.

**NON-CLAIMS:** no marked complement/source theorem, Keller realization,
finite-group classification, or unrestricted JC2 conclusion is asserted.
