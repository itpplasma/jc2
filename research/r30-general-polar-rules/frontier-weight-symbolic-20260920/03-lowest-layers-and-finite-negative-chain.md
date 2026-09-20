# Lowest hyperbolic layers and the finite negative-chain frontier

20 September 2026. **AUTHOR-DERIVATION / SCOPED FRONTIER NOTE.**
Base inspected: `main@05d79e669526b22f062d7429552e0a98db987567`.
This note audits and repairs a proposed lowest-weight argument. It does not
promote a JC2 conclusion and it does not identify an arbitrary missing
divisorial valuation with a monomial hyperbolic grading.

The homogeneous no-mate theorem is already recorded separately. The useful
new content here is the exact lowest-layer dichotomy and the isolation of a
finite negative-layer cancellation chain.

## 1. Hyperbolic grading

Fix coprime (a,b>0) and
[
w(x)=-a,qquad w(y)=b,qquad sigma=b-a.
]
For a (w)-homogeneous polynomial (F), write (w(F)) for its weight.

For homogeneous (F,G),
[
w(J(F,G))=w(F)+w(G)+a-b=w(F)+w(G)-sigma.
]

The existing hyperbolic no-mate theorem says that if a nonconstant
homogeneous (H) has a polynomial mate
[
J(H,R)=cinmathbf C^	imes,
]
then (H) is a scalar multiple of (x) or (y). Its proof must retain the
possible (T^k)-cancellation edge case before concluding the monomial
prefactor has exponent zero.

## 2. Homogeneous Jacobian-zero common-root lemma

Let (F,Ginmathbf C[x,y]) be nonconstant and homogeneous with weights
(p,q), and suppose
[
J(F,G)=0.
]

Let
[
E=-axpartial_x+bypartial_y.
]
In the rational function field, (dFwedge dG=0) gives
(dG=ho,dF). Contracting with (E) yields
[
qG=ho,pF.
]

If exactly one of (p,q) is zero, this is impossible for two nonconstant
polynomials. If (p=q=0), then both polynomials lie in
[
mathbf C[T],qquad T=x^by^a.
]

If (p,q
e0), they must have the same sign. Otherwise integration of the
displayed logarithmic relation makes a nonconstant polynomial product
constant. For the same-sign case,
[
pF,dG=qG,dF,
]
so
[
G^{|p|}=cF^{|q|}
]
after cancelling the common sign. Put
[
d=gcd(|p|,|q|),qquad
r=|p|/d,qquad s=|q|/d.
]
Unique factorization gives
[
F=alpha H^r,qquad G=eta H^s
]
for a polynomial (H). The (C^	imes)-action defined by the grading is
connected and permutes the finitely many irreducible factors only trivially,
so (H) may be taken homogeneous.

Thus every nonzero-weight homogeneous dependent pair is a coprime power pair
of one homogeneous primitive root after extracting any proper power from
(H).

## 3. Lowest-weight dichotomy

Let
[
P=P_0+P_1+cdots,qquad
Q=Q_0+Q_1+cdots
]
be decomposed by strictly increasing (w)-weight. First replace P and Q by
P-P(0) and Q-Q(0), respectively; this target translation preserves the
Jacobian and makes P_0 and Q_0 nonconstant. Write
[
p_0=w(P_0),qquad q_0=w(Q_0),qquad
lambda=p_0+q_0+a-b.
]

If (J(P,Q)=1), then
[
lambdale0.
]

If (lambda=0), only (J(P_0,Q_0)) has weight zero at the bottom, hence
[
J(P_0,Q_0)=1.
]
The homogeneous no-mate classification makes the pair, up to order and
scalars,
[
(P_0,Q_0)=(x,y).
]

If (lambda<0), then
[
J(P_0,Q_0)=0.
]
At nonzero weights, Section 2 therefore gives
[
P_0=alpha H^r,qquad
Q_0=eta H^s,qquad (r,s)=1,
]
after choosing (H) primitive. The weight-zero case instead gives
(P_0,Q_0inmathbf C[T]) and must be treated separately.

## 4. First post-leading layer at weight zero

Assume
[
P_0=alpha H^r,qquad
Q_0=eta H^s,
qquad alphaeta
e0,
]
with (H) homogeneous and nonconstant.

Let (P_1,Q_1) denote the next homogeneous pieces when present, and set
[
mu_1=rw(H)+w(Q_1)+a-b,
]
[
mu_2=w(P_1)+sw(H)+a-b,
qquad
mu=min(mu_1,mu_2).
]

All pairings involving two later pieces have strictly larger weight than
(mu). Thus (mu) is the first possible Jacobian weight after the
vanishing leading bracket.

If (mu>0), the constant weight-zero Jacobian can never occur, impossible.

If (mu=0), the complete weight-zero layer contains only
[
alpha rH^{r-1}J(H,Q_1)
]
when (mu_1=mu), and
[
-eta sH^{s-1}J(H,P_1)
]
when (mu_2=mu).

If (r,sge2), the entire layer belongs to the proper ideal ((H)), so it
cannot equal (1).

If (r=1), then in the tied case the layer is exactly
[
J!left(
H,,
alpha Q_1-eta sH^{s-1}P_1
ight),
]
and in the untied case with (mu_1<mu_2) it is simply (J(H,alpha Q_1));
with (mu_2<mu_1) it is (-beta sH^{s-1}J(H,P_1)). The case (s=1) is
symmetric. Hence a weight-zero constant layer produces a
polynomial Jacobian mate of (H), and the homogeneous no-mate theorem forces
(H) to be a scalar coordinate.

Therefore:

[
oxed{
	ext{a genuine multi-term }H	ext{ cannot have its first post-leading
possible Jacobian layer at weight }0.
}
]

This is an exact polynomial statement. It does not require a divisorial
valuation.

## 5. The finite negative-chain frontier

For a multi-term primitive (H), the only remaining possibility within this
fixed grading is
[
mu<0.
]
The weight-(mu) layer must cancel, then the next negative layer must
cancel, and so on until the eventual weight-zero layer equals (1).

Because (P,Q) have finite Newton support, this is a finite chain.

The first tied negative layer can have a genuine transverse cancellation
[
alpha rH^{r-1}J(H,Q_1)
=
eta sH^{s-1}J(H,P_1)
]
without either Hamiltonian derivative vanishing. This supplies a natural
first transverse seed (S_0).

No theorem currently proves that all subsequent pieces lie in
(mathbf C[H,S_0]), nor that the final weight-zero layer is a polynomial
multiple of (J(H,S_0)). Either conclusion would be powerful: if
[
P,Qinmathbf C[H,S_0],
]
then
[
J(P,Q)=J_{H,S_0}(P,Q),J(H,S_0),
]
and (J(P,Q)=1) forces (J(H,S_0)inmathbf C^	imes), contradicting the
no-mate theorem for multi-term (H).

This Poisson-generation implication is OPEN.

## 6. Scoped monomial-valuation statement

Let (nu) be the literal Gauss monomial valuation
[
nu(sum c_ij x^i y^j)=min_{c_ij!=0}(-ai+bj),
nu(x)=-a,qquad nu(y)=b.
]
For this literal monomial valuation, nu(x^i y^j)=w(x^i y^j) on every
monomial. If P and Q are regular for nu, then nu(P),nu(Q)>=0.
then the case (lambda=0) of Section 3 is impossible. Indeed the homogeneous
classification would give one of (P_0,Q_0) equal to a nonzero scalar
multiple of (x), hence the corresponding polynomial would have value
(-a<0).

Therefore
[
lambda<0
]
for this literal monomial valuation.

The sign in the proposed draft was misstated: nu equals the displayed weight
on monomials; it is not its negative.

## 7. Missing-divisor adapter remains open

Section 6 does **not** apply to an arbitrary missing divisor.

A relevant exact boundary control has
[
x=z^{-2},qquad y=z^{-3}+z+z^6w,
]
hence
[

u_E(x)=-2,qquad 
u_E(y)=-3.
]
Both coordinates have poles. This valuation is not a scalar multiple of a
mixed-sign grading on (x,y).

A linear source change and rational Puiseux slope do not by themselves prove
that the actual divisorial valuation becomes the literal monomial valuation
used in Section 6, nor that the lowest (w)-piece is the (
u_E)-initial
piece. Such a statement requires a polynomial key-form / Newton-adapter
theorem preserving the actual source and all retained/missing labels.

Thus the implication
[
	ext{actual missing divisor}
Longrightarrow
	ext{literal hyperbolic monomial valuation on }(x,y)
]
is rejected as unsupported.

## 8. Relation to the concurrent filtered descent

Current main also contains a finite legal target-shear descent for a
**maximal positive** hyperbolic initial form that is not a proper power. Its
exact stopping boundary is the coprime proper-power sector.

The present note is complementary: it analyzes the **minimal** hyperbolic
layers and shows that a multi-term common root cannot jump directly from the
leading dependent layer to weight zero. It does not close the proper-power
sector or the actual missing-divisor adapter.

## 9. Exact live targets

There are now two clean, non-equivalent red targets.

### Algebraic target
Prove or falsify:
[
oxed{
	ext{finite negative hyperbolic cancellation chain with primitive
multi-term }H
Longrightarrow
P,Qinmathbf C[H,S_0]
	ext{ or }J(H,S_0)inmathbf C^	imes.
}
]

A weaker useful result would show that the final weight-zero layer is a
polynomial multiple of (J(H,S_0)).

### Geometric/source target
Prove an actual-source polynomial key-form adapter from a missing divisorial
valuation to a finite hyperbolic Newton filtration, without replacing the
source by a Laurent/local/formal model.

Neither target is currently proved.

**Status:** new scoped lowest-layer lemma; finite negative-chain and
missing-valuation adapters remain open.
