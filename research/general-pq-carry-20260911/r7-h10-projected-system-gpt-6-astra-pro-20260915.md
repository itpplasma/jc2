# R7-5: the typed, gauged 9m-row system for controller computation

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF of the combined
specification, consuming reviewed U1; source inconsistency OPEN.**
No rational Groebner basis or large system was computed. The purpose is
to make the three rebuilt controller jobs smaller without losing a mode.

## 1. Reviewed input and a crucial distinction between endpoints

Read on main: u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md,
sections 2,3,6, blob 3f9f0b1d7946b9c78a114acdbdd4869b053a2c01.
Its header records the independent CONDITIONAL-PASS and the proved H5
projection/rank scope, retaining the inherited H5 embedding hypothesis.
This note does not claim the U1 projection theorem as new mathematics.

U1's two projections below are at t=infinity and t=0 in the SAME
rational coefficient field C(u). They are not R6's adapted finite and
infinity delta/epsilon charts. No assertion that projections commute
with a chart change is made.

Use the normalized typed families of the R7 normalized-families note,
c=1 and lambda=1, and all size-m coefficients of the explicit-family-
systems note. Write

    F=sum_(l=-3m)^(6m) P_ml(u)t^l,
    B0=u(u-1)^5, e0=-4,
    [t^(6m)]F=B0^(3m), [t^(-3m)]F=e0^(3m).

For each k use the formal branches with leading terms B0*t^2 and e0/t
for F^(1/(3m)) at the respective ends, and define

    T_k=[F^(k/(3m))]_(t>=0,infinity), 0<=k<=3n;
    N_k=[F^(k/(3m))]_(t<0,zero),      1<=k<=3n.           (1)

These are uniquely defined finite Laurent polynomials over C(u), not
independent root choices or asserted polynomial coefficients in u.
U1 proves that every G satisfying all high and low homogeneous rows is
exactly

    G=T_(3n)+N_(3n)+sum_(k=0)^(3n-1) A_k*T_k
                         +sum_(k=1)^(3n-1) D_k*N_k,      (2)

with constants A_k,D_k. Both fixed leading constants equal one because
the entire marked pair has its prescribed top and bottom faces. The
remaining constants number 6n-1 before gauge or other marked equations.

Every negative N_k satisfies the inherited negative marks; U1's uniform
triangular negative-block minor is

    (3m*e0^(3m))^((3n-1)^2)
                     *product_(l=1)^(3n-1)(2l-1)! != 0. (3)

No finite-n extrapolation is substituted for that reviewed proof. All
positive membership conditions, the finite common H, and the rest of
the polar face must still be imposed on the ENTIRE expression (2).

## 2. No implicit symbolic integration or variable pivot

For either formal expansion write F=leading*(1+sum_(i>=1) U_i X^i).
At infinity X=t^-1; at zero X=t. For q=k/(3m), compute its unit power
by the exact finite recurrence

    b_0=1,
    l*b_l=sum_(i=1)^l (((q+1)i-l)*U_i*b_(l-i)).            (4)

T_k needs l<=2k, and N_k needs l<=k-1. This follows from their leading
t-powers 2k and -k. Formula (4) is obtained by comparing coefficients
in U*(U^q)'=q*U'*U^q; thus it is polynomial arithmetic with rational
constant divisions only, not a free formal completion.

The only nonconstant denominators in (2) are powers of the FIXED
polynomial B0. Indeed an infinity coefficient at deficit l has an
expression with denominator at most B0^(3ml-k), with l<=2k. Thus the
single monic common denominator

    D(u)=B0^((6m-1)*3n)                                  (5)

suffices for all terms; it may be far larger than necessary. At zero
all leading-coefficient divisions are powers of the nonzero constant
e0. Numeric rational denominators can be cleared over Q. No unknown
coefficient, beta, or b is silently inverted.

To impose polynomiality without adding G-coefficient variables, form
the numerator of each t-row over (5), divide by the monic D(u), and
set EVERY remainder coefficient to zero. Polynomial division by a
fixed monic polynomial needs no variable pivot. Use the quotient rows
to impose the complete size-n support, both outer faces and the finite
Newton divisibility/initial H^n specified in R7 S(1)--(4). Remainder
conditions are load-bearing: clearing the Jacobian denominator alone
would admit non-descending rational companions.

## 3. Exact source rows and a particularly simple composition gauge

Once (2) is imposed, the high toric Jacobian rows l>=6m-1 and the low
rows l<-3m-1 vanish identically over C(u) by U1. The ENTIRE remaining
source requirement is therefore the following 9m Laurent rows:

    R_l(u)=sum_(i+j=l+1)(i P_mi P_nj'-j P_mi' P_nj),
    R_l(u)=kappa*[l=0], -3m-1<=l<=6m-2.                 (6)

Here P_nj are the polynomial quotient rows from section 2; on the
remainder-zero locus they equal the actual rows of (2). Every u
coefficient of (6) is imposed. No negative or zero spectral mode is
removed. This is the same full plane Jacobian as in R7 S(8), not an
additional truncation approximation.

**Lemma 12 (AUTHOR PROOF).** Put q=floor((n-1)/m). Target additions of
1,F,...,F^q give a unique representative of (2) satisfying

    A_0=0, A_(3mj)=0 for j=1,...,q.                     (7)

Proof. T_0=1. For each integer j with 3mj<3n, the two projections of
the actual Laurent polynomial F^j sum to F^j exactly:

    F^j=T_(3mj)+N_(3mj).

Adding lambda_j F^j shifts A_(3mj) and D_(3mj) by the SAME lambda_j,
without shifting any other constant. The expansions in (2) are unique:
T_k have distinct highest nonnegative degrees 2k, N_k distinct lowest
negative degrees -k, and the two supports are disjoint. Thus (7) is a
unit-pivot gauge with no missing zero stratum. It is an alternative to
the monomial gauge S(10), NOT an additional gauge imposed alongside it.
The R7 proof that these target additions preserve every H5 mark applies
unchanged. QED.

**Theorem 13 (AUTHOR PROOF, equivalent specification).** Use the complete
typed size-m F rows, (1)--(7), all remainder and marked membership
conditions of section 2, w*beta*kappa=1, and 2b^2-5b+5=0 in family A.
This is equivalent, up to the explicit target gauge, to the full marked
Keller system on that family.

Proof. Any such Keller pair has U1's unique representation (2), and
Lemma 12 gives (7). Conversely the remainder/mark equations give an
actual descended F,G with both required faces and finite H^m,H^n.
U1 makes every row outside (6) zero, and (6) gives exactly the constant
Jacobian on the remaining interval. The saturation keeps the nonzero
source and scale. Both b roots are retained. QED.

The unknown count, with NO auxiliary G-row variables, is

    N_m+(6n-q-2)+3+[family A], N_m=(69m^2-13m)/2.          (8)

The last terms count beta,kappa,w and optionally b. Thus:

    family  (m,n)  unfixed F rows  G constants after gauge  total  source rows
      C     (2,5)       125                 26              154       18
      A     (2,7)       125                 37              166       18
      B     (3,7)       291                 38              332       27

The reduction trades variables for higher-degree polynomials in F.
It does not predict faster Groebner elimination or prove emptiness by
counting. The full-source rank theorem in the R7 source-rank note applies
with either complete gauge, after all membership equations are included;
a single selected minor can still vanish and cannot be used generically.

## First gap and controller request

Run the THREE saturated systems of Theorem 13, preserving both quadratic
roots in A and every zero coefficient. Their fixed-case decisions remain
unreported here: t9-h10-exceptional-systems-20260915.md was still absent
when rechecked. Uniform exclusion requires an all-m argument for the
remaining full-rank compatibility locus in F, not these sample jobs.
No H10 family or unrestricted JC2 theorem is declared solved.

## Controls and validation

P10 of check_r7_h10_common_coefficients_gpt_6_astra_pro.py compares (4)
with independently truncated finite binomial products, checks the three
counts and the exact 9m intervals, and verifies that all gauge indices
are strictly below 3n. The completed checker ran 1996 exact checks in
13.940 s, including P1--P9 and their polynomial, rational and source-rank
controls. U1's projection proof, not these counts or finite tests, gives
its universal scope. No rational Groebner basis or controller-scale
system was computed.
