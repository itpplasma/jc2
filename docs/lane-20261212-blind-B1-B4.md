# Blind packets B1--B4: resultant, weighted-top, Hurwitz and moment walls

This note triages and executes packets `Blind B1`--`Blind B4` of
[idea-inbox.md](idea-inbox.md) for the unrestricted plane Jacobian target
(\(P,Q\in\mathbb{C}[x,y]\), \(J(P,Q)=1\)).

## 1. Blind B1: resultant \(H=\operatorname{Res}_Y(P-u,Q-v)\) and \(dQ/dX=-1/P_Y\) (WALL / overlaps `W16_RESULTANT_DIRECT_MONICITY_NOGO`)

Along any formal branch \(Y_i(X,u)\) of \(P(X,Y)=u\) at \(X\to\infty\),
\(P_X+P_Y Y_i'=0\) gives \(\frac{d}{dX}Q(X,Y_i)=-J(P,Q)/P_Y(X,Y_i)\).
Thus a finite limit \(Q(X,Y_i)\to q_0(u)\) requires \(P_Y(X,Y_i)\sim cX^a\)
with \(a>1\) (since \(a=1\) produces a logarithm), and then the factor
\((q_0(u)-v)\) enters the leading \(X\)-coefficient of \(H\).

**Finite-order realization.** On the `PLAN.md` §4 non-Keller controls
\(P=x+x^2y\), \(Q=H_N=-y(1+U+\cdots+U^N)\) (\(U=1+xy\),
\(J(P,H_N)=1-(N+2)U^{N+1}\)), the branch \(y=(u-x)/x^2=-x^{-1}+ux^{-2}\)
has \(U=u/x\), \(P_y=x^2\) (\(a=2>1\)), \(Q\to0\), and
\(J(P,H_N)=1+O(x^{-N-1})\), satisfying \(dQ/dX=-1/P_Y\) to arbitrary finite
order in \(1/x\) (preserved under generic shears \(x=X+\lambda Y\),
\(y=Y\)) while the leading \(X\)-coefficient of \(H\) depends on \(v\).

**Wall.** Constant leading \(X\)-coefficient of \(H\) is equivalent to
integrality of \(X\) over \(\mathbb{C}[P,Q]\) (no affine missing prime,
`PLAN.md` A1 / `W16_RESULTANT_DIRECT_MONICITY_NOGO`); the local branch ODE
does not obstruct \(a>1\).

## 2. Blind B2: local expansion \(y=h(t)+b(s)t^{m+e}+\cdots\) and \((1,-(1+e))\)-weights (WALL / overlaps `C2`, `PLAN.md` §4)

**Proposition 1 (Refutation of the \(h=0\) cheapest test).** Fix \(m\ge1\),
\(e\ge1\), and weights \(w(x)=m\), \(w(y)=-(m+e)\). Every nonconstant
monomial \(x^\alpha y^\beta\) with \(w(x^\alpha y^\beta)=\alpha m-\beta(m+e)\le0\)
satisfies \(\beta\ge1\). Hence if \(P,Q\in\mathbb{C}[x,y]\) are both bounded
along \(x=t^{-m}\), \(y=b(s)t^{m+e}+\cdots\) with \(h(t)=0\), then
\(P,Q\in\mathbb{C}+y\mathbb{C}[x,y]\), forcing \(y\mid J(P,Q)\), so
\(J(P,Q)|_{y=0}=0\ne1\).

**Wall for \(h\ne0\).** Polynomial shears \(y\mapsto y-p(x)\) remove only
*nonpositive* powers of \(t\) from \(h(t)\) (since \(x=t^{-m}\)), leaving
positive powers \(h(t)=c_a t^a+\cdots+c_{m+e-1}t^{m+e-1}\) with
\(1\le a<m+e\) (equivalently \(e>a-m\), the mixed-frame inequality `C2`).
Cancellation along \(y=h(t)\) allows polynomials of *positive*
\((m,-a)\)-weight (e.g. \(P=x+x^2y\) at \(m=1,a=1,h(t)=-t\)) to remain
bounded on the branch; this is the shared wall of `PLAN.md` §4
([local realization no-go](../research/experiments/source-first/local-realization-nogo-20261021/result.md)).

## 3. Blind B3: generic-fiber Hurwitz count \(\sum(e_i-1)=2g-2+d+r\) (DUPLICATE: `F10`, `G1-G3`, `G7`, `PLAN.md` §4)

The ramification identity \(\sum_i(e_i-1)=2g-2+d+r\) on a compactified
generic fiber \(P=u\) is recorded in `F10`, `G1-G3`, `G7`, and
[boundary-defect transport](../research/experiments/source-first/boundary-defect-transport-20261021/result.md).
The cheapest test (\(g=0,r=1\)) is already excluded for every counterexample
(`G1-G3`: generic linear target fibers have \(g\ge1\)), while on a single
fiber \(\mathbb{C}[z,(z-b)^{-1}]\) the polynomial \(Q=a(z-b)^d+c\) has
unit derivative \(da(z-b)^{d-1}\). Excluding ramified finite punctures on
\(g\ge1\) fibers is the open global gap of `PLAN.md` §4.

## 4. Blind B4: local \(L^{2D}\)-integrability and dyadic area bound (DUPLICATE / WALL: `early-rejection-20261005.md`)

On the local model \(x=t^{-m}\), \(y=h(t)+s t^{m+e}\) with \(|s|\le R\)
(representing \(F^{-1}(B)\) near a missing prime of orders \((m,e)\)),
fixing \(x\) on the dyadic annulus \(T<|x|<2T\) fixes \(|t|=|x|^{-1/m}\),
so \(y\) fills a disk of radius \(\asymp|x|^{-1-e/m}\) and planar area
\[
  \operatorname{Area}(\{y:(x,y)\in F^{-1}(B)\})\asymp T^{-2-2e/m}.
\]
In particular, on Blind B4's cheapest test \(x=t^{-1}\), \(y=st^{D+1}\)
(\(m=1,e=D\)), the slice area is \(\asymp T^{-2D-2}\) (sharp exponent
\(\delta=0\)), and \(\int_{T_0}^\infty r^{2D}\cdot r^{-2D-2}\cdot r\,dr=\int r^{-1}\,dr=\infty\)
diverges logarithmically. Likewise on the polynomial control \(P=x+x^2y\)
(\(m=1,e=1\)), \(|x+x^2y|\le R\) gives slice area \(\pi R^2|x|^{-4}=\pi R^2 T^{-4}\).
Thus the \(L^{2D}\) moment / \(O(T^{-2D-2-\delta})\) area bound is an exact
detector for missing primes with \(e\le D\), with no source producer
(already parked in [early rejection](early-rejection-20261005.md) and
[parked bridges](parked-bridges.md)).
