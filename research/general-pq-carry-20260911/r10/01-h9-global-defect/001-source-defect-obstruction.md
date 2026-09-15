# One global defect: exact all-row source/defect obstruction spaces

Status: AUTHOR PROOF, unreviewed, for Theorems 1--5 below.
Universal H9 and the positive-contact exclusion remain OPEN.
This is a fallback-B reduction, NOT another contact catalogue and NOT an
exclusion theorem. It applies to the complete pair and its actual global
binomial defect. In particular it cannot discard the R9-02 control.

## 1. Hypotheses and notation

Work over a characteristic-zero field K. Fix coprime 1<m<n and D>=1.
Put alpha=mD, beta=nD, S=alpha+beta and M=mnD. Thus M>S.
Let h,k in K[z] be the actual terminal radial contact coefficients, with

    C = beta*h'*k - alpha*h*k' in K^*,                  (1)
    deg h=mE, deg k=nE, E>=1.

In the actual application the complete finite Laurent pair is

    F=t^alpha sum_(i>=0) f_i(z)t^(-i), f_0=h,
    G=t^beta  sum_(i>=0) g_i(z)t^(-i), g_0=k.           (2)

Only finitely many f_i,g_i are nonzero. The identities also make sense
coefficientwise for formal t^(-1) series; that larger category is NOT
substituted for finite marked source descent.

Use the ONE inherited global scalar Lambda!=0, and suppose its transport
has been justified for the actual adapter chain. Set

    Delta=G^m-Lambda*F^n
         =t^M sum_(j>=0) d_j(z)t^(-j),
    B=k^m-Lambda*h^n=d_0.                              (3)

No subsequent row or contact is allowed to choose a different Lambda.
For the contact-degree statements additionally require
Lambda=lc(k)^m/lc(h)^n. The row identities themselves need only Lambda!=0.
The boundary-to-radial-interface theorem is an explicit external input;
this note does not repair or assume the old angular/radial identification.

## 2. The contact defect algebra has no hidden repeated-root stratum

**Theorem 1.** B is nonconstant and squarefree under the normalized
contact-degree hypotheses, with

    d=deg B=(mn-m-n)E+1,
    lc B=C*lc(k)^(m-1)/(D*lc(h)*((m+n)E-1)).           (4)

Consequently A=K[z]/(B) has dimension d and B' is a unit in A.

Proof. A common zero of h,k in an algebraic closure would contradict (1).
The product rule gives the EXACT polynomial identity

    n*h'*B-h*B'=(C/D)*k^(m-1).                         (5)

If B=0 identically, (5) is impossible. Scalar cancellation gives
deg B<mnE. Writing d=deg B, the highest coefficient on the left is
lc(h)*lc(B)*(mnE-d), which cannot vanish. Comparing its degree and
coefficient with the right side proves (4), including nonconstancy.
If B(zeta)=0, neither h(zeta) nor k(zeta) vanishes. Equation (5) then gives

    B'(zeta)=-(C/D)*k(zeta)^(m-1)/h(zeta)!=0.

Thus B is squarefree. Bezout gives the last assertion. This is a derived
property of the sourced terminal binomial B, NOT an assumption that earlier
effective roots or H6 faces were squarefree. QED.

The squarefreeness argument remains valid for any nonzero Lambda whenever
B is nonconstant. All coefficient-zero specializations satisfying (1) and
the stated degrees obey it. No generic discriminant is inverted.

## 3. Exact coupling of every complete source row to Delta

Define sigma_j by

    J_(z,t)(F,G)=t^(S-1) sum_(j>=0) sigma_j(z)t^(-j).

For j>=1 set

    R_j=sum_(i=1)^(j-1) [
        (beta-j+i)*f_i'*g_(j-i)
       -(alpha-i)*f_i*g_(j-i)' ],                      (6)

and define T_j as the coefficient of s^j in

    (sum_(i=0)^(j-1) g_i*s^i)^m
       -Lambda*(sum_(i=0)^(j-1) f_i*s^i)^n.             (7)

These are the COMPLETE nonlinear contributions from earlier rows.
They are zero for j=1, but must not otherwise be suppressed.
Put

    U_j=(beta*k*f_j-alpha*h*g_j)/C,
    V_j=(h'*g_j-k'*f_j)/C.                             (8)

**Theorem 2 (exact row equations).** Polynomial row pairs (f_j,g_j) and
(U_j,V_j) are in bijection, with inverse

    f_j=h'*U_j+alpha*h*V_j,
    g_j=k'*U_j+beta*k*V_j.                             (9)

For the SAME complete pair and global Delta,

    sigma_j=C*(U_j'+(S-j)*V_j)+R_j,
    d_j=B'*U_j+M*B*V_j+T_j.                           (10)

Proof. The matrix in (9) has determinant C, a nonzero scalar, so (8)
is its polynomial inverse. Direct differentiation of (2) shows that the
part of sigma_j linear in the new row is

    beta*k*f_j'-(alpha-j)*k'*f_j
       +(beta-j)*h'*g_j-alpha*h*g_j'.

Substitute (9). Differentiating (1) gives C'=0; all second-derivative
terms cancel, leaving C*(U_j'+(S-j)V_j). Every other source term is
exactly (6). The new-row contribution to d_j is
m*k^(m-1)g_j-Lambda*n*h^(n-1)f_j. Substitution of (9) makes its U_j
coefficient B' and its V_j coefficient M*B. The remaining terms are
exactly (7). This proves (10) without truncating any earlier product. QED.

For a prescribed source row s_j and prescribed defect row d_j define

    q_j=(s_j-R_j)/C,       e_j=d_j-T_j.                 (11)

In the actual radial Keller interface s_j=0 for all j>=1. The next two
theorems concern the simultaneous IMAGE of the two row maps with earlier
rows fixed, not an assertion that an already fixed f_j,g_j may be changed
without respecting its original source marks.

## 4. Nonresonant rows: a uniform finite-dimensional cokernel

For j!=S put gamma=(S-j)/M, a nonzero rational number strictly less than 1,
and define

    nabla_gamma(U)=B*U'-gamma*B'*U.                    (12)

**Theorem 3.** Prescribed rows (s_j,d_j) are simultaneously attainable by
some polynomial f_j,g_j if and only if

    B*q_j-gamma*e_j belongs to nabla_gamma(K[z]).       (13)

When attainable, f_j,g_j are UNIQUE. The cokernel of nabla_gamma has
exact dimension d-1, for every coefficient stratum satisfying Theorem 1.

Proof. Solve the first equation of (10) for V_j:
V_j=(q_j-U_j')/(S-j). Substitution in the second gives exactly (13),
with U_j its preimage. Equations (9) reconstruct the row, proving both
necessity and sufficiency.

If a nonzero polynomial U belongs to the kernel, division in K(z) gives
U'/U=gamma*B'/B. At each simple root of B, its residue forces ord(U)=gamma.
A polynomial order is a nonnegative integer. Since gamma<1 and gamma!=0,
this is impossible. Thus the kernel is zero and the solution is unique.
This residue argument is just comparison of first powers at a root; it
uses no unproved rational contact representation.

For U of degree ell, the candidate highest coefficient in nabla_gamma(U)
is lc(B)*lc(U)*(ell-gamma*d), of degree ell+d-1. Choose an integer N>=0
with N>gamma*d. On polynomials of degree <=N, the operator is injective
and maps into degree <=N+d-1. The finite-dimensional quotient therefore
has dimension (N+d)-(N+1)=d-1. Every column of degree ell>N has a nonzero
new leading entry in degree ell+d-1, so elimination of successively higher
degrees identifies this finite quotient with the full cokernel. QED.

**Theorem 4 (degree-adapted exact membership bound).** For nonzero r(z),
any polynomial solution of nabla_gamma(U)=r has degree at most

    L=max(0, deg(r)-d+1, ell_*),                       (14)

where ell_* is included ONLY if gamma*d is a nonnegative integer, in
which case ell_*=gamma*d. Thus full coefficient comparison on U of degree
<=L is an exact, finite membership test. For r=0 the sole solution is U=0.

Proof. If deg U is not ell_*, its leading coefficient just computed is
nonzero, so deg U=deg r-d+1. The only remaining possibility is ell_*.
No generic minor or guessed row template occurs. QED.

The exceptional leading-column cancellation at ell_* is real. It must be
included even though the full operator stays injective. The checker has a
specific case where omitting ell_* wrongly rejects an attainable row.

## 5. The source resonance j=S and its retained kernel constant

Let I_j be the unique polynomial primitive of q_j with I_j(0)=0.

**Theorem 5 (resonant defect class).** At j=S, prescribed source and defect
rows are simultaneously attainable by polynomials f_j,g_j if and only if

    Omega_j = [ e_j*(B')^(-1)-I_j ] in A/(K*1)          (15)

vanishes. This is a d-1 dimensional obstruction space, with NO division
by S-j. If it vanishes, its representative in A is a unique scalar c,
and the unique row is obtained from

    U_j=I_j+c,
    V_j=(e_j-B'*(I_j+c))/(M*B),                        (16)

followed by (9). The division by B in (16) is exact polynomial division.

Proof. At resonance (10) says U_j'=q_j. Hence U_j=I_j+c, with the
kernel constant c explicitly retained. The remaining equation is
 e_j=B'*(I_j+c)+M*B*V_j. Since B' is invertible in A, this is equivalent
to (15). Scalar representatives are unique in A because B is nonconstant.
Polynomial divisibility gives (16); uniqueness follows as well. QED.

Over a splitting field, (15) says that

    e_j(zeta)/B'(zeta)-I_j(zeta)

has the SAME value at every root zeta of B. This is an equivalent
interpretation, not an instruction to select rational roots. The quotient
algebra test retains all residue fields and needs no root enumeration.

## 6. What this does and does not supply to universal H9

These results replace a two-polynomial new-row calculation by an EXACT
one-variable image test of fixed obstruction dimension

    d-1=(mn-m-n)E.                                    (17)

They couple the full Jacobian with the SAME global defect and retain all
nonlinear earlier rows. A chosen row is not declared forced merely from
its contact leading monomial. Kernel constants and the leading-column
resonance are handled explicitly, not generically.

To use (13) or (15) for H9, each f_j,g_j,d_j must still come from the same
finite original coefficient vector through the complete marked adapter
map. Original support, both endpoints, deck, source inverse and every
remaining Jacobian row are additional simultaneous constraints. Theorems
3--5 assert unrestricted polynomial-row attainability only. Their unique
reconstructed row must be checked against the full marked image; passing
the quotient test alone does not ensure that membership.

In particular neither dimension d-1 nor a nonzero abstract cokernel proves
that the actual marked source produces a nonzero class. The R9-02 polynomial
control has zero resonance class at j=7 despite its failed source rows at
j=5 and j=16. All of those rows must remain.

## First gap

For every actual terminal contact and globally admissible coefficient
vector, prove that one of the exact row obstruction classes (13)/(15),
or the subsequent marked-image test on the unique row, necessarily fails
before the finite source support is exhausted. No such universal
nonvanishing or marked-image-failure theorem is proved here.

Conditional composition is exact: if that all-contacts failure theorem
were proved for the COMPLETE marked pairs and the R10-03 radial boundary
replacement passed independent review, every alleged marked solution
would enter a radial contact and fail one of its necessary coefficient
identities. This would exclude kappa!=0 and supply the UniversalCollapse
input in docs/jc2-assembly.md. Neither missing premise is silently supplied.
