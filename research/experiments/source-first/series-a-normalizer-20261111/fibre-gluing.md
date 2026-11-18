# Rational Jacobian mates in Wright's ring

Can two components of one affine fibre always obstruct a Jacobian mate in
Wright's ring? Put $S=\mathbb C[x,y]$, $h=x^3y-x$, and
$A=\mathbb C[y,xy,x^2y,h]$. For $P\in A$, a rational mate is
$T\in\mathbb C(x,y)$ with $J(P,T)=P_xT_y-P_yT_x=1$.
The boundary line $E$ in Wright's chart has equation $t=0$, where

$$
x=t^{-1},\qquad y=t^2+t^3w,\qquad h=w,\qquad
A=S\cap\mathbb C[t,w]. \tag{1}
$$

Call $P$ horizontal on $E$ if $P(0,w)$ in this chart is nonconstant.
[Ring identity, equation (7) and its proof](../../cross-library/first-binomial-branch-20261118/result.md)

## The obstruction after a target change

Suppose there is a pair in $A$ with nonzero constant Jacobian and
nonconstant image of $E$. A polynomial automorphism of the target keeps
both outputs in $A$ and preserves the nonconstancy of this image.
In the last step of Kaliman's proof, after a target automorphism giving
outputs $U,V$, every fibre of $P=U+bV$ is irreducible for all but
finitely many $b\in\mathbb C$. At most one further $b$ makes $P$
constant on $E$, since two would make both $U,V$ constant there.
Choose any remaining $b$ and rescale the second output to normalize the
Jacobian. The selected $P$ is horizontal, has no critical point and has
only irreducible affine fibres. The target change may change both degrees
and weighted leading forms. [Kaliman, main theorem and end of its proof, pp. 45 and 50](https://doi.org/10.1090/S0002-9939-1993-1106179-7)

Conversely, take any horizontal $P\in A$ with no critical point and only
irreducible affine fibres. A rational mate then gives a mate in $A$.
Indeed, let $D=J(P,\cdot)$. If $T$ has a pole of order $m>0$ on
an irreducible affine curve $f=0$, differentiating $f^{-m}$ shows that
$f\mid Df$, since otherwise $DT$ has order $-m-1$. The induced
derivation on the curve is nonzero because $P_x,P_y$ never vanish
together. Its constants are $\mathbb C$, so $P=c$ on that curve.
Irreducibility and smoothness give $f=P-c$ up to a scalar.
The residue of $(P-c)^mT$ along it is a constant $a$, since its
derivative vanishes there. Subtract $a/(P-c)^m$ to lower the pole order.
Repeating at the finitely many poles gives a mate $Q\in S$.
[Full principal-part theorem, §2](https://github.com/itpplasma/jc2/blob/c63b7036/research/r28-integrable-systems/02-native-polar-torsion.md)

The only possible denominator of $Q$ in (1) is a power of $t$. Write
$p(w)=P(0,w)$. If $Q=t^{-m}a(w)+O(t^{1-m})$ with $m>0$ and
$a\ne0$, the two expressions for the same Jacobian give

$$
J_{t,w}(P,Q)=m p'(w)a(w)t^{-m-1}+O(t^{-m}),\qquad
J_{t,w}(P,Q)=-t. \tag{2}
$$

Since $p'\ne0$, (2) rules out the pole. Thus $Q\in A$. The resulting
pair is noninvertible since its outputs generate a subring of $A$ and
$x=t^{-1}\notin A$.

## A smooth example with no affine splitting

Let $X,Y$ be independent variables. Define Briançon's polynomial $g$
and its pullback $P$ by

$$
s=1+XY,\qquad k=1+Xs,\qquad
g=k^2(s^2+Y)-\tfrac53ks-\tfrac13s,\qquad
P(x,y)=g(x^2,-y). \tag{3}
$$

Every affine fibre of $g$ is smooth and irreducible. On $X=0$,
$g(0,Y)=Y-1$. Thus $X$ has a simple zero on each fibre and cannot
be a square in its function field. Adjoining $x$ with $x^2=X$ gives
an integral fibre for every value. The cover is étale off $x=0$, and
$P_y=-1$ on $x=0$, so every fibre of $P$ is smooth.
[Dimca and Sticlaru, (1.5) and Theorem 1.7](https://arxiv.org/html/2406.19795v4)

Substitution of (1) gives $s=-tw$, $k=1-w/t$, and hence

$$
P=(t-w)^2(w^2-1-tw)-\tfrac53w^2+2tw,\qquad
P(0,w)=w^4-\tfrac83w^2. \tag{4}
$$

In particular $P\in A$ is horizontal. This substitution also appears
for the original Briançon polynomial with the opposite sign of $w$.
[Cassou-Noguès, §II.1(a)](https://www.impan.pl/shop/en/publication/transaction/download/product/85201)

Over $K=\mathbb C(c)$, the field of rational functions in the fibre
value $c$, put $B=8k^2-4k-1$ and $v=6cX+B$. On $g=c$,

$$
3cX^2+BX=3k^3(k-1),\qquad v^2=B^2+36c k^3(k-1). \tag{5}
$$

These equations recover $X=(v-B)/(6c)$ and $Y=(k-1-X)/X^2$.
The quartic on the right has discriminant $-559872c^2(9c+16)^2$.
Its smooth completion is elliptic, with $dk/v$ nowhere vanishing.
Over the algebraic closure of $K$, (5) gives zeros of $X$ of orders
three at $(k,v)=(0,-1)$ and one at $(1,3)$. Indeed
$(v-B)(v+B)=36c k^3(k-1)$, with $v+B\ne0$ at both points.
The two points at infinity are poles of order two of $X$.
The double cover $x^2=X$ branches exactly at the two zeros, so its
smooth completion has genus two by Riemann–Hurwitz.

Differentiating (5) at fixed $k$ and using $k_Y=X^2$ gives
$J_{X,Y}(g,k)=-v/3$. Pullback by $(X,Y)=(x^2,-y)$ gives

$$
J_{x,y}(P,k)=2xv/3,\qquad
dT=\frac{3\,dk}{2xv}\quad\text{on the generic fibre if }J(P,T)=1. \tag{6}
$$

At a simple branch of the double cover the pullback of $dk/v$ vanishes
to order one. The orders of $x$ over the two zeros of $X$ are three
and one, respectively. Thus the differential in (6) has exactly one pole,
of order two. A rational primitive would have exactly one simple pole and
therefore give a degree-one map of a genus-two curve to the projective
line. This is impossible. [Earlier double-cover calculation and independent review](https://github.com/itpplasma/jc2/tree/c63b7036/research/autonomous-20260922/briancon-double-cover-low)

The same $P$ realizes the six-sheet binomial profile before any target
change. Take $Q=-2h^2-3(1-x^2y)$. The highest terms for weights
$1,-2$ on $x,y$ are $h^4,-2h^2$ in $P,Q$, respectively. In (1),

$$
Q=-2w^2+3tw,\qquad
P-\tfrac14Q^2-\tfrac43Q=t^2(\tfrac34w^2-1-tw). \tag{7}
$$

The image of $E$ is the parabola defined by the left side of (7), since
$Q(0,w)=-2w^2$. Its transverse parameter vanishes to order two.
To count sheets, fix the transcendental value $Q=b$ and substitute
$t=(b+2w^2)/(3w)$ into (4). Then

$$
P=\frac{(w^2-b)^3-3b^2+24bw^2-12w^4}{27w^2}. \tag{8}
$$

Over $\mathbb C(b)$ the numerator has degree six in $w$ and constant
term $-b^2(b+3)\ne0$. The rational function has degree six, and $t$ is
recovered from $b,w$, which gives the claimed field degree. On the
source line $x=0$, both $P$ and $Q$ are even in $x$, so their Jacobian
vanishes there. This six-sheet pair realizes the stated weights, smooth
irreducible first-output fibres and transverse order two in a single
source. Its Jacobian fails the Keller hypothesis.

## The five-sheet comparison

The five-sheet polynomial pair in the binomial-branch calculation has first
output $H=h^2+y+xy^2$. On $H=c$, completing the square in $y$ gives

$$
W=H_y=2(x^6+x)y+1-2x^4,\qquad
W^2=4cx^6-4x^4-4x^3+4cx+1. \tag{9}
$$

The sextic at $c=1$ has resultant $-1244659712$ with its derivative.
Thus the generic sextic is squarefree. It gives the function field of
the fibre since $y$ is recovered from $x,W$. A mate would have
$dT=-dx/W$ there. This nonzero differential is holomorphic on the
smooth completion, including at each simple branch point and at both
points at infinity. A rational function with holomorphic derivative on a
complete curve is constant. Thus this fixed $H$ admits no rational mate
of any degree. [Five-sheet pair](../../cross-library/first-binomial-branch-20261118/result.md)

## Remaining question

For pairs whose image of $E$ is nonconstant, (1)–(2) reduce existence
to a single question. Does some horizontal $P\in A$ with smooth,
irreducible affine fibres have an exact differential
$-dx/P_y$ on its generic fibre or equivalently $dy/P_x$ when $P_x$ is nonzero?
Equations (3)–(6) realize all the stated geometric conditions and fail
exactness. They rule out using a reducible affine fibre as a necessary
feature of these first outputs. They exclude no previously surviving
Keller profile. The case where both outputs are constant on $E$ is
outside this reduction.
