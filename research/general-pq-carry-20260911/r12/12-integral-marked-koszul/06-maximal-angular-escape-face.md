# Maximal angular escape faces are common powers

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. H9/H10 remain OPEN.**

This note attacks the first gap left by note 05.  It proves that a genuine
higher-centre polynomial descent cannot escape the strict relative separator
in an arbitrary way.  The maximal escaping rows of the two components form a
new weighted face whose Jacobian vanishes identically; over a field that face
is a pair of powers of one common polynomial, and the leading centre value is
a root of that common polynomial.

The theorem is elementary but global in the finite chart: no row prefix is
selected, and every lower row competes in the maximum.

## 1. Setup and the angular filtration

Let A be a characteristic-zero integral domain for the identity statements;
for the common-power conclusion take its fraction field K (or directly an
algebraically closed characteristic-zero field).  Fix a finite chart

    x=A_c(t)+L*z*t^R,       y=C_y*t^(-H),                         (1)

with H>0 and L,C_y units.  Suppose

    A_c(t)=a_L t^Ldeg + lower powers,      Ldeg>R,

where a_L is nonzero.  Put

    e=Ldeg-R>0.                                                    (2)

Let a finite pair in the chart be written

    F=sum_(j>=0) f_j(z)t^(alpha-j),
    G=sum_(j>=0) g_j(z)t^(beta-j),                                (3)

with alpha,beta>0.  Assume f_0=h and g_0=k are nonzero.  Write

    A0=deg h,       B0=deg k.                                     (4)

For a nonzero monomial z^p in row j define its angular score

    wt_e(z^p t^(-j)) = e*p-j.                                    (5)

Let

    mu_F=max{e*p-j : [z^p]f_j !=0},
    mu_G=max{e*q-l : [z^q]g_l !=0}.                               (6)

Then mu_F>=e A0 and mu_G>=e B0.  Define the complete maximal-face
polynomials

    Phi(W)=sum_(e*p-j=mu_F) [z^p]f_j * W^p,
    Psi(W)=sum_(e*q-l=mu_G) [z^q]g_l * W^q.                       (7)

No cancellation has yet been imposed in these definitions.  Equivalently,
with

    W=z*t^(-e),                                                    (8)

the maximal angular parts of (3) are exactly

    F_max=t^(alpha+mu_F) Phi(W),
    G_max=t^(beta +mu_G) Psi(W).                                  (9)

Put

    a=alpha+mu_F,       b=beta+mu_G.                              (10)

Both a and b are positive integers.

## 2. Literal polynomial descent forces the centre root

Assume F and G are the pullbacks of actual plane polynomials P,Q under (1).
Set x=0 in the inverse chart.  Then

    z=-L^(-1) A_c(t)t^(-R),
    W=-L^(-1) A_c(t)t^(-Ldeg)
      =w0+lower negative powers of t,
    w0=-L^(-1)a_L.                                                 (11)

On the other hand

    F|_(x=0)=P(0,C_y t^(-H)),
    G|_(x=0)=Q(0,C_y t^(-H)),                                     (12)

so neither expression has a positive power of t.

### Theorem 1 (maximal-face centre root)

Under the hypotheses above,

    Phi(w0)=0,       Psi(w0)=0.                                   (13)

Proof.  The unique coefficient of the highest possible t exponent a in the
complete substitution (11) is Phi(w0): terms of smaller angular score give
strictly smaller powers, and lower terms of W-w0 also lower the power.
Because a>0, (12) makes that coefficient zero.  The G argument is identical.
QED.

Thus the strict-bound separator of note 05 is only the special case in which
Phi is a single nonzero monomial and cannot vanish at nonzero w0.  Any genuine
escape must create a complete face with at least two terms.

The proof is literal and survives coefficient rings with nilpotents as an
identity Phi(w0)=0 whenever the indicated leading coefficients and degrees
remain defined.  The factorization conclusion below is stated over a field.

## 3. The maximal-face Jacobian

Assume now that the full chart pair has the exact source

    J_(z,t)(F,G)=C*t^(alpha+beta-1),       C!=0.                    (14)

This includes the terminal Keller chart after the usual chain-rule scale.
The maximal angular contribution to the Jacobian is obtained by substituting
(9).  Direct differentiation gives

    dF_max/dz = t^(a-e) Phi'(W),
    dF_max/dt = t^(a-1) [a Phi(W)-e W Phi'(W)],

and analogously for G.  Therefore

    J(F_max,G_max)
      =t^(a+b-e-1) [ b Phi'(W)Psi(W)-a Phi(W)Psi'(W) ].             (15)

Every contribution involving a lower angular face has strictly smaller
angular score and hence cannot alter the coefficient in (15).

Since

    mu_F+mu_G >= e(A0+B0) > e,                                    (16)

the exponent in (15) is strictly greater than alpha+beta-1.  Here
A0+B0>=2; in the actual positive contact A0=mE,B0=nE and it is much larger.
Equation (14) has no term at that exponent.  Hence:

### Theorem 2 (escape Wronskian)

    b Phi' Psi - a Phi Psi' = 0.                                  (17)

This is an identity of polynomials, obtained from the COMPLETE maximal faces,
not a tangent-space or first-row approximation.

## 4. Common-power classification over a field

Let K be a characteristic-zero field and take Phi,Psi in K[W] nonzero.
Let g=gcd(a,b), a=g*a0, b=g*b0 with gcd(a0,b0)=1.

### Theorem 3 (common-power escape face)

Equation (17) is equivalent to the existence of R0(W) in an algebraic closure
of K[W] and nonzero constants c1,c2 such that

    Phi=c1*R0^a0,
    Psi=c2*R0^b0.                                                 (18)

If K is algebraically closed, R0 may be taken in K[W].  Moreover (13) implies

    R0(w0)=0.                                                      (19)

Proof.  In K(W), (17) says

    d/dW (Phi^b/Psi^a)=0.

The constants of the rational-function derivation in characteristic zero are
K, so Phi^b=c Psi^a.  At every irreducible factor r,

    b*v_r(Phi)=a*v_r(Psi),

hence v_r(Phi)=a0*n_r and v_r(Psi)=b0*n_r because a0,b0 are coprime.
Collect the factors r^n_r into R0; the remaining quotients are constants.
Conversely (18) makes (17) immediate.  Since both Phi and Psi vanish at w0,
(18) gives (19).  QED.

Thus every surviving unit-leading higher-centre chart carries a SECOND
common-power face, now for the weight determined by the leading centre
exponent Ldeg.  Its reduced exponents are the coprime pair

    (a0,b0)=((alpha+mu_F)/g,(beta+mu_G)/g).                         (20)

No assertion is made that this pair equals the terminal (m,n); that equality
would need an additional Newton/support theorem.

## 5. Original-plane interpretation

Let d0=gcd(Ldeg,H), write

    Ldeg=d0*r0,       H=d0*h0,       gcd(r0,h0)=1.                  (21)

A monomial of fixed (Ldeg,-H)-weight differs from another by a power of

    U=x^h0 y^r0.                                                   (22)

The maximal original weighted face of P therefore has the form

    x^i y^j A_P(U),                                                (23)

and similarly for Q.  Under x~a_L t^Ldeg, y~t^-H, U tends to a_L^h0.
The identity (13) is exactly the statement that the corresponding face
polynomials vanish at that value.  Thus

    U-a_L^h0                                                       (24)

is a factor of both appropriate face polynomials.  Theorem 3 refines this:
the complete escaping profiles are powers of a common polynomial in the
zero-weight coordinate.

This agrees with, but does not assume, the corrected highest-weight-face
mechanism in R12-07.  The derivation here starts directly from the finite
terminal chart and its literal descent quotient.

## 6. A well-founded quantity, and why it is not yet a completed descent

The finite centre A_c has only finitely many exponents above R.  Replacing
Ldeg by the next exponent corresponds geometrically to passing from the
coarser maximal-weight face to the next Newton face.  The number of centre
exponents is therefore a well-founded bookkeeping quantity.

However Theorems 1-3 do **not** by themselves produce an allowed polynomial
target/source transformation deleting the leading centre term.  Such a
coordinate change would generally involve y^(-Ldeg/H) and need not be a plane
polynomial automorphism.  Treating this finite Newton peeling as a legal
polynomial descent would simply restate the missing H9 implication.

The exact new reduction is instead:

    genuine high-centre polynomial descent
      => a complete maximal escape face (Phi,Psi)
      => the literal centre root (13)
      => the common-power identity (18)-(19).                      (25)

Hence the open principal strata D(kappa*a_L) of R12-02 need only be attacked
on this common-power escape locus.  Any proposed certificate which does not
use (17) is leaving a universal source consequence unused.

## 7. Next gap

To close the higher-centre sector it is enough to prove one of the following
for every actual terminal record:

1. the common-power face (18) is incompatible with the opposite endpoint or
   original source rectangle;
2. its centre-root multiplicity forces a nilpotent relative separator in the
   sense of note 05 section 6;
3. it supplies a legal dynamic transformation which strictly lowers a
   well-founded marked invariant and preserves the complete Keller/source
   record.

Theorems 1-3 prove the premise needed by all three options.  They do not claim
the missing terminal implication.
