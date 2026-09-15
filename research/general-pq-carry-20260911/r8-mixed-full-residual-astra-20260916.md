# R8-3: full-residual jet lifting and delayed mixed-divisor controls

**Hypotheses and scope.** Work over C in characteristic zero, with c=0,
b!=0, q monic of integer degree d>=4, q(0)=m, q'(0)=0,
A(0)=-m^2/4, A'(0)=b, [y^2]A=0. A full solution must have deg A=2d
and the complete square residual E=0 defined below. A reconstruction
or formal germ is explicitly NOT assumed to be a full solution.
All new results are **AUTHOR PROOF**, pending independent review.
Both leading roots and both m strata are retained. The arbitrary mixed
sector exclusion requested in R8-3 is **not proved** here.

Publication branch: worker/r8-mixed-full-residual-publication-astra-20260916.
Original requested branch: worker/r8-mixed-full-residual-astra-20260916.
Initial read base: main, round-8 state 5d318ba. Publication reread:
main 4a98d94ac3fbdbed7f4b4995c687e3870386e9bc. The original branch was
advanced concurrently to 6575da00cba30a5395af6903213322965b3be6ba;
this publication branch preserves that complete delivery as its parent.
No force push, main/max edit, or overwrite of the concurrent branch is made.
All repository writes use the connector with complete UTF-8 text.
The initial attachment's statement that no writer was exposed is historical
and is superseded by this publication record.

## Inputs and exact residual

Paths below are relative to research/general-pq-carry-20260911/.

- [R6] r6-mixed-moment-gpt-6-astra-pro-20260915.md, particularly its
  full-residual identity and Theorem 2's CRT construction.
- [B] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md.
- [Review] controller-uniform/reviews/r6-mixed-moment-astra-opus.md:
  CONDITIONAL-PASS at the stated inherited scalar-system hypotheses.
- [R7] r7-mixed-origin-rows-astra-20260915.md, AUTHOR PROOF on main:
  the origin-row window and the degree-48 control.
- The reviewed C1--C5 Route B chain and R5 mixed-contact notes supply
  the local trichotomy and full principal parts used by [R6].
- [Parallel] r8-mixed-full-residual-gpt-6-astra-pro-20260916.md on
  worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916, commit
  3bae8588530f85372b3f9bea9745d6c7160c89a3. Its first-mismatch and
  delayed-CRT results overlap sections 1 and 3 of this earlier delivery;
  cite that lane as well, not as an independent review. The retained
  proofs are the already-delivered arguments, not new reproofs in this
  follow-up. Section 2 gives the explicit H1/S1 zero-quadratic-jet
  exclusion, complementing that lane's treatment retaining the zero jet.
- [Connection handoff] controller-uniform/handoffs/
  r7-global-connection-square-class-astra-20260915.md was read on main.
  Its rational-descent and square-class claims are neither reproved here
  nor used to promote any arbitrary-profile exclusion.

Set

    B0=mq/4-by/6, C=q^2-2mq+4by, R=1-2yT,
    A=C/(4R),
    E=6(A-q^2/4+B0)^2-4yAA'-6B0^2+byq^2,
    F=A'-6yT^2 A-b(1+3yT)+(3/2)mqT.

On reconstruction, [R6] proves E=-4AyF. We use this identity; we do not
claim its rewriting as a new obstruction. T in a reconstruction is an
independent profile function. It is not identified with the expression
involving q0' before the full residual/reconstruction hypotheses hold.
For polynomial q,A of the displayed degrees, deg E<=4d; the leading-root
equation kills degree 4d. All row indices below refer to this square
residual, not to a further denominator-cleared polynomial multiple.

## Coordination at publication

Read before publication: AGENTS.md, PLAN.md, packets/preamble.md, current
worker branches, and controller-uniform/handoffs/
r7-global-connection-square-class-astra-20260915.md on main. The latter
cites checkpoint 216ebabae9f9a363c41b04271b52c8c04343fce9 and supplies
an AUTHOR PROOF field/square-class obstruction, not used below.

The parallel file r8-mixed-full-residual-gpt-6-astra-pro-20260916.md,
read at 3bae8588530f85372b3f9bea9745d6c7160c89a3 on
worker/r8-mixed-full-residual-gpt-6-astra-pro-20260916, independently
contains first-mismatch and formal-lifting lemmas (Theorem 2, Lemma 3)
and delayed CRT families (Theorem 4), plus a stronger borderline-degree
continuation. It remains AUTHOR PROOF at that read. The existing proofs
in sections 1 and 3 below are preserved from the initial delivery for
provenance, not claimed as additional new progress over that parallel
branch. Future work should cite that lane instead of repeating the CRT
construction. Section 2's zero-quadratic-jet exclusion closes the branch
left untreated by its nondegenerate m!=0 germ theorem, on the stated
profile only. No global-connection or finite-colength result is reproved.

## 1. All-order triangular origin lifting

### Theorem 1a: m=0

Let k>=2, b!=0, and T=tau*y^(2k-2)+O(y^(2k-1)), tau!=0, be any
formal series. There are precisely two formal q with ord q=k on this
reconstruction satisfying E=0. Their leading coefficients eta satisfy

    eta^2=-2b*tau*(4k-3)/k.

For either choice of eta, every subsequent coefficient of q is uniquely
fixed. More precisely, replacing q by q+epsilon*y^n, n>k, changes no
row below y^(n+k+1), and changes that row by

    -2b*eta*(n+k)*epsilon.                              (1)

Proof. The equation F=0 is the regular linear equation

    A'=6yT^2 A+b(1+3yT), A(0)=0.

Coefficient recursion gives a unique formal A. Its first correction to
by is 3b*tau*y^(2k)/(2k). Therefore Q=4RA-4by has initial term
-2b*tau*(4k-3)*y^(2k)/k. Its two formal square roots are exactly the
asserted q. Conversely, any reconstructed formal solution obeys this
same linear equation and hence has that A and one of these square roots.
For the variation, delta A=(eta*epsilon/2)y^(n+k)+higher terms.
In F the derivative supplies its first change, of coefficient
eta*epsilon*(n+k)/2 at degree n+k-1. Since A=by+higher terms,
E=-4AyF gives (1). All other variation terms have higher order.
This proves the statement for every n, not just a finite sample. QED.

### Theorem 1b: m!=0, regular quadratic jet

Write T=tau2*y^2+tau3*y^3+... and q=m+a2*y^2+... . The first
potentially nonzero row is

    E4=m^2*(a2^2+5b*tau2-m^2*tau3/2).                   (2)

If Delta=m^2*tau3/2-5b*tau2 is nonzero, each of the two choices
 a2^2=Delta gives a unique formal q satisfying all of E=0. For n>=3,
changing q by epsilon*y^n changes no row below n+2 and changes row n+2 by

    m^2*(n+2)*a2*epsilon/2.                             (3)

Proof. Direct substitution gives (2), with all lower rows zero.
Since C=-m^2+4by+(q-m)^2, the first variation of A is
(a2*epsilon/2)y^(n+2). The first variation of F is its derivative,
at degree n+1. Now -4Ay=m^2*y+higher terms, which gives (3).
Its coefficient is nonzero. Starting at n=3, solve each successive
row uniquely, without changing earlier rows. This constructs the
formal solution in the y-adic topology and proves uniqueness. QED.

This theorem does not discard Delta=0; that stratum is handled for the
CRT profile in section 2. No assertion of formal solvability on a
zero quadratic jet of an arbitrary different profile is made.

## 2. A genuine zero-stratum exclusion for the minimal mixed profile

Fix integer d>=4 and either theta satisfying theta^2=d/3. Choose either
beta satisfying theta*beta^2=(beta-1)^2, and put

    P=(y-1)^2*(y-beta), N=theta*y^2, D=P-2yN, T=N/P.

Thus neither leading root nor either beta root is selected away.
At zero, with z=1/beta,

    tau2=-theta/beta,
    tau3=tau2*(2+z), tau4=tau2*(3+2z+z^2).              (4)

**Theorem 2.** For m!=0 and b!=0, no formal reconstructed solution on
this profile has a2=0. This is an origin-row exclusion, independent of
fixed-degree computation.

Proof. Directly from the original square, the next row is

    2E5=-8b*a2^2+5m^2*a2*a3+3m^3*a2*tau2
         -40b^2*tau2+18bm^2*tau3-2m^4*tau4.

If a2=0, equation (2) forces b=m^2*tau3/(10tau2); tau2!=0.
Substitution gives

    E5=m^4*(7tau3^2-10tau2*tau4)/(10tau2).

Thus E=0 requires 3z^2-8z+2=0. But theta=(1-z)^2 and
 d=3(1-z)^4. Their resultant in z is

    3*(27d^2-322d+243).

For an elementary verification of the resultant, reduce modulo
3z^2-8z+2: one has 3(1-z)^4=(44z-5)/9. The two roots have sum 8/3
and product 2/3, so the norm of d-(44z-5)/9 is
(27d^2-322d+243)/27; the resultant includes the factor 3^4.
The checker now verifies this remainder as well as the resultant itself.

The quadratic discriminant is 77440, not a square integer, so the
quadratic has no rational root, in particular no integer d. Contradiction.
If tau3=0, equation (2) already contradicts b!=0; no division by tau3
or by a2 was used. Both choices of theta and beta were retained. QED.

## 3. Arbitrarily delayed full-residual CRT controls

**Theorem 3.** Let d>=11, 3<=delta<=d-8, and take the profile of section 2.
For m=0 take any b!=0 and either eta^2=5b*theta/beta.
For m!=0 take any b!=0 for which Delta in Theorem 1b is nonzero, and
either a2^2=Delta. Then there is a one-parameter family of monic degree-d
polynomials q_lambda with polynomial A_lambda of degree 2d, satisfying
all of [R6]'s profile-relaxation equations, full contact principal parts,
marked initial conditions, and both leading-root conditions. Generically
it has one simple contact, one simple-A location and d-2-k simple regular
locations, where k=2 for m=0 and k=0 for m!=0. Moreover

    ord_0 E = delta+3, generically, if m=0;
    ord_0 E = delta+2, generically, if m!=0.              (5)

All lower rows vanish identically throughout the family. The displayed
first row is affine in lambda with nonzero slope, and therefore has
exactly one zero over C. For Delta=0 on this profile, Theorem 2, rather
than a division by the vanishing quadratic jet, supplies the obstruction.

Proof. Use [R6]'s CRT construction, replacing its short origin congruence
by q=qhat mod y^delta, where qhat is the formal solution of section 1.
For completeness, the other congruences are

    q(1)=0, q'(1)=t, q''(1)=r, q(beta)=0,
    t^2=-2b/(3t_contact), t_contact=theta/(1-beta),
    r=(m-(theta+1)t)/t_contact,
    q=m+v mod D, v^2=m^2-4by mod D.                      (6)

Theorem 2 of [R6] proves these are precisely the required principal
parts and polynomiality congruences. It also proves D is squarefree:

    disc D=-4*(beta-1)^4*(2beta+25)/beta^2.

The exceptional beta=-25/2 would give
 d=1594323/390625, not an integer. Also D(0)=-beta,
D(1)=-2theta and D(beta)=-2theta*beta^3 are nonzero.
Thus all four CRT moduli are coprime. Every square-root value in v is
allowed, including zero values when m!=0. None makes q zero at a D-root:
q(xi)=0 would imply 4b*xi=0.

Let q_* be the unique remainder of degree <delta+7 and set

    M_delta=y^delta*(y-1)^3*(y-beta)*D,
    q_lambda=q_*+M_delta*(y^(d-delta-7)/(1-2theta)+lambda),
    A_lambda=(q_lambda^2-2m*q_lambda+4by)*P/(4D).         (7)

These formulas give polynomial A, monic q, and the required degrees and
leading coefficient a=1/(4(1-2theta)). The origin congruence is preserved
because d-delta-7>=1. At 1, A has order 2 and A/q^2=3/4; at beta,
A has order 1 and A'(beta)=-b/2. Any other nonzero root gamma of q has
A(gamma)!=0, since C(gamma)=4b*gamma and D(gamma)!=0.
The corrected initial conditions follow from R=1+O(y^3) and
C=-m^2+4by+(q-m)^2.

Only finitely many lambda produce extra multiple q-roots. Indeed the
fixed derivative at 1 is nonzero, the marked origin is fixed, and the
derivative at beta is a nonconstant affine function of lambda.
Writing q_bar for (7) with lambda=0, any other repeated root is a root
of q_bar'*M_delta-q_bar*M_delta'. This polynomial is nonzero because
q_bar/M_delta has a pole at 1. It has finitely many roots, each imposing
at most one lambda. This is the same elementary pencil argument as [R6].

Finally, [y^delta]M_delta=-beta^2. Since q_lambda agrees with qhat below
degree delta, (1) and (3) show all the asserted lower rows vanish. Their
first possible coefficients have respective lambda-slopes

    2b*eta*(delta+2)*beta^2,
    -m^2*a2*(delta+2)*beta^2/2,                           (8)

both nonzero. Hence (5) holds away from one additional parameter value.
This proves the theorem uniformly in d and delta. QED.

Taking delta=d-8 gives generic first failures at y^(d-5) for m=0 and
y^(d-6) for m!=0. Consequently NO fixed number of origin rows, independent
of d even with contact mass h=1 and simple-A count s=1 fixed, excludes
these reconstructed local-data controls. This is not a counterexample
to E=0: the controls have a later nonzero residual row.

More strongly, whenever d>=delta+9 one can use (7) with delta+1 to obtain
a generic nondegenerate family that also kills the first row in (5).
Thus the cancellation is not merely a formal point forced onto a
multiple-root boundary. The theorem does not say that every polynomial
row system, or a degree-dependent complete row system, is insufficient.

## 4. Calibration and an inherited all-degree profile corollary

At d=11, delta=3 is allowed. The CRT moduli are nondegenerate on every
root of 3(beta-1)^4-11beta^4; the checker verifies this by an exact gcd.
The generic first failures are y^6 for m=0 and y^5 for the regular
m!=0 branch. This is a calibration of the construction, not a d=11
full-solution or ideal-emptiness certificate.

For the existing degree-48 control, b=-3, theta=4, beta=-1, m=0,
 eta=2sqrt(15), the independently checked original-square row is

    E6=60sqrt(15)*q3-1008.

The prescribed old q3=0 fails it. The new value

    q3=28sqrt(15)/25

kills it. Taking delta=4 in (7) preserves every local datum and polynomial
A while realizing this cancellation generically. It does not kill all E.

For a FULL solution let h be the total q-multiplicity of the nonzero
contacts, s the number of simple-A nonzero locations, and k=ord_0(q)
when m=0. The reviewed [B], Theorem 3, and [Review] imply

    m=0: d<=5h+2s-k+1;   m!=0: d<=6h+3s-1.

Hence the h=s=1 profile is empty for m=0 when d>=7, and for m!=0 when
d>=9. In particular NONE of the families (7), even at the affine row's
unique zero, is a full solution. This corollary inherits the reviewed
scalar-system hypotheses; it is not a new proof of the parent bounds.
Taking the controller's supplied degree-4-through-8 certificates as an
input excludes this profile for every d>=4. More generally, when m=0,
ALL profiles with h=1 and s<=2 are excluded, irrespective of the number
or multiplicities of regular locations: k>=2 makes the bound at most 8.
For m!=0 the same conclusion holds for h=1, s<=1. Thus a surviving
one-simple-contact profile must have s>=3 in the m=0 stratum and s>=2
in the m!=0 stratum. These are corollaries, not new fixed-degree
certificates; the supplied low-degree results were not rerun or
independently certified by this checker.

## 5. The other attempted closure and the remaining mathematical gap

For m=0 write A=P*B/4. The exact three-term equation is

    P*(P*B)' - 6y*N^2*B - 4b*(P+3yN) = 0.              (9)

It follows by multiplying F by 4P. Applying Mason--Stothers requires
removing the actual common divisor; coprimality must not be assumed.
Even on a coprime stratum, the radical of the free factor B of degree
2d-deg P is not bounded by contact multiplicities alone. The direct
three-term rewrite did not produce an inequality excluding unbounded
h,s. This records a failed closure, not a no-go theorem for all abc
arguments.

The first gap for R8-3 remains exclusion of common zeros of the COMPLETE
residual rows on arbitrary mixed profiles with unbounded h or s. A
nonzero row polynomial or nonzero leading form is not enough: its
vanishing locus need not be empty. Theorem 3 gives exact saturated
controls against treating the first additional origin row as nowhere
zero. No arbitrary-profile exclusion, (C_d), (Res_j), or B16 promotion
is claimed. No work from the active finite-colength or global-connection
lanes is duplicated.

## Verification and hostile-control scope

The companion checker derives the syzygy and displayed rows from the
original square, checks the all-degree resultant, CRT discriminant,
d=11 nondegeneracy, both formal recursions, and the degree-48 cancellation.
Finite first-variation checks are regressions of section 1's proof,
not extrapolations. It uses no Groebner bases and enforces a 55-second cap.

The b=0 homogeneous families at BOTH leading roots survive, as does the
degree-zero arbitrary-b solution q=m, A=-m^2/4+by, which is outside d>=4.
Abhyankar's J(C,D)=C, triangular automorphisms and Jacobian-zero
compositions are bracket controls only; no chart-to-scalar map is asserted.
The completion f+alpha*w, Max finite-row, (32,48) near-Keller, and remaining
chart controls are not certified by this scalar checker. No implication
from finite rows to the complete equation is made; the new theorem
explicitly demonstrates that implication's failure in this relaxation.
No independent referee or repository-wide gate has been run.


## Publication verification

The strengthened original-square oracle retains arbitrary q_4 and q_5
when deriving the m!=0 origin rows, verifies the quadratic remainder
in section 2, reports each check, and preserves explicit failures under
optimized Python. Frozen prediction: 54 PASS, 0 FAIL. Local replay:
normal Python 54 PASS, 0 FAIL in 4.002 s; optimized Python 54 PASS,
0 FAIL in 4.099 s. The checker has a fixed 54-check guard and a
55-second cap. Its published blob is
6da4097542227d55817769329e8b6677460df4ad (commit 6f59c507144131a17c9a9b0998c519859fb45211).

During preparation, a proposed explanatory quadratic-remainder line had
a transcription error. It was corrected to (44z-5)/9 before publication
and is covered by the added exact check. No theorem, displayed resultant,
or prior frozen prediction changed. The first ref update was rejected as
non-fast-forward; the concurrent branch was preserved, not force-pushed.
The first gap remains the arbitrary mixed-profile complete-residual
exclusion described in section 5. No independent review or repository-wide
gate is claimed, and neither R8-3 nor B16 is promoted.
