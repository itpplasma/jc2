# Recovering the entire plane source from one coordinate and its first target jets

27 September 2026. AUTHOR PROOF; independent mathematical review pending.
Read base: 2e1b77cfe3dc10c96f324cd846dc86ca2f5f3083.
Consumer: W16_SCOPE_ASSEMBLY. Universal target: U3.
Existing owner: W16_GLOBAL/algebra/global-obstruction-descent.

## 0. Result, gain, and boundary

Let F=(P,Q): X=A2_C -> Y=A2_C have J_(x,y)(P,Q)=kappa in C*.
Keep S=C[x,y], R=C[P,Q] and the SAME polynomial map. Define the polynomial
lifts of the two target derivations by

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa.

THEOREM. Outside a finite exceptional set of lambda in C, the LINEAR source
coordinate t=y+lambda*x, with companion s=x, satisfies

    S = R[t,D_P(t),D_Q(t)]
      = C[t,P,Q,P_s,Q_s].                              (1)

Here the s-derivatives hold t fixed. The map to affine five-space with these
five displayed generators is a closed immersion of the ENTIRE original X.
In particular there is no need to keep adjoining higher target derivatives
in order to obtain the normalization of B_proj=R[t]: adjoining the two first
ones, and taking the algebra they generate, already gives S.

More precisely, d=deg(P) before this source change is finite but arbitrary.
In a good source frame S is free of rank d over T0=C[t,P]. Put a=D_P(t),
b=D_Q(t). The d^3 elements

    Q^k*a^i*b^j, 0<=i,j,k<d,                           (2)

generate S as a T0-module. The resulting d by d^3 polynomial coefficient
matrix is surjective over T0, not merely over its fraction field. This is a
derived finite normalization certificate, NOT a cutoff on hypothetical maps.

This is NOT S=R or S=R[t]. It does not prove that a,b are in R[t], that t is
integral over R, or that the two open W16 parents close. No hypothetical
Keller source is excluded. The exact gain is a source-wide, first-derivative
normalization construction and a finite module certificate. The nonlinear
membership step that would remove the derivative generators is still absent.

Globality contract:
- kind: theorem
- claim: Every plane Keller source has a linear source-coordinate projection whose normalization is recovered by its two first target derivatives, with a derived finite polynomial module certificate.
- quantifiers: Every actual complex polynomial Keller pair; arbitrary source degrees and extension degrees; all equal-image pairs and all source points, not a bounded family or a generic-source assumption.
- gain: Replace an unspecified derivative-adjoining or normalization-generator process by one algebra adjunction and the explicit bound (2). No universal source-exclusion quantifier is removed.
- failure: A nonsmooth pair-fibre, failure of finite projection, omitted equal-image pair, non-polynomial target derivative, or unjustified passage from a bijection to an isomorphism defeats the argument.

The proof below reconstructs the pair argument. It needs neither the earlier
seminormality import, a triple-point assertion, nor any BGV theorem. The
notation B_proj avoids the Keller-lift use of B in docs/target.md.

## 1. All actual equal-image pairs and the finite exceptional set

Let E be the complement of the diagonal in X x_Y X. Since F is separated
and etale, the diagonal is both open and closed. E is affine, smooth of pure
dimension two when nonempty, and of finite type. Its map to Y is etale.
There are finitely many irreducible components. All data are from THIS F.

On U=E[(x2-x1)^(-1)] define the regular function

    rho=-(y2-y1)/(x2-x1).

A distinct pair with t2=t1 necessarily has x2!=x1, since otherwise it has
also y2=y1. Thus no pair relevant to the projection is lost on U. Components
or subloci outside U cannot contain an equal-t distinct pair.

There are only finitely many critical values of rho on U. To see this without
assuming properness, its critical locus is the closed zero locus of d rho in
the locally free cotangent sheaf of U. It has finitely many irreducible
components. On each reduced component the differential of the restricted
function is zero. At its function field, characteristic zero then makes the
function constant over the algebraically closed constant field C. Therefore
the images of these components are finitely many constants. This includes
components of U on which rho is constant and isolated critical points.

Avoid those constants. The COMPLETE equal-t pair scheme is then

    D={(p1,p2) in E: t(p2)=t(p1)}
     =rho^(-1)(lambda) inside U.                       (3)

It is smooth and reduced of dimension one, or empty. Moreover the differential
of its defining function phi=t2-t1 is nonzero at EVERY point of D, because

    phi=(x2-x1)*(lambda-rho),
    d phi|D=-(x2-x1)*d rho|D.                          (4)

We also need finiteness, not just separation. Write P_d for the nonzero
highest homogeneous part of P. The polynomial P_d(1,-lambda) is not
identically zero. Avoid its finitely many roots. Then

    P(s,t-lambda*s)

has s-degree d with a NONZERO CONSTANT leading coefficient. Consequently
s satisfies a monic equation over T0=C[t,P], and

    S=T0[s], basis 1,s,...,s^(d-1).                    (5)

Both exceptional sets are finite; their complement is nonempty. The original
R is unchanged by this source-coordinate re-expression. One may divide the
monic equation by its constant leading coefficient without altering P or R.

## 2. First target derivatives separate every branch

Put a=D_P(t), b=D_Q(t), explicitly

    a=(lambda*Q_y-Q_x)/kappa,
    b=(P_x-lambda*P_y)/kappa.                          (6)

These are polynomials on all of X, including every potential conductor point.
Since E -> Y is etale, the simultaneous lifts of partial_P and partial_Q form
a basis of its tangent sheaf. Acting on phi=t2-t1, their values are

    delta_a=a(p2)-a(p1), delta_b=b(p2)-b(p1).

Equation (4) therefore gives

    (delta_a,delta_b)!=(0,0) at EVERY point of D.       (7)

In particular (t,P,Q,a,b) separates every pair of distinct complex points:
equality of the first three puts the pair in D, where (7) excludes equality
of the last two. No triple or higher fibre is ignored, since any failure of
injectivity contains a distinct pair. As D is affine, (7) also says the two
jump functions generate the unit ideal in its coordinate ring when D is
nonempty; this does NOT say that they generate the unit ideal in B_proj.

## 3. Why this gives equality of rings, not just set-theoretic separation

Let C1=R[t,a,b] subset S. It is a finite-type domain. By (5), S is a finite
C1-module: the same d monomials in s generate it, because T0 subset C1.
Also Omega_(S/C1)=0, as it is a quotient of Omega_(S/R)=0. Hence

    j: Spec S -> Spec C1

is finite and unramified; integrality makes it surjective. By (7), each closed
fibre contains exactly one complex point. A finite unramified algebra over C
is a product of copies of C, with no nilpotents. Thus every such fibre is C.

For any maximal ideal m of C1, the finite C1_m-module S_m is generated by 1
modulo m. Nakayama's lemma makes it generated by 1 itself. The inclusion
C1_m -> S_m is therefore surjective and injective. The finite module S/C1
vanishes at every maximal ideal, hence is zero. This proves (1).

This is the elementary affine proof of the finite-unramified, one-geometric-
point criterion; compare Stacks, Lemmas 41.7.2 and 41.7.3. Mere bijectivity
would NOT be enough (the cusp control in section 6 fails unramifiedness).

Likewise B_proj=R[t] has fraction field L=Frac S. It is finite over T0, and
S is finite over it. If its generic field extension had degree bigger than
one, its off-diagonal fibre product would have a dimension-two component in
characteristic zero. Its off-diagonal scheme is precisely D, of dimension
at most one. Thus the generic degree is one. Normality of S makes it the
finite normalization of B_proj in L. This deduction does not use an inverse
for the original F.

## 4. A genuinely finite reconstruction certificate

Represent multiplication by Q,a,b on the free T0-module (5). Each matrix has
size d. Its characteristic polynomial is monic of degree d over T0 and
annihilates the corresponding element (Cayley-Hamilton). Thus every monomial
in Q,a,b reduces to a T0-linear combination of the elements in (2).
Equation (1) makes this span the WHOLE S. It is not only a span after
localizing in t or in P.

Let M be the d by d^3 matrix of these elements in the basis (5). It presents
a surjection T0^(d^3) -> T0^d. Therefore its maximal minors generate the unit
ideal in T0. An exact polynomial Bezout relation between the maximal minors,
combined with adjugate matrices, constructs a right inverse for M. In
particular it constructs s as a polynomial in t,P,Q,a,b. The case d=1 is
immediate from the monic linear P equation, with no missing basis vector.

This is an exact terminating algebraic procedure for a SPECIFIED pair and
good lambda over an effective characteristic-zero coefficient field. Polynomial
module/ideal computations use their complete inputs; no guessed source-degree
cutoff is introduced. Coefficient or complexity bounds are not claimed.
For arbitrary noncomputably given complex coefficients the statement remains
an algebraic existence theorem, not a numerical algorithm on unspecified data.

The essential limitation is the coefficient ring T0=C[t,P], not literal R.
The certificate still uses t,a,b. A finite module over T0 or B_proj is not a
finite module over R, because integrality of t over R has not been established.

## 5. One derivative combination removes divisorial defects, but not the goal

As a secondary consequence, for generic eta in C put

    g=a+eta*b, C_eta=R[t,g].

On the smooth affine curve D, coincidence after adjoining g means
 delta_a+eta*delta_b=0. Where delta_b=0 this is impossible by (7). Elsewhere
it is a level set of -delta_a/delta_b. Avoid the values of that function on
any component where it is constant. On every remaining curve component each
level set is zero-dimensional and finite. Hence the unramified finite
normalization Spec S -> Spec C_eta is an isomorphism outside finitely many
points. In particular its entire remaining normalization quotient has finite
length, rather than divisor support.

No S2 property of C_eta is inferred. Gluing two smooth surface points can
produce a reduced ring with isolated nonnormality that fails S2. Even an
independently proved S2 property would give S=R[t,g], with TWO extra generators,
not S=R[t] or S=R. The inverse conclusion is not smuggled into this corollary.

## 6. Precise scope controls and the remaining inverse step

The target-derivative generators cannot simply be deleted from (1). If
 a,b were BOTH in B_proj, equation (1) would give S=B_proj. The previous
monogenic inverse argument would then yield R=S. Their membership is not
proved here. Equivalently, nonempty D has a nonzero derivative jump at each
point by (7); differentiating resolves the projection's identifications by
ENLARGING its ring. It does not prove that the original identifications were
absent. This distinction is the mathematical boundary of this result.

Finite reconstruction alone is not finiteness over R. The explicit non-Keller
control P=s^2, Q=t+s^3-s has B_proj=C[t,s^2,s^3-s], normalization S=C[t,s],
and S=B_proj[P_s,Q_s] since P_s=2s. Its conductor (s^2-1)S is not a unit.
Its source Jacobian -2s is not constant, so it is NOT a counterexample to a
Keller-specific continuation; it shows why the algebra equality alone is not
an inverse proof with the full hypotheses erased.

The cusp control C[t,s^2,s^3] subset C[t,s] is finite and bijective on complex
points but not an equality. Its normalization is ramified at s=0. This tests
the unramified hypothesis in section 3, rather than invalidating that lemma.

For a nongeneric chosen coordinate, even local etaleness need not separate
first jets. Let P=s^2, Q=t+s*(s^2-1)^2. At (t,s)=(0,1) and (0,-1), the
same target is (1,0); the Jacobian -2s is nonzero at both points, but the
first target jets of t are a=0,b=1 at both. The pair is a critical fibre of
the direction test. The full map is not Keller, and good-lambda selection
is indispensable in the proof rather than assumed for every direction.

No R terminal, residual B terminal, or hypothetical noninverse is excluded.
No author proof is marked independently reviewed and no parent is promoted.

## 7. Provenance and validation

The prior source-coordinate-nodalization packet supplies the motivation and
its exact read base. Sections 1-3 above reconstruct everything needed for
this first-jet theorem directly; the stronger triple/seminormal statements
of that packet are not imported as assumptions.

Primary comparison: The Stacks Project, Section 41.7, Lemmas 41.7.2 (04XV)
and 41.7.3 (04DG), https://stacks.math.columbia.edu/tag/06ND . Their statement
and proofs were read; the affine Nakayama proof needed here is given above.
E. Hamann's 2003 publisher abstract was rechecked for the classical finite
projection/conductor setting; its full article was not accessed. No priority
claim is made for jet separation, finite normalization, or conductor methods.

verify.py checks exact target-derivation identities, coordinate changes,
finite module reconstruction on positive controls, critical-value/separation
identities, and the explicit failure controls. These are finite checks, NOT
an independent proof of the all-source geometric quantifiers. No AI agents,
independent reviewers, or full-repository CI are represented as having run.
