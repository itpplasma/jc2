# A genuine residue separator and the small complete dual interface

2026-09-15. GPT-6 Astra Pro. **AUTHOR PROOF; independent review pending.**
Decision: INVENT NEW PATH within the resultant-zero sector, then FOLLOW
THROUGH on the exact remaining dual. This is not a universal H10 closure.
Notation and complete retained equations are those of note 04.

## 1. A normalized residue adjoint, without selecting a sheet

Suppose a monic polynomial g(y) of degree s>=1 divides BOTH A_0'(y) and
A_1(y), in the actual coefficient ring. No squarefreeness is assumed.
For an arbitrary complete source-Jacobian target polynomial H(xi,y), set

 lambda_g(H)=[y^-1]_(infinity)
                 (y^(s-1)/g(y))*[xi^0]H(xi,y).          (1)

The notation means the coefficient of y^-1 in the formal Laurent
expansion at infinity. The geometric residue at infinity of the same
one-form is its negative. Monicity of g makes the expansion unique over
ANY commutative C-algebra, including a nonreduced one.

**Theorem 1.** On this common-factor incidence ring,

    lambda_g(J(A,B))=0 for EVERY complete raw B,
    lambda_g(kappa)=kappa.                              (2)

Thus, with zero weights on all mark rows and the -h row rescaling of
note 04 equation (1), lambda_g is a genuine source-separating adjoint
of the FULL raw T. It is not only a cochain or a source-slot evaluation.

Proof. The xi^0 row is A_1 B_0'-A_0' B_1 and is divisible by g for every
B. Multiplying it by y^(s-1)/g gives a polynomial, whose y^-1 coefficient
is zero. On 1 the quotient y^(s-1)/g starts with y^-1 with coefficient 1.
This proves both identities over the coefficient ring itself. QED.

A finite, denominator-free coefficient implementation is

 lambda_g(H)=[y^(s-1)] rem_y(y^(s-1)*[xi^0]H,g).          (3)

To verify (3), divide the numerator by monic g. The polynomial quotient
has no residue; for a remainder of degree <s, its y^(s-1) coefficient
is exactly the y^-1 coefficient after division by g. All target y
coefficients through D+E-1 are included when (3) is expanded as a row
covector. No unexplained evaluation or moment cutoff is used.

The differential y^(s-1)dy/g has its finite poles on the common divisor
and at most a simple pole at infinity. Repeated factors retain their
actual multiplicities. This test does not flatten jets on separate
sheets, so the selector/character-transport hypotheses of note 03 are
not invoked. Its complete annihilation follows from exact divisibility,
not from declaring unexamined compensating residues zero.

## 2. Exhaustion of the resultant-zero field fibres and ring boundary

Over a field, Delta=0 in note 04 means A_0' and A_1 have a nonconstant
common divisor. Take their monic gcd g. Its degree belongs to the finite
list s=1,...,D-1, and (1)--(3) give the requested lambda, with c=1.
There is ONE formula on each monic common-factor incidence family

    A_0'=g*C_0, A_1=g*C_1, g monic of degree s,

not a simple-root assumption or an independent endpoint gauge. A gcd
need not be computed to apply the theorem: any displayed monic common
factor gives a valid certificate. Exact subresultant/rank charts may
produce these factor data when desired, with their zero strata retained.

A nilpotent specialization with Delta=0 need NOT admit such a monic
common-factor lift over its original ring. For example, C=y^2 and
class(A_1)=eps over C[eps]/(eps^2) have zero multiplication determinant,
but no positive-degree monic polynomial can divide the nonzero constant
eps. Therefore this residue family covers all FIELD-valued Delta=0
fibres; it is not misrepresented as a factorization theorem over every
nonreduced coefficient ring.

The all-ring exclusion of the latter sector is the separate exact norm
certificate in note 04:

    Delta*Norm(class(B_0'))=kappa^(D-1).

On Delta=0 it contradicts invertibility of kappa. Hence no nilpotent
sector is omitted even where a global normalized A-linear residue
separator is unavailable. On any nonreduced common-factor incidence
ring where the displayed divisibility DOES hold, (2) holds unchanged.

This precisely implements the two allowed outputs of the dual method:
actual linear adjoints on the field/factor/rank charts, and a polynomial
source certificate where a single scalar-normalized global linear
adjoint is too strong. It does not falsely infer a globally normalized
H10 functional from geometric emptiness alone.

## 3. A second explicit unit minor on the surviving sector

On Delta!=0 let d=D-1, C=A_0'/(D*tau), and M_a1 be multiplication by
class(A_1) on A_base[y]/(C), in the basis 1,y,...,y^(d-1).
After the permanent high-strip elimination of note 04, the remaining
xi^0 equations are

    rem_y(A_1 B_0',C)=kappa.                            (4)

Choose as pivot columns the coefficients of y^j in B_0 for j=1,...,d.
The d-by-d coefficient matrix of those equations on these columns is

    M_a1 * diag(1,2,...,d).                             (5)

Indeed the derivative of y^j is j*y^(j-1), with exponent below d, and
(4) multiplies its class by a1. Consequently

    det(5)=Delta*d! in A_base[Delta^-1]^*.              (6)

This is not a guessed generic minor. Delta's zero stratum was EXCLUDED
by the genuine source adjoints and norm certificate above; localization
here is on the explicit remaining open stratum. The top-y mark B_0,E=tau_n
has a separate pivot 1, because E>d. The constant coefficient remains.

Combining the two proved unit blocks and that top mark leaves exactly

    q_small=(n-m)V+1

free coefficients before the OTHER marked source equations. This is an
upper bound for the size of the remaining unknown vector, not a dimension
claim for its solution scheme.

## 4. Exact small affine system and contravariant transport

Let z be those q_small coefficients. Equivalently use the explicit
polynomial-integral coordinates of note 04 equations (14)--(16). There
are matrices/vectors over A_base[Delta^-1] giving

    g=g_face+kappa*g_source+K_small*z.                  (7)

The inverse extracts the same uneliminated coefficients. Every removed
equation has been solved using a stated unit pivot, so (7) is an exact
affine parametrization of their common solution locus over every
A_base[Delta^-1]-algebra. No root field, reducedness, or rank constancy
of the REMAINING equations is assumed.

Substitute (7) into every remaining row and mark. With all affine shifts
retained, the complete linear system becomes

    T_small*z=b_small, b_small=b0+kappa*b1.              (8)

If an H9 relation is nonlinear in G, substitute the SAME expression (7)
into it and keep it as an additional incidence equation. Equation (8)
by itself is not licensed to replace those nonlinear equations.

Every adjoint nu of T_small lifts to an adjoint lambda of the original
T by the Schur-complement formula of note 01, applied successively to
the permanent strip, (5), and the top mark. Explicitly at each step,
for T=[[P,Q],[R,S]],

    nu*(S-R P^-1 Q)=0,
    lambda=(-nu R P^-1,nu),
    lambda*b=nu*(b_K-R P^-1 b_I).                       (9)

All eliminated source and face entries occur in the right side of (9).
Thus a source-normalized adjoint of (8) is a source-normalized adjoint
of the COMPLETE original map, with no endpoint-matching hypothesis left
over from the linear algebra.

The finite cofactor family of note 02 can now be applied to T_small,
whose number of columns is q_small rather than (nU+1)(nV+1). Its ranks,
source-minor zero loci and nonlinear H9 incidence equations remain
explicit. This is the useful universal compression for the adjoint lane.
It is not a proof that every remaining source-minor locus is empty.

## 5. Comparison with the refreshed primal lane

R10-04 was refreshed at 38b9a82858af17c67f62757735f9e53ff6481c02.
Its new `03-canonical-source-block-over-the-coefficient-ring.md` was read
in full. It supplies an additional polynomial raw linear source diagnostic
from the native source primitive, while explicitly retaining the source-
survival gap. Its main conclusions used for comparison are its equations
(14),(17),(21); none is imported here as an independently reviewed theorem.

Any proved raw diagnostic C_raw*g=kappa*s_raw can be transported through
(7) by the exact substitution

 C_raw*K_small*z=kappa*s_raw
                     -C_raw*g_face-kappa*C_raw*g_source. (10)

This retains its affine part and every common variable. It cannot be
called a new independent obstruction merely because it is expressed in
fewer variables. If such a diagnostic is appended to T_small, its status
as a consequence of the complete source equations must remain explicit.

The permanent unit strip and (5) do not require the primal bifiltration
to be strict, and do not assert that the compressed basis preserves its
split degree shifts. A Rees consumer must transport the ACTUAL filtrations
through (7) or stay on the original raw module. The adjoint lift (9),
by contrast, is an exact coefficient-ring identity without a filteredness
assumption. This keeps the two lanes complementary rather than silently
replacing R10-04's raw module.

## 6. Predictions and remaining terminal obligation

Before adding the new controls: the direct xi^0 residual map on columns
y,...,y^(D-1) should have determinant Delta*(D-1)!, and the residue (3)
should annihilate every raw column for monic common factors of degrees
1,2,3, including repeated roots and nilpotent coefficient specializations.
Its value on the complete source must be kappa.

The exact universal H10 obligation which REMAINS is: on Delta!=0, prove
source nonmembership for (8), with every remaining mark and the actual
H9 incidence relations, for all corners and coprime m,n. A valid dual
certificate would have nu*T_small=0 and nu*b_small=c*kappa with c!=0;
(9) then supplies the original requested lambda.

Neither a proof of that nonmembership nor an H10-specific impossibility
of a single global normalized functional has been established here.
The zero-resultant adjoints and universal compression are proved auxiliary
results, not an unsupported closure of the terminal theorem.
