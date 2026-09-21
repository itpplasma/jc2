# An (I=2) retained-embedding control on the same carrier

21 September 2026. Author discovery packet; independent review pending.
This is a scoped control for the first surviving intrinsic-excess sector. It
does not promote H_A, R1, or JC2, and it is not an actual Keller source.

## Contract and frozen inputs

The worktree was frozen at `main@75bb57826125a4f2f0a4ff333660d36b38668f21`.
The exact input files used here were:

| input | Git blob | SHA-256 |
|---|---|---|
| `R1-TUBE/retained-embedding-41a2251a-astra/proof.md` | `34c94d11f3bafea3e538b1c6d25cd8a11a7bf838` | `19962f5e07ac849390aefac5c8e490cc25f8f4ebc130fc9108b4418e20f19fee` |
| `R1-TUBE/source-equality-04b870fa-astra/proof.md` | `a8558e4c9406377d6f2f6934d29f9a583833ccaf` | `14e7c4bd0d3a7f244e71eb03786586ff81fe31119c5c58e9ad540e8ca67eaa52` |
| `R1-TUBE/source-equality-04b870fa-astra/global-control.md` | `3aad35f9563cb763d0f2ee2487cd8b13ca688ac8` | `d5e446916d148946b4ba63d59304f8b06c939623443e12210bc58c40bbac5acc` |
| `R1-TUBE/slack-one-445e31a3-astra/01-source-extension.md` | `529ff685c31791fc422416e1b77c0643c2bcca6f` | `50f7eaac9a864824dd018b9a301e64c2cf08122ec590de9ba8529f92d1e04d0e` |

The reviewed retained-embedding packet proves the common boundary-value and
order condition for literal source coordinates on an actual smooth affine
carrier (Y containing X = A^2) with one missing prime M. The reviewed
source-index identity allows an (I=2) equality record; it does not identify
the retained curve's higher-multiplicity local germ. I therefore test the
first concrete one-branch subcase: one multiplicity-three branch, one
ordinary-node pair, (L=0), and (J=e-1). This is a control, not a claim
that every (I=2) record has this profile.

For this scalar profile,

\[
 \mu-1=e+2(e-1),\qquad \mu=3e-1,
\]

and for e=3, d=mu-e=5. The source ledger would give defect
2(e-1)=4 at the multiplicity-three point and n=1 there, while an
ordinary two-branch point has n=mu-2e=2. The construction below realizes
the corresponding retained-cover/contact record on the SAME (Y) and SAME
open plane. It intentionally does not supply a target curve, finite map, or
Keller Jacobian.

## First bridge tested

The tempting bridge is:

> smooth affine Y, X=A^2 contained in Y, and M isomorphic to A^1,
> K_Y=(e-1)M, exact extension of dx wedge dy, literal source-coordinate
> compatibility, and the retained E-in-Y contact census already contradict
> the I=2 equality sector.

The explicit construction below falsifies that bridge at (e=3). The first
missing datum is the simultaneous actual finite map
\[
 \pi=(P,Q):Y\longrightarrow\mathbb A^2,
 \qquad dP\wedge dQ=\kappa\,dx\wedge dy,
\]
with its complete target divisor, source action, and infinity marking. The
unrelated finite map naturally present on this carrier has an affine critical
divisor and the wrong normal index. Thus this packet supplies an exact
same-carrier control, not a counterexample to Keller.

## 1. The carrier Y and its actual open plane

Let S=P^1_x times P^1_z, let D be the graph z=x^2, and put
\[
 Y=S\setminus D,\qquad M=Y\cap\{x=\infty\},
 \qquad X=Y\setminus M.
\]
On the finite (x)-chart set
\[
 y=\frac1{z-x^2}.
\]
Then X is A^2_(x,y), with inverse z=[x^2y+1:y]. On the other base chart
use u=x^{-1} and
\[
 w=-\frac{z}{1-u^2z}.
\]
The complete overlap is
\[
 x=u^{-1},\qquad y=u^4w-u^2,\qquad M=\{u=0\}.
\]
The regular function
\[
 W=x^4y+x^2
\]
on X is exactly w on the second chart. This is the graph-complement
carrier from the existing global-control packet, now used with a concrete
retained curve rather than an abstract cover.

The same chart calculation gives
\[
 K_Y=2[M],\qquad dx\wedge dy=-u^2\,du\wedge dw
   =d\bigl((u^2w-1)\,du\bigr).
\]
Thus the carrier has the e=3 canonical coefficient and a global exact
regular extension of the plane volume form. It is smooth affine, M is A^1,
and contains the literal original open plane X.

## 2. The irreducible retained curve

Define
\[
 \begin{aligned}
 G(u,w)&=u^5+(w-20)\bigl(u^4-w^3u^3
                 +w^{12}(w-10)(w-11)\bigr),\\
 H(x,y)&=x^5G\bigl(x^{-1},x^4y+x^2\bigr).
 \end{aligned}
\]
The second expression is a polynomial: every term of G has u-order
at most five. The curve E_X is V(H) in X, and E is its reduced closure in Y.
On the (u,w) chart,
\[
 H(u^{-1},u^4w-u^2)=u^{-5}G(u,w),
\]
so the closure is exactly V(G). Since G(0,w) is not identically zero, no
component of E is M.

The curve is irreducible over C, not just over a finite test field. Regard
G as a polynomial in u over C[w]. At the
prime (w-20), its monic leading coefficient is a unit, every lower
coefficient is divisible by w-20, and its constant coefficient
\[
 (w-20)w^{12}(w-10)(w-11)
\]
is not divisible by (w-20)^2. Eisenstein and Gauss therefore give
irreducibility in C[u,w]. The Laurent change (x,y) <->
(u,w)=(x^{-1},x^4y+x^2), together with H|_(x=0)=1, transfers this to H
in C[x,y]. Thus E is a single literal closed curve on the carrier.

## 3. Exact boundary/contact census

At the missing line,
\[
 G(0,w)=(w-20)w^{12}(w-10)(w-11).
\]
At w=0, put u=w^3 v and divide by w^12. The exact identity is
\[
 w^{-12}G(w^3v,w)=w^3v^5+(w-20)\bigl(v^4-v^3+(w-10)(w-11)\bigr).
\]
At w=0 the residual polynomial is
\[
 -20(v^4-v^3+110).
\]
It is squarefree: v^4-v^3+110 is coprime to
4v^3-3v^2 (the only possible common roots are 0 or 3/4, and
neither is a root). The implicit-function theorem therefore gives four
distinct smooth local branches
\[
 u=w^3v_j(w),qquad j=1,\ldots,4,qquad v_j(0)\ne0.
\]
All four branches meet the one geometric point (u,w)=(0,0) on M, and
each has intersection length ord(u)=3 with M. The fifth point above w=0
is retained: G(u,0)=u^4(u-20), and (u,w)=(20,0) in X is smooth and
unramified for the w-projection.

The retained point is deliberately only a cover point in this control; it is
not asserted to carry the singularity of a target triple branch. An actual
etale finite map to a singular target would impose that additional local
equation on the retained pullback. Supplying that equation is part of the
missing target-map datum identified in Section 4, not a consequence of the
carrier/contact calculation.

At a=10 and b=11,
\[
 G(u,a)=u^3\bigl(u^2+(a-20)(u-a^3)\bigr).
\]
The quadratic factor has two nonzero simple roots. Also
\[
 G_w(0,a)=(a-20)a^{12}(a-b)\ne0,
 \quad G_u(0,a)=G_{uu}(0,a)=0,
 \quad G_{uuu}(0,a)=-6(a-20)a^3\ne0.
\]
Hence the branch through (0,a) is smooth with parameter u, has
intersection length one with M, and satisfies `w-a = unit * u^3 + ...`.
It is therefore a missing ramification point of index e=3 for the
degree-five projection E^nu -> A^1_w. The other two points over each of
a,b are retained and unramified.

Consequently the exact marked projection record is:

| parameter | missing points | retained points |
|---|---|---|
| w=0 | four distinct normalization points over one M-point, each contact 3 | one point, unramified |
| w=10 | one point, ramification 3, contact 1 | two unramified points |
| w=11 | one point, ramification 3, contact 1 | two unramified points |

The generic degree is five because (G) is monic of degree five in (u).
The total missing contact is therefore
\[
4\cdot3+1+1=14,
\]
with precisely the I=2, e=3, N=1 pattern suggested by the source
ledger: a four-branch multiplicity-three defect at one parameter and two
node ends. No abstract cover has been substituted for the embedded curve;
the equations are on the same Y containing the same X=A^2.

The literal source coordinates pass the retained-embedding test. Along the
four branches at w=0, ord(x)=-3 and ord(y)=6. Along either simple missing
branch, ord(x)=-1 and ord(y)=2. In all cases the boundary values are
x=infinity and y=0, and the orders are exactly
the common (1:2) coordinate-order ratio multiplied by the intersection
length. Thus the actual coordinate condition from the retained-embedding
packet does not see an obstruction here.

## 4. The missing source datum is real

The carrier has an unrelated finite morphism
\[
 \Pi=(y,W):Y\to\mathbb A^2.
\]
On X,
\[
 \det D\Pi=-2x(2x^2y+1),
\]
which vanishes at affine points, and its boundary normal index is 2, not
e=3. It is therefore not the original Keller pair and cannot
realize the source action or complete target divisor required by R1.

This is the exact repair of the failed bridge: any exclusion consuming this
control must add a theorem about the SAME two global functions (P,Q), their
constant Jacobian, the complete finite normalization, and the marked target
infinity data. Smoothness of (Y), the open plane, (K_Y), an exact volume
form, the source-coordinate order condition, and even the embedded (I=2)
contact record do not suffice.

## Scope and review request

This packet is an author-level negative control for the proposed source-
geometry obstruction. It does not settle the two-multiplicity-two I=2
profile, arbitrary higher I, reducible support, special infinity, or the
actual Keller realization. It also does not assert that every (I=2) source
has the displayed contact census; that profile is the explicitly named
subcase tested.

A fresh review should reconstruct: the graph-complement carrier; the
Eisenstein irreducibility transfer to (H); the four-branch local expansion;
the two ramified simple ends; and the precise distinction between the
embedded control and the absent Keller finite map. The companion checker is
an exact algebraic oracle with deliberate mutation controls, not a proof of
the global source statements.
