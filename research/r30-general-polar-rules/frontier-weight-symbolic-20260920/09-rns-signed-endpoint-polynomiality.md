# RNS signed-face endpoint polynomiality and multiplicity obstruction

20 September 2026. **AUTHOR-DERIVATION / INDEPENDENT REVIEW REQUIRED.**
Base: main@b2bfbfea6438300cee24c7eb3951614a344eaad4.

This packet records a signed-face endpoint obstruction derived from the exact
native recurrence. It excludes the maximal-squarefree (1,2) sector and a
larger bounded-multiplicity family, but does not close unrestricted RNS.

## 1. Setup

Let
\[
h=H_E=x^a y^b C(z),\qquad z=x^B y^A,\qquad C(0)\ne0,\qquad n=\deg C\ge1,
\]
with signed weight w(x)=-A, w(y)=B, 0<A<B and gcd(A,B)=1. Put
\[
d=w(h)=Bb-Aa,\qquad k=B-A,\qquad
u=a+Bn,\qquad v=b+An.
\]
Assume d>0 and
\[
\operatorname{in}_w P=h^r,\qquad
\operatorname{in}_w Q=\beta h^s,\qquad J(P,Q)=\kappa\ne0.
\]
The weighted rescalings
\[
\mathscr P(t)=t^{rd}P(t^A x,t^{-B}y),\qquad
\mathscr Q(t)=t^{sd}Q(t^A x,t^{-B}y)
\]
satisfy
\[
J(\mathscr P,\mathscr Q)=\kappa t^{N_w},\qquad
N_w=(r+s)d-k.
\]
The leading Jacobian identity has a nonzero right-hand side, so
\(N_w\ge1\).

## 2. Endpoint extraction

In R=C[x,y,h^{-1}], the unit \(\mathscr P/h^r\) has a formal binomial
power. Remove the commuting leading term
\[
\mathscr C_0=\beta h^s(\mathscr P/h^r)^{s/r}.
\]
Inductively, if the current remainder has first row t^j B_j, the Jacobian
equation gives J(h^r,B_j)=0. Euler contraction then shows that
\[
\mathscr C_j=t^j B_j(\mathscr P/h^r)^{(sd-j)/(rd)}
\]
commutes with \(\mathscr P\) and removes that row. After rows
1 through N_w-1 are removed, the first inhomogeneous row satisfies
J(h^r,R_{N_w})=\kappa. Set
\[
\boxed{\sigma=r h^r R_{N_w}.} \tag{1}
\]
Then
\[
\boxed{J(h,\sigma)=\kappa h,\qquad w(\sigma)=k.} \tag{2}
\]
This is a finite signed-face extraction, not a claim that the formal
corrected series terminates or that its terms are polynomial.

## 3. One-variable endpoint equation

Every rational homogeneous function of weight k has the form
\[
\sigma=xy\,W(z),\qquad W\in C(z).
\]
Substitution into (2) gives
\[
\boxed{(a-b)W+kz(C'/C)W-dzW'=\kappa.} \tag{3}
\]

## 4. Polynomiality and endpoint divisor

Every rational solution of (3) is polynomial. At a nonzero root alpha of C
of multiplicity m, a pole of W of order ell would have leading coefficient
\[
\alpha(km+d\ell)w_{-\ell},
\]
which cannot vanish because k,d,m,ell are positive. At a finite non-root,
the derivative term alone has the highest pole order.

At z=0, a pole of order M would require a-b+dM=0. This would give
b-a=Md, but d=Bb-Aa is strictly larger than b-a in the present
0<A<B setup, a contradiction. Thus
\[
\boxed{W\in C[z],\qquad \sigma\in C[x,y].} \tag{4}
\]

At every root alpha of C, regularity gives W(alpha)=0; hence
\[
\boxed{\operatorname{rad}(C)\mid W.} \tag{5}
\]
Taking the finite value at a root of multiplicity m_alpha gives
\[
\boxed{\alpha W'(\alpha)(k m_\alpha-d)=\kappa.} \tag{6}
\]
At zero,
\[
\boxed{(a-b)W(0)=\kappa.} \tag{7}
\]
The highest-degree coefficient gives, with ell=deg W,
\[
a-b+kn-d\ell=0,\qquad
\boxed{d\ell=u-v.} \tag{8}
\]
Thus u>v and the extracted endpoint package is
\[
\sigma=xyW(x^B y^A),\quad W(0)=\frac{\kappa}{a-b},\quad
\operatorname{rad}(C)\mid W,\quad
\deg W=u-v,
\]
together with (6) at every root of C.

Equation (6) also shows that every root of C is a simple root of W. At a
root beta of W not belonging to C, equation (3) gives
\(-d\beta W'(\beta)=\kappa\), so that root is simple as well. Since
\(W(0)\ne0\), W is squarefree.

## 5. Axis-reaching multiplicity obstruction

Take a=0, so h=y^b C(x^B y^A), d=Bb, u=Bn, and v=b+An.
If m_i is the multiplicity contributed by C at the i-th root of W, then
\[
n=\sum_i m_i,\qquad
\boxed{\sum_i(km_i-d)=b>0.} \tag{9}
\]
Consequently some root has
\[
\boxed{m_{\max}>\frac{d}{k}=\frac{Bb}{B-A}.} \tag{10}
\]
Therefore no polynomial Keller pair can have these shared first signed forms
when every root of C has multiplicity at most Bb/(B-A). In particular every
squarefree base face in this axis-reaching sector is excluded.

For (A,B)=(1,2), d=2b and k=1, so
\[
\boxed{n=b(2\ell+1),\qquad m_{\max}\ge2b+1.} \tag{11}
\]
The same degree relation gives d/g divides B-A for g=gcd(u,v). Hence
axis-reaching faces with d>B-A cannot have gcd(u,v)=1; for (1,2),
\[
\boxed{\gcd(u,v)=2b.} \tag{12}
\]

## 6. Controls and repeated-root survivor

The zero-sum controls are outside the positive-k proof. For
C_0=x(1+xy), Z=y/(1+xy), the endpoint is sigma=C_0 Z=xy and
J(C_0,sigma)=C_0. For
H=y^2(xy-alpha), P=H^2+1/y, and
Q=H^3+(3/2)y(xy-alpha), the first remainder has a pole and
sigma=-(3/4)(xy-alpha) satisfies J(H,sigma)=(3/2)H.

The multiplicity threshold is real. Let
\[
z=x^2y,\qquad h=y(z-1)^3,\qquad \sigma=xy(z-1).
\]
Then J(h,sigma)=h, with (A,B)=(1,2), b=1, n=3, (u,v)=(6,4), and
d=2. Here W=z-1 satisfies the endpoint conditions. Moreover
Z=sigma/h=x/(z-1)^2 and J(h,Z)=1, so
\[
P=h^r,\qquad
Q=h^s+\frac{Z}{r h^{r-1}}
=h^s+\frac{x}{r y^{r-1}(z-1)^{3r-1}}
\]
is an exact rational Jacobian-one model with P polynomial and Q nonpolynomial.
Endpoint polynomiality alone therefore does not prove simultaneous original
polynomiality.

## 7. Remaining native-to-original interface

Let V^Q_{N_w} be the span of monomials in the original Q rectangle having
signed weight k-rd. Since R_{N_w}=\sigma/(r h^r), an actual polynomial RNS
input must satisfy
\[
\boxed{
\frac{\sigma}{r h^r}
+[t^{N_w}]\sum_{j<N_w}\mathscr C_j
\in V^Q_{N_w}.
} \tag{13}
\]
The lower coefficients determine the correction terms, and P must
simultaneously remain in its original rectangle. This is the exact remaining
native-to-original bridge, not a condition on an independently chosen tail.

**Verdict.** The all-order endpoint invariant excludes the maximal-squarefree
(1,2) sector and axis-reaching faces below the stated multiplicity threshold.
Repeated-root survivors and the original-support bridge remain open.
