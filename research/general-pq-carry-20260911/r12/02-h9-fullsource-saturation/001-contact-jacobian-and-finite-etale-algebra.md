# A universal inverse for the normalized contact Jacobian

Date: 2026-09-16. Evidence: AUTHOR PROOF; independent review pending.
Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
**This is a contact-coefficient theorem, not H9_FULL_SOURCE.**

## 1. Literal-ring statement

Let A be any commutative Q-algebra. Nilpotents and zero divisors are allowed.
Fix positive integers m,n,D,E with p=mE>=2, q=nE>=1, and put

    alpha=mD, beta=nD, S=alpha+beta, L=p+q, N=L-1.

Let h,k in A[z] be monic of degrees p,q and suppose the WHOLE polynomial
identity

    W := beta*h'*k-alpha*h*k' = C

holds for a specified unit C of A. Fix the coefficient of z^(p-1) in h
as well as the two leading coefficients. The full linearized contact map is

    M: A[z]_(<=p-2) + A[z]_(<=q-1) -> A[z]_(<=L-2),
    M(f,g)=beta*(f'*k+h'*g)-alpha*(f*k'+h*g').             (1)

Both free modules have rank N. The output bound follows because the possible
z^(L-2) coefficient from g is allowed, and the z^(L-1) coefficient is already
zero by beta*p=alpha*q.

**Theorem 1.** Map (1) is an isomorphism over A. Its inverse uses additions,
multiplications, differentiation, rational constants, and ONE division by C.
No coefficient of h or k, root difference, discriminant, or generic minor is
inverted. The construction commutes with arbitrary A-algebra base change.

This does not assume that A is reduced, that its spectrum is connected, or
that a field-valued contact has been selected.

## 2. Explicit inverse and proof

Given e in A[z]_(<=L-2), seek U in A[z]_(<=L-1) for which

    H=h'*U+(alpha/S)*h*(e-U')                            (2)

has degree at most p-2. Construct U by descending coefficient cancellation:
start U=0 and H=(alpha/S)*h*e; for j=L-1,L-2,...,0, add u_j*z^j to U and
add

    u_j*(h'*z^j-(alpha/S)*h*j*z^(j-1))

to H, where u_j is the negative of the current coefficient of z^(p+j-1)
divided by

    p-(alpha/S)*j = p*(L-j)/L.                         (3)

Every denominator (3) is a nonzero rational number. Its positivity is just
integer bookkeeping, not a condition on A. The initial degree of H is at
most p+L-2, and no step changes a previously cancelled higher coefficient.
This determines a unique U and leaves deg H<=p-2, over every A.

Now set

    f=H/C,
    g=(k'*U+(beta/S)*k*(e-U'))/C.                       (4)

The polynomial matrix identities give

    beta*k*f-alpha*h*g=U,
    h'*g-k'*f=(e-U')/S.                                (5)

Indeed the determinant of the relevant adjugate pair is exactly W=C.
Since deg f<=p-2 and deg U<=L-1, the first equation of (5) implies

    deg(alpha*h*g)=deg(beta*k*f-U)<=L-1.

Multiplication by a monic polynomial preserves degree of every nonzero
polynomial even over a ring with zero divisors. Thus deg g<=q-1. Finally,
directly differentiating the first expression in (5) gives the identity

    M(f,g)=U'+S*(h'*g-k'*f)=e.                          (6)

For uniqueness, any solution of M(f,g)=0 in the prescribed degree windows
has U=beta*k*f-alpha*h*g of degree <=L-1. Equations (2),(5) hold with e=0.
The same descending triangular cancellation forces U=0, hence f=g=0.
This proves the theorem and both inverse identities, not just surjectivity
at geometric points.

## 3. An explicit Fitting/determinant certificate

Use the monomial bases in (1). Apply the construction to every e=z^i,
0<=i<N, and form the resulting inverse matrix R. Put B=C*R. All entries
of B are polynomial in the contact coefficients with rational constants.
In the LITERAL contact coefficient algebra,

    M*B = C*Id_N,       B*M = C*Id_N,
    det(M)*det(B) = C^N.                               (7)

Thus the contact Jacobian determinant is a unit after the prescribed C
localization, with displayed inverse det(B)/C^N. There is no unexamined
rank-drop stratum of THIS matrix on C!=0. This is a certificate that a
Fitting ideal of a CONTACT differential module is the unit ideal; it is
not a certificate that the FULL-SOURCE incidence ideal is the unit ideal.

For certificate lifting before quotienting by the contact equations put
r=W-C and construct U by the same triangular rule. Let f,g denote the
untruncated expressions (4). Direct expansion, without W=C, gives

    C*M(f,g)=W*e+W'*U=C*e+r*e+r'*U.                    (8)

Equation (8) records every contact-row remainder. If bounded columns are
needed before quotienting, eliminate the high coefficients of g using
monic division in alpha*h*g=beta*k*f-W*U/C. Every discarded coefficient
is explicitly a contact-row combination. Alternatively perform all of
(7) in the contact quotient and retain the contact generators when lifting
it back. Neither operation removes any original source coefficient.

## 4. The normalized contact algebra is finite etale, not merely generically so

Let B0=Q[C,C^-1]. Introduce the coefficients of

    h=z^p+sum_(i=0)^(p-2) h_i*z^i,
    k=z^q+sum_(i=0)^(q-1) k_i*z^i,

and impose all N coefficients of W-C (degrees 0 through L-2). Call the
resulting B0-algebra T. Empty cases are allowed: T can be the zero ring.

**Theorem 2.** T is finite etale over B0.

Proof. The coefficient presentation has N variables and N relations. Its
Jacobian is M, whose determinant is a unit by (7). The square Jacobian
criterion therefore makes T etale over B0. For completeness this criterion
is the standard-smooth presentation with as many relations as variables;
its relative cotangent complex is zero because its displayed differential
matrix is invertible.

The fibre T1=T/(C-1) is etale and of finite type over Q, hence is a finite
product of finite separable extensions, or zero. To obtain FINITENESS over
B0 rather than only quasi-finiteness, take the faithfully flat finite free
extension

    B0 -> B1=Q[lambda,lambda^-1],    C -> lambda^N.

The substitutions

    h(z)=lambda^p*hbar(z/lambda),
    k(z)=lambda^q*kbar(z/lambda)

give an isomorphism T tensor_(B0) B1 = T1 tensor_Q B1: differentiation shows
W(h,k)=lambda^(p+q-1)*W(hbar,kbar)(z/lambda), and the inverse substitution
uses only the already invertible lambda. Thus the base change is finite
over B1. Finiteness descends here directly: choose a finite set of elements
of T containing all components of finite B1-module generators in the tensor
product, and let M0 be their B0-span. Then B1 tensor_(B0)(T/M0)=0;
faithful flatness gives T=M0. Hence T is finite. Etaleness was already
proved over B0. QED.

Standard algebra references (accessed 2026-09-16): Stacks Project,
Section 10.143, tag 00U0, and Lemma 10.143.4, tag 00U3. The triangular
inverse and the Kummer trivialization above are supplied explicitly here;
no external theorem about this contact system is being quoted.

## 5. Transport of actual normalizations

Actual contacts have unit leading scalars h_p,k_q, not necessarily 1.
Replace h,k by h/h_p,k/k_q and C by C/(h_p*k_q). Depress the resulting
monic h by the translation z=w-h_(p-1)/p. These are invertible coefficient
changes using only actual units and a positive integer. Carry their graph
equations through the SAME source chart, contact, endpoints, and descent.
Do not impose monicity or depression as extra untransported H9 assumptions.
In particular the translated centre can acquire a t^R term; Theorem 1 does
not identify that presentation with a new arbitrary actual routing word.

Inherited multiple roots before terminal contact are not discarded. The
constant nonzero TERMINAL Wronskian excludes repeated terminal roots by its
own equations; no assertion here excludes every repeated-root predecessor.

## 6. Exact boundary of the result and failed universal certificate

An invertible contact matrix does not force an inconsistent contact. For
example

    h=z^2+1, k=z^3+(3/2)z, (alpha,beta)=(2,3), C=-3

is a genuine contact, and f=-1/6,g=-z/4 satisfies M(f,g)=1. Consequently no
functional annihilating this entire normalized tangent image can be a
nonzero source obstruction. This is an explicit falsifier for promoting
(7) to an emptiness certificate.

Even the full Laurent pair F=t^2*h,G=t^3*k has J_zt(F,G)=-3*t^4. It fails
original polynomial descent in the relevant source charts; it is NOT a
Keller counterexample. The full-source coefficient algebra over T can have
nonreduced fibres: the R10-01 calibration with source ideal (lambda^2)
persists unchanged. Finite etaleness of T makes no reducedness assertion
about an algebra obtained by adjoining all lower coefficients and imposing
additional nonlinear source/descent equations.

The useful universal conclusion is exact finite contact-parameter control
without rank-drop localization. The remaining source-fibre nonmembership
on those contacts has NOT been proved by this theorem.
