# M2 coordinate-residue and section-filtration control

Status: `AUTHOR-DERIVATION`, independently reviewed with scope by Luna review 186.
This note records a restriction and a falsifier, not a JC2 proof.

## Setup

Let (S) be a normal affine domain, (B=mathbf C[x,y]subset operatorname{Frac}S), and suppose (operatorname{Spec}Bhookrightarrowoperatorname{Spec}S) is an open immersion with the same fraction field. Let (E) be a missing height-one prime of (S), with valuation (v_E). Assume (P,Qin S) are algebraically independent. At a finite missing divisor choose (din S) with positive order at every missing prime and set

\[
J_n=S\cap d^nB,qquad F_n=d^{-n}J_n.
\]

## Coordinate-residue lemma

At least one of (v_E(x),v_E(y)) is negative. Otherwise the valuation center would define a morphism to (operatorname{Spec}B), and its composition with the open immersion would give two centers in the separated scheme (operatorname{Spec}S), contradicting that (E) is missing.

Moreover, the rational pencil ([x:y]) has constant generic value on (E). If the two orders differ, the value is (0) or (infty). If both equal (-m<0), let (	heta) be the residue of (y/x). If (	heta) were transcendental over (mathbf C), the highest homogeneous part of every nonconstant polynomial (f(x,y)) would evaluate nontrivially at ((1,	heta)), giving (v_E(f)=-mdeg f<0). This contradicts regularity of the nonconstant elements (P,Qin S). Hence (	hetainmathbf C). The same argument applies to every polynomial coordinate pair generating (B).

This does **not** say that every polynomial function regular at (E) has constant residue: in the explicit control below, (t=xy^2+y) is regular on (E) and has nonconstant residue.

The section filtration always satisfies

\[
F_nF_m\subseteq F_{n+m},qquad B=\bigcup_{n\ge0}F_n
\]

provided (d) has positive order at all missing height-one primes. If (J_n=gS), then (J_nB=d^nB) forces (g=c,d^n) with (cinmathbf C^*). A contradiction requires the additional condition ((J_n)_E=S_E), or equivalently a pole-semigroup assertion; that condition is not automatic because valuation semigroups can have gaps. The exact logarithmic identity for (a=d^kx,b=d^ky) is

\[
d,da\wedge db-kb,da\wedge dd+ka,db\wedge dd=d^{2k+1},dx\wedge dy.
\]

It gives divisor balance but no branch selector by itself.

## Explicit polynomial-plane control

Take

\[
h=x,quad t=xy^2+y,quad z=xy+1,quad
S=\mathbf C[h,t,z]/(z^2-z-ht).
\]

Then (S) is smooth normal and

\[
X=D(h)\cup D(z)=Y\setminus E,qquad E=(h,z)\simeq\mathbf A^1_t.
\]

Set (P=h+t^2, Q=t^3-t). The ring (S) is generically degree six over (mathbf C[P,Q]); the missing image is the nodal cubic

\[
d=Q^2-P(P-1)^2=0,qquad (P,Q)=(t^2,t^3-t).
\]

Writing

\[
K=h^2+(3t^2-2)h+3t^4-4t^2+1,
\]

gives (d=-hK). At (t=pm1), the missing points lie over the node ((1,0)), while (K=0) is transverse retained. For (J_n=S\cap d^nB),

\[
a=dx=-h^2K,quad b=dy=-K(z-1),quad B=S[a/d,b/d],
\]

and in this model (J_n=K^n(h,z-1)^n). The ideal ((h,z-1)) is invertible but nonprincipal, and the coordinate pencil is constant on (E): ([a:b]|_E=[0:1]). Thus two sections, finite Rees generation, and the logarithmic identity do not produce a branch selector.

The control is explicitly non-Keller:

\[
J(P,Q)=(2z-1)(3t^2-1).
\]

It is therefore a polynomial-plane cross-branch falsifier for the proposed section/principality shortcut, not a JC2 counterexample.

## Exact first open bridge

The unproved implication needed for a contradiction remains

\[
J(P,Q)=1\Longrightarrow	ext{a genuinely new Keller-specific branch selector or section obstruction exists}.
\]

The coordinate pencil is forced to be constant, not nonconstant. Multiple missing components, valuation gaps, target infinity, cusps and unibranch strata remain outside this lemma. Unrestricted JC2 remains open.
