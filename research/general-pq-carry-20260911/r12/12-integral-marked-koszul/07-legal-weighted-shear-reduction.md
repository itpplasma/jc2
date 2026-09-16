# Legal weighted-shear reduction of the high-centre escape

Date: 2026-09-16.
Status: **AUTHOR PROOF; independent review pending. Universal H9/H10 remain OPEN.**

This note consumes note 06 and the literal centre certificate of R12-02.  It
turns a large part of the high-centre open cover into an actual contradiction
using only polynomial target automorphisms.  The residual case is stated
exactly: a primitive common-power face with both reduced exponents greater
than one.

## 1. Move the leading centre into the radial exponent

Start with the chart of note 06,

    x=A_c(t)+L*z*t^R,       y=C_y*t^(-H),
    A_c(t)=a_L*t^Ldeg+A_<(t),       Ldeg>R,               (1)

and put e=Ldeg-R, w0=-L^(-1)a_L.  Set

    W=z*t^(-e),       Z=W-w0.                              (2)

Then the SAME original plane coordinates are

    x=A_<(t)+L*Z*t^Ldeg,       y=C_y*t^(-H).               (3)

Indeed L*w0*t^Ldeg=-a_L*t^Ldeg.  This is an invertible Laurent chart change:

    z=t^e*(Z+w0),       Z=t^(-e)z-w0.                      (4)

No source polynomial is changed and no fraction-field coefficient of P or Q
is introduced.  The chart Jacobian now has the exact scale

    J_(Z,t)(x,y)=-H*L*C_y*t^(Ldeg-H-1)                    (5)

up to the fixed unit convention.  Hence an original Keller pair has

    J_(Z,t)(F,G)=C0*t^(Ldeg-H-1),       C0 in A^*.         (6)

The centre in (3) has degree strictly less than the new radial exponent
Ldeg.  This is the correct rechart: merely replacing z by z-w0*t^e while
continuing to call R the radial exponent hides the new Newton face.

## 2. Fixed-weight leading pair

Work first over a characteristic-zero field.  For a finite Laurent polynomial
F(Z,t), define deg_t F to be its largest t exponent, and write

    F=t^p*phi(Z)+lower t powers,
    G=t^q*psi(Z)+lower t powers,                         (7)

with phi,psi nonzero.  In a genuine high-centre escape, note 06 supplies
p,q>0 and, before the translation W->Z, a common-power maximal face.  After
the translation the leading degree may drop; recompute (7) exactly.

For ANY polynomial Keller pair in the fixed chart (3):

    p+q >= Ldeg-H.                                       (8)

If p+q>Ldeg-H, then

    q*phi'*psi-p*phi*psi'=0.                             (9)

Proof.  The Jacobian of the displayed leading terms is

    t^(p+q-1)*(q*phi'*psi-p*phi*psi').                   (10)

Every other pair of rows has smaller t degree.  Equation (6) has degree
Ldeg-H-1.  If p+q<Ldeg-H it cannot be reached at all, proving (8).  If the
inequality is strict, (10) lies above the source and must vanish, proving
(9).  QED.

Let g=gcd(p,q), p=g*a, q=g*b with gcd(a,b)=1.  As in note 06, (9) gives

    phi=c1*rho^a,       psi=c2*rho^b                    (11)

for a polynomial rho after algebraic closure.  All statements below about
cancelling a face descend whenever the displayed scalar ratio belongs to the
coefficient field; for the terminal complex setting the relevant face
coefficients already lie in that field.

## 3. Exponent-one faces admit genuine target automorphisms

### Theorem 1 (legal weighted shear)

Suppose p+q>Ldeg-H.

* If a=1, the polynomial target automorphism

      P1=P,
      Q1=Q-lambda*P^b,
      lambda=c2/c1^b,                                   (12)

  preserves the constant Jacobian and strictly lowers deg_t Q while leaving
  deg_t P unchanged.

* If b=1, the analogous automorphism

      P1=P-lambda*Q^a,
      Q1=Q,
      lambda=c1/c2^a                                    (13)

  strictly lowers deg_t P.

Proof.  When a=1, q=b*p and the leading coefficient of P^b is
c1^b*rho^b, so (12) cancels the complete t^q face of Q.  No higher face is
created.  The target map (r,s)->(r,s-lambda*r^b) is a polynomial automorphism
with determinant one, hence J(P1,Q1)=J(P,Q).  The other case is identical.
QED.

This is a source transformation, not a formal manipulation of the leading
forms.  All original-plane polynomial descent is automatic after every step.
Endpoint/contact labels may change and must be recomputed; no fixed U1 label is
claimed invariant.

## 4. Finite termination in one fixed radial weight

Apply Theorem 1 repeatedly, always recomputing p,q and the new leading faces.
Each step strictly lowers the nonnegative integer

    E=deg_t P+deg_t Q.                                  (14)

The original pair remains polynomial Keller throughout.  Thus the process is
finite.  At its endpoint one of two things occurs.

### Case A: the source face is reached

If

    p+q=Ldeg-H,                                          (15)

then p,q are both strictly smaller than Ldeg because H>0 and p,q>0.  The
centre A_< in (3) has degree <Ldeg.  Therefore the complete literal source
certificate of R12-02 Theorem 3 applies to this recharted pair: both chart
upper bounds are < the radial exponent and the centre is subcritical.  It
gives

    kappa in I_full.                                    (16)

On the Keller open kappa!=0 this is a contradiction.  Notice that (16) uses
the complete original coefficient graph; it is not inferred from leading
faces alone.

If one of p,q is nonpositive before (15), then p+q<Ldeg-H because the other
finite degree is bounded by the actual source equation at the first
noncancelling pair; equivalently the degree bound in the proof of (8) fails.
Thus a genuine Keller endpoint cannot terminate there.  The useful endpoint
is (15).

### Case B: a primitive common-power face remains

If

    p+q>Ldeg-H                                             (17)

and neither shear applies, then the reduced exponents in (11) satisfy

    a>1,       b>1,       gcd(a,b)=1.                    (18)

This is the ONLY obstruction to continuing the legal triangular reduction in
this fixed radial weight.

Consequently every genuine high-centre H9 state either is already excluded by
Case A or produces a polynomial Keller pair whose leading forms in the
recentered radial weight are coprime powers greater than one of one common
polynomial.

## 5. Minimality formulation

Among the target orbit generated by triangular maps

    (P,Q)->(P,Q-h(P)),       (P,Q)->(P-h(Q),Q),           (19)

choose a pair minimizing the integer E in (14).  Such a minimum exists.  If
its p+q>Ldeg-H, equations (9)-(11) hold and minimality forces (18).  Thus the
residual primitive face is intrinsic to this triangularly minimal orbit; it is
not an artefact of a greedy cancellation choice.

This formulation is sometimes more convenient because it permits arbitrary
finite sequences which temporarily alter lower faces.  Any final pair with an
exponent-one leading relation would contradict minimality by one more legal
shear.

## 6. The residual binomial defect drops weighted degree

In Case B put

    D_esc = Q^a - Lambda*P^b,
    Lambda=c2^a/c1^b.                                  (20)

Then

    deg_t D_esc < a*q=b*p=g*a*b.                        (21)

This is an exact polynomial cancellation of the complete top weighted face.
It is not an invertible target coordinate when a,b>1, so (21) is NOT called a
new Keller pair.  It is, however, a canonical lower-weight polynomial attached
to the residual obstruction and is the correct input for an approximate-root
or source-class continuation.  Its derivatives satisfy

    J(P,D_esc)=a*Q^(a-1)*J(P,Q),
    J(D_esc,Q)=-b*Lambda*P^(b-1)*J(P,Q).                (22)

Thus the constant source has not disappeared; it becomes an explicit
multiplicative source for the escape defect.

## 7. Precise next gap

The high-centre sector is now reduced to the following exact question:

> Can a polynomial Keller pair admit, in the recharted weight (3), a
> triangularly minimal leading pair `c1*rho^a,c2*rho^b` with coprime
> `a,b>1` and `p+q>Ldeg-H`, while satisfying the complete opposite endpoint
> and finite-support marks?

Equivalently one may use the degree-lowered polynomial D_esc in (20) and prove
that its complete source/mark recursion cannot terminate in the legal lattice.
The ordinary Koszul primitive is irrelevant here; notes 05-06 retain its
relative descent class.

No universal exclusion of (18) is claimed in this note.  What is proved is a
finite legal reduction showing that **all other high-centre faces are already
in the literal kappa-saturated sector**.
