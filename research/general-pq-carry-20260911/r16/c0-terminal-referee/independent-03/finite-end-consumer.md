# Conditional FE-to-four-inverses consumer, with finite holes retained

2026-09-16. Label: CONDITIONAL. The antecedent FE is not proved here.
This supplies the complete endgame, not a substitute for its missing input.

Let R=C[x,y], P,Q in R and J(P,Q)=kappa in C*. Put K=C(P), L=C(x,y),
and S=K tensor_(C[P]) R. FE means: every finite-Q missing point of the
smooth projective geometric generic P-fibre has ramification index one
for Q. A coordinate-projection ramification index is not this index.

## 1. The original generic fibre is geometrically integral

Let E be the relative algebraic closure of K in L and let B be the integral
closure of C[P] in E. The extension E/K is finite. Thus B is a finite normal
curve algebra over C[P]. Every element of B is integral over R as well;
since R is integrally closed in L, B is a subring of R.

Choose a nonconstant element b of B and an affine source line on which b
is nonconstant. Restriction gives a dominant morphism A1 -> Spec B, hence
a nonconstant morphism P1 -> Cbar, where Cbar is the smooth projective
completion of Spec B. Riemann-Hurwitz implies genus(Cbar)=0. Every point
of Cbar outside Spec B has all its preimages in the single missing point
of P1\A1. Surjectivity of the nonconstant projective-curve morphism shows
there is at most one such point. There is at least one since Spec B is a
positive-dimensional affine curve. Therefore Spec B is A1 and B=C[H]
for a polynomial H in R. In particular P=h(H) for h in C[T].

If deg h>1, take a root c of h'. The nonconstant polynomial H-c has a
complex zero. At that source point, dP=h'(H)dH=0, contradicting the
nonzero Jacobian. Thus h is affine-linear and E=K.

For completeness, the smooth projective model C of L/K then has
H^0(C,O_C)=K: its global functions form a finite field extension of K in
L, and E=K. Since C is smooth in characteristic zero it is geometrically
reduced. Stacks Project, Lemma 33.9.5 (tag 0366), gives geometric
connectedness. Over an algebraic closure it is still smooth, so distinct
irreducible curve components cannot meet; connectedness therefore makes
it geometrically integral. Its generic affine open Spec S has the same
property. No connected-generic-fibre assumption is left implicit.

## 2. Exact ramification inventory

Work over an algebraic closure k of K. Let Cbar be the resulting smooth
projective integral curve, g its genus, and n the degree of
Q:Cbar -> P1. It is nonconstant and separable, and n is the original
field degree [L:K(Q)]. Let r>=1 be the number of distinct poles of Q.
Their pole orders sum to n.

On the actual affine source the identity delta(Q)=1, with
 delta=J(P,-)/kappa, proves that dQ never vanishes. All finite ramification
therefore lies at the missing finite-Q points T. Riemann-Hurwitz gives

    2g-2 = -2n + sum_(v in T)(e_v-1) + sum_(Q(v)=infinity)(e_v-1)
         = -2n + sum_(v in T)(e_v-1) + n-r.

Equivalently,

    sum_(v in T)(e_v-1) = 2g-2+n+r.                     (RH)

Under FE the left side is zero. Since g>=0 and n,r>=1, necessarily

    g=0, n=1, r=1.                                    (1)

This has NOT yet proved that T is empty. Unramified finite holes would
contribute zero to (RH). They must not be erased by a puncture-count shortcut.
The degree statement does already imply L=K(Q)=C(P,Q).

## 3. Denominator cancellation on the actual entire affine plane

Write rational inverse coordinates using that field equality:

    x=A(P,Q), y=B(P,Q),  A,B in C(U,V).

We now prove R intersect C(P,Q)=C[P,Q], not assume it. The Jacobian condition
makes (P,Q) dominant and quasi-finite: at every point its differential is
invertible, so every algebraic fibre is zero-dimensional. In particular
P,Q are algebraically independent and substitution C[U,V] -> R is injective.

Let a(P,Q)/b(P,Q) be in R, where a,b are coprime in C[U,V]. If b is
nonconstant, choose an irreducible factor h of b. The nonconstant polynomial
h(P,Q) has a nonempty irreducible divisor C0 in A2. The image of C0 lies in
the target curve h=0. It cannot be a point, since the map is quasi-finite;
its closure is therefore the whole irreducible curve h=0. Because h does
not divide a, a does not vanish identically on h=0, and a(P,Q) has valuation
zero along C0. The denominator has positive valuation along C0. Their
quotient then has a pole along C0, contradicting membership in R.
Thus b is constant. Apply this argument separately to x and y to obtain
A,B in C[U,V]. These rational representations, followed by reduction of
numerator and denominator, give the inverse assembly; no denominator is
assumed to be a unit beforehand.

## 4. All four polynomial identities and the final puncture count

The original field representations give

    A(P,Q)=x, B(P,Q)=y.                                (2)

Define H(U,V)=P(A(U,V),B(U,V))-U. Substitution U=P,V=Q and (2) give
H(P,Q)=0. Injectivity of the substitution map implies H=0. Applying the
same argument to Q gives the other two identities:

    P(A,B)=U, Q(A,B)=V.                                (3)

Now R=C[P,Q], and after localizing in nonzero polynomials of P,
S=K[Q]. Hence the actual generic affine fibre is A1_K. It has no finite
missing point and exactly one place at infinity. Thus |T|=0 and the full
puncture count is one, derived AFTER the polynomial inverse, not assumed
from (RH).

## 5. D1 consumer and the still-missing implication

At a geometric finite place let Q-a=t^e. The normalized derivation is
( e t^(e-1) )^-1 d/dt. If e>1, any full finite k[[Q-a]]-lattice contains
(Q-a)^M t for some M. Its successive derivatives have nonzero coefficients
and valuations 1+e(M-j), unbounded below. A finite lattice cannot be stable.
Therefore constructing the lattice requested in D1 at all finite places
would imply FE, and the preceding argument would finish all four identities.

What remains unproved is exactly that construction, equivalently FE, for
an arbitrary polynomial Keller pair. Stability of S, an infinite
localization, does not construct a finite stable lattice in the integral
finite-Q normalization. This consumer does not resolve that implication.

## Sources and evidence

The primary Riemann-Hurwitz formula and its characteristic-zero different
multiplicity were checked in Stacks Project Section 53.12, tag 0C1B.
The geometric connectedness criterion was checked in Section 33.9, tag 0366.
Repository inputs: P1 source identity at b91484183ef88ad999f395a528b1a02dda18b2c6;
P2 degree-one assembly in note 05 at 2fd3e4eb3de015eceb3ce58624512eb6134c6e3a;
U3 terminal record at e7eb4cdb0dbf55b4b3d97c112f8ac70c8888a803; D1 local
trace-dual theorem at 0b5156994ca94dcff8499b2c23176aecc8f378bb.
The cross-lane checker tests all four identities on a nontrivial polynomial
automorphism as a calibration, not as a proof for arbitrary inputs.

OPEN
