# The literal integral marked complex

2026-09-15. Decision: FOLLOW THROUGH.
Status: AUTHOR PROOF of the algebra below, independent review pending.
No universal source nonvanishing or JC2 conclusion is claimed in this file.

## 1. The correct finite base

Let P be nonconstant in C[x,y]. No nonzero finite-dimensional C-subspace
M of C[x,y] is stable under C[P]. Indeed if 0!=q belongs to M, the elements
P^j q are C-linearly independent: a relation gives q f(P)=0 in the domain,
whence f=0 since P is transcendental over C. Thus a bounded literal source
rectangle cannot be a finite C[P]-module. Passing to C[P]M increases the
allowed support, even BEFORE introducing denominators.

The finite base below is the COEFFICIENT-PARAMETER ring A. It is a finitely
generated C-algebra, not necessarily reduced or irreducible, containing
coefficients of P, all required face parameters and their stated equations.
Only explicitly required nonzero scalar parameters are inverted (equivalently,
adjoin inverse variables and their product-one equations). The source
variable kappa is kept separate when the other data do not depend on it.
This use of A is exact: the coefficients of a polynomial mate vary in an
A-algebra; powers of P do not become arbitrary scalar coefficients.

Fix an actual corner's finite source rectangles, r=m,n:

    S_r={(i,j):0<=i<=rU, 0<=j<=rV}.

All prescribed missing monomials, strict-successor conditions and faces
are equations, not discarded zero strata. Define

    M=A^{S_n},    q=sum_(i,j in S_n) q_ij x^i y^j.

Let B:M->N be the finite matrix of ALL affine-linear Q marks, with required
value d in N. P-only equations belong in A. Q-dependent NONLINEAR equations
remain polynomials on the same q variables; they are not falsely put in B.
For example, a face equation linear in q with a nonlinear prescribed face
coefficient in external parameters is still a legitimate row of Bq=d.

Take a finite monomial target envelope F containing 1 and every possible
nonzero monomial of J(P,q), including rows whose coefficients happen to
vanish on a special fibre. On a plane basis column,

    D_P(x^i y^j)=sum_(a,b) (a*j-b*i) p_ab x^(a+i-1)y^(b+j-1).       (1)

Zero-coefficient terms with formally negative exponents are omitted.
All actual exponent rows remain. Define a two-term finite free complex

    K_mark: M --T=(D_P,B)--> F direct-sum N,        degrees 0,1,
    E_mark=coker T,
    beta_kappa=(kappa*1,d).                                         (2)

The source slot 1 is present even if every column has zero in that slot.
This convention prevents a zero source row from being lost by a support scan.

### Theorem 1: exact representability and arbitrary base change

For every A-algebra A', the equation beta_kappa'=T' q is equivalent to
ALL marked affine-linear plane equations J(P',q)=kappa', B'q=d'. Moreover

    H^1(K_mark tensor_A A') = E_mark tensor_A A'.                     (3)

Proof. Equality in the free monomial target is equality of every Jacobian
coefficient. The second block is precisely the retained marking. Cokernels
commute with tensor products by the presentation definition; no flatness is
required for (3). Neither kernels nor images separately are asserted to
commute with a nonflat specialization. QED.

Thus [beta_kappa] is a single exact obstruction SECTION on the coefficient
base. Nonzero as a section is NOT nonzero on every field-valued fibre.
A full nonlinear marked system additionally requires the equations in section 7.

## 2. Affine marks and the often missing constant class

For arbitrary maps D:M->F, B:M->N there is an exact sequence

    0 -> F/D(ker B) -> coker(D,B) -> coker B -> 0.                    (4)

Proof. The last map sends [(f,n)] to [n]. If n=Bg, subtract (Dg,Bg)
to represent its class by (f-Dg,0). Two such representatives differ by
Dh for h in ker B. This proves both injectivity and exactness. QED.

If Bq0=d over the chosen base, put W=ker B. Then the affine class is
represented in the left term by

    [kappa*1-Dq0] in F/DW.                                          (5)

It is independent of the chosen MARKED lift q0, because two lifts differ
by W. This is the finite integral analogue of the marked primitive quotient,
but (2), not a guessed free basis of W, is the safe base-change presentation.

There is a stronger assertion which must NOT be presumed. Suppose T and d
are independent of kappa, so E_mark over A[kappa] is E_mark(A)[kappa]. Then

    [beta_kappa] is divisible by kappa
    iff [(0,d)]=0 in E_mark(A)
    iff there exists q_h with Bq_h=d and Dq_h=0.                     (6)

Proof. Evaluate at kappa=0. Conversely a zero-source marked lift q_h makes
[beta_kappa]=kappa*[(1,0)]. This is a polynomial-module coefficient identity,
so it holds over nonreduced A as well. QED.

The distinction is essential: a nonzero prescribed face need not have a
polynomial zero-source completion. Without q_h the honest class is affine,
not kappa times a canonical fixed class. One must either retain that constant
term, prove (6), or homogenize the marks without claiming equivalence to
fixed affine normalization. A source-line reformulation does not erase it.

## 3. Complete homogeneous modes, without mode inflation

Every raw variation h in M contributes the boundary Th, hence has zero
class in (2). A legal homogeneous difference of two solutions lies in ker T.
U1 modes that solve only outer equations need NOT lie in ker T: their middle
residual rows are part of Th, not absent from the complex.

If a finite endpoint parametrization gives a map S:L->M, enforce q=Sc by
the graph complex

    M direct-sum L -> (F direct-sum N) direct-sum M,
    (q,c) |-> (Tq, q-Sc),     source (beta_kappa,0).                  (7)

Its source vanishes exactly when TSc=beta_kappa. It represents the original
system only after the required image/mark equivalence has been proved.
No K=C(P)-linear span of formal modes is substituted for im S. Missing
homogeneous constants and lower fractional modes are therefore visible as
missing columns, not implicitly quotiented away.

## 4. Exact plane-to-H6/R7 chart chain isomorphism

Under x=1+u*t^rho, y=t^-h, a source monomial maps to

    x^i y^j |-> sum_(k=0)^i binom(i,k) u^k t^(rho*k-h*j).            (8)

Its image is the raw rectangle with the exact congruence

    0<=k<=nU, rho*k-h*nV<=ell<=rho*k, ell=rho*k mod h.

The inverse coefficient matrix is

    q_ij=sum_(k=i)^(nU) (-1)^(k-i) binom(k,i)
                              g_(k,rho*k-h*j).                      (9)

Both matrices are triangular with diagonal one, over A itself. Equation
(9) transports EVERY original mark. In particular the highest-y row is

    g_(k,rho*k-h*nV)=tau_n binom(nU,k),

not merely its constant bottom endpoint.

For phi denoting (8), chain rule gives

    J_(u,t)(phi P,phi q)=-h*t^(rho-h-1)*phi(J_(x,y)(P,q)).           (10)

Use exactly the image lattice -h*t^(rho-h-1)*phi(F) in the target and the
same mark module N. Equations (8)--(10) give a chain ISOMORPHISM from (2)
to the translated literal complex. Using an envelope containing additional
zero equations only adds a target summand with zero source; it does not
change solvability or create a spurious source obstruction.

The deck action (u,t)->(zeta^-rho*u,zeta*t), zeta^h=1, fixes every column
(8). Each Jacobian row u^k t^ell has

    ell-rho*k = rho-1 mod h,

which is also the character of the source t^(rho-h-1). This character is
NOT the invariant character of a Q column. Both infinity endpoints are
coefficient observations of the same phi(M); they are never assigned
independent primitive coefficients.

## 5. Actual chart transitions and why a fake Cech class adds nothing

For any injective exact chart substitution phi_i into a Laurent/rational
or formal-series algebra, define M_i=phi_i(M) as the LITERAL image, and
F_i=Jac(phi_i)*phi_i(F), retaining all marks. On a common comparison chart,
transport a basis element by its SAME original plane monomial. This defines
chain isomorphisms whenever the displayed Jacobian factor is invertible
in that comparison algebra. Composition is automatic on each plane basis
monomial. A ramified cover is not asserted to be a coordinate automorphism:
its deck-invariant literal image and the multiplier are explicitly retained.

These transported lattices must not be replaced by all local functions
having the same pole budget. The latter is an enlargement whose quotient
must be separately measured.

An augmented Cech complex made only of identical transported copies of M
and identity transition maps is exact in positive degree (fix one index
and contract by inserting it). It cannot magically produce a new source
cocycle. A genuine endpoint-gluing obstruction requires specified LARGER
local lattices and the comparison with the literal image. Also, H6 root
covers are not automatically a Zariski open cover of one curve. The graph
of the literal chart maps is valid without that false geometric assertion.

## 6. Identification with the saturated raw Rees source

The R10-04 matrix is (2) conjugated by (8)--(9) and, optionally, its unipotent
orbit basis u^i0*(u^h-lambda)^k t^ell. This is an actual coefficient-matrix
identification, not a comparison of only endpoint symbols.

Give raw columns degrees d_j, rows degrees e_i and a shift Delta large
enough to homogenize T. Let T^H and beta^H be the entrywise two-variable
homogenizations. For each coefficient algebra A',

    beta' in im T'
      iff beta'^H in (im T'^H):(XY)^infinity.                       (11)

Proof. If beta'=T'q, multiply the homogenized equality by enough powers
of X,Y to put every actual column at one common bidegree. This places a
power of XY times beta'^H in im T'^H. Conversely specialize a saturation
identity at X=Y=1. Both arguments use A' coefficients, not Frac(A'). QED.

Consequently the literal source class and R10-04's SATURATED source class
have exactly the same vanishing test on every fibre. Saturation before a
nonflat coefficient specialization is not substituted for saturation after
it. Nor is initial-symbol nonmembership a proof of source survival.

## 7. Nonlinear completion and the exact global object

Adjoin the actual variables q, endpoint auxiliaries and contact variables.
Let N(q,aux) be every remaining exact nonlinear mark, including graph
definitions of auxiliary powers, defects, squares, and H9 contacts. Define

    R_inc=A[kappa,q,aux]/(Tq-beta_kappa, N(q,aux)).                    (12)

Together (K_mark,beta_kappa,R_inc) form the integral marked source object.
All rows are literal polynomial equations; nonzero scalar hypotheses have
explicit inverses, and nonreduced strata remain.

On R_inc the source class vanishes tautologically, since the universal q
is its primitive. A nonvanishing proof must therefore exclude the relevant
coefficient fibres, not use this tautology in reverse. The exact universal
contradiction for a fixed system is R_inc[1/kappa]=0. A proof uniformly in
all actual corners would exclude the prepared witness of docs/jc2-assembly.md
and hence imply JC2 at those documented foundation assumptions.

This file constructs the object and its exact interfaces. It does not
assert that (12) has zero localization for the universal H9/H10 family.
