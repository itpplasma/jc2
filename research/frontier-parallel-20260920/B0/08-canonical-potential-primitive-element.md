# B0 — The canonical Euler potential generates the entire source field

20 September 2026. **AUTHOR-PROOF; fresh Luna review required.**
Novelty: **NOVELTY-UNRESOLVED**. This is a universal source-adapter theorem, not a proof that the field extension has degree one.

Pre-write live main: `3ef2fdaed607ae64038e1971c0cc4561f825087f`. Comparisons from `59d34294525e6227eb14ff95422c38a0f28646d1` changed only other lanes. The corrected note 07 was remotely verified at `91662c538a062a749747aa0a548cb24d7e459967`, blob `323e8f655c116bc8022f47f75964a8afd85354ec`. No shared dashboard is edited.

## 1. Statement and exact consumer

Let P,Q in B=C[x,y] satisfy J(P,Q)=1, and write

    A=C[P,Q], K=C(P,Q), L=C(x,y), mu=[L:K].

Let r,s be positive integers, C=r+s, and let the actual polynomial S satisfy

    dS=rP dQ-sQ dP-C x dy.                                  (1)

Existence of S is elementary polynomial exactness, as in note 07. Set

    X=(rP Q_y-sQ P_y)partial_x-(rP Q_x-sQ P_x)partial_y,
    E=x partial_x.

Then

    X(P)=rP, X(Q)=sQ, C E=X+J(S,-).                         (2)

**Theorem 12.** The canonical S is a primitive element for the full source extension:

    C(P,Q,S)=C(x,y).                                         (3)

In particular the minimal polynomial of S over K has degree EXACTLY mu, not merely a divisor of mu. No nontrivial intermediate field between K and L can contain S.

The proof explicitly reconstructs x and y as rational functions of P,Q,S, using finitely many source-Euler projections and a one-variable rational reconstruction. It does NOT assert that these rational functions are polynomials, that S is integral over A, or that S belongs to K.

**Consumer.** The B0 potential is no longer an arbitrary auxiliary native seed: adjoining this one polynomial recovers the whole source field. A source-to-field adapter is supplied for all later generator transitions through this field, with their denominators retained. The remaining finite-orbit/target-membership step in note 07 still has to be proved. Rational reconstruction using S is not an inverse of the original two-component map.

## 2. A source-Euler-stable intermediate field is already the full field

**Lemma 12.1.** Suppose K is contained in a field K' contained in L, and E(K') is contained in K'. Then K'=L.

**Proof.** Expand the ACTUAL source polynomials in x:

    P=sum_(i=0)^D x^i p_i(y),
    Q=sum_(i=0)^D x^i q_i(y),
    D=max(deg_x P,deg_x Q)>=1.

Zero coefficient polynomials are retained. The elementary spectral projector

    Pi_i(E)= product_(0<=j<=D, j!=i) (E-j)/(i-j)             (4)

extracts x^i p_i(y) from P and x^i q_i(y) from Q. Since E preserves K', every extracted polynomial belongs to K'. In particular

    p_0(y), q_0(y), x p_1(y), x q_1(y) belong to K'.         (5)

The Jacobian identity restricted to the ORIGINAL source axis x=0 is

    p_1(y) q_0'(y)-p_0'(y) q_1(y)=1.                        (6)

Hence p_0,q_0 cannot both be constant, and their derivatives have no common zero.

The one-variable lemma proved in section 3 gives

    C(p_0(y),q_0(y))=C(y).                                  (7)

Therefore y belongs to K'. Both derivative polynomials in (6) now belong to K'. Multiplying (6) by x supplies the coordinate without dividing by a possibly vanishing p_1 or q_1:

    x=(x p_1(y))q_0'(y)-(x q_1(y))p_0'(y).                  (8)

All terms on the right belong to K' by (5) and (7). Thus x,y belong to K', proving K'=L. QED.

This lemma uses the full Keller identity only at the literal axis row (6), plus polynomiality. It does not assume that restriction to the axis is injective as a map of closed points: a polynomial immersed curve may have self-intersections. Only its function-field birationality is used.

## 3. The one-variable lemma and its exact classical input

**Lemma 12.2.** If f,g in C[y] are not both constant and gcd(f',g')=1, then C(f,g)=C(y).

If one of f,g is constant, the derivative of the other is a nonzero constant; the conclusion is immediate. Otherwise let K_0=C(f,g).

We import only the following classical one-variable Luroth statement:

> If C is properly contained in K_0 and K_0 is contained in C(y), then K_0=C(h) for a rational function h in C(y).

The characteristic-zero, one-variable hypotheses are exactly those here. A primary author exposition with the statement and constructive field proof was read on 20 September 2026: Pinaki Mondal, “Luroth's theorem (a constructive proof),” published 28 December 2021, theorem and proof preceding its Applications section. The theorem is classical, not an original claim of this packet. The polynomial adaptation below is supplied explicitly.

Write f=F(h), g=G(h) with F,G rational. The nonconstant polynomial f has just one pole on the source projective line, at infinity. Every pole value of F has a nonempty inverse image under the nonconstant rational map h. All these inverse images must therefore be the single source point infinity. It follows that F has one pole value c and h^(-1)(c)={infinity}. Make a fractional-linear change of the generator h sending c to infinity. The resulting h has no finite pole, hence is a polynomial in y.

In this generator, F and G have no finite poles: a finite pole value would have a finite preimage under the nonconstant polynomial h and would create a pole of f or g. Thus F,G are polynomials. Differentiation gives

    f'=F'(h)h', g'=G'(h)h'.

The common polynomial factor h' must be a nonzero constant because gcd(f',g')=1. In characteristic zero this says deg h=1. Consequently K_0=C(h)=C(y), proving the lemma.

The use of projective-line pole values is only a proof of the one-variable polynomial factor statement. It is not a compactification assumption on the plane Keller source.

### Rational reconstruction, not a hidden polynomial inverse

Equation (7) can be made explicit by computing, over C(p_0,q_0), the monic gcd in an auxiliary variable z of

    p_0(z)-p_0(y), q_0(z)-q_0(y).

Since (7) holds, this gcd is z-y. To see this without confusing fields with rings, choose a rational expression y=R(p_0(y),q_0(y)), which exists by (7). At the generic point its denominator is nonzero. Any common root of the two displayed polynomials must give the same value of R and hence must be y; the derivative condition makes that root simple. The gcd coefficient reconstructs the rational expression for y by the Euclidean algorithm. Its denominators may vanish at special points of the parametrized target curve, and are NOT discarded.

## 4. Apply the intermediate-field lemma to K(S)

Let K'=K(S). The extension L/K is finite and separable: P,Q are algebraically independent and characteristic is zero. Every derivation of K has a unique extension to any algebraic extension. In particular the two target partial derivatives

    D_Z=J(-,Q), D_T=J(P,-)

preserve K'. This can be checked directly: if theta is algebraic over K and f(theta)=0 is its separable minimal polynomial, differentiation solves D(theta) in K(theta) by division by f'(theta), which is a NONZERO FIELD element.

For a,b in L,

    J(a,b)=D_Z(a)D_T(b)-D_T(a)D_Z(b).

Hence K' is closed under the full source Jacobian bracket. Since S belongs to K', J(S,-) preserves K'. The derivation

    X=rP D_Z+sQ D_T

also preserves K'. Identity (2), with C nonzero, now shows E(K') subset K'. Lemma 12.1 gives K'=L, proving Theorem 12.

No polynomial regularity is inferred from the minimal-polynomial denominator in this argument. The argument takes place in a field until the final coordinate recovery. That separation is essential.

## 5. An explicit field-level recurrence with all denominators retained

Let R(Z,T,W) in C[Z,T,W] be a nonzero polynomial obtained by clearing denominators from the minimal polynomial of S over K. It can be chosen primitive and irreducible. Define

    Delta=R_W(P,Q,S),

which is nonzero in L by separability. The extended target derivatives are

    D_Z S=-R_Z(P,Q,S)/Delta,
    D_T S=-R_T(P,Q,S)/Delta.

Therefore the source Euler derivation on the three generators is exactly

    E P=(rP+R_T(P,Q,S)/Delta)/C,
    E Q=(sQ-R_Z(P,Q,S)/Delta)/C,
    E S=-(rP R_Z(P,Q,S)+sQ R_T(P,Q,S))/(C Delta).            (9)

These formulas give a rational derivation on C(P,Q,S). Applying the finite projectors (4) to P and Q using (9) constructs the four elements in (5) as rational expressions in P,Q,S. The one-variable gcd step reconstructs y, and (8) reconstructs x.

The localization C[P,Q,S,1/Delta] is stable under E by (9) and the quotient rule. The subsequent one-variable rational reconstruction may introduce additional denominators; they too must be recorded. This is a genuine rational source adapter, not a claimed polynomial descent or an illicit saturation step.

In the RNS family, D=su, so each source-Euler projector needs at most su applications. This does not bound or terminate the DIFFERENT orbit under the lifted target Euler X. Confusing E with X would erase the main remaining gap.

## 6. Additional elementary consequence: rational target membership is enough

The gcd preservation already proved in note 07 gives

    C[x,y] intersect C(P,Q)=C[P,Q].                         (10)

Indeed, write a polynomial source function as a(P,Q)/b(P,Q) with coprime target polynomials a,b. Coprimality persists under the Keller pullback. Polynomiality forces b(P,Q) to divide a(P,Q), so b(P,Q) is a unit. Injectivity makes b constant.

Thus for this S the following are equivalent:

    S in K;
    S in A;
    mu=1;
    (P,Q) is a polynomial automorphism.                    (11)

For the implication mu=1 to invertibility, x,y belong to K and are source polynomials, so (10) puts them in A and evaluation injectivity gives the right inverse identities. Alternatively note 07 supplies its explicit gcd-of-one-form construction.

Equation (3) does NOT establish the first condition of (11). It says that S realizes the full extension, which can still have degree greater than one. This is the exact remaining field obstruction, not a claimed proof of JC2.

## 7. Original-source coverage and controls

Theorem 12 applies to every original polynomial Keller pair. No RNS minimality, monic polynomial frame, simple Newton root, angular period, primitive monomial, or finite-normalization regularity is needed. Therefore it applies without loss to all B0 strata. Additive constants in S do not change K(S).

The source axis x=0 is not removed by localization. Its full identity (6) is retained before any rational reconstruction. All cases p_1=0 or q_1=0 are handled by the division-free expression (8). A rational Keller example with a pole on the axis does not have this polynomial axis row and is outside the theorem.

A non-Keller polynomial parametrization f=y^2,g=y^4 shows why derivative coprimality is needed: it generates C(y^2), not C(y), and both derivatives vanish at zero. Conversely f=y^2,g=y^3+y has derivative gcd one and is birational despite possible self-intersections of the image; no closed-point injectivity is asserted by Lemma 12.2.

The proof does not say that A[S] equals B, that S is integral over A, or that Delta is a unit. All three would be substantially stronger claims and require separate proofs.

## 8. Fresh Luna obligations and literature record

1. Verify the separable-derivation argument for every intermediate field, and the signs in (2) and (9).
2. Verify the exact polynomial projectors (4), including absent x coefficients and D=1.
3. Rebuild the original axis row (6), the one-variable Luroth applicability, the polynomial pole adaptation, and the division-free recovery (8).
4. Check the gcd-based rational reconstruction at the GENERIC point; keep all special-value denominators rather than declaring a polynomial inverse.
5. Verify (10) directly from the already proved pullback gcd lemma, not from a presumed theorem of JC2.
6. Audit the two different derivations: source E has finite orbits on B automatically; target lift X does not. The first remaining proof task is still a source-global restriction forcing S into K, or the exact finite X-orbit condition of note 07.

Primary source read for the sole external lemma:
https://pinakimondal.org/luroths-theorem-a-constructive-proof/
Read depth: theorem and constructive proof, not merely abstract. No source proof is copied here; the field statement is imported, and the derivative-coprimality polynomial application is derived above. Proposed canonical literature addition must be integrated by the coordinator; this lane does not edit shared literature registries.

No CAS, repository gate, Lean build, or independent review was executed for this packet. The field equalities are AUTHOR-PROOF, not computational or review receipts. B0 remains open at the explicitly stated field/finite-orbit step.
