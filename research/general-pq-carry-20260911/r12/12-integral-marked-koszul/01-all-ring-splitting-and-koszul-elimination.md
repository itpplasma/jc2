# All-ring power-kernel splitting and exact nonlinear Koszul elimination

Date: 2026-09-16. Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Status: **AUTHOR PROOF, independent review pending**. These are structural
results, not universal H9/H10 source nonvanishing. No terminal status is promoted.

## 1. What is new and the exact scope

R10-11/07 identifies the complete bounded Jacobian kernel on smooth field
fibres, but explicitly leaves nonreduced coefficient-base formation unresolved.
Here the *explicit supported power columns*, not geometric constant rank alone,
give a split complex over the literal coefficient ring. This then permits an
exact elimination of all nonkernel Q coefficients from the **nonlinear** Koszul
incidence. The remaining power coefficients and nonlinear marks are NOT discarded.

The splitting theorem requires a **unit full mixed corner coefficient** in a
fixed rectangle. It is not permission to impose this on records where it is
absent. The unreduced free incidence complex of section 6 still works on such
records. Section 10 gives a nilpotent countercontrol to dropping this hypothesis.

Write A for a commutative Q-algebra; it can have nilpotents and zero divisors.
Take positive U,V,m,n and

    P = sum_{0<=i<=mU, 0<=j<=mV} p_ij x^i y^j,
    c = p_(mU,mV) in A^*,
    u P_x + v P_y = 1 in A[x,y].                         (1)

The last identity is an actual polynomial smoothness certificate. It can be
included by adjoining the finitely many coefficients of u,v and imposing every
coefficient of (1). For a Keller state with kappa a unit, u=Q_y/kappa and
v=-Q_x/kappa provide such a certificate with finite bounds. Keeping these as
auxiliaries does not assert the existence of a Keller mate. Product-one equations
encode only the prescribed units. No arbitrary coefficient minor is inverted.

Let M be the free A-module on the rectangle [0,nU] x [0,nV]. Let F be the free
module on [0,(m+n)U-1] x [0,(m+n)V-1], including the constant source row even
when its matrix entries vanish. Set

    D = J(P,-): M -> F,
    D(x^i y^j) = sum_(a,b) (a*j-b*i) p_ab x^(a+i-1)y^(b+j-1).       (2)

Terms with zero scalar multiplier are omitted before interpreting exponents.
Thus no genuinely nonzero negative-exponent term is silently dropped.

## 2. The field input, at its actual mathematical scope

Over an algebraically closed characteristic-zero field k, a polynomial P with
unit gradient ideal has

    ker(J(P,-):k[x,y]->k[x,y]) = k[P].                    (3)

For provenance, R10-11/07, sections 1-2, supplies the proof. Its argument is
algebraic and works over any algebraically closed characteristic-zero field,
not only over C. The reasoning is as follows. The relative algebraic closure
K0 of k(P) in k(x,y) is finite over k(P). Normalize k[P] in K0; the normal affine
curve ring is finite over k[P] and embeds in k[x,y] by normality. Restriction to
a line on which P is nonconstant embeds it in k[t]. The resulting dominant
A1-map extends to a map P1 onto its smooth projective completion. Riemann-Hurwitz
gives genus zero, and all missing points have preimages at the one point at
infinity. Hence that curve is A1, its ring is k[z], and P=h(z). The unit gradient
ideal forces h'(z) to be a nonzero constant, hence deg h=1. A rational function
killed by J(P,-) is algebraic over k(P): otherwise this nonzero derivation
would vanish on a separating transcendence basis and then on the finite
separable extension k(x,y). Finally k[x,y] intersect k(P)=k[P], since a finite
pole in a rational function of P persists on a nonempty fibre divisor. This
proves (3). The cited normalization argument and its field input remain
independently review-gated in this packet.

Put r=floor(n/m). The unit mixed corner proves, over each field fibre,

    ker D = span{1,P,...,P^r}.                            (4)

Indeed a polynomial in P of degree j has the noncancelling corner monomial
x^(jmU)y^(jmV), so it fits M exactly when j<=r. Lower powers cannot cancel it.
No coprimality of m,n is needed for this structural assertion.

## 3. A literal split basis, before any specialization

Let C:A^(r+1)->M have columns P^j. Let J:M->A^(r+1) extract the coefficients
of x^(imU)y^(imV), for 0<=i<=r. The matrix S=JC is upper triangular with diagonal
1,c,c^2,...,c^r. Thus S is invertible over A itself. Define

    R = S^(-1) J,
    pi = 1 - C R,
    M0 = ker J = span{all the other original monomials}.

Let i:M0->M be the literal inclusion and let W:M->M0 be pi followed by
coefficient extraction on the nonpivot monomials. Direct multiplication gives

    RC=1, WC=0, Wi=1, iW+CR=1, DC=0,
    D=D0 W, where D0=Di.                                (5)

These are polynomial/unit identities over A. In particular M0 is a specified
free module, not a kernel guessed after passing to a fraction field.

### Theorem 1: split exactness on every coefficient algebra

There is an A-linear left inverse L:F->M0 of D0. Consequently

    ker D = im C,
    E = coker D is finite projective,
    F = im D0 direct-sum ker L.                          (6)

All these kernel, image and cokernel descriptions commute with **every**
A-algebra base change, including nonflat and nonreduced ones.

**Proof.** Let s=rank M0. For any maximal ideal of A, pass to an algebraic
closure of its residue field. Equations (1) and the unit corner persist.
Equation (4), together with RC=1, says D0 has full column rank s. Hence the
ideal generated by all s-by-s minors of D0 lies in no maximal ideal, and is
literally the unit ideal of A. Thus there are finitely many a_I in A with

    sum_I a_I det(D0_I)=1.

For R_I the row-selection matrix, define

    L = sum_I a_I adj(D0_I) R_I.                          (7)

Then LD0=1 by the adjugate identity. Equations (5) give (6), and all splittings
survive tensoring. QED.

This is not the false inference "constant geometric rank implies flatness":
the supported kernel columns were first split *as exact A-module maps*, leaving
a full-column-rank map. Nor was a source ideal replaced by its radical. The
maximal-ideal argument proves the determinant ideal contains 1; (7) is an
identity in A, with all nilpotents retained. For a finitely presented effective
coefficient algebra, the a_I can be obtained by unit-ideal membership with a
Bézout certificate. The construction uses no denominator in P and no selection
of one generically nonzero minor. The choice of L is not canonical; E is.

An explicit homotopy splitting of [M -> F] is supplied by iL:F->M. In degree M,

    iLD=iW=1-CR,

and in degree F, D iL=1-Pi, where Pi=1-D0L. Thus the complex retracts onto the
zero-differential complex [A^(r+1) -> E], with E represented as im Pi=ker L.

## 4. A canonical source, and the affine marking that must remain

Let e in F be the coefficient vector of 1. The class

    eta = [e] in E,
    xi_kappa = kappa eta                               (8)

is canonical and formation commutes with arbitrary base change. Its representative
eta_L=Pi e depends on the chosen splitting, but not its class. Set

    q_* = kappa i L e in M.

For any A-algebra A', the exact equation Dq=kappa e is equivalent to

    kappa eta_L=0,
    q=q_*+Cz, z in (A')^(r+1).                           (9)

The coefficient z is unique. Proof: apply L to Dq=kappa e and use (5); the
remaining target component is precisely kappa Pi e. Conversely substitute (9).
This is an all-ring parametrization, not a field-valued rank argument.

Let B:M->N be the **entire** affine-linear mark matrix and d its prescribed
value. Then the original marked system is equivalent to

    kappa eta_L=0,
    BCz = d-Bq_*.                                       (10)

The complete homogeneous polynomial modes are represented by C, but they are
not all legal marked modes. In particular BC must not be suppressed, and any
remaining nonlinear equations must be evaluated on q_*+Cz.

It remains false that the *marked* source (kappa e,d) is automatically a pure
kappa multiple in coker(D,B). This requires a marked zero-source lift, as shown
in R10-11/01. Equation (8) concerns the Jacobian source; equation (10) retains
the affine shift rather than pretending to remove it.

## 5. Exact finite nonlinear residual algebra

Take a complete finite marked record. Let R_1(q,b),...,R_t(q,b) be all its
remaining polynomial equations, with b the other auxiliary variables. This
list includes the equations Bq-d and every nonlinear contact/graph/descent
condition not already imposed in A. It is an input list, not a selected subset.
Define

    Rfull = A[kappa,q,b]/(Dq-kappa e, R_1(q,b),...,R_t(q,b)),
    Rsmall = A[kappa,z,b]/(kappa eta_L,
                         R_1(q_*+Cz,b),...,R_t(q_*+Cz,b)).         (11)

For a vector in the finite projective module E, its ideal means the image of
the evaluation map E^*->A[kappa,z,b]. Equivalently use all its coordinates in
F through the idempotent Pi; no freeness of E is presumed.

### Theorem 2: literal nonlinear elimination

There is an isomorphism of A-algebras Rfull ~= Rsmall, given by

    q |-> q_*+Cz,
    z |-> Rq,                                           (12)

with the other variables unchanged. Both composites are the identity in the
respective quotient rings. In particular (11) is an isomorphism over every
nonreduced A-algebra, not just a bijection on geometric points.

**Proof.** Rq_*=0 by Ri=0. Equation (9), valid as a polynomial identity modulo
the Jacobian ideal, gives the converse composite. Substitution transports every
R_j. No elimination closure, tangent approximation or nonlinear projection is
used. QED.

## 6. A finite DG algebra including all original incidence

For any finite record, even without (1) or a unit corner, the free construction
is as follows. Use a polynomial coefficient ring R0 with original p_ij,q_ij,
all chart/contact/defect auxiliaries, kappa and inverse variables for declared
nonzero scalars. The equations are generated, without support scanning, by:

* all original finite source/coefficient/zero/normalization marks;
* all coefficients of J(P,Q)-kappa using (2), including the constant row;
* all actual endpoint pullback coefficient equations;
* for Delta=Q^m-Lambda P^n, every coefficient of that graph equality;
* every remaining nonlinear terminal/contact equation in the full record;
* all required product-one equations.

Thus the arbitrary nonlinear list in section 5 has a literal interpretation.
A particular H9 record can use the finite reconstruction and stopping index in
R10-01/004-005, but its coefficients must all be retained. No incomplete
coefficient catalogue is certified as the full record by this note.

For this full list f_1,...,f_N, define the homological DG algebra

    Kfull = exterior_R0(e_1,...,e_N),
    deg e_i=1, d e_i=f_i, d r=0 for r in R0,
    d(e_i1 ... e_ik)=sum_j (-1)^(j-1) f_ij e_i1 ... omit(e_ij) ... e_ik.  (13)

Here d has degree -1. Each pair of omitted generators occurs twice in d^2,
with opposite signs; hence d^2=0 over any commutative coefficient ring. Its
zeroth homology is precisely the full unreduced incidence algebra. No claim
that it is a resolution in higher degrees is made. This construction is finite
free over the full literal polynomial coefficient ring and commutes termwise
with arbitrary base change. Higher homology need not commute with base change.

## 7. Stronger result: eliminate at the Koszul level, not only in H0

In this section Kfull is the relative incidence Koszul algebra over the
fixed coefficient algebra A of Theorem 1. Its already-imposed P-only and
smoothness-certificate relations are in the base A. No DG isomorphism is
asserted over a larger prequotient ring where those identities hold only
modulo additional Koszul relations: that would require separate coherent
lifts. The free prequotient construction (13) remains available without
this extra assertion.

On this split coefficient base, write

    q=i w+q_*+Cz.

This is an invertible affine coordinate change on all Q coefficients, because
q_*=i(kappa L e) and (5) is a domain isomorphism. The Jacobian residual becomes

    Dq-kappa e = D0 w-kappa eta_L.                       (14)

Under F ~= M0 direct-sum E, its two components are w and -kappa eta_L.
This gives a Koszul isomorphism with generators in M0^* direct-sum E^*.
The projective part is concrete: E=im Pi and E^*=im Pi^transpose.

For every nonlinear row there are explicitly defined polynomials H_ji with

    R_j(iw+q_*+Cz,b) = R_j(q_*+Cz,b)+sum_i w_i H_ji(w,z,b).       (15)

Define H_ji by telescoping through w_1,...,w_s, setting the later variables to
zero; divide the difference by w_i as a **formal monomial operation**, since
all its monomials have that factor. This is not localization at w_i and works
in rings with zero divisors. Replace the exterior generator for R_j by

    e_Rj - sum_i H_ji e_wi.

This is an invertible triangular change of generators. Its differential is
exactly R_j(q_*+Cz,b). Therefore

    Kfull ~= K_graph(w_1,...,w_s) tensor Ksmall,           (16)

after the stated coordinate change, where

    Ksmall = K(-kappa eta_L, R_1(q_*+Cz,b),...,R_t(q_*+Cz,b)).

This is an isomorphism of DG algebras, with the target/source projective
splitting understood, not merely a tangent or set-theoretic correspondence.

The graph factor has a completely explicit augmentation contraction over
A[kappa,z,b]. Give w_i and e_wi weight 1. On a homogeneous term of total graph
weight N>0, put

    h = (1/N) sum_i e_wi wedge partial/partial w_i;

put h=0 at weight zero. The graded anticommutator with

    d_graph=sum_i w_i contraction_(e_wi)

is the Euler operator counting polynomial plus exterior weight. Thus

    d_graph h+h d_graph = 1 - inclusion*augmentation.     (17)

Tensor with Ksmall with the ordinary signed total differential. Cross terms
cancel, so the same contraction proves the augmentation in (16) is a
quasi-isomorphism. The homotopy is linear over A[kappa,z,b], not over the
larger ring with the w_i acting before augmentation. Every denominator in
(17) is a positive integer, invertible in A. The formulas persist under
arbitrary A-algebra base change.

## 8. Nilpotent nonlinear information is genuinely retained

In the calibration f1=w-a, f2=w^2, equation (15) is

    w^2 = a^2+(w+a)(w-a).

The exact residual algebra is A/(a^2), not A/(a). The generator shear gives
K(w-a,w^2) ~= K(w-a,a^2), followed by the graph contraction. The nonzero class
of a survives in H0. This tests the second-order information the R10 source
ideal (lambda^2) makes load-bearing; it does not replace that complete contact
calibration by this toy system. The checker also directly retains the actual
R10 dual-number contact pair and its quadratic source term.

## 9. Both endpoint and deck data are transported, not duplicated

For the H6 chart x=1+u t^rho, y=t^(-h), the exact column map is

    x^i y^j -> sum_(k=0)^i binom(i,k) u^k t^(rho*k-h*j),
    q_ij = sum_(k=i)^(nU) (-1)^(k-i) binom(k,i) g_(k,rho*k-h*j).

These mutually inverse triangular maps transport *all* marks B and nonlinear
rows R_j. The whole highest-y binomial face is retained, as is the other
endpoint; local primitive coefficients at the endpoints are never made
independent. The Q columns have deck character 0, whereas Jacobian rows have
character rho-1 modulo h, since

    J_(u,t)(phi P,phi Q)=-h t^(rho-h-1) phi(J_(x,y)(P,Q)).

For a composite center A(t), use the coefficient map in R10-01/004, equation
(38), retaining its full inverse-image equations. Laurent/deck membership is
not substituted for the plane-polynomial lattice. A change of chart is not a
claim of a Zariski infinity cover.

## 10. Sharp scope control when the corner is not a unit

Over A=Q[eps]/(eps^2), set

    P=x+eps x^2 y^2,
    Q=y-(2/3)eps x y^3.

Then J(P,Q)=1 in A[x,y]. They fit the nominal (2,3) rectangles, but the full
mixed corner of P is the nonunit eps. Also P^2=x^2+2eps x^3y^2 fits the
(3,3) rectangle, although floor(3/2)=1; and eps*x^3 is an extra bounded
homogeneous mode. This is a nilpotent deformation of an automorphism, NOT a
counterexample and NOT a genuine unit-corner terminal record.

It proves why one must not extend Theorem 1 by reducing the corner condition
to geometric leading support or by silently killing its nilpotents. Retain
(13) on records outside its exact scope, or prove a different supported
kernel splitting for those records.

## 11. Terminal obligation, not a completed theorem

Equations (8)-(17) do not prove eta is nonzero on every actual nontrivial
record. On a complete solution, (9) forces kappa eta=0. With kappa inverted,
the exact remaining condition is that the ideal in (11), generated by the
source order ideal and the substituted nonlinear marks, be the unit ideal
uniformly over all actual records. No such universal identity is proved here.

The reduction is useful because it removes the large block of nonkernel Q
variables *without losing nilpotents or nonlinear constraints*. It does not
turn a source-class definition into its nonvanishing proof. In particular the
power variables z remain in the nonlinear system, even when they are zero in
the unmarked Jacobian obstruction.

## Primary algebra checks and reproducibility

The elementary proofs are supplied above. Standard conventions agree with
Stacks Project tags 0621 (Koszul differential, generator changes and homotopies),
07Z6 (minor ideals and base change), and 00NX (finite projective modules), checked
in HTML on 2026-09-16. The upstream polynomial-kernel proof is R10-11/07, not a
claimed universal source theorem. Run `python3 check_integral_marked_koszul.py`.
The exact regressions are evidence for the formulas/calibrations, not a proof
of an unbounded quantifier by finite testing.
