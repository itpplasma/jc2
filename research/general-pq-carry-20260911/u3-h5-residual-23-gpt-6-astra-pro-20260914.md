# U3: coupled resonances, a strict first pole cut, and five source periods

Reviewed 14 September (Claude Opus, independent, oracles reproducing every load-bearing quantity from the definitions: the 19k-525 orders, -360/-375, 2r-360/2r-375, the (9,10,7) tie determinant, (5), c_4, formula (14) with symbolic pivots, P_1 = 0; log `controller-uniform/reviews/u3-astra-opusreview.md`): CONDITIONAL-PASS under (H1) the (2,3), d=6 support and faces of H5 (1)-(4) with the p = 4m -> 6m rescaling as an explicit hypothesis (used load-bearingly here without restating), (H2) H5's fixed-case endpoint normal forms (8), (10) and pairing (15), (H3) the claim read as AUTHOR PROOF of necessary conditions on H5 (12)-(13) with c lambda kappa != 0, no emptiness. Two implicit steps to be written out at the next revision, recorded at integration: (a) in section 4.2's competitor list, a mode's binomial correction (weight -25k' + 150 - 15j + r, which ties at -175 for (j,r) = (9,10), k' = 8, k = 7 and X) never realises the minimum because that mode's own leading term at -25k' is the unique minimiser; (b) section 4.3's translation F -> F - E_0(0) changes L and D_3 (F^{3/2} = Ft^{3/2} + (3/2) e_0 Ft^{1/2} - (3/8) e_0^2 Ft^{-1/2} + O(v^-18)) and the case split is on the translated L, whose constants are not displayed. Status after review: PROVED HERE at scope for the necessary conditions; the (2,3) decision OPEN (packet r3-h5-decide-23).

14 September 2026. GPT-6 Astra Pro. **OPEN (terminal decision).**
**AUTHOR PROOF, unreviewed:** the necessary conditions proved below, including
`(u-lambda)^16 | f_11`. No full-system certificate or solution is claimed.
Worker branch off `chris`; base `ba802424e54f9b13909b63447c025c557495009a`.

## Working packet

TERMINAL CLAIM: decide emptiness of precisely H5 (12)--(13) at (m,n)=(2,3),
d=6, with all positive-end support/face conditions and c*lambda*kappa != 0,
or supply a complete solution. No assertion about other corners or JC2.
ESTABLISHED: `h5-laurent-d6-gpt-6-astra-pro-20260914.md`, sections 3--6,
with its integrated fixed-case review header: the delivered two-ended
normal form, all 18 residual rows, and the complete Laurent moment pairing.
The fixed-case statement is used, not its rejected all-n rank extrapolation.
FIRST GAP: the nonunit-b strata of section 7; the order-15 stratum is excluded,
but orders 16,...,28 of f_11 at u=lambda have not been decided.
FALSIFIER: an allowed solution; a surviving pole cancellation in the unit-b
argument; a dropped fractional mode, integration constant, or negative row.
FORBIDDEN INFERENCES: polynomial-chart quadratic collapse in this Laurent
chart; individual-row nonvanishing without testing ties; support from
integrality; generic-rank or finite-sample emptiness; saturation by a free
coefficient; discarding the seven negative Jacobian rows after (4).
CHECK: `check_u3_h5_residual_23.py`, generic symbolic row hashes against H5,
independent source derivatives/Newton roots, all finite identities below,
and hostile controls. No Groebner basis, msolve, or numerical emptiness test.

## 1. Input and scope of the result

Notation is H5's, unchanged. Put B=u(u-lambda)^5, e=-4c^3, and

    F = sum_(i=-6)^12 f_i(u) v^i,   f_12=B^6, f_-6=e^6.

Every f_i is polynomial, with u-exponents between max(0,ceil(i/2)) and
12+2i. Both prescribed faces are retained. In particular
f_11 is in u^6 C[u], has degree 34 and leading coefficient -36c.
For G the ranges are -9<=i<=18 and max(0,ceil(i/2))<=a<=18+2i.
Let T_k and N_k be exactly H5's nonnegative-infinity and negative-zero
projections of F^(k/6), respectively. Start from its delivered expression

    G = sum_(k=0)^9 A_k T_k + sum_(k=1)^9 C_k N_k,
    A_9=C_9=1, A_0,...,A_8,C_1,...,C_8 in C.                  (1)

The 18 remaining identities are

    R_t := sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')
           + kappa*[t=0] = 0,            -7<=t<=10.          (2)

No equation or positive-end membership condition is removed from the problem.
The results below eliminate 21 of the 270 F coordinates: sixteen by a
linear divisibility condition and five by triangular unit-linear equations.
This is not a dimension claim for the solution set, or an emptiness proof.

## 2. Five coupled resonances and the exact sourced coefficient

All expansions in this section are at v=infinity over C(u). Define
S_0=sum_(k=0)^9 A_k F^(k/6), so H=G-S_0 has only negative powers.
If its first unmatched coefficient is h_l v^-l, the coefficient of
v^(11-l) in J(F,H) is exactly

    -l (B^6)' h_l -12 B^6 h_l'.                             (3)

Indeed every other term has strictly lower v-degree. The homogeneous
solutions are h_l=D B^(-l/2). A nonzero rational solution requires l even:
its order at the simple zero u=0 of B would otherwise be a half-integer.
For l=2i, subtracting D_i F^(-i/6) from H removes precisely that leading term.
Thus the ten rows R_10,...,R_1 are equivalent to the existence of five
uniquely determined constants D_1,...,D_5 for which

    S = S_0 + sum_(i=1)^5 D_i F^(-i/6),
    [v^-l]S = g_-l                  (1<=l<=10),  g_-10=0.   (4)

Conversely (4) makes H=O(v^-11), which kills those ten rows. This is a
coupling, not permission to choose the two ends independently: g_-l is
computed from the SAME F by the N_k in (1). Successively,
D_i=B^i[v^(-2i)](G-S_0-sum_(a<i)D_a F^(-a/6)) must be constant.
In particular [v^-1]S_0=g_-1 is an actual rational regularity constraint.
Every zero D_i and all eight original C_k are retained.

Set N=2u(u-lambda)(2u-3lambda)/(3lambda^2). Direct differentiation gives
N'-(B'/2B)N=1. For l=11, R_0 says (3)=-kappa. Its unique rational solution
is h_11=kappa*N/(12B^6); uniqueness again uses the odd homogeneous exponent.
Since G has no v^-11 term, every solution must satisfy the exact equality

    [v^-11]S = -kappa*N/(12B^6).                            (5)

The right side has pole orders exactly 5 at u=0 and 29 at u=lambda.
For h_11 (with the opposite sign), the corresponding leading coefficients
are kappa/(6lambda^30) and -kappa/(18lambda^6), both nonzero. Its degree at
infinity is -33. Equations R_-1,...,R_-7 remain mandatory; (4)--(5) are only
a prefix reduction. The first H5 primitive survives, rather than contradicts,
this computation: (N/sqrt(B))'=1/sqrt(B).

## 3. First divisibility cut: order at least fifteen

Write delta=u-lambda and nu=ord_delta, the VANISHING order (nu(0)=infinity).
Let k=nu(f_11). In [v^-1]F^(h/6), 1<=h<=9, each binomial monomial has
indices r_1+...+r_q=2h+1 and equals a constant times

    B^(h-6q) product_a f_(12-r_a).

Its order is at least 5h-30q+k*#{a:r_a=1}. If k<15 the unique least-order
term, across every retained mode, is the top h=9 term with nineteen ones:

    binomial(3/2,19) f_11^19/B^105,  order 19k-525 < 0.      (6)

To prove uniqueness, replacing r ones by one part r>=2 increases the
lower bound by 30(r-1)-rk >= 30-2k > 0. All-ones terms of lower mode h
have larger order by (9-h)(55-2k)>0. Zero binomial coefficients or zero
mode constants only remove competitors. The coefficient in (6) is nonzero.
But [v^-1]S_0=g_-1 is polynomial. Hence k>=15, with no genericity assumption.
Consequently M=B^3 and b=f_11/(2M) are polynomial, b in u^3 C[u], deg b<=16.
The next section excludes exactly the case b(lambda)!=0, that is k=15.

## 4. Equality-order exclusion of the unit-b stratum

Work in R=C[[delta]], where M=delta^15 times a unit. This is a necessary
local test, not a descent assertion. Here (0) means delta=0, not u=0.
Suppose b is a unit. Every coefficient
of F and of g_-1,...,g_-9 is in R; (4) gives the same regularity for all
s_-l=[v^-l]S, 1<=l<=10. We keep (5) as the nonzero forcing.
All finite Laurent polynomials introduced below have coefficients in R;
their negative v-powers are allowed, and F=A^2+E remains an exact identity.

### 4.1. The first tied face must be square

Substitute v=delta^-15 z. The least delta-order of F is -150, with face

    M_0^2 z^12(1+alpha/z+eta/z^2),
    M_0=[delta^15]M, alpha=2b(0)/M_0 != 0, eta=f_10(0)/M_0^2.

All lower v-rows have strictly larger order. The top F^(3/2) mode is the
unique possible contribution of order -225 to S; every other mode is later.
Regularity of s_-9,s_-10 forces c_27=c_28=0 for the coefficients c_j of
(1+alpha*t+eta*t^2)^(3/2). Differentiating this defining power gives

    j c_j = alpha(5/2-j)c_(j-1) + eta(5-j)c_(j-2).          (7)

If eta!=0, the two zeros descend through j=28,...,6 to c_4=0. Direct
expansion gives c_4=3(alpha^2-4eta)^2/128. If eta=0, c_27 is a nonzero
multiple of alpha^27, impossible. Thus eta=alpha^2/4 and f_10(0)=b(0)^2.
Take A=Mv^6+bv^5 and E=F-A^2: deg_v E<=10 and nu(E_10)>=1.

### 4.2. A local cascade retaining every fractional mode

Inductively suppose deg_v E<=j, 1<=j<=10, and A is a finite Laurent
polynomial in R[v,v^-1] with the same two highest coefficients M,b. If
E_j=0 there is nothing to divide. Otherwise put r=nu(E_j). Suppose r<15
(and r>=1 when j=10). At the same scaling, E has the single leading
monomial delta^(r-15j)*epsilon*z^j, epsilon!=0, while A has face

    delta^-75 a(z),  a(z)=M_0 z^6(1+beta/z), beta=b(0)/M_0 != 0.

The relative order of E/A^2 is 150-15j+r>0. Thus binomial expansion is
legitimate for computing the first local coefficient at each fixed v-power.
Terms A^3+(3/2)AE+A_6 F+A_3 A+A_0 already have regular coefficients.
The first potentially polar top correction is (3/8)E^2/A, of order

    W=75-30j+2r <= 73,

with face a nonzero scalar times z^(2j-6)/(1+beta/z). Later binomial terms
have strictly larger order. The correction from A_3 F^(1/2) is later by
15j-r>0. The modes F^(-1/2), F^(-2/3), F^(-5/6) have orders 75,100,125,
so they cannot cancel this term. The only other possible leading competitors
are a_k F^(k/6), k in {8,7,5,4,2,1,-1,-2}, with distinct orders -25k;
here a_k=A_k for positive k and a_-i=D_i. Their leading faces are a(z)^(k/3).

Use BOTH v^-9 and v^-10. A unique least-order term has a nonzero coefficient
there and cannot be regular: its coefficient orders are W-135,W-150, or
smaller. In a tie between the main correction and one mode, the ratios
of the two consecutive coefficients (second divided by first) are

    -beta,       beta*((k/3)-(2k+9))/(2k+10).

They coincide only for k=-3, which is not a competitor. Each first
coefficient is nonzero. The two-by-two determinant therefore excludes a
tie as well. Explicitly the possible ties (j,r,k) are (9,10,7), (7,5,5),
(4,10,1), (2,5,-1), and each determinant is a nonzero scalar times a power
of beta. This argument uses the least order among NONZERO modes, so no
zero-coefficient stratum is lost and no lower mode is silently discarded.

We conclude nu(E_j)>=15. Replace A by A+(E_j/(2M))v^(j-6) and E by F-A^2.
The added coefficient is in R, the v^j term cancels, and all new terms
have smaller v-degree. The two leading terms of A are unchanged. Repeat
j=10,...,1. This yields A with v-powers -5,...,6, and deg_v E<=0.
Now every top or square-root remainder has local order at least 75.
A largest remaining k in {8,7,5,4,2,1,-1,-2} would have a nonzero leading
v^-9 coefficient at order -25k<75. Hence all those constants vanish IN
THIS STRATUM. This is not a statement about the higher-vanishing strata.

### 4.3. The final equality coefficient cannot have pole order twenty-nine

Through v^-11 the surviving expression is

    S = F^(3/2)+A_6 F+L F^(1/2)+A_0
        +D_3 F^(-1/2)+D_4 F^(-2/3)+D_5 F^(-5/6).           (8)

A lawful constant translation F -> F-E_0(0) makes E_0 divisible by delta.
It preserves both faces, support, J, M, b, and A through v^-5. Re-expanding
(8) changes only its displayed constants through v^-11; new indices below
-5 start at v^-12 or later. Thus the same expression and (5) still apply.
Write E_-r=[v^-r]E. Modulo R, the v^-6 coefficient of (8) is

    (D_3 + L E_0/2 + 3E_0^2/8)/M.

Since nu(E_0)>=1, regularity first forces D_3=0. If L!=0, it then forces
nu(E_0)>=15. If L=0 it first forces nu(E_0)>=8; when 8<=r=nu(E_0)<15,
the v^-7 coefficient has the unique dominant term -3bE_0^2/(8M^2),
whose order 2r-30 is smaller than the cross-term order >=r-15.
D_4 and D_5 have not started yet. This also forces nu(E_0)>=15.
Add (E_0/(2M))v^-6 to A, retaining regular coefficients and deg_v E<=-1.

If L!=0, the v^-7 coefficient now forces nu(E_-1)>=15; absorb that term
into A. At v^-8 the term D_4/B^4 has pole 20, whereas L E_-2/(2M) has
pole at most 15 and the quadratic correction starts at v^-10. Thus D_4=0,
then nu(E_-2)>=15. Absorb it; v^-9 similarly gives nu(E_-3)>=15.
After absorption, v^-10 forces D_5=0 (pole 25 versus at most 15), then
nu(E_-4)>=15. Absorb once more. Now deg_v E<=-5, and the only potentially
polar term at v^-11 is L E_-5/(2M), of pole at most 15. This contradicts (5).

If L=0, v^-8 first forces D_4=0 (pole 20 versus at most 15), then
nu(E_-1)>=8. At v^-9 the same dominant-square versus cross-term comparison
forces nu(E_-1)>=15. Absorb it, leaving deg_v E<=-2. At v^-10 one gets
D_5=0 (pole 25 versus at most 15) and nu(E_-2)>=8. At v^-11 the potentially
polar contribution is exactly

    (3/8)(2E_-2 E_-3/M - b E_-2^2/M^2),                    (9)

with pole at most max(7,14)=14, again contradicting (5).
Every absorption is the exact identity E=F-A^2; deeper negative E rows
are retained. Cubic and later corrections start below the cited v-rows.
The inequalities include E_i=0, and the split L=0 / L!=0 is exhaustive.
This completes the order-15-stratum exclusion. Together with section 3,

    (u-lambda)^16 divides f_11                              (10)

for every solution with kappa!=0. In particular f_11=u^6(u-lambda)^16 H(u),
deg H=12 and leading coefficient -36c: twelve, rather than twenty-eight,
free coefficients remain in this row. No global quadratic collapse is used.

## 5. Six source periods, of which five are new constraints

The complete H5 pairing gives I_-h'=kappa*Phi_h for 1<=h<=6, where
Phi_h=Res_v F^(h/12) lies in E=C(u,sqrt B). Its poles as a differential
Phi_h du can occur only above 0,lambda,infinity. A binomial term of depth
h+1 has order at u=0 at least h/2-sum floor(r_a/2), hence at least 0 for
even h and -1/2 for odd h. Thus the differential is regular there.
For odd h the differential has even powers in the local coordinate
sqrt(u-lambda), and therefore no residue at that branch point either.
For even h it is rational in u and its only possible finite residue is at
lambda; that residue is the negative of the residue at infinity.

The coefficient cover is rational: t^2=u/(u-lambda) gives u=lambda*t^2/(t^2-1).
Its two points over infinity are unramified. For odd h their residues are
opposite; for even h their vanishing is equivalent to the residue in u.
On this rational curve a rational differential has a rational primitive iff
all residues vanish: partial fractions integrate every term except a simple
pole, and a rational derivative has no simple-pole term. Consequently

    Phi_h has a primitive in E iff P_h:=[u^-1]Phi_h=0,       (11)

where sqrt B=u^3(1-lambda/u)^(5/2) fixes the infinity branch. Since kappa
is nonzero, (11) supplies necessary conditions for the actual moments.

For explicit finite formulas set epsilon=1/u, z=(u^2 v)^-1 and

    F=u^12 z^-12 U(z,epsilon),  U=sum b_(r,d) z^r epsilon^d,
    b_(r,d)=[u^(36-2r-d)]f_(12-r),
    [z^0]U=(1-lambda*epsilon)^30,
    U(z,0)=(1-6cz+9c^2z^2-4c^3z^3)^6.

The exponent substitution gives Phi_h=u^(h-2)[z^(h+1)]U^(h/12), hence

    P_h=[z^(h+1) epsilon^(h-1)]U^(h/12).                   (12)

P_1 vanishes identically: its coefficient is [z^2](1-cz)sqrt(1-4cz)=0.
For 2<=h<=6, (12) has coefficient exactly h/12 on b_(h+1,h-1). No other
term can contain that variable: its z-degree and epsilon-degree already
exhaust the requested coefficient. Higher r never occurs. These are five
triangular unit-linear pivots, respectively on

    [u^29]f_9, [u^26]f_8, [u^23]f_7, [u^20]f_6, [u^17]f_5. (13)

Each is an unfixed interior coefficient, disjoint from the f_11 cut.
For example, direct expansion of F^(1/6) gives

    Phi_2 = f_9/(6B^5)-5f_11 f_10/(36B^11)+55f_11^3/(1296B^17),
    6P_2=b_(3,1)+30c b_(2,1)+495c^2 b_(1,1)-178800c^3lambda. (14)

Here the leading polar coefficients of f_11,f_10,f_9 are -36c,594c^2,-5964c^3.
This proves (14) by taking the next infinity coefficient. The checker
constructs all five polynomials by partitions and independently by a
source-defined bivariate binomial expansion. The degree bounds make both
computations finite. Conditions (11)--(14) do NOT replace the moment rows.

## 6. Exact replay and provenance

The checker passes 241 checks in 29.95 s (SymPy 1.14.0), with a 55-second
deadline. Its generic builder compares all 18 symbolic row bases before
specialization, using independent f_i,f_i',B,e,B' and the fixed extremal
coefficients B^6,e^6. Partition powers and H5's recurrence agree coefficient
by coefficient; full Jacobian rows agree and all outside rows vanish.
The canonical per-row SHA256 manifest is `GENERIC_HASHES` in the checker;
172248 exact Laurent monomials occur across these row bases. Substituting
any of the 270 supported coefficient choices preserves these identities.

Independent Newton sixth roots and direct ORIGINAL source derivatives also
replay both H5 fixtures, a new unit-b composition, and distinct endpoint
constants. The local cascade, four tied determinants, source poles, all five
period pivots and explicit formula (14) have definition-based oracles.
These checks verify the stated identities, not emptiness of the full system.
The unchanged H5 checker separately passes its 51 blocks in 14.21 s.
Frozen new checker SHA256:
`66d389f0d5bafc07b430202e042aa7e097603108a8667f3c962c2ec693dacb68`.

Pinned H5 checker Git blob: `b6eab71399588b91c1b7bd162d17028bd0ce9331`;
it was first read on the H5 worker branch and then found integrated on chris
with the SAME bytes. The reviewed H5 note has blob
`3289c144175cde19ed4f0e28e45650a350f3755e`. The polynomial comparison inputs
are `uniform-two-n-emptiness-author-proof.md` sections 5--6 and
`h2ii-general-m-endgame-opus-20260914.md` sections 4--6; their collapse is
not imported. The equality-family note and cascade how-to were read, but no
polynomial-chart cascade certificate is treated as a Laurent certificate.
Shell cloning failed DNS. Reads and the single two-file worker commit use
the GitHub connector; the repository-wide gate was not run. No existing
note, checker, dashboard or graph is edited. No status promotion is made.
Prediction differences: none of the executed exact checks contradicted a
recorded prediction. The stricter cut (10) was a new, separately tested
prediction after the initial fifteen-fold cut, not an inferred full solution.

## 7. Why the next stratum is not covered

If nu(f_11)>=16, b is no longer a unit and the two-row determinant argument
at weight 15 no longer applies. A concrete local algebra control is

    A=delta^15 v^6+delta v^5, E=delta^14 v^10+v^9,
    E/A=delta^-1 v^4,
    E^2/A=delta^13 v^14+delta^-1 v^13.

Thus a polar square-root coefficient need not produce a negative-v tail
in the first nonlinear correction. This control FAILS positive-end
regularity and is neither an H5 solution nor a Keller counterexample.
It refutes only an unconditional extension of the tail nonvanishing step;
any next proof must use the full support and further coupled cancellations.

## First gap

**OPEN:** decide the nonunit-b strata nu_lambda(f_11)=16,...,28 with the
five periods (12), all constants in (1), all 18 rows (2), and the entire
positive-end support. The first unsupported extension is that these data
force a local root/mode normal form whose v^-11 coefficient has pole less
than 29 when b(lambda)=0. Sections 4.2--4.3 establish that bound only when
b is a unit. Neither a complete certificate nor a solution was obtained.

## Controls

The new full-face control A=x^3(xy^2-1)^15+
[y(x^2y^3-1)^2(x^2y^3-4)]^3-x^18y^30, F=A^2+1, G=A^3 has J=0 and
f_11=-36u^19(u-1)^15. It passes both endpoints and the coupled homogeneous
rows; only the NONZERO source in (5) excludes its order-15 pattern.
The two original H5 fixtures retain their zero/nonconstant Jacobians.
The completion f+alpha*w lacks descent; no support condition is removed.
Max's finite-row family violates the fixed top form used in section 3.
The near-Keller (32,48) and extreme-row controls have the recorded nonzero
J_11 and row-2 defects; an injective chart substitution cannot erase them.
Those four historical scripts were not replayed and are not d=6 fixtures.
The automorphisms P=x+y^n,Q=y+P^2, n=2,3, have chart J=-1 and are checked,
not excluded because of Laurent poles; they lack the prescribed faces.
The Abhyankar control has J(C,D)=C, verified directly. The square step here
uses the actual noninteger ratio 3/2 from the top mode, the full fixed face,
and the matched Jacobian rows; the strict cut uses kappa!=0 essentially.
No perfect-power assertion is made from a leading coefficient alone.
