# Uniform node theorem for the iterated cubic family

Date: 2026-09-21. Mode: **PROVE**. Author packet requiring fresh review.

## Theorem

Put
\[
 p(t)=\frac{t^3}{3}-\frac{t^2}{2},\qquad F_0(t)=t,\qquad
 F_{k+1}(t)=\int_0^t p'(z)F_k(z)\,dz.                   \tag{1}
\]
For every \(k\ge1\), the polynomial parametrization
\[
 \nu_k:\mathbf A^1\to C_k,\qquad t\mapsto(p(t),F_k(t)) \tag{2}
\]
is finite and birational. Its finite singularities are exactly:

* one unibranch \(A_{2k}\) point at \(t=0\);
* one unibranch \(A_{2k}\) point at \(t=1\);
* exactly \(k\) ordinary nodes.

No node is a triple point, and the endpoint singular values contain no
additional normalization branch.

This is a target-curve theorem. It uses no complement-group computation.

## 1. Degree, finiteness, and endpoint difference formula

Induction in (1) gives
\[
 \deg F_k=3k+1
\]
with nonzero leading coefficient. Since \(p(t)=u\), after clearing a scalar,
is the monic equation
\[
 t^3-\frac32t^2-3u=0,                                  \tag{3}
\]
\(\nu_k\) is finite.

If \(a\ne b\) and \(p(a)=p(b)=u\), repeated integration by parts in (1)
gives the exact identity
\[
 F_k(b)-F_k(a)
 =\frac{(-1)^k}{k!}\int_a^b(p(t)-u)^k\,dt.              \tag{4}
\]
Indeed the boundary term vanishes at each integration because
\(p(a)-u=p(b)-u=0\), and the last derivative is \(F_0'=1\).

At \(u=0\), the roots of \(p(t)=u\) are the double root \(0\) and the third
root \(3/2\). The integrand in (4) has constant nonzero sign on
\((0,3/2)\), so
\[
 F_k(3/2)\ne F_k(0).                                    \tag{5}
\]
At \(u=-1/6\), the roots are the third root \(-1/2\) and the double root
\(1\); the same sign argument on \((-1/2,1)\) gives
\[
 F_k(-1/2)\ne F_k(1).                                   \tag{6}
\]
Thus neither endpoint image has an extra normalization branch.

For the two roots coalescing at either critical parameter, (4), after the
local scale \(t-c=h\), has a nonzero leading term of order \(2k+1\), while
\(p-p(c)\) has order two. After subtracting analytic functions of the first
coordinate, the primitive local parametrization therefore has orders
\((2,2k+1)\). Each endpoint germ is \(A_{2k}\), with
\[
 \delta=k.                                               \tag{7}
\]

Away from \(t=0,1\), \(p'(t)\ne0\), so (2) is immersive. Its only remaining
possible finite singularities are collisions of distinct parameters with
the same \(p\)-value.

## 2. Cubic inverse branches and their base ODE

Set
\[
 x=12u+1,\qquad z=t-\frac12.
\]
Then \(p(t)=u\) becomes
\[
 4z^3-3z=x.                                              \tag{8}
\]
Let \(t_1(x),t_2(x),t_3(x)\) be the three local inverse branches away from
\(x=\pm1\). Every branch \(z_i=t_i-1/2\) satisfies
\[
 L_0z_i=0,\qquad
 L_0=(1-x^2)D^2-xD+\frac19,\quad D=\frac d{dx}.          \tag{9}
\]
This follows either by two differentiations of (8), or from
\(z_i=\cos((\arccos x+2\pi j)/3)\). Hence every difference
\(t_i-t_j=z_i-z_j\) satisfies (9).

Along an inverse branch, (1) and \(dx/dt=12p'(t)\) give
\[
 D\,F_m(t_i(x))=\frac1{12}F_{m-1}(t_i(x)).
\]
Therefore, for
\[
 Y_{ij}=F_k(t_i)-F_k(t_j),
\]
\[
 D^kY_{ij}=12^{-k}(t_i-t_j).                            \tag{10}
\]

## 3. The intertwined differential equation

Define
\[
 L_k=(1-x^2)D^2+(2k-1)xD+\left(\frac19-k^2\right).      \tag{11}
\]
Leibniz's rule gives the exact operator identity
\[
 D^kL_k=L_0D^k.                                         \tag{12}
\]
Indeed the coefficient of \(D^{k+1}\) on the left is
\((-2k+2k-1)x=-x\), and the coefficient of \(D^k\) is
\[
 -k(k-1)+k(2k-1)+\frac19-k^2=\frac19.
\]
Equations (9), (10), and (12) show
\[
 D^k(L_kY_{ij})=0.                                      \tag{13}
\]
On any simply connected branch domain, \(L_kY_{ij}\) is consequently a
polynomial in \(x\) of degree below \(k\).

The cubic monodromy is \(S_3\). For any pair \(i,j\), a based loop exists
which exchanges \(t_i,t_j\), so analytic continuation sends
\[
 Y_{ij}\longmapsto-Y_{ij}.
\]
It likewise sends \(L_kY_{ij}\) to its negative. But the latter is a
single-valued polynomial in \(x\); continuation fixes it. Hence
\[
 L_kY_{ij}=0                                             \tag{14}
\]
for every pair.

## 4. Every collision is an ordinary node

The coefficients of (14) are regular at every finite \(x\ne\pm1\).
If at such a point
\[
 Y_{ij}=D Y_{ij}=0,
\]
uniqueness for the second-order ODE would give \(Y_{ij}\equiv0\). This is
impossible by (10), since \(t_i-t_j\) is not identically zero. Therefore
every zero of \(Y_{ij}\) away from the endpoint branch values is simple:
\[
 Y_{ij}=0\quad\Longrightarrow\quad DY_{ij}\ne0.         \tag{15}
\]

But
\[
 DY_{ij}=\frac1{12}
 \bigl(F_{k-1}(t_i)-F_{k-1}(t_j)\bigr)
\]
is the difference of the two tangent slopes \(dF_k/dp\), divided by \(12\).
Thus two colliding image branches have distinct tangents. Every remaining
double collision is an ordinary node.

There are no triple collisions. Two differences, say \(Y_{12},Y_{13}\),
are linearly independent solutions of (14): near an endpoint where
\(t_1,t_2\) coalesce, \(Y_{12}\to0\), while \(Y_{13}\) has a nonzero limit
by (5) or (6). Their Wronskian is therefore not identically zero. Abel's
identity for (14) makes it nonzero at every ordinary point \(x\ne\pm1\).
A triple collision would give
\[
 Y_{12}=Y_{13}=0
\]
and hence zero Wronskian, a contradiction.

It follows in particular that the finite normalization is generically
one-to-one, so the finite map (2) is birational as asserted.

## 5. Counting the nodes

Let \(n=3k+1=\deg F_k\). The projective closure of (2) has degree \(n\) and
one normalization point at infinity. In the chart at that point, with
\(\tau=1/t\), its two local coordinate valuations are
\[
 n-3=3k-2,\qquad n=3k+1.
\]
They are coprime. Hence the infinity branch has the single Puiseux pair
\((n-3,n)\), and
\[
 \delta_\infty=\frac{(n-4)(n-1)}2.                     \tag{16}
\]
The arithmetic genus of a degree-\(n\) plane curve is
\((n-1)(n-2)/2\). Since the normalization has genus zero, the total finite
delta invariant is
\[
 \frac{(n-1)(n-2)}2-\delta_\infty=n-1=3k.              \tag{17}
\]
The two endpoint \(A_{2k}\) germs consume \(2k\) by (7). Every other finite
singularity is an ordinary node by Section 4 and consumes one. Therefore
there are exactly
\[
 3k-2k=k                                                \tag{18}
\]
nodes.

## 6. Frozen result

**RESULT:** for every \(k\ge1\), the curve
\((p,F_k)\) has precisely two \(A_{2k}\) points and \(k\) ordinary nodes,
with no extra branch at either endpoint and no triple collision.

**DEPENDENCIES:** only the recurrence (1), elementary cubic monodromy and
ODE uniqueness, and the standard one-place plane-curve genus/delta formula.

**NON-CLAIMS:** no marked source-path theorem, Keller-source realization,
complement-group classification, or unrestricted JC2 conclusion is proved
here.
