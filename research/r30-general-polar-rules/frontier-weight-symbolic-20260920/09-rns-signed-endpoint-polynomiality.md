# RNS signed-face endpoint polynomiality and multiplicity obstruction

20 September 2026. **AUTHOR-DERIVATION / UNREVIEWED.**

Base: `main@b2bfbfea6438300cee24c7eb3951614a344eaad4`.

This packet records a new signed-face endpoint obstruction derived from the exact native recurrence. It is deliberately scoped: it excludes the maximal-squarefree ((1,2)) sector and a larger bounded-multiplicity family, but it does **not** close unrestricted RNS.

## 1. Setup

Let the shared first signed face be
[
h=H_E=x^a y^b C(z),qquad z=x^B y^A,
]
with (C(0)
e0), (n=deg Cge1), signed weight
[
w(x)=-A,qquad w(y)=B,qquad 0<A<B.
]
Put
[
d=w(h)=Bb-Aa,qquad k=B-A>0.
]
The northeast exponent of (h) is
[
u=a+Bn,qquad v=b+An.
]
Assume (d>0) and
[
operatorname{in}_wP=h^r,qquad operatorname{in}_wQ=eta h^s,qquad J(P,Q)=kappa.
]

Define
[
mathscr P(t)=t^{rd}P(t^Ax,t^{-B}y),qquad
mathscr Q(t)=t^{sd}Q(t^Ax,t^{-B}y).
]
Then
[
J(mathscr P,mathscr Q)=kappa t^{N_w},qquad
N_w=(r+s)d-k.
]

## 2. Endpoint extraction lemma

There is a rational homogeneous function
[
sigmainmathbf C[x,y,h^{-1}],qquad w(sigma)=k,
]
such that
[
oxed{J(h,sigma)=kappa h.}	ag{1}
]

### Derivation

In (R=mathbf C[x,y,h^{-1}]), the unit (mathscr P/h^r) lies in (1+tR[[t]]), so rational binomial powers are defined formally. Subtract first
[
mathscr C_0=eta h^s(mathscr P/h^r)^{s/r}.
]
Inductively, suppose the current remainder begins at row (j<N_w):
[
t^jB_j+O(t^{j+1}).
]
The Jacobian equation gives (J(h^r,B_j)=0), hence (J(h,B_j)=0). Since (B_j) is homogeneous of weight (sd-j), contraction with the Euler field (E=-Axpartial_x+Bypartial_y) gives
[
dB_j=rac{sd-j}{d}rac{B_j}{h},dh.
]
Therefore
[
mathscr C_j=t^jB_j(mathscr P/h^r)^{(sd-j)/(rd)}
]
commutes with (mathscr P) and removes row (j). After the finite elimination (j=1,dots,N_w-1),
[
mathscr Q-sum_{j<N_w}mathscr C_j
=t^{N_w}R_{N_w}+O(t^{N_w+1}),
]
and the first inhomogeneous row is
[
J(h^r,R_{N_w})=kappa.
]
Set
[
sigma=rh^rR_{N_w}.
]
Then (1) follows, and (w(sigma)=k).

This is the signed-face form of the first inhomogeneous native row. It does **not** assert termination or polynomiality of the corrected formal series.

## 3. Exact one-variable endpoint equation

Since (w(sigma)=w(xy)=k), write
[
sigma=xy,W(z),qquad Winmathbf C(z).
]
A direct calculation from (1) gives
[
oxed{
(a-b)W+kzrac{C'}C W-dzW'=kappa.
}	ag{2}
]

## 4. Polynomiality of the extracted endpoint

Every rational solution of (2) is polynomial:
[
oxed{Winmathbf C[z],qquad sigmainmathbf C[x,y].}	ag{3}
]

At a nonzero root (alpha) of (C), multiplicity (m>0), a pole of (W) of order (ell>0) would give leading coefficient
[
alpha(km+dell)w_{-ell}
]
in (2), impossible since (k,d,m,ell>0). At a non-root finite point the derivative term alone has the highest pole order.

At (z=0), because (C(0)
e0), a pole (Wsim w_{-M}z^{-M}) would require
[
a-b+dM=0.
]
Thus (b>a) and (b-a=Md). But
[
d=Bb-Aa=B(b-a)+(B-A)age B(b-a)>b-a,
]
contradicting (b-a=Md) for (Mge1). Hence (W) has no finite poles and is polynomial.

## 5. Divisor and degree invariant

At every root (alpha) of (C), regularity of (2) forces
[
W(alpha)=0,
]
so
[
oxed{operatorname{rad}(C)mid W.}	ag{4}
]
These zeros are simple. Taking the finite value of (2) at a root of multiplicity (m_alpha) gives
[
oxed{
alpha W'(alpha)(km_alpha-d)=kappa.
}	ag{5}
]
In particular (km_alpha
e d).

At (z=0),
[
oxed{(a-b)W(0)=kappa,}	ag{6}
]
so (a
e b) and (W(0)
e0).

Let (ell=deg W). The highest-degree coefficient in (2) gives
[
a-b+kn-dell=0.
]
Since (u-v=a-b+(B-A)n=a-b+kn),
[
oxed{dell=u-v.}	ag{7}
]
Thus (u>v).

The complete necessary endpoint package is therefore
[
oxed{
egin{gathered}
sigma=xyW(x^By^A)inmathbf C[x,y],\
W(0)=kappa/(a-b),quad W	ext{ squarefree},quad operatorname{rad}(C)mid W,\
ddeg W=u-v,\
alpha W'(alpha)(km_alpha-d)=kappa
quad(alpha:C(alpha)=0).
end{gathered}}	ag{8}
]

## 6. Axis-reaching multiplicity obstruction

Now take
[
h=y^bC(x^By^A),qquad a=0.
]
Then (d=Bb), (u=Bn), (v=b+An), and (7) becomes
[
kn-dell=b.
]
If (alpha_1,dots,alpha_ell) are the roots of (W), put (m_i=0) for roots not belonging to (C). Since (operatorname{rad}(C)mid W),
[
n=sum_i m_i,
]
hence
[
oxed{sum_{i=1}^{ell}(km_i-d)=b>0.}	ag{9}
]
Therefore at least one root satisfies
[
oxed{
m_{max}>rac d k=rac{Bb}{B-A}.
}	ag{10}
]

Consequently:

> **Bounded-multiplicity exclusion.** If
> [
> H_E=y^bC(x^By^A),quad 0<A<B,quad C(0)
e0,
> ]
> and every root of (C) has multiplicity at most (Bb/(B-A)), then no polynomial Keller pair can have shared first signed forms (H_E^r,eta H_E^s).

In particular every squarefree base face is excluded.

## 7. Primitive ((1,2)) consequence

For ((A,B)=(1,2)),
[
h=y^bC(x^2y),qquad d=2b,qquad k=1.
]
Equations (7),(9) give
[
oxed{n=b(2ell+1),qquad m_{max}ge2b+1.}	ag{11}
]
Hence the maximal-squarefree even-(u) subcase is impossible for arbitrary (r,s), without a finite-row truncation argument.

There is also an arithmetic consequence. Writing (g=gcd(u,v)), (7) implies
[
oxed{rac dgmid B-A.}	ag{12}
]
For an axis-reaching face, (d=Bb>B-A), so (gcd(u,v)=1) is impossible. In the ((1,2)) case,
[
oxed{gcd(u,v)=2b.}	ag{13}
]

## 8. Controls

The standing rational controls are not falsely excluded.

For
[
C_0=x(1+xy),qquad Z=y/(1+xy),
]
the relevant weight has zero sum ((k=0)); the extracted endpoint is (sigma=C_0Z=xy), satisfying (J(C_0,sigma)=C_0). The positive-(k) divisor argument above does not apply.

For
[
H=y^2(xy-alpha),quad
P=H^2+1/y,quad
Q=H^3+rac32y(xy-alpha),
]
the same zero-sum boundary occurs. Expanding the commuting term shows first remainder
[
-rac38(Hy^2)^{-1},
]
and the extracted endpoint is
[
sigma=-rac34(xy-alpha),
]
with
[
J(H,sigma)=rac32H.
]
Again no false polynomiality conclusion for (P) is made.

## 9. Sharp surviving repeated-root model

The multiplicity threshold is real. Let
[
z=x^2y,qquad h=y(z-1)^3,qquad sigma=xy(z-1).
]
Then
[
J(h,sigma)=h.
]
Here
[
(A,B)=(1,2),quad b=1,quad n=3,quad (u,v)=(6,4),quad d=2,
]
and (W=z-1) satisfies all conditions above.

Moreover
[
Z=sigma/h=x/(z-1)^2,qquad J(h,Z)=1,
]
so
[
P=h^r,qquad
Q=h^s+rac{Z}{rh^{r-1}}
=h^s+rac{x}{r,y^{r-1}(z-1)^{3r-1}}
]
is an exact rational Jacobian-one model. (P) is polynomial and (Q) is not. Thus endpoint polynomiality alone does not prove simultaneous original polynomiality.

## 10. Remaining native-to-original bridge

Let
[
V^Q_{N_w}=
operatorname{span}_{mathbf C}
{x^iy^j: 0le ile su, 0le jle sv, -Ai+Bj=k-rd}.
]
Since
[
R_{N_w}=sigma/(rh^r),
]
actual polynomial RNS input must satisfy the coupled original-support condition
[
oxed{
rac{sigma}{rh^r}
+[t^{N_w}]sum_{j<N_w}mathscr C_j
in V^Q_{N_w}.
}	ag{14}
]
The (mathscr C_j) are determined by the actual lower coefficients, while all coefficients of (P) must simultaneously stay inside the original (P)-rectangle. This is the exact remaining interface; it is not a condition on an independently chosen corrected tail.

**Verdict.** New all-order signed endpoint invariant. It closes the maximal-squarefree ((1,2)) sector and all axis-reaching (A<B) faces with (m_{max}le Bb/(B-A)). Repeated-root survivors remain, and unrestricted RNS is not claimed.
