# Exact finite global consumer: one defect, canonical source, all source marks

Status: AUTHOR PROOF, unreviewed, for the equivalence below; emptiness OPEN.
All hypotheses on the actual adapter and source marks are explicit. No
boundary theorem, source-normalization classification, or H9 exclusion is
asserted by this equivalence.

## 1. Scalar passport, reconstructed at the scope actually used

At a strict common-power state let the actual face coefficients be c_F*A^m
and c_G*A^n. At a nonzero shared vertex whose coefficient in A is a, the
ratio of pair coefficients is

    (c_G*a^n)^m/(c_F*a^m)^n=c_G^m/c_F^n=Lambda.

If the next strict common-power face is d_F*Q^m,d_G*Q^n and shares that
actual vertex, its corresponding ratio is d_G^m/d_F^n. Equality of the
actual vertex coefficients proves equality of the two ratios. Recentring
at a root of Q multiplies the pair's selected nonzero root coefficients by
r^m,r^n for the SAME r, which cancels in the ratio. A lower-vertex slide
uses another nonzero coefficient of the same Q and obeys the same identity.
The terminal contact inherits the common incoming vertex, so its highest
coefficient ratio is again Lambda. Substitution is a ring map, hence

    Phi(Q_source^m-Lambda*P_source^n)
       =Phi(Q_source)^m-Lambda*Phi(P_source)^n.

This proves passport transport for an actual chain having these shared
vertices, including the radial replacement chain if its stated geometric
hypotheses have been established. It does not prove existence of that
chain or identify different angular and radial adapters. The ratio does
not divide by a vanished center or by a primitive effective-root index.
This algebra independently reconstructs the needed R8/R9 passport claim.

## 2. Exact complete marked image, not just deck invariance

Fix the actual finite radial composite

    Phi: x=A(t)+z*t^R, y=t^(-H),
    A in K[t], R>H>=1, R-H=S,
    C=-H*kappa!=0.                                    (37)

The original source record includes finite supports S_P,S_Q in rectangles
[0,mU]x[0,mV] and [0,nU]x[0,nV], respectively, and ALL additional
source/starting-face/endpoint/normalization/zero-stratum equations. The
record is not replaced by just these rectangles. The Jacobian equation is
enforced by the source-class test below, not assumed again as an input
to the inverse-image test.

For any source polynomial sum c_ij*x^i*y^j the exact coefficient map is

    [z^a t^ell]Phi(P)
      =sum_(i,j) binom(i,a)*[t^(ell-Ra+Hj)]A(t)^(i-a)*c_ij.   (38)

This is the binomial theorem. The inverse is z=(x-A(t))*t^(-R).
A finite Laurent expression is in the marked source image iff this inverse
has only terms x^i*t^(-Hj), with integers i,j>=0 in the prescribed support,
and its recovered coefficients satisfy every original mark. This is
necessary and sufficient; it retains negative rows, both endpoint equations
and the whole deck character. No averaging or generic minor is introduced.
The source coefficient map and the inverse are explicit polynomial maps
in the center coefficients, also when a center coefficient is zero.

In particular each allowed pullback has lower t bounds

    ord_t F >= -H*mV,  ord_t G >= -H*nV.               (39)

Indeed x=A(t)+zt^R has no negative t powers, while y^j=t^(-Hj).

## 3. A sufficient finite stopping index, proved rather than guessed

Let delta(x,y) be a candidate ORIGINAL global polynomial defect, supported
in [0,mnU]x[0,mnV]. Additional necessary support/face conditions may be
imposed, but none may replace the full pair-image test below. Require its
complete pullback to have highest radial row t^M B(z). Define

    N_F=alpha+H*mV,
    N_G=beta+H*nV,
    N_delta=M+H*mnV,
    N_source=S+H*(m+n)V.                              (40)

All are integers. Since mn>m+n, N_delta>N_source and N_delta>N_F,N_G.
By (39), any marked pair has no f_j after N_F or g_j after N_G. Its
binomial defect has no row after N_delta. Its Jacobian has no normalized
source row after N_source: differentiation in t can lower its lowest
exponent by at most one, and differentiation in z does not change t order.
This bound does not depend on a generic support coefficient being nonzero.

## 4. Exact defect-only criterion

**Theorem 12.** Fix the entire terminal contact record and (37), as well as
the original full source marks. A candidate original polynomial delta
comes from a complete marked Keller pair with this contact and this SAME
Lambda if and only if all of the following finite conditions hold:

(a) Phi(delta) has the required top row t^M B and no higher t row.

(b) Apply Theorem 10's canonical reconstruction to its EXACT coefficients
    through j=N_delta. Every canonical source coefficient rho_j in that
    range is zero.

(c) The reconstructed f_j vanish for N_F<j<=N_delta, and g_j vanish for
    N_G<j<=N_delta.

(d) The resulting finite F=sum_(j=0)^N_F f_j*t^(alpha-j) and
    G=sum_(j=0)^N_G g_j*t^(beta-j) pass the complete inverse-image test (38),
    including ALL original support, starting-corner, opposite-face,
    source-inverse, normalization, deck and coefficient-zero marks.

There is at most one resulting pair for a given delta and contact.

Proof, necessity. A marked Keller pair has source C*t^(S-1). By Theorem 10
it is the canonical pair of its exact global defect. Bounds (39)--(40)
prove (b)--(c), and its actual inverse source record gives (d). Its contact
supplies (a). Uniqueness is Theorem 6.

Proof, sufficiency. Form F,G from the finite reconstructed rows in (d).
Through index N_delta they agree with the canonical series by (c).
The coefficient identities of the construction give

    G^m-Lambda*F^n=Phi(delta), J(F,G)=C*t^(S-1)

through all those indices. The finite bounds (40) show there is NO
remaining defect or source coefficient beyond them. Hence both identities
hold as complete Laurent polynomial identities, not as a finite-prefix
approximation. Inverse-image test (d) reconstructs actual polynomials P,Q
with every original mark. The determinant of (37) is
-H*t^(R-H-1)=-H*t^(S-1). By the chain rule and injectivity,
J(P,Q)=kappa. Injectivity likewise gives Q^m-Lambda*P^n=delta.
This proves sufficiency and exact global descent. QED.

This is a uniformly stated finite criterion for each actual finite marked
record, NOT a fixed-parameter table promoted to all records. Proving the
finite conditions inconsistent uniformly is a separate task.

## 5. Both opposite-face strata remain

If the recorded highest-y source coefficients are tau_m*x^(mU) and
tau_n*x^(nU), multiplication shows that the entire y^(mnV) source face of
delta is

    beta_opp*x^(mnU)*y^(mnV),
    beta_opp=tau_n^m-Lambda*tau_m^n.

After the initial translation x=1+u*t^rho,y=t^(-h) it contributes the
ENTIRE binomial face beta_opp*(1+u*t^rho)^(mnU)*t^(-h*mnV).
For beta_opp=0 that whole source face cancels, rather than just one row;
for beta_opp!=0 it remains. The coarser bound N_delta safely includes both
cases. Conditions (a)--(d) impose the full corresponding source equations,
not just the extreme coefficient. This proves neither stratum empty.

No chain joining the starting face to a different global upper vertex is
assumed merely to force beta_opp=0. Such a chain would need its own proof.

## 6. Exact downstream obligation

The missing theorem is now:

    For every actual H6/R7/U1 terminal contact record with kappa!=0,
    NO original polynomial delta satisfies (a)--(d).

A universal proof of this assertion, combined with an independently valid
radial boundary/termination theorem covering all actual marked solutions,
implies absence of every complete marked solution with kappa!=0. That is
the UniversalCollapse input required by docs/jc2-assembly.md.

Theorem 12 proves the equivalence and sufficiency of this target. It does
NOT prove the target. In particular a canonical source can vanish formally
while its pair fails (c) or (d); conversely one failed reference Delta does
not establish failure for every permitted Delta. The R9-02 fixed fibre is
excluded by (b) at j=5, but the universal quantifier remains OPEN.
