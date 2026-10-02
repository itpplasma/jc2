# Independent review B: commuting dilation control and missing Keller rows

VERDICT: PASS for the frozen universal-weight mathematical claims, with the
monodromy erratum below. This control refutes the dilation-only repair; it
is NOT a Keller counterexample and does NOT refute the zero-count claim.

Frozen author: sol-joint-20261002-workerB.md, verified SHA-256
851f215ec11b790b7d63dd190bdcd4544daf73d7e93330b6c9cdbf8d19fd14fb.
Author/task-start base: 1c31b4fefc97e258b4545d3ac71fca91ccdaab61;
author/task-start full HEAD patch SHA-256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
Controller subsequently reports shared-state patch SHA-256
31a7f3ee00ca6a84949d7df5ebccca468bbf65946164c7dfa19e3de41531778e.
This review audits only the frozen mathematical author, not shared-state edits.
No original frozen artifact is rewritten.

## 1. Independent source and Lie-algebra reconstruction

Fix any positive coprime integers 1<r<s. Put d=r+4s, z=xy^4,
W=d-3z, X=x partial_x, Y=y partial_y, and

V=5x^2 y^4 partial_x-2xy^5 partial_y,
A=X+V/d, B=Y+4V/d.

All fields are polynomial on the SAME whole affine plane. Direct calculation
gives divV=0, [X,V]=V, [Y,V]=4V, [X,Y]=0. Hence

divA=divB=1, [A,B]=(4/d)V-(4/d)V=0.

Explicitly,
A=(x(1+5z/d), -2yz/d),
B=(20xz/d, y(1-8z/d)).

Taking their determinant independently yields
Delta=xy[(1+5z/d)(1-8z/d)+40z^2/d^2]=xyW/d.
The characteristic/cofactor calculations are
Az=zW/d, Bz=4zW/d,
AW=-3zW/d, BW=-12zW/d,
A Delta=B Delta=Delta.

Both fields vanish simultaneously only at origin. Their weighted sum
rA+sB=x(r+5z)partial_x+y(s-2z)partial_y has divergence r+s and only
origin as its complete finite zero set: off the axes a zero would require
-r/5=s/2. Its origin spectrum is r,s. Rational companions H,h from the
frozen flow control remain valid for this same field, with J(h,H)=r+s.
No extra finite saddle or zero is omitted.

## 2. Exact two-parameter flow and composition

For generic x0,y0 with z0=x0 y0^4!=0,d/3, define

rho=exp(tau_A), sigma=exp(tau_B),
D=1+(3z0/d)(rho sigma^4-1), w^3=D,
x=x0 rho w^5, y=y0 sigma w^(-2), w(1,1)=1.

Then z=z0 rho sigma^4/D. Differentiating logD gives
partial_tau_A logD=3z/d, partial_tau_B logD=12z/d.
The coordinate logarithmic derivatives are exactly

(1+5z/d,-2z/d) for A,
(20z/d,1-8z/d) for B.

Thus these formulas solve the actual commuting polynomial fields.
For a=rho sigma^4, k=3z0/d, first-step D1=1+k(a1-1) and
updated k1=k a1/D1. Direct multiplication gives

D1[1+k1(a2-1)]=1+k(a1a2-1).

Near the identity the unique cube-root germs therefore compose as w1w2;
rho and sigma multiply independently. The formal joint composition law
is genuine and does not eliminate global algebraic branching.

D=0 is a smooth nonempty divisor INSIDE Gm2: its rho derivative is
(3z0/d)sigma^4!=0, and its required rho sigma^4 value is nonzero.
The normalization w^3=D has exact ramification index 3. Its coordinate
field contains w because

w=(x/(x0 rho))(y/(y0 sigma))^2.

Therefore this is not an auxiliary cover. At its generic ramification
place, ord_w x=5, ord_w y=-2, so the endpoint genuinely escapes the
whole affine source while both group parameters stay finite and nonzero.

MONODROMY ERRATUM: w->zeta w gives
x->zeta^5 x=zeta^2 x,
y->zeta^(-2)y=zeta y.

The frozen single-flow author and its earlier independent review said
both coordinates acquire zeta^2. That sentence is incorrect. The correct
phases still give three distinct coordinate branches and leave the
ramification/escape verdict unchanged. Their old hashes are preserved;
this review supplies the correction without rewriting frozen inputs.

## 3. Entire rational character lattice: independently derived

Suppose a nonzero rational f has Af=m f and Bf=n f with constant weights.
At any affine prime g occurring with nonzero multiplicity in div(f),
the logarithmic derivative A(f)/f can have no g-pole. All other factors
are units in the DVR at g, so this forces g|A(g). Similarly g|B(g).
Thus both fields are tangent to g=0. Their determinant must vanish there.
Since x,y,W are distinct irreducibles and factor Delta, the prime is
one of these three. W is irreducible because it is primitive and linear
in x over C[y], with coprime coefficients y^4 and nonzero d.

Unique factorization consequently gives f=C x^a y^b W^e, a,b,e in Z.
There is no additional affine unit, since C[x,y]^*=C*.
Exact logarithmic differentiation then gives

Af/f=a+(5a-2b-3e)z/d,
Bf/f=b+4(5a-2b-3e)z/d.

These are constant iff 5a-2b-3e=0. Thus m=a,n=b are integers, and the
ENTIRE rational character lattice is

{(m,n) in Z^2:m=n mod3},
f=C x^m y^n W^((5m-2n)/3).

Conversely every displayed lattice point gives a rational character.
The lattice has index 3; weights (1,0),(0,1) are absent even rationally.
Polynomial characters additionally require all three prime exponents
nonnegative. This is an exact characterization, not a degree-bounded search.

## 4. Missing common coordinates, translations, and isotropy

Actual Keller dilation rows A=P D_P and B=Q D_Q have primitive characters
P,Q of weights (1,0),(0,1). The control fails these rows already in C(x,y).
It therefore cannot have the full common polynomial translation frame.

On the algebraic cover a^3=W, the fractional characters
P=x a^5, Q=y a^(-2) satisfy those weights and J_xy(P,Q)=d.
This follows independently from J Delta=PQ=xyW. But Q has a pole on
a=0, and these expressions do not descend to rational plane functions.
A prospective D_P=A/P has x coefficient (1+5z/d)/a^5. At W=0 its
numerator is 8/3, so its order-five pole cannot cancel. Polynomial
translation rows fail at a precise actual divisor, not by assertion.

The joint isotropy failure can be read without choosing coordinates on
the cover. On W=0, x=d/(3y^4), and

A=-(2/3)y partial_y, B=-(5/3)y partial_y,
5A-2B=0, while neither A nor B vanishes.

By contrast, for ANY actual Keller pair det(A,B)=PQ/kappa. The unit
Jacobian makes P,Q squarefree with no common irreducible curve and makes
their intersections transverse. On every component P=0, A itself vanishes
and B is generically nonzero; on every component Q=0 the roles reverse.
Every actual determinant divisor therefore has coordinate isotropy.
The control's extra W divisor has mixed isotropy (5,-2), exactly excluded.

The author's general constancy-of-isotropy claim also checks: any commuting
divergence-one A,B satisfy A Delta=B Delta=Delta. They are tangent to
each determinant component. If A vanishes along a component g, divA=1
forces its normal first-order coefficient to be one; A Delta=Delta then
forces g's multiplicity in Delta to be one. Both fields cannot vanish
there, since that would force determinant multiplicity at least two.
Where A is nonzero, B=phi A on the component; commutation gives A(phi)=0.
On an irreducible complex curve the constants of a nonzero rational
vector field are C, so phi is constant. No properness is used.

## Scoped conclusion

PASS for every positive coprime 1<r<s on the stated whole-plane source.
The commuting divergence-one dilation pair, determinant cofactors, rational
integrability, all-positive finite zero set, and genuine formal joint
torus composition coexist with finite cubic branching and escape.

The exact unfulfilled actual-source rows are primitive polynomial common
characters and their polynomial inverse-Jacobian translations; mixed
divisorial isotropy exposes the failure. The actual Keller joint frame
remains unrefuted. The at-most-one-zero claim remains unrefuted.

## Late bounded extension: exact-hash review scope

Read the complete 48-line sol-joint-20261002-extension.md and verified
SHA-256 2f9b73b4d3b251b01c19e7929a113daa05352bdcc67927048960efc27efb1869.
PASS for its mathematical control, character, pole, isotropy, monodromy,
and scoped no-go claims. The A/P order-five pole is correctly stated;
no D_Q pole is asserted. The explicit erratum has the correct two phases.

The 'every positive integer weighted direction' sentence is also valid
for the FIXED pair A,B: for arbitrary positive integers u,v, the rational
character x^(3v)y^(-3u)W^(5v+2u) is annihilated by uA+vB, by the lattice
formula. Thus this sentence does not accidentally change d or the source.

The final product-normalization sentence is contextual and consistent
with worker A's exact coordinate-change derivation. This review does not
independently promote worker A's separate result or any shared proof state.
The extension's proved consequence remains precisely: commuting polynomial
divergence-one dilations, their determinant cofactors and formal algebraic
torus composition do not force unramified joint flow or completeness.
Primitive polynomial outputs and common polynomial translations are absent;
full Keller hypotheses and the at-most-one-zero assertion remain unrefuted.
