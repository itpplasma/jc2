# Universal saturation attempt: exact result and first unproved arrow

Date: 2026-09-16. This is an obstruction/handoff record, not a parallel
project dashboard. `PLAN.md` and `docs/proof-graph.yaml` remain authoritative.
The packet's `STATUS.md` is supplied because the worker mission requests it.

## A. Universal Fitting certificate: obtained, but for the wrong obstruction

Note 001 supplies a universal symbolic unit certificate for the normalized
CONTACT Jacobian. It retains every contact coefficient stratum over C!=0.
Its finite-etale consequence is stronger than generic contact rigidity.

The attempted terminal implication was:

    contact differential matrix has a unit determinant
       => complete positive-contact source incidence is empty.

This implication fails. The normalized tangent map is surjective, including
on the affine constant source. At h=z^2+1,k=z^3+(3/2)z, C=-3, the explicit
variation f=-1/6,g=-z/4 maps to 1. More generally Theorem 1 proves the whole
bounded contact-output space is the image at every contact. The inverse is
not a separating source functional. The full lower-source/descent equations
must contribute something further.

No claim is made that source-row, endpoint, or completion matrices have no
rank drops. Those are different matrices over different coefficient rings.
The R10-01 (lambda^2) calibration remains an exact nonreduced source fibre.

## B. Pivot to original polynomial source coefficients

Note 002 does not use a projected contact image. It starts with all original
coefficients and the exact complete pullback graph, and produces

    kappa=U+sum_(ell>R)a_ell*Psi_ell,    U in I.          (1)

Every cofactor is explicit, polynomial over the literal coefficient ring
with only the actual coordinate scale inverted. This closes the centre
sector with no exponent >R and every specified finite nilpotent thickening
of that sector. The power of kappa is explicit.

The first remaining arrow is precisely:

    prove I localized at kappa*a_ell is the unit ideal

for each potentially nonzero higher centre coefficient, uniformly over all
actual words, supports, degree ratios, and endpoint equations. Neither (1)
nor Theorem 1 proves that arrow.

A Noetherian cover is not a proof of it. The elementary algebra

    Q[a,v,kappa,kappa^-1]/(a*v-kappa)

is nonzero although kappa belongs to the ideal (a). This is a logical
control for the invalid inference, NOT an H9 incidence model or a Keller
counterexample. One must actually produce the open-stratum certificates
before applying the R10-07 all-strata gluing identity.

## C. A complete source witness for the failed descent relaxation

The following exact example tests whether a proposal has inadvertently
replaced original polynomial descent by Laurent descent. Put

    z0=x*y^6-y^-2,
    Pr=y^-2*(z0^2+1),
    Qr=y^-3*(z0^3+(3/2)*z0).

These belong to Q[x,y,y^-1], not Q[x,y]. Direct differentiation gives

    J_xy(Pr,Qr)=3.

Under the pole-centre chart x=t^8+z*t^6,y=t^-1, they become

    F=t^2*(z^2+1), G=t^3*(z^3+(3/2)*z),
    J_zt(F,G)=-3*t^4.

Thus all Laurent source rows and a genuine positive contact hold. The
native constant source is compatible with the chart determinant -t^4.
What fails is exactly polynomial descent at y=0: Pr contains y^-6+y^-2,
and Qr contains negative y powers as well. No theorem in this packet calls
this a polynomial Keller state. No coefficient-space saturation claim is
made after deleting that missing descent condition.

This control also prevents using the contact finite-etale algebra alone to
manufacture a stable original-plane lattice: it supplies no reason that the
negative y powers must disappear.

## D. Why contracting the centre has not closed the open cover

For a standard chart whose centre exponents, after removing its constant,
are >R, a tempting rescaling is

    A_lambda(t)=lambda^-R*A(lambda*t),
    P_lambda(x,y)=lambda^-s*P(lambda^R*x,lambda^-H*y),
    Q_lambda(x,y)=lambda^-q*Q(lambda^R*x,lambda^-H*y),
    s+q=R-H.

It preserves the constant Jacobian for lambda!=0 and contracts each higher
centre coefficient with positive weight ell-R. But a lower complete chart
row at degree k acquires weight k-s for P and k-q for Q. These weights are
negative. The formula is therefore a family over the punctured parameter
line, not in general a polynomial family extending to lambda=0. Replacing
it by its closure can change the source/normalization fibre. Equation (1)
shows exactly why a regular extension with kappa a unit and all higher
centre coefficients vanishing is impossible: some completion coefficient
or cofactor must fail to extend. That is not a contradiction for the
punctured family.

This blocks the attempted reduction of every nonzero pole centre to the
already-excluded centre-zero locus. It does not prove that some other
incidence-preserving descent cannot exist.

## E. Complete statement of what is still required

A terminal continuation must supply an additional identity or a genuinely
well-founded construction producing, on EVERY remaining D(kappa*a_ell),
a finite certificate

    (kappa*a_ell)^N=sum A_i*E_i

from the FULL incidence generators, with all actual inverse marks and both
endpoint graphs retained. Then the explicit closed/open gluing rules can
be applied. This packet contains no such universal open-stratum producer.

Accordingly it supplies neither H9_FULL_SOURCE nor UniversalCollapse.
It does not change H10, the unrestricted inverse theorem, or their formal
interfaces from OPEN/BLOCKED to proved.
