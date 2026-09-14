# R5-3: exact circuit mining of the complete residue system

**Hypotheses and scope.** Work over characteristic zero with the corrected
normalized GGV equation (9) and initial conditions (11) of
`h2ii-family-resj-astra-20260914.md`, a monic q of degree d=j+1>=3, BOTH
leading roots, and unrestricted free coefficients, including both mu3 strata.
The chart implication additionally uses the reviewed dictionary and its audited
inputs. **AUTHOR PROOF** of the all-d construction in Sections 1-3;
**OPEN** for the terminal assertion b=mu2=0. The determinant below is a
construction determinant, NOT a determinant forcing b=0.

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
    CHECK: check_r5_resj_miner.py; independently multiply and differentiate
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

## First gap

No determinant, resultant or recurrence proving
b in radical(R_(2d),...,R_(4d-4)) for every d has been established here.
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
