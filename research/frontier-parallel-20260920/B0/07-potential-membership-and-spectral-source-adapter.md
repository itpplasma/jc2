# B0 — Euler-potential membership supplies the missing inverse, not just a seed

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. The arguments below are self-contained; no classification of polynomial actions, polynomial Luroth theorem, or birational Keller theorem is imported.

Live main immediately before creation: `d5a7c2025ce352f6c821dca47cccdfea2b12b47d`. Comparison from this lane's `dec41ba71e26579dd005ded3639607fa19f90c8e` changed no B0 source packet or proof input. Shared dashboards are not edited.

Author correction after remote verification of commit `1e2a15c0f8b51256f338edbd00ea5847c38d41d3`: the shear-control coefficient in section 7 was mistyped as r(N-1); its correct numerator is rN-s. The complete theorem and proofs are unchanged. The corrected control now includes the actual target primitive and gcd reconstruction. Pre-correction main was refreshed to `c5ae7ee234081691982b232fa9fae36a1237cb63`; no concurrent change touched this file.

## 1. Quantified statement

Let P,Q in B=C[x,y] satisfy J(P,Q)=1. Let r,s be positive integers and C=r+s. Write A=C[P,Q] and use Z,T for independent target variables. Define

    a_E=rP Q_y-sQ P_y,
    b_E=rP Q_x-sQ P_x,
    X=a_E partial_x-b_E partial_y.

The polynomial one-form

    omega=rP dQ-sQ dP

has d omega=C dx wedge dy. Therefore there is a polynomial S, unique up to a constant, such that

    dS=omega-C x dy,
    S_x=b_E, S_y=a_E-Cx,
    X=C x partial_x-J(S,-),
    X(P)=rP, X(Q)=sQ.                                      (1)

These identities hold for every polynomial Keller pair, not just RNS.

**Theorem 10 (potential membership with a constructive consumer).** The following are equivalent:

1. S belongs to A;
2. (P,Q) is a polynomial automorphism.

Given a polynomial F(Z,T) with S=F(P,Q), the proof below constructs target polynomials U,V and proves ALL FOUR identities

    U(P,Q)=x, V(P,Q)=y,
    P(U,V)=Z, Q(U,V)=T.                                    (2)

Thus membership of this PARTICULAR potential is sufficient. The statement does not assert that membership of an arbitrary approximate root H_+ supplies a companion; the additional exact one-form identity (1) is load-bearing.

**Theorem 11 (spectral source adapter).** Assume P(z_0)=Q(z_0)=0 for an actual finite source point z_0. For every f in B,

    f belongs to A
       iff dim_C span{f,Xf,X^2f,...}<infinity
       iff chi(X)f=0 for some nonzero chi in C[t].           (3)

The polynomial relation in (3) gives a finite reconstruction of f as a target polynomial. No finite-order approximate annihilation is enough.

In particular, under the centering hypothesis, (P,Q) is invertible if and only if S alone has a finite-dimensional X-orbit. Local finiteness of X on the WHOLE source ring is not assumed.

## 2. Elementary gcd preservation by a polynomial Keller pullback

The evaluation map ev:C[Z,T]->B is injective. For completeness, choose a nonzero kernel polynomial of smallest total degree. Applying the chain rule and the invertible source Jacobian makes both first target derivatives vanish under evaluation. Minimality then makes both derivatives zero, so the polynomial is constant, a contradiction.

**Lemma 10.1.** If a,b in C[Z,T] are coprime, then a(P,Q), b(P,Q) are coprime in B.

**Proof.** The common zero set of two coprime polynomials in the target plane is finite (or empty). If an irreducible source polynomial h divided both pullbacks, the irreducible source curve h=0 would map into that finite set, hence to one point (z,t). Thus h divides both P-z and Q-t. Write P-z=h p and Q-t=h q. Direct differentiation shows h divides J(P,Q), contradicting J(P,Q)=1. This also covers an empty target common zero set; constants cause no exception. QED.

Consequently, for arbitrary a,b not both zero and h=gcd(a,b),

    gcd(a(P,Q),b(P,Q))=h(P,Q)                              (4)

up to a nonzero scalar. Indeed, factor out h and apply the lemma to the residual coprime pair. This is an exact source adapter; no finite-normalization saturation or unproved factor descent is used.

**Lemma 10.2 (content of a pulled-back one-form).** Let eta=a(Z,T)dZ+b(Z,T)dT. The gcd of its two source coefficients after pullback is h(P,Q), up to a scalar, where h=gcd(a,b).

**Proof.** The coefficient vector after pullback is obtained from (a(P,Q),b(P,Q)) by multiplication by the transpose of the source Jacobian matrix. That matrix and its inverse have polynomial entries, since its determinant is 1. Hence the two vectors generate the same coefficient ideal and have the same gcd. Apply (4). QED.

The lemmas remain true with a nonzero constant Jacobian, after keeping its scalar in the displayed formulas. We normalize to 1 here to avoid irrelevant factors.

## 3. Full inverse construction from S in A

Suppose S=F(P,Q). Formula (1) gives

    x dy=ev^*(eta),
    eta=a dZ+b dT,
    a=(-sT-F_Z)/C,
    b=(rZ-F_T)/C.                                         (5)

Let h=gcd(a,b). The source one-form x dy has coefficient gcd x. Lemma 10.2 therefore gives

    h(P,Q)=lambda x, lambda in C*.                         (6)

In particular h is nonconstant. Set

    sigma=(a/h)dZ+(b/h)dT.

This is a POLYNOMIAL target one-form, because h is the actual target gcd. Pulling back (5) and using (6),

    ev^*(sigma)=dy/lambda.                                 (7)

Thus ev^*(d sigma)=0. Pullback of g(Z,T)dZ wedge dT is g(P,Q)dx wedge dy; injectivity of ev therefore forces d sigma=0.

A closed polynomial one-form on the target plane has a polynomial primitive. An explicit construction is to integrate a/h termwise in Z, and then add the polynomial in T needed to make the T-derivative equal to b/h. Let K(Z,T) be the resulting polynomial, so dK=sigma. Equation (7) implies

    K(P,Q)=y/lambda+c_0

for a constant c_0. It can be read at any chosen finite source point. Now define

    U=h/lambda,
    V=lambda(K-c_0).                                      (8)

Equations (6)-(8) prove the two left inverse identities in (2).

For the right identities, evaluate P(U,V)-Z and Q(U,V)-T at (P,Q). They vanish by the two left identities. Injectivity of ev then proves that they were zero target polynomials. This proves all four identities without assuming surjectivity, generic degree one, or the Jacobian conjecture.

Conversely, if (P,Q) is an automorphism, A=B, so S belongs to A. Theorem 10 is proved.

The operations in (5)-(8) are target polynomial differentiation, gcd extraction, polynomial division by that KNOWN gcd, polynomial integration, and scalar normalization. There is no division by the source monomial H, no formal coordinate change, and no guessed complementary generator.

## 4. Positive Euler spectrum reconstructs target membership

Assume P(z_0)=Q(z_0)=0. Because J(P,Q)=1, they are formal coordinates at z_0. Every polynomial f in the source has a unique formal expansion

    f= sum_(i,j>=0) c_ij P^i Q^j

in the completed local source ring. This uses a FORMAL inverse only for coefficient extraction; it does not presume that inverse is polynomial.

By (1), X acts diagonally on this expansion:

    X(P^i Q^j)=(ri+sj)P^i Q^j.

If chi(X)f=0 for a nonzero polynomial chi, then coefficientwise

    chi(ri+sj)c_ij=0.                                      (9)

There are only finitely many roots of chi. Since r,s>0, each equation ri+sj=lambda has only finitely many pairs of nonnegative integers. Therefore only finitely many c_ij are nonzero. The formal expansion is an actual target polynomial F(P,Q).

Equality of two polynomial source functions in the completed local ring implies their equality in B. This proves f in A. Conversely, every polynomial in P,Q is a finite sum of X-eigenmonomials, so it has a finite orbit and a polynomial annihilator. Linear dependence of the orbit is equivalent to an annihilator. This proves (3).

Repeated roots of chi introduce no generalized eigenvectors: (9) is diagonal. The minimal annihilator of a nonzero finite-orbit f is the squarefree product of the weights ri+sj actually occurring.

### Finite reconstruction from an annihilator

Let Lambda be the set of nonnegative integer roots of chi that occur as ri+sj. Its elements are finite in number. The target polynomial is supported on

    {(i,j) in N^2: ri+sj in Lambda}.

Hence a finite formal inverse jet, through max Lambda/min(r,s) in total target degree, determines all its coefficients. If Lambda is empty, f=0. This reconstruction is justified by the EXACT annihilator (9), not by agreement with a bounded jet.

## 5. Centering, with all coordinate transports kept

There is no need to assume that an arbitrary prescribed target origin is in the image. Choose a finite source point z_0, put a=P(z_0), b=Q(z_0), and set

    P_bar=P-a, Q_bar=Q-b.

This is an explicit invertible target translation and C[P_bar,Q_bar]=A. Let X_bar,S_bar be constructed from the centered pair. Direct expansion gives, up to the chosen additive constant,

    S_bar=S-r a Q+s b P.                                  (10)

Therefore S_bar in A iff S in A. Theorems 10-11 applied to the centered pair give

    automorphism
      iff S in A
      iff S_bar in A
      iff chi(X_bar)S_bar=0 for some nonzero chi.            (11)

The original inverse is obtained by substituting Z-a,T-b into the centered inverse. All four compositions transport accordingly.

For RNS, target translations preserve the literal P,Q rectangles and the integers u,v,r,s. They can CHANGE the cancellation exponent k and the potential exponent ell. The old ell must not be carried through (10) without recomputing its actual corner. The membership/spectral criterion itself needs no bound on ell.

## 6. Exact consumer for B0 and generator transitions

For the original RNS pair, the earlier native construction supplies an actual polynomial S with a strictly bounded rectangle, not an arbitrary formal series. This note closes the implication

    S in C[P,Q] => complementary target generator and all four inverses.

It also gives the exact replacement source adapter

    exact polynomial annihilator chi(X_bar)S_bar=0
       => actual target expression for S_bar
       => explicit four-identity inverse.

For a literal RNS pair satisfying the hypotheses of note 06, a polynomial
automorphism would supply the source automorphism
`Theta=(P,Q)^(-1)` and the target identity `Psi`. Applying note 06, Theorem 8
to these two maps gives

    2 = deg(id_1)+deg(id_2)
      >= (u*deg(Theta_1)+v*deg(Theta_2))*(r+s)
      >= (u+v)*(r+s) > 2,

which is impossible. Thus the RNS pair is not a polynomial automorphism, and
any proof of the exact finite-orbit condition for all native survivors gives a
direct contradiction. It need not manufacture an ordinary-degree-lowering
source/target coordinate move, which note 06 has excluded.

More generally a newly exposed NATIVE polynomial seed f may be assigned target provenance once an exact finite-orbit relation under X_bar is supplied. Addition, multiplication, and Jacobians of such seeds stay in A. For eigenvectors the weights of products add, and a nonzero Jacobian has weight lambda+mu-(r+s), by the constant-divergence identity. Accumulated brackets are retained literally. No claim is made that all native seeds automatically have finite orbits.

**First remaining gap:** prove the finite-orbit condition for the canonical S_bar from the complete native support equations, or force a different literal support contradiction. The existence of S_bar as a polynomial does not itself make its X_bar-orbit finite. This is not inferred from finite generation of B, arbitrary-depth compatible prefixes, or positivity of the local spectrum.

## 7. Controls and finite Luna obligations

1. Reconstruct the gcd lemma, including the proof that a source curve cannot be contracted by a polynomial Keller map. The target common-zero locus must be finite; do not apply the lemma to noncoprime target polynomials before removing their gcd.
2. Verify the signs in (1), (5), and (10), and that the Jacobian matrix gives an INVERTIBLE polynomial change of one-form coefficients.
3. Check (6)-(8) and the separate right-inverse argument. This is the actual companion construction missing for a generic approximate root.
4. Check the completed-local argument coefficientwise, positivity of r,s, repeated roots of chi, and the exact finite coefficient set in (9).
5. Automorphism control P=x, Q=y: S=-sxy, F=-sZT, eta=Z dT, h=Z, K=T; the construction returns U=Z,V=T.
6. Shear control P=x, Q=y+x^N, N>=2: the CORRECT potential is S=-sxy+(rN-s)x^(N+1)/(N+1). Replacing y by T-Z^N gives F=-sZT+N(r+s)Z^(N+1)/(N+1). Then eta=-N Z^N dZ+Z dT, h=Z, sigma=-N Z^(N-1)dZ+dT, K=T-Z^N. With lambda=1 and c_0=0 the construction returns the actual inverse (Z,T-Z^N). Differentiating S directly checks the corrected coefficient; no CAS replay is claimed.
7. Rational Keller control: the polynomial-coefficient gcd/curve argument and the existence of a regular completed source point fail at genuine finite poles. It is not covered.
8. The one-seed and aperiodic RNS controls do not have J=1, so neither the gcd preservation nor the finite-spectrum membership conclusion may be imported for them.

No CAS, gate, Lean execution, or fresh independent review was run for this note. All finite items are obligations, not receipts.

## 8. Literature boundary

Primary abstract records checked during this continuation: van den Essen–Wright–Zhao, arXiv:1004.0521v2 (9 December 2010; J. Pure Appl. Algebra 215 (2011), 2130–2134), concerning images of locally finite derivations and Mathieu subspaces; Vénéreau, arXiv:0704.1561v2 (7 May 2007), concerning degree estimates; and Gavran–Stepukh, Algebra and Discrete Mathematics 18(1) (2014), primary journal abstract for weakly semisimple Jacobian derivations in separated-variable cases. Read depth here is ABSTRACT/BIBLIOGRAPHIC only. None is imported to prove Theorems 10–11 or asserted to establish the required finite orbit. No claim of worldwide novelty follows from these limited checks. URLs and proposed canonical bibliography updates belong in the lane integration note, not an unauthorized edit of shared registries.
