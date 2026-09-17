# Global normal-cofactor rigidity and the forbidden stripping move

17 September 2026. **PROVED-HERE**, using the explicitly identified **QUOTED-CHECKED** polynomial common-generator lemma below. Independent review pending. No novelty claim is made. Terminal verdict: **OPEN**.

## 1. Theorem NC-R

Let U,V,H belong to C[x,y], with H nonconstant, and let 1<r<s be integers. There cannot be two nonzero constants lambda,kappa with

    J(U,V)=lambda,
    J(U+H^r,V+H^s)=kappa.                         (1)

The exponents need not be coprime. The polynomials U,V need not be affine or already-known coordinates. In particular the proof does NOT invoke JC2 for the lower pair.

### Step 1: the two constants would have to coincide

Put k=s-r>0. Expanding in the original ring gives

    kappa-lambda
      =H^(r-1)*(r J(H,V)+s H^k J(U,H)).          (2)

Since H is nonconstant and r>1, a nonzero constant cannot be divisible by H^(r-1). Thus kappa=lambda, and cancellation in the domain C[x,y] gives

    r J(H,V)-s H^k J(H,U)=0.

Define the ORIGINAL polynomial

    W=r V-s U H^k.

Then

    J(H,W)=0.                                   (3)

### Step 2: use a polynomial common generator, not a rational coordinate

If W is constant, set K=H, h(T)=T and w(T)=W. Otherwise the polynomial common-generator lemma gives

    H=h(K), W=w(K),
    K in C[x,y] nonconstant,
    h,w in C[T], h nonconstant.                 (4)

The lemma used is precisely: two algebraically dependent nonconstant polynomials over C belong to C[K] for a polynomial K. In characteristic zero J(H,W)=0 supplies algebraic dependence. It does not assert that K is a coordinate.

Primary provenance: I. V. Arzhantsev and A. P. Petravchuk, *Closed and Irreducible Polynomials in Several Variables*, arXiv:math/0608157v2 (20 May 2007), Lemmas 4 and 5, printed page 5. Lemma 5 proves the polynomial statement using Noether normalization and Proposition 1; it is not a statement about merely C(K). The primary PDF's parsed statements and their proof were read, and the v2 metadata was checked. Screenshot calls failed with a PDF cache miss, so no successful visual audit is claimed for this source. The concrete monomial RNS case also has the elementary source-free proof in section 3 below.

### Step 3: the polynomial unit product is impossible

From rV=s U h(K)^k+w(K), calculate

    r lambda
      = [s*k*U*h(K)^(k-1)*h'(K)+w'(K)] * J(U,K).       (5)

Both factors are POLYNOMIALS in C[x,y]. Their product is a nonzero constant. They are therefore both nonzero constants. Write the first constant as c. Because k>0, h is nonconstant, and the characteristic is zero,

    s*k*h(K)^(k-1)*h'(K) != 0.

Equation (5) then forces

    U=(c-w'(K))/(s*k*h(K)^(k-1)*h'(K)) in C(K).

Consequently J(U,K)=0, contradicting the other nonzero constant factor in (5). This use of C(K) is a contradiction to a polynomial Jacobian already known to be a unit; it is NOT a polynomial-descent inference. This finishes the proof. QED.

## 2. A useful general form

The same argument gives a polynomial-slope rigidity statement. Suppose F,G in C[T] satisfy

    F' != 0, G'=R F', R in C[T] nonconstant.

If J(U,V)=lambda!=0, H is nonconstant polynomial, and

    J(U+F(H), V+G(H))=lambda,

then cancellation of F'(H) gives

    J(H,V-R(H)U)=0.

Using (4), the unit product is now

    lambda=[(R o h)'(K)*U+w'(K)]*J(U,K),

which is impossible by the same reasoning. If deg F>=2, any two constant Jacobians in this statement are automatically equal, because their difference has the nonconstant factor F'(H). This formulation records the exact global ingredient: polynomiality turns a factorization of a nonzero constant into unit factors.

The theorem is a consumer for a double-Keller hypothesis; it does not show that arbitrary lower remainders form a Keller pair.

## 3. Original monomial RNS needs no external common-generator theorem

For H=x^u y^v, g=gcd(u,v), set

    K=x^(u/g)*y^(v/g), H=K^g.

Direct native differentiation gives

    J(H,W)=x^(u-1)*y^(v-1)*(u*y*W_y-v*x*W_x).

The last Euler operator acts diagonally on monomials x^i y^j with eigenvalue uj-vi. Its polynomial kernel is exactly C[K]. Thus (3) implies W=w(K) by coefficient comparison in the ORIGINAL polynomial ring. Steps (4)–(5) follow with h(T)=T^g.

Therefore the application to the original RNS northeast root is elementary and does not depend on a cover, a coordinate claim, or the external lemma's proof.

## 4. Necessary nonconstant lower defect for every genuine RNS survivor

For any nonconstant polynomial H and r,s as in the theorem, put

    P=H^r+U, Q=H^s+V,
    C_H=r J(H,V)+s H^(s-r)J(U,H).

If J(P,Q)=kappa!=0, then

    J(U,V)=kappa-H^(r-1)*C_H.                    (6)

The lower Jacobian J(U,V) cannot be constant. Indeed, if it were any constant lambda, equation (2) would first force lambda=kappa!=0, and NC-R would then give a contradiction. Hence

    C_H != 0,
    J(U,V) is nonconstant.                       (7)

This is valid without a degree bound on U,V. Applied to the literal RNS H=x^u y^v, it says that a survivor necessarily retains a genuinely nonlinear lower-remainder Jacobian. A proof that discards J(U,V) or replaces it by kappa is not removing an inessential term; it removes a term which EVERY survivor would have to possess.

For the monomial H, the more explicit equation is

    J(U,V)-kappa
       =-x^(ru-1)*y^(rv-1)*(u*y*W_y-v*x*W_x),
    W=rV-sU H^(s-r).                             (8)

The right-hand cofactor cannot vanish. The diagonal Euler formula and its resonance zeros are elementary native identities, not a new all-support exclusion. Ordinary or bidegree estimates alone do not force the cofactor to be zero: the allowed remainder rectangles are large enough to contain nonzero terms in (8).

## 5. A genuine no-go for the proposed descent shape

A source or target polynomial automorphism sends a Keller pair to another pair with a nonzero constant Jacobian (possibly a different constant). Therefore NC-R has the following precise consequence:

> Simultaneously stripping the two proper powers H^r and H^s from a Keller pair, with nonconstant polynomial H and 1<r<s, cannot itself be realized as a legal Keller-preserving source/target descent whose resulting pair is exactly (U,V).

This is not a prohibition on all approximate-root techniques. It forbids the literal move

    (P,Q) -> (P-H^r,Q-H^s)

as a legal polynomial descent of this form. A future invariant using approximate roots must specify a DIFFERENT legal move and prove its decrease, rather than treating common-root extraction as a coordinate change.

## 6. Falsification and scope guards

1. Equal exponents are excluded for a reason. With U=x,V=y,H=x-y and r=s>=2,

       P=x+H^r, Q=y+H^r

   is a polynomial automorphism with J=1. Its inverse is x=P-(P-Q)^r, y=Q-(P-Q)^r. Here the ratio of the derivative increments is constant, so the unit-product contradiction does not apply.
2. The r>1 condition is required when allowing DIFFERENT Jacobian constants. U=x,V=y,H=x,r=1,s=2 gives P=2x,Q=y+x^2 and J(P,Q)=2 rather than 1.
3. Polynomial H is essential. For U=x,V=y and H=2y/(3x),

       J(x+H^2,y+H^3)=1

   in C(x,y). The factors in (5) are then rational units, not polynomial units. This is a negative control, not a polynomial counterexample.
4. K in (4) is never declared an invertible coordinate. Even after the unit product yields J(U,K) constant, the proof uses only differentiation and reaches a contradiction; it does not use invertibility of that pair.
5. The theorem has arbitrary r,s and arbitrary polynomial U,V. Finite checks verify identities only; they do not establish these quantifiers.
6. The proposed producer remains unproved. Congruence J(U,V)==kappa mod H^(r-1), all axis values, or a finite normal jet do NOT imply equality. The preregistered F1/F2 controls are analyzed in the next note.

## 7. Terminal status of this mechanism

NC-R survives the stated algebraic controls and gives a complete global polynomial proof at its hypotheses. It does NOT kill the unrestricted repeated-face survivor, because that survivor is now shown to require a nonconstant lower Jacobian, rather than to supply a second Keller pair. The legal-stripping route is blocked, not completed.

The next question is the full coupled NORMAL COFACTOR in (6), not another field-degree-one assertion and not an unproved zero-cofactor assumption. Producing a different global contradiction or a different legal move remains OPEN.

OPEN
