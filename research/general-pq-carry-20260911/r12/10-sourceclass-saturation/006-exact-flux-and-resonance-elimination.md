# Exact polynomial-descent flux and elimination of the row-S resonance constant

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**

This note adds one genuinely global mark to the capped normal form of note 005.
It uses the fact that the radial pair is the pullback of an **original
polynomial Keller pair**, not merely a finite Laurent pair with constant
Jacobian.  The result is literal over arbitrary coefficient Q-algebras and
therefore retains nilpotents.  It eliminates the unique logarithmic/flux
constant at radial row `j=S`.  It does not eliminate the other retained modes
and does not by itself prove universal H9 or H10.

## 1. A relative polynomial primitive in the original plane

Let `A` be a commutative Q-algebra and let `P,Q in A[x,y]`.  Let `kappa in A`
be constant for the relative differentials.  In the quotient by the complete
coefficient ideal of

    J(P,Q)-kappa=0,                                      (1)

the polynomial one-form

    omega=P*dQ-kappa*x*dy                               (2)

is exact.

Indeed

    d omega=dP wedge dQ-kappa*dx wedge dy
           =(J(P,Q)-kappa)*dx wedge dy.                (3)

Over a Q-algebra the usual radial homotopy is polynomial: for a closed
polynomial one-form `a dx+b dy`,

    R(x,y)=integral_0^1 [x*a(sx,sy)+y*b(sx,sy)] ds     (4)

is a polynomial because integration only divides a homogeneous monomial by a
positive integer, and `dR=a dx+b dy`.  Applying this in the literal quotient
of (1) gives a polynomial `R` with

    dR=P*dQ-kappa*x*dy.                                (5)

This is an identity in a quotient ring, not an argument with closed points.
Equivalently, (5) can be lifted to the universal coefficient ring with an
explicit polynomial combination of the native Jacobian coefficient
residuals, by applying the same homotopy to (3).  Thus every consequence
below has an effective ideal-membership certificate if the graph equations
are retained.

## 2. Pullback to an actual terminal radial chart has zero correction residue

Use the actual terminal adapter

    X=A0(t)+z*t^R,     Y=t^(-H),
    R>H>=1,                                             (6)

and put `F=P(X,Y), G=Q(X,Y)`.  The reviewed radial construction supplies the
extra property

    every nonconstant exponent occurring in A0(t) is > R. (7)

Pulling back (5) gives

    F*dG-kappa*X*dY=d R(X,Y).                          (8)

The right side is the differential of a Laurent polynomial in `t`, so its
`t^-1 dt` coefficient is zero.  The correction term also has zero residue:

    X*dY=-H*(A0(t)+z*t^R)*t^(-H-1) dt.                (9)

A `t^-1` term in its first summand would require a centre coefficient of
`t^H`, which (7) forbids because every nonconstant centre exponent is `>R>H`;
the constant centre has exponent zero.  The `z` summand would require `R=H`,
contrary to (6).  Therefore the complete original polynomial graph and native
Keller equations imply the literal marked equation

    Res_t(F*dG)=0.                                     (10)

Here `Res_t` means coefficient of `t^-1 dt`.  No analytic residue theorem,
normalization, root selection or field reduction is involved.

The radial-centre hypothesis is necessary for this particular zero value.  If
an illegal term `a_H*t^H` is inserted into `A0`, then (9) has residue
`-H*a_H`; the proof does not silently discard it.

## 3. The residue is exactly the row-S moment

Write the complete finite radial pair as

    F=sum_(i>=0) f_i(z)*t^(alpha-i),
    G=sum_(j>=0) g_j(z)*t^(beta-j),
    alpha=mD, beta=nD, S=alpha+beta,                  (11)

with `f_0=h, g_0=k`.  Direct coefficient extraction gives

    M_S(z):=Res_t(F*dG)
           =sum_(i+j=S) (beta-j)*f_i*g_j.              (12)

Differentiate (12).  Since `i+j=S`,

    -(alpha-i)=beta-j,

hence

    M_S'
      =sum_(i+j=S) [(beta-j)f_i'*g_j
                    -(alpha-i)f_i*g_j']
      =sigma_S,                                        (13)

where `sigma_S` is the **complete** Jacobian coefficient at radial drop `S`.
Thus the familiar row-S source equation says only that `M_S` is constant.
The original polynomial descent mark (10) fixes that constant to zero.  This
explains why differentiating the moment gives no new recurrence while the
undifferentiated polynomial-descent mark still contains one scalar datum.

No finite-prefix inference is present: all terms with `i+j=S` occur in (12).

## 4. Unit elimination of the source-resonance constant

Use the exact contact row coordinates

    U_j=(beta*k*f_j-alpha*h*g_j)/C,
    V_j=(h'*g_j-k'*f_j)/C,
    C=beta*h'*k-alpha*h*k' in A^*.                    (14)

At `j=S`, the two current-row terms in (12) are

    beta*f_S*k-alpha*h*g_S=C*U_S.                     (15)

Every other term uses indices strictly between `1` and `S-1`.  Put

    E_S=sum_(i=1)^(S-1) (i-alpha)*f_i*g_(S-i).         (16)

Then

    M_S=C*U_S+E_S.                                     (17)

Moreover `E_S'=R_S`, the complete nonlinear earlier-row term in the source
formula, so the row-S equation is exactly the derivative of (17):

    sigma_S=C*U_S'+R_S=(C*U_S+E_S)'.                  (18)

The source recurrence therefore determines every nonconstant coefficient of
`U_S` and leaves its additive constant free.  Equation (10) supplies

    C*U_S+E_S=0,                                       (19)

and since `C` is a prescribed contact unit it is a literal graph equation
with unit coefficient on that remaining constant.

**Theorem 11 (exact row-S flux elimination).** In the complete marked radial
incidence algebra of an actual original polynomial Keller pair, quotienting by
the row-S source equations and the polynomial-descent graph, the row-S kernel
constant is uniquely

    const(U_S)=-const(E_S)/C                           (20)

(after the already determined nonconstant part is substituted).  Eliminating
it by (20) is a quotient-ring isomorphism over every coefficient base,
including nonreduced bases.  Every later/tail/endpoint/inverse-image/nonlinear
equation is transported by literal substitution.

Consequently note 005's cap-preserving normal form may remove the constant
low response coordinate at `j=S` in addition to all of its nonresonant
nonconstant coordinates.  This is not a fraction-field pivot: `C^-1` is
already one of the prescribed units of the actual positive-contact stratum.

**Proof.** Equations (10),(17) give (19) in the complete quotient.  Equation
(18) shows that modulo the source rows all positive powers of `z` in (19) are
already fixed/redundant, leaving one scalar equation.  Its coefficient on the
constant of `U_S` is exactly the unit `C`.  Standard graph substitution gives
(20) and the stated quotient isomorphism.  Because all formulas are polynomial
apart from the prescribed unit `C`, arbitrary base change commutes with the
construction. QED.

## 5. Why this constant is the unique logarithmic flux mode

The preceding algebra has a useful intrinsic interpretation.  Linearize about
the homogeneous contact pair

    F0=t^alpha*h(z),  G0=t^beta*k(z).

A row-`r` variation written as

    f_r=h'*a+alpha*h*b,
    g_r=k'*a+beta*k*b                               (21)

is the action of the homogeneous vector field

    X_r=t^(-r)*a(z)*partial_z+t^(1-r)*b(z)*partial_t. (22)

The linear source is

    C*(a'+(S-r)b).                                    (23)

Thus a source-free row preserves the weighted area form

    Omega=C*t^(S-1) dz wedge dt.                      (24)

Indeed

    i_(X_r) Omega
      =C*[a*t^(S-r-1)dt-b*t^(S-r)dz].                 (25)

For `r!=S`, the zero-source relation `b=-a'/(S-r)` makes (25) the Laurent
polynomial exact form

    C/(S-r) * d(a*t^(S-r)).                           (26)

At `r=S`, source-freeness only says `a'=0`; the `b` part is exact in `z`, but
the constant `a=c` contributes

    C*c*dt/t,                                         (27)

whose Laurent residue is `C*c`.  This is precisely the constant fixed by
(19).  Hence row `S` is not an arbitrary algebraic nuisance: it is the unique
non-Hamiltonian flux mode of the local weighted symplectic recurrence.  The
original polynomial primitive (5) forces its total nonlinear flux to zero.

This interpretation does **not** say that the other source-free modes are
irrelevant.  They are Hamiltonian local coordinate changes and can still fail
or satisfy the global polynomial-descent/end-point marks in nontrivial ways.

## 6. Exact remaining modes after notes 005-006

After applying the cap-preserving diagonal normal form and Theorem 11, the
source layer no longer contains an unresolved row-S constant.  The surviving
universal obligations are:

1. the constant low coordinates at rows `j!=S`;
2. the finitely many nonconstant response resonances
   `j=S-r*M/gcd(M,d)` from note 005;
3. every high quotient/cap variable `q_j` and original defect coefficient;
4. mandatory angular escape modes on high-centre charts;
5. the complete pair-tail, original inverse-image, endpoint, deck/root and
   nonlinear incidence equations.

A universal `kappa`-saturation certificate for this surviving marked ideal
would close the R12-10 H9 mission and feed H10.  Theorem 11 is a strict
reduction of that ideal, not such a certificate by itself.
