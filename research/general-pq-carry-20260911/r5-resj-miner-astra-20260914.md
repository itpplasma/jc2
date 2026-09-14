# R5-3: exact circuit mining of the complete residue system

**Hypotheses and scope.** Work over characteristic zero with the corrected
normalized GGV equation (9) and initial conditions (11) of
`h2ii-family-resj-astra-20260914.md`, a monic q of degree d=j+1>=3, BOTH
leading roots, and unrestricted free coefficients, including both mu3 strata.
The chart implication additionally uses the reviewed dictionary and its audited
inputs. **AUTHOR PROOF** of the all-d construction in Sections 1-3 and
of the finite tail certificates at j=2,3,4,5 in Section 6 and the nonlinear
all-d unit/companion presentation in Section 8; **OPEN** for
the all-j terminal assertion b=mu2=0. The determinant in Section 2 is
a construction determinant, NOT a determinant forcing b=0. Section 6
supplies genuinely tail-forcing determinants, only at the stated finite j.

Base: `c9b3a901048750c4a06e1f9a63c4aaafbd90d10f`.
Branch: `worker/r5-resj-miner-astra-20260914`.

    TERMINAL CLAIM: for every j>=2, both roots and all free coefficients,
      every surviving residue constraint vanishing implies P1=0.
    ESTABLISHED: corrected normalized GGV dictionary, sections 1-4;
      h2ii-family-uniform-fable-20260914.md sections 2-4 (Piv_j);
      equality-endgame sections 1-4, with both review corrections;
      controller-uniform/reviews/h2ii-equality-opus.md ORACLE.
    FIRST GAP: the nonlinear residual ideal below contains a power of b,
      or an equivalent all-d argument proving b=0 on its zero locus.
    FALSIFIER: an omitted GGV coefficient not identically zero, a failed
      root norm, or a complete residual solution with b!=0.
    FORBIDDEN INFERENCES: construction determinant as tail certificate;
      expanded finite-j data as induction; ignoring a root or c=0;
      P1^2 membership (already refuted upstream at j=3).
    CHECK: check_r5_resj_miner.py, check_r5_resj_minors.py and
      check_r5_resj_companion.py;
      independently multiply and differentiate
      original equation (9); direct moment oracles; j<=6 full-polynomial
      comparisons; exact arithmetic-circuit construction through j=30.

## 1. A smaller exact presentation, without a large expanded polynomial

Put k=6-8d and let lambda satisfy

    k lambda^2 - 3 lambda + 3/8 = 0.                         (1)

The root algebra used by the implementation is literally

    Q[x]/(x^2-d*x/(2d-1)+d*(3d-1)/(12*(2d-1)^2)),
    lambda=(3*(2d-1)*x-3*(2d+1)/4)/(4d-3).                  (2)

This is the normalized c4 algebra, not a numerical choice of root. It is
etale for d>=3; for d=3,12,27 (j=2,11,26 within the table), it splits into
two rational factors, and both factors are retained. Every inverse below
has nonzero norm, so this splitting causes no localization at one root.

Write t=1/y and introduce exactly j free parameters of weights
1,...,d-2,d:

    q(y)=y^d Q(t),  Q(t)=1+q1*t+...+q_(d-2)*t^(d-2)+c*t^d.
    A(y)=y^(2d) L(t),  L(t)=lambda+sum_(r=1)^(2d) a_r*t^r.

Here q'(0)=0 is built in, c=mu3, and the original initial conditions give

    a_(2d)=-c^2/4,  a_(2d-1)=b,
    mu1=-c*a_(2d-2)/3,  mu0=b*a_(2d-2)/3.                   (3)

The last identity follows from the y^3 coefficient of (9), as in the
reviewed dictionary, section 4. No coefficient of q has been set to zero
except its required linear coefficient; no division by a free mode or c.

For r>=1 let L_<r=lambda+sum_(h=1)^(r-1) a_h*t^h, and define

    H_r=(k+2r)[t^r]L_<r^2 -3[t^r](L_<r Q^2)
        +3c[t^(r-d)](L_<r Q) +3/8[t^r]Q^4
        -3c/4[t^(r-d)]Q^3,                                (4)

where a negative-index coefficient is zero. The entire descending solver is

    a_r=-H_r/((2k+4r)lambda-3),       1<=r<=2d-2,
    b=-H_(2d-1)/(k lambda-3/2),
    a_(2d)=-c^2/4.                                         (5)

These are polynomial arithmetic circuits in the free coefficients, not
implicit equations and not numerical samples.

## 2. Proof of the recurrence and its nonvanishing denominators

Expanding the ORIGINAL corrected equation, with E=left minus right, gives

    E=6A^2-4yAA'-3Aq^2+3cAq-2byA+3q^4/8-3cq^3/4
      +3byq^2/2-3mu1*y^2*q+6mu0*y^3.                      (6)

The coefficient of t^r in y^(-4d)E, before the b term first enters, is

    (k+2r)[t^r]L^2 -3[t^r](LQ^2)
      +3c[t^(r-d)]LQ+3/8[t^r]Q^4-3c/4[t^(r-d)]Q^3.

The derivative coefficient uses [t^r]tLL'=r[t^r]L^2/2.
Thus the coefficient of a_r is ((2k+4r)lambda-3), proving the
first recurrence. At r=2d-1, substitute a_r=b; the two b-source terms
add (-2lambda+3/2)b, changing this coefficient to k lambda-3/2.
This proves the second recurrence, without assuming any residual row.
Induction in (5) gives wt(a_r)=r and wt(b)=2d-1; equation (6) then
shows wt(R_e)=e. These are polynomial, not just rational, identities.

Let N denote the norm over the COMPLETE quadratic algebra (1). Directly
from the sum and product of its two roots,

    N(((2k+4r)lambda-3))
        = -3*((r-4d)^2-12d)/(4d-3),
    (k lambda-3/2)^2=3d,
    N(k lambda-3/2)=-3d.                                   (7)

For 1<=r<=2d-2, 4d-r>=2d+2 and
(2d+2)^2-12d=4(d^2-d+1)>0. Every denominator is a unit, at BOTH
roots. The argument includes every free-parameter zero stratum.

The Jacobian of the descending equations with respect to
(a1,...,a_(2d-2),b) is triangular. Its determinant Delta_d therefore has

    N(Delta_d)=-3d*(3/(4d-3))^(2d-2)
                 *product_(r=1)^(2d-2)((4d-r)^2-12d).       (8)

Equation (8) is proved, not interpolated. Its factor-by-factor recurrence
is the product recurrence in r. It proves that the exact construction
works uniformly; it does NOT prove Res_j.

## 3. Exactly the remaining equations

After (3)-(5), retain every coefficient

    R_e=[y^(4d-e)]E,       2d<=e<=4d-4.                    (9)

There are 2d-3=2j-1, with weights 2j+2,...,4j. The high coefficients
vanish by (1) and (5). The y^0,y^1,y^2 coefficients vanish by the
initial conditions in (3), q(0)=c and q'(0)=0; direct expansion gives
[y^3]E=6mu0-2b*a_(2d-2)=0. There are no further coefficients.

Conversely, any polynomial solution of (9),(11) in the reviewed dictionary
has degree A=2d and leading coefficient (1) (dictionary section 4).
Descending its high coefficients, the units (7) force precisely (5);
the low coefficients force (3). Hence (9) is an EXACT presentation of
that polynomial-solution locus, and every zero of (9) reconstructs a
solution of the original normalized equation. By the reviewed polynomial
converse it is equivalent to the FULL post-pivot residue problem, not
just the residue-labelled rows. No unproved off-shell identification of
individual mode coordinates is required for this zero-locus equivalence.

## 4. First calibration objects

Directly from G=[F^(n/m)]_+, F=u^(-m)(1+delta*u^j/v+x*delta^2*u^(2j)/v^2):

    j=2: [v^-5]I2=7*delta^5*(250x^2-125x+16)/3125,
         [v^-4]I4=-7*delta^4*(5x-1)*(5x-2)/125.
    j=3: c4=5*(147x^2-84x+11)/2401,
         [v^-4]I5=-7*delta^4*c4,
         5[v^-5]I2=delta^5*x*tau  modulo c4,
         kappa=10*delta^5*(27 +/- 10sqrt(3))/7203.

These reproduce the review ORACLE and the j=3 calibration. At j=2,
x=1/5 (lambda=-1/4), the new target polynomial is particularly short:

    b=-3*q1^2*(125c+6q1^3)/3125.                            (10)

The reviewed mode coordinates obey

    q1=10c6/7,  c=-4*(49c4-20c6^3)/343,
    b=(75/7)*P1,
    P1=(58800*c4*c6^2-38400*c6^5)/4501875.                  (11)

Substitution proves (11) exactly; no numerical specialization of a mode
was used. The implementation retains both roots for all the comparisons.

## 5. Delivered exact systems and checks

`check_r5_resj_miner.py --tables --max-j 30 --emit DIR` constructs every
full system (9) as explicit additions and multiplications over (2), with
all free variables. The JSON nodes and output references ARE the exact
polynomials in compressed arithmetic-circuit representation. They are
not just the linearization, a subset of rows, or evaluated samples.
The companion table records their deterministic SHA256 digests and sizes.
There are 61,648 nodes at j=30; all 29 systems took 5.13 seconds to build
and serialize, totalling 11 MB. The exporter regenerates the complete
files; those 11 MB are not inserted into the repository as expanded prose.

Default regression: 25 PASS, 10.85 seconds. A separate implementation
multiplies/differentiates the original unexpanded equation (9) in y and
compares EVERY coefficient with the recurrence, as full free-parameter
polynomials for j=2,...,6. Saved circuits are independently expanded and
compared. Root algebra arithmetic checks both roots simultaneously.

## 6. Fixed tail-forcing minors: b^3 belongs, b^2 does not

**Theorem (AUTHOR PROOF, finite scope).** At j=3,4,5 and BOTH roots,
let I_d be the complete ideal generated by (9). Then b^3 belongs to I_d
and b^2 does not. Thus the least positive exponent of b in I_d is 3.
At j=2 both root systems imply b=0 by the resultants below.
These are exact alternative certificates for previously computed finite
cases, NOT a proof for j>=6 or the uniform theorem.

Define M_(j,N) as follows. Its rows are all monomials of weight
T=N(2d-1) in variables q1,...,q_(d-2),c, with weights 1,...,d-2,d.
Its columns are the coefficient vectors of q^alpha R_e, for every
2d<=e<=4d-4 and every monomial of weight T-e. Order e increasingly,
then order exponent tuples lexicographically increasingly; use the same
order for row monomials. No chart or free-parameter localization occurs.
Let M*_j be the square submatrix at N=3 selected by the following
zero-based inclusive column index ranges (all row indices retained):

    j=3: columns 0..39, omit 28..31;
    j=4: columns 0..215, omit 108..115,153..162,194..202;
    j=5: columns 0..885, omit 350..366,490..511,619..639,
         729..744,825..836.

The checker constructs the ORIGINAL coefficient polynomials, reduces
at the displayed primes and roots, checks every rational denominator
is prime-invertible, then replays exactly these square determinants:

| j | M_(j,3) rows x columns | prime p | x modulo p | det M*_j modulo p |
|---:|:---|---:|---:|---:|
|3|36 x 65|10000019|9622665|1012208|
|3|36 x 65|10000019|4663077|2575503|
|4|189 x 290|10000019|8229965|785294|
|4|189 x 290|10000019|3992281|882073|
|5|798 x 1027|10000079|6374808|4405243|
|5|798 x 1027|10000079|8170762|119403|

**Why this proves characteristic-zero membership.** A zero determinant
in the characteristic-zero coefficient field has zero image under
EVERY defined reduction map. A displayed nonzero image therefore proves
the specified characteristic-zero determinant is nonzero. For d=4,5,6
the quadratic in (2) is irreducible over Q (3d is nonsquare), so the
nonzero field element is nonzero under BOTH complex embeddings. We
nevertheless replay both finite-field roots. M*_j is invertible over
that number field, hence spans the entire weight-T component. In
particular b^3 is a linear combination of its columns; its coordinates
are explicitly given by Cramer's rule. No rational reconstruction of
those possibly large coordinates is required for this proof.
This is a proof from a fixed nonzero minor, NOT the invalid inference
"a mod-p unit ideal implies a characteristic-zero unit ideal."

For N=2, the full matrices have respectively dimensions 20x18,71x46,
228x104. At each displayed root their column ranks are 18,46,104,
and adjoining b^2 gives ranks 19,47,105. The same nonzero-minor argument
lifts these LOWER bounds, and the numbers of columns supply the matching
UPPER bounds for M_(j,2). Therefore b^2 is not in their column spaces
in characteristic zero. Weighted homogeneity implies this is genuine
ideal nonmembership: taking the homogeneous component of any proposed
identity would give a weight-2(2d-1) identity already represented here.
Nonmembership of b and membership of b^3 follow as asserted. QED

At j=2, x=1/5, the three rows of weights 6,7,8 are exactly

    R6=-3*q1^3*(1375c+59q1^3)/15625,
    R7=-6*q1^4*(775c+34q1^3)/15625,
    R8=-3*q1^2*(-46875c^2+1000c*q1^3+147q1^6)/781250.

On q1!=0, use its weight-one action to put q1=1; the primitive
first two equations have resultant 1025 in c. On q1=0, b=0 by (10).
At x=2/5 the corresponding primitive first two equations on q1=1 are

    49433741312c^2-392411136c-48281373,
    3806398081024c^2-16122815232c-1986398181,

with nonzero resultant
7323721655258186443534573944585584640000; on q1=0 the target again
vanishes identically. Thus neither root discards a zero stratum.

`check_r5_resj_minors.py` replays the two resultants, all six selected
square determinants and all six quadratic augmented-rank obstructions:
14 finite-case checks PASS; a separate exact 72x72 rational determinant
oracle verifies the j=3 norm against both saved modular determinants.
It imports the definition-checked equation builder, but not an external
prover, Groebner computation or status.

## 7. Prediction failures and the next precise computation

The initial probe prediction was that the first membership exponent
would be N=j, following the earlier j=2,3 certificates. This is FALSE:
at j=4 and j=5 the exponent is already 3. The positive b^j-membership
part survives, but cannot justify that exponent as minimal or uniform.
The circuits, moment calibration, denominator factors and row counts
matched their predictions. No finite result here is extrapolated.
The candidate reusing only the construction determinant's prime support
fails too: the exact j=3 tail-minor norm has a 454-digit numerator,
628-digit denominator, and numerator prime factors outside the
construction support {2,3,11,13,37,59,73}; the extra oracle replays this.
The cubic full-row mechanism CANNOT be uniform: at j=7 the exact matrix
has 10110 rows but only 8803 columns. These dimensions follow from the
coefficients of product_(w in {1,...,j-1,j+1})(1-t^w)^(-1).
The companion checker replays the counts (rows exceed columns also for
j=8,...,30); this refutes full-row extrapolation, NOT b^3 membership.

Controller request (not run here): at j=6,d=7, use the delivered
`macaulay_mod` constructor to test whether b^3 belongs to the row-weight
39 column span. The complete matrix has 2993 rows and 3166 columns,
with all six variables of weights (1,2,3,4,5,7). Preserve both roots.
Return a selected nonzero minor AND an exact membership witness or a
certified characteristic-zero upper rank bound; a same-rank modular
target test alone does not prove membership if full row rank fails.
The next target power b^4 has weight 52 and a 9632x18119 matrix; do not
compute it unless the cubic test actually requires it.

The all-j construction recurrence is proved in Section 2. An all-j
recurrence for a TAIL-FORCING minor or an identity for b^N is not.

## 8. A nonlinear all-d unit: the first residual is quadratic in mu3

**Theorem (AUTHOR PROOF, every d>=4, both roots).** The coefficient eta_d
of c^2 in R_(2d) is a unit of the complete leading-root algebra. Put

    g=((16d-12)lambda-1)/(4*(3d-4)),
    eta_d=(6-4d)g^2+(2d-3)lambda+3/4-3g.

Then its exact norm is

    N(eta_d)=-(d-3)*(27d^3-64d^2+48d-9)
                  /(4*(3d-4)^2*(4d-3)).                  (12)

Proof. Weight homogeneity makes b affine in c, each a_r affine in c for
r<2d, and R_(2d) at most quadratic in c. Its c^2 coefficient is constant
in the other free variables, so compute on their zero locus. There
q=y^d+c and A=lambda*y^(2d)+g*c*y^d-c^2/4, by weights and (3)-(5),
while b=mu1=mu0=0. The coefficient of c*y^(3d) of the original GGV equation
is ((12-12d)lambda-3)g-3lambda+3/4. Solving it, then reducing by (1),
gives the displayed g. The coefficient of c^2*y^(2d) gives eta_d.
Multiplying its two conjugates using (1) gives (12). For d>=4 the cubic
factor is d^2*(27d-64)+48d-9>0, and every other factor is nonzero.
Thus eta_d is a unit at both roots, including when the root algebra splits.
At d=3 its norm vanishes; directly eta_3=16*(5x-1)/25, preserving the
exceptional x=1/5 branch already treated in Section 6. QED

This proves an all-degree NONLINEAR elimination step, not merely another
linear pivot. It gives an exact two-row target-mining problem as follows.
Let S be the polynomial ring over the root algebra in q1,...,q_(d-2).
Divide R_(2d) by the scalar unit eta_d and write

    phi=c^2+ell*c+h,        b=u*c+v,              ell,h,u,v in S.

Reduce every remaining R_e modulo phi to sigma_e+rho_e*c. Since phi is
monic, S[c]/(phi) is a FREE rank-two S-module with basis (1,c), including
all c=0 and discriminant-zero strata. The image of the entire residual
ideal is exactly the S-column module generated, for every e>2d, by

    (sigma_e, rho_e)^T,
    (-rho_e*h, sigma_e-rho_e*ell)^T.                        (13)

Indeed these are R_e and c*R_e; the quadratic relation reduces all
higher multipliers in c, proving both containments. There are exactly
two rows and 4d-8 columns. Independent polynomial division gives the
candidate b^3 vector

    (v^3-3u^2*v*h+u^3*ell*h,
     3u*v^2-3u^2*v*ell+u^3*(ell^2-h))^T.                   (14)

Thus the uniform cubic certificate would follow by proving (14) belongs
to module (13) over S, NOT over its fraction field. Inverting a generic
2x2 minor loses that minor's zero stratum and is forbidden. No such
all-d membership is asserted. This smaller determinant problem retains
all original constraints and is available independently of the heavy
Macaulay matrix request in Section 7.

`check_r5_resj_companion.py` derives (12) from the original GGV squares
with y*d/dy=d*T*d/dT, compares the complete first rows at j=2,...,6,
and independently divides to check (13)-(14). Its `build_companion(d)`
returns every polynomial module column and the cubic target and verifies
the complete divisions at j<=6. It also checks the full-row obstruction.

## First gap

No determinant, resultant or recurrence proving
b in radical(R_(2d),...,R_(4d-4)) for every d has been established here.
The first degree not decided by these certificates is j=6,d=7.
The recurrence (5) gives all equations cheaply; its denominator product
cannot be substituted for the missing nonlinear certificate. Construction
through j=30 does not assert their zero-locus decision.

## Controls

Both mu3 strata and every free-coefficient zero stratum are included
because (5) divides only by the units (7). At a split root algebra neither
factor is discarded. The j=2 exceptional [v^-2]I2 row is retained through
the COMPLETE equation (6) and the reviewed dictionary, not residue labels.
The Abhyankar pair has J=C, the automorphism controls have J=1, and the
composition controls have J=0; these identities are checked directly,
and none is a normalized quartic-source pencil of this theorem.
The completion and finite-row families fail the upstream leading/source
hypotheses; the (32,48) control fails J_11=0; the extreme-row control fails
row 2 (review `h2ii-equality-opus.md`, CONTROLS). These exclusions are
inherited, not claimed to have been rerun here. No perfect-power inference,
new truncation of the chart, or new applicability claim is used.
