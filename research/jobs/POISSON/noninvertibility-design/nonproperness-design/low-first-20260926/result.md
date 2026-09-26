# Exact universal collision for the decoded map

## Scope and setup

Work over a characteristic-zero coefficient field containing (1/2). Let

\[
D=1+x^2y,\qquad \phi_2(x,y)=(q,w,r)=(xD,D^2,2y+x^2y^2),
\]

with target surface (B_2: q^2r=w(w-1)). For any native polynomials (F,G\in B_2), define the decoded plane map

\[
\Psi_{F,G}(x,y)=\bigl(P(x,y),Q(x,y)\bigr)
 =\bigl(F(\phi_2(x,y))/2,\;G(\phi_2(x,y))\bigr).
\]

This is a conditional statement for every such (F,G); it does not assert that an admissible or bracket-one native pair exists.

## Exact collision

At (p=(1,0)), (D=1), so \(\phi_2(p)=(1,1,0)\). At (p'=(-1,-2)), (D=1+(-1)^2(-2)=-1), hence

\[
q=(-1)(-1)=1,\quad w=(-1)^2=1,\quad r=2(-2)+(-1)^2(-2)^2=0,
\]

and \(\phi_2(p')=(1,1,0)=\phi_2(p)\). This point lies on (B_2), since (q^2r=0=w(w-1)). Consequently

\[
P(p)=P(p')=F(1,1,0)/2,\qquad Q(p)=Q(p')=G(1,1,0).
\]

The factor (1/2) in (P) does not affect equality; it must be retained in the decoded map definition. Since (p\ne p'), \(\Psi_{F,G}\) is noninjective and therefore has no polynomial inverse, for every (F,G\in B_2). In particular, if a native bracket-one pair exists, its decoded map inherits this collision; the collision itself is independent of any bracket calculation.

## Nonproperness distinction

This is a two-point collision, not a nonproperness certificate. It supplies no escaping sequence, curve, or valuation whose decoded image remains bounded. Thus it proves noninvertibility of the decoded map by noninjectivity, but does not prove that the decoded map is nonproper. The native map ((F,G)) on (B_2) may remain injective: equality of its values at the shared target point \((1,1,0)\) says nothing about distinct native inputs.

## Exact scope, gap, and next test

The verification above is direct polynomial evaluation; no candidate coefficients or further source assumptions are needed for the universal collision. It establishes neither existence of a native bracket-one pair nor nonproperness of a decoded map. A distinct nonproperness result would require, for a specified (F,G), an explicit escaping source path (or exact algebraic valuation at infinity) along which both coordinates of \(\Psi_{F,G}\) stay bounded. No such path is provided here.
