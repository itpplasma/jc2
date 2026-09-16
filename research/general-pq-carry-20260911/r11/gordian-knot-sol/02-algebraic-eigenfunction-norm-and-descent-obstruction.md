# Algebraic Euler eigenfunctions: norm, invariant divisors, and the descent obstruction

2026-09-16. Evidence: AUTHOR PROOF, independent review pending.
Decision: FOLLOW THROUGH.

This note gives a global function-field consequence of the Lie algebra in 01. It does not assert that the terminal formal H9 eigenfunction algebraizes globally.

## 1. Target weighted Euler field

Let

    R=C[P,Q],   K=C(P,Q),
    E=m P d/dP+n Q d/dQ,                               (1)

with coprime positive integers m,n. Let `L/K` be any finite separable extension carrying the unique extension V of E. The actual Keller function field `L=C(x,y)` is one such extension because the polynomial derivation V of 01 restricts to E on K.

Put the invariant

    zeta=Q^m/P^n.                                       (2)

Then

    E(zeta)=0.                                          (3)

The invariant subfield of E in K is exactly

    K^E=C(zeta).                                        (4)

One proof: choose integers a,b with `a*m+b*n=1`; after the birational monomial change to one weight-one coordinate and zeta, E is the Euler derivation on the weight-one coordinate and kills zeta. Equivalently this is the rational quotient of the algebraic G_m action `t.(P,Q)=(t^m P,t^n Q)`.

## 2. Rational eigenfunctions are one character times an invariant

Let `0!=g in K` satisfy

    E(g)=lambda*g,                                      (5)

for a constant `lambda in C`.

Since E integrates to the algebraic G_m action with integer weights m,n, every rational semi-invariant has an integral character. Thus

    lambda in Z.                                        (6)

Choose integers a,b with

    m*a+n*b=lambda.                                     (7)

Then

    h=g/(P^a Q^b)

satisfies E(h)=0, so by (4)

    g=P^a Q^b * phi(zeta)                               (8)

for some `phi in C(zeta)^*`.

Conversely every expression (8) is an E-eigenfunction of weight lambda.

For completeness, (6) can be proved without invoking group language: write g=A/B with coprime A,B in C[P,Q]. Equation (5) gives `B E(A)-A E(B)=lambda AB`; coprimality implies A and B are Darboux polynomials for the diagonal Euler derivation. Each irreducible factor is weighted homogeneous, hence has an integer weighted degree, and lambda is the difference of two such degrees.

## 3. Norm theorem for an algebraic lifted eigenfunction

Let `0!=f in L` satisfy

    V(f)=alpha*f                                         (9)

with constant alpha. Let `L0=K(f)` and

    r=[L0:K].                                            (10)

Because the extension is separable in characteristic zero, V commutes with every K-embedding of L0 into a normal closure. Therefore for the field norm

    N=N_(L0/K)(f) in K^*                                (11)

we have

    E(N)/N=sum_sigma V(sigma f)/(sigma f)
           =r*alpha.                                    (12)

Hence by section 2

    r*alpha in Z,                                        (13)

and there are integers a,b and `phi in C(zeta)^*` with

    m*a+n*b=r*alpha,
    N=P^a Q^b phi(Q^m/P^n).                             (14)

**Theorem 3.1.** Every global algebraic V-eigenfunction has norm divisor supported on weighted-Euler invariant target curves. Its eigenvalue denominator must divide its algebraic degree.

For the terminal H9 exponent

    alpha=-c=-H/D,                                      (15)

write `H/D` in lowest terms as `h0/d0`. Then any nonzero GLOBAL algebraic eigenfunction must have

    d0 | r.                                              (16)

This is an exact arithmetic obstruction; no root or coefficient stratum is localized.

## 4. Integral negative eigenfunctions are impossible

Suppose in addition f is integral over

    R=C[P,Q].                                            (17)

Then its norm N is integral over R and lies in K. Since R is integrally closed,

    N in R=C[P,Q].                                      (18)

Every nonzero polynomial E-eigenfunction has NONNEGATIVE integer weight, because every monomial P^i Q^j has weight mi+nj>=0 and an eigenpolynomial is weighted homogeneous. Therefore (12) is impossible when

    alpha<0.                                             (19)

**Theorem 4.1 (no integral negative Euler eigenfunction).** In any finite algebraic extension of `C(P,Q)` carrying the lifted weighted Euler derivation, no nonzero element integral over `C[P,Q]` can satisfy

    V(f)=alpha f

with `alpha<0`.

In particular, if the terminal H9 formal correction of y could be promoted to a nonzero element of the target normalization N integral over `C[P,Q]`, the contact would be impossible immediately.

This strengthens the naive target `formal eigenfunction -> polynomial source element`: integrality over the target ring alone would already contradict the Euler weights.

## 5. Exact shape of the only possible global failure

If a global algebraic negative eigenfunction exists in L at all, it must be NONINTEGRAL over C[P,Q]. By (14), its norm has a denominator supported on weighted invariant curves. After clearing monomial P,Q factors, the remaining invariant curves are fibres of

    Q^m/P^n=lambda,

namely

    Q^m-lambda P^n=0.                                  (20)

Thus the global failure of the formal H9 negative eigenfunction to descend integrally can only be witnessed, at norm level, on exactly the same weighted-binomial target geometry as the global-defect expressions used throughout H9.

This is a precise bridge, not yet a contradiction:

    terminal homological correction
      -> if global algebraic, negative V-eigenfunction
      -> cannot be target-integral
      -> norm poles lie on weighted-Euler invariant curves (20).

The remaining question is whether the complete H6/U1 marks and H10 source conditions prohibit precisely these norm poles.

## 6. Minimal-polynomial coefficient version

The same conclusion can be read coefficientwise locally or globally. Let

    F(T)=T^r+a_(r-1)T^(r-1)+...+a_0 in K[T]             (21)

be the monic minimal polynomial of f. Apply V to `F(f)=0`. The polynomial

    G(T)=sum_(i=0)^r (E(a_i)+alpha*i*a_i) T^i

vanishes at f. Since `deg G<=r` and its leading coefficient is `alpha*r`, minimality gives

    G=alpha*r*F.                                        (22)

Hence

    E(a_i)=alpha*(r-i)*a_i                              (23)

for every i (with `a_r=1`). In particular

    E(a_0)=alpha*r*a_0,                                 (24)

which is exactly the norm statement up to sign.

For alpha=-c<0, every nonzero coefficient below the leading one has negative weighted eigenvalue. Therefore an integral monic polynomial for such f over R cannot exist: all `a_i in R` would have to vanish, forcing `F=T^r` and f=0.

This is another proof of Theorem 4.1 and may be easier to match to a finite H10 coefficient presentation.

## 7. Relation to the different / stable-lattice route

R10-05 identifies failure of target integrality/regularity at finite boundary places with the normalization different and proves that a finite full-rank `C(P)[Q]`-lattice stable under `dQ` would eliminate those places.

Theorem 4.1 shows why a successful polynomial descent of the H9 formal negative eigenfunction is stronger than necessary: target-normalization integrality already gives the contradiction. Conversely any nonterminating H9 correction which globalizes must acquire precisely the target-boundary poles measured by the different.

This is the first exact conceptual bridge on this branch between:

- H9 homological descent;
- weighted global defect geometry;
- R10-05 target normalization/different;
- the maximal-rank H10 source-compatibility problem.

## 8. Exact boundary

This note does NOT prove that the terminal formal eigenfunction is global algebraic over K, nor that its local completion class lies in the target normalization. A completion contains many elements not coming from the global field. Promoting local formal solvability to global algebraization would be a forbidden inference.

NEXT ACTION: determine whether the complete two-ended U1/H10 marks force the local negative eigenfunction's minimal-polynomial coefficients to glue to global rational E-eigenfunctions. Equivalently, seek a finite connection/monodromy criterion turning the local homological solution into a target-normalization element; Theorem 4.1 would then close the contact immediately.