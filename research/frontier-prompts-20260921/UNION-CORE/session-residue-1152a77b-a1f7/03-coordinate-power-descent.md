# Actual-source repair: reduced pullbacks and coordinate-power descent

21 September 2026. AUTHOR-PROOF; independent review pending.
Classical ingredients are rederived below; no originality is claimed for
square-free preservation, root closure, or this scoped inversion criterion.

## EXACT TARGET

Let F=(P,Q):A2_C->A2_C have J(P,Q)=kappa in C*. If t is a polynomial SOURCE
coordinate and t^n=H(P,Q) for some integer n>=1 and H in C[U,V], construct
polynomials A,B and prove separately A(P,Q)=x, B(P,Q)=y, P(A,B)=U,
Q(A,B)=V. No degree, complete-divisor, immersion or connector assumption
is added. A source coordinate means that an actual polynomial automorphism
(s,t) and its polynomial inverse are supplied or established; it does not
mean an arbitrary nonconstant polynomial.

CONSUMER: this proves the degree-one/four-identity suffix at this explicitly
specified source scope. It also detects the finite residue-invisible control
in 02-all-moments-finite-control.md, whose target V has nonreduced pullback.
It does not assert that the additional power membership is universally forced.

## FIRST UNSUPPORTED BRIDGE

The proof below has no conditional mathematical suffix beyond its stated
power-membership and coordinate hypotheses. Their production from arbitrary
intersecting-nongraph source geometry is OPEN. Normalizer membership or
integrality of t alone is not the stated hypothesis, and cannot replace it.

## 1. Elementary source lemmas

Write S=C[x,y], R=C[P,Q], K=Frac(R). The Jacobian condition makes P,Q
algebraically independent. F contracts no irreducible affine curve to a
point: at a general smooth point of the curve an invertible differential
cannot annihilate its nonzero tangent vector.

### Lemma 1 (coprime pullback and rational descent)

If A0,B0 in C[U,V] are coprime, A0(P,Q) and B0(P,Q) are coprime in S.
Consequently S intersect K = R.

Proof. A common prime source divisor would map into the finite common zero
set of A0,B0. Its irreducible image would be a point, contradicting the
preceding no-contraction fact. If a rational target function A0/B0 pulls
back to an element of S, take A0,B0 coprime. Its denominator then divides
its numerator in S and must be a unit. A nonconstant target polynomial has
nonconstant pullback by dominance, so B0 is constant. This is polynomial
descent, not merely existence of a rational inverse. QED.

### Lemma 2 (reduced pullback)

The pullback of any square-free target polynomial is square-free in S.

Proof. It suffices, by Lemma 1, to take an irreducible nonconstant H.
Every source prime in H(P,Q)=0 maps dominantly to the curve H=0, because
it cannot be contracted. A general point of H=0 is smooth in characteristic
zero. Near a general source point above it, H is a local reduced parameter
and the differential of F is invertible. Its pullback has a nonzero
transverse derivative and hence vanishing order exactly one. This applies
to every prime source factor. QED.

This classical property is checked in primary literature at de Bondt--Yan,
Irreducibility properties of Keller maps, arXiv:1304.0634v3 (23 March 2016),
Theorem 2.1 and Corollary 2.2. The corollary states the equivalence with the
Keller condition for polynomial maps over a characteristic-zero field.
The version above supplies the needed two-dimensional proof directly.

### Lemma 3 (root closure)

For any f in S and n>=1, f^n in R implies f in R.

Proof. Constants and f=0 cause no difficulty. Otherwise write
f^n=H(P,Q), H=c product_l H_l^a_l, with H_l pairwise nonassociate
irreducible target polynomials. By Lemmas 1--2 their pullbacks are nonconstant,
pairwise coprime and square-free. Comparison of source-prime multiplicities
therefore gives n|a_l for every l. Since C is algebraically closed, choose
c0 with c0^n=c. Then H=H0^n for H0=c0 product_l H_l^(a_l/n).
The identity f^n=H0(P,Q)^n in a domain implies f=zeta H0(P,Q) for an nth
root of unity zeta. Thus f belongs to R. The correct root is fixed by
substitution in the original source identity. QED.

Root closure is also classical. The relationship with square-factorial
closedness is discussed by Jedrzejewicz--Zielinski, An approach to the
Jacobian Conjecture in terms of irreducibility and square-freeness,
European Journal of Mathematics, DOI 10.1007/s40879-017-0145-5,
section 6, Theorem 6.2. No theorem from that discussion is required here.

## 2. Constructive inversion when a source coordinate lies in R

First work in the actual polynomial source coordinates (s,t). Put
kappa0=J_(s,t)(P,Q), a nonzero constant, and suppose t=T(P,Q).
Define the explicit derivation of the TARGET polynomial ring

    D = kappa0 (T_V partial_U - T_U partial_V).             (6)

The chain rule and the Jacobian identity give

    P_s=kappa0 T_V(P,Q),    Q_s=-kappa0 T_U(P,Q).

Therefore for every target polynomial W,

    (D W)(P,Q) = partial_s(W(P,Q)).                        (7)

This is an equality on the original polynomial source, not an assumed
extension of a derivation to an arbitrary normalizer.

At least one of P,Q has positive s-degree. Suppose first that

    P(s,t)=a_d(t)s^d+...+a_0(t),    d>=1, a_d!=0.

Termwise differentiation gives

    (D^(d-1) U)(P,Q)=d! a_d(t)s+(d-1)!a_(d-1)(t).

Thus the explicitly known rational target expression

    S0 = [D^(d-1) U-(d-1)!a_(d-1)(T)]/[d!a_d(T)]           (8)

pulls back to s. Lemma 1 proves that S0 actually lies in C[U,V]; to compute
it, cancel the numerator and denominator by polynomial gcd. The remainder
denominator is a nonzero constant, not a new unproved descent condition.
If P has degree zero in s, use Q and V instead. The d=1 case is included.
There is no need for a_d to be constant or to have no roots.

Both source coordinates s,t now belong to R, with polynomial target
expressions S0,T. Let (x,y)=(X(s,t),Y(s,t)) be the supplied inverse of the
source coordinate automorphism. Set

    A(U,V)=X(S0(U,V),T(U,V)),
    B(U,V)=Y(S0(U,V),T(U,V)).                              (9)

These are polynomials and, separately,

    A(P(x,y),Q(x,y))=x,    B(P(x,y),Q(x,y))=y.              (10)

For the other two identities, substitute F into
P(A(U,V),B(U,V))-U and Q(A(U,V),B(U,V))-V. Each becomes zero by (10).
Dominance makes the pullback C[U,V]->S injective, so separately

    P(A(U,V),B(U,V))=U,    Q(A(U,V),B(U,V))=V.              (11)

This proves all four required identities without silently replacing one
composition by the other. All coordinate transports in (9) are genuine
polynomial automorphisms with their inverses supplied.

## 3. Coordinate-power theorem and its exact scope

**Theorem.** Under EXACT TARGET, F is a polynomial automorphism with the
constructive procedure (6)--(9).

Proof. Lemma 3 first gives t=T(P,Q) from t^n=H(P,Q), including constants
and the correct nth-root factor. Section 2 then constructs A,B and proves
(10)--(11). QED.

Equivalent applicable input: one target polynomial pulls back to a nonzero
constant times a positive power of a source polynomial coordinate (including
a translated coordinate). Its reduced source zero divisor is a single
coordinate line in those genuine coordinates. The constant can be absorbed
in H. This is an infinite structural source subclass with no degree bound;
no assertion says that arbitrary actual sources lie in it.

Do NOT weaken the hypothesis to t being regular on Y, integral over R,
lying in a finite extension of R, or merely a nonconstant source polynomial.
None supplies the source-to-R membership used in (6)--(8).

## 4. Exact calibrations and falsification before use

1. For any actual coordinate automorphism, the four inverse identities and
   their coordinate-power identities are positive controls. The checker uses

       Q=y+x^2,  P=c x+Q^3,  c in {1,2},
       S=(U-V^3)/c,  T=V-S^2.

   Its Jacobian is c, P has x-degree six, and D^5 U/720=S.
   Both compositions and several power identities are checked independently
   as polynomial identities. The d=1 shear case is also checked.
2. Dropping the source Jacobian hypothesis: (x,y^n), n>1, has y^n in its
   target algebra but is not invertible; its pullback of V is not reduced.
   Likewise (x^3,y) has a source coordinate in its target algebra but its
   source derivative does not satisfy the needed stability.
3. Dropping coprime-pullback descent: (x,xy) pulls the coprime target U,V
   back to x,xy; V/U becomes polynomial y on the source, but y is not in
   C[x,xy]. Its Jacobian x vanishes and it contracts x=0.
4. Reversing the sign in (6), or dropping kappa0 for c=2, breaks (7) and the
   recovered inverse; the checker detects these mutations.
5. In the finite all-moments control, V=v^q is an explicit nonreduced
   pullback. The entire residue hierarchy can vanish while this essential
   actual-source property fails. It is not a Keller counterexample.

## 5. Handoff and boundary

The repaired criterion distinguishes actual Keller sources from the exact
finite residue controls and supplies a complete inverse construction under
its stated additional input. Its square-free and root-closure ingredients
are classical, not newly discovered universal JC2 implications.

The assigned all-union frontier is still the source producer: construct a
budget-compatible jointly generating family in its actual connector frame,
or prove a genuinely universal different obstruction. This paper neither
produces coordinate-power membership for that frontier nor manufactures
positive Euler slack. No authoritative graph node is promoted by authoring
or by successful computational checks.

Primary sources read at theorem level (HTML, no PDF import):

- https://arxiv.org/html/1304.0634v3, section 2, Theorem 2.1 and Corollary 2.2.
- https://link.springer.com/article/10.1007/s40879-017-0145-5, section 6 and
  Theorem 6.2 (context for the classical root-closure statement).

Independent reconstruction and applicability review remain pending.
