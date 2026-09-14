# R3-H5: the order-16 stratum and a regular-multiplier endgame

14 September 2026. GPT-6 Astra Pro. **OPEN: the complete decision.**
**AUTHOR PROOF, unreviewed:** every solution of the specified marked system
has `(u-lambda)^17 | f_11`. A local multiplier criterion is also proved below.
No complete emptiness certificate, solution, or status promotion is claimed.
Branch base: `chris@00bccfb3d283f8450b05c0f2bdab99510fd2cc56`.

## Working packet

TERMINAL CLAIM: decide H5 (12)-(13) at (m,n)=(2,3), d=6, with the ENTIRE
positive-end support, both faces, every coefficient stratum, and
c*lambda*kappa != 0; a full certificate or a full supported solution.
ESTABLISHED: H5 sections 1-5 at the integrated fixed-case scope; U3 sections
2-5 with the review `controller-uniform/reviews/u3-astra-opusreview.md`.
The support and both faces, including the p=4m -> 6m rescaling of the
Type-II source input, are explicit hypotheses here, not a coverage theorem.
FIRST GAP: the b-orders 2,...,13, equivalently f_11 orders 17,...,28;
producing the local root and mode hypotheses of section 3 there is open.
FALSIFIER: a full supported solution; a missed least-weight competitor;
a discarded zero coefficient, negative row, or sixth-root mode.
FORBIDDEN INFERENCES: generic saturation by b; polynomial-only moments;
local regularity as global descent; a polynomial first correction as root
regularity; fixed-case computation as universal proof; timeout as emptiness.
CHECK: `check_r3_h5_decide_23_gpt_6_astra_pro.py`, standalone SymPy, exact
18-row rebuild, independent root/derivative oracles, local certificates,
all b-stratum composition controls; no Groebner computation.

## 1. The unchanged system and the sourced prefix

Here H5 means `h5-laurent-d6-gpt-6-astra-pro-20260914.md`; U3 means
`u3-h5-residual-23-gpt-6-astra-pro-20260914.md`. Start from H5 (12)-(13),
not a new truncation. The source supports and prescribed faces are

    E_h={(a,b)>=0: 2a-b<=6h, 2b-3a<=6h}, h=2,3;
    [x^3(xy^2-lambda)^15]^h,
    [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h).

Under x=u*v^2, y=v^-1 the exact marked coefficient ranges are

    -3h<=j<=6h, max(0,ceil(j/2))<=a<=6h+2j.                (1)

Indeed j=2a-b and b=2a-j recover the original nonnegative exponents
and both half-planes. The chart determinant is -1. Set

    B=u(u-lambda)^5, e=-4c^3, M=B^3,
    F=sum_(j=-6)^12 f_j(u)v^j, f_12=B^6, f_-6=e^6.

For T_k=[F^(k/6)]_(v>=0 at infinity) and
N_k=[F^(k/6)]_(v<0 at zero), the delivered expression is

    G=sum_(k=0)^9 A_k T_k + sum_(k=1)^9 C_k N_k,
    A_9=C_9=1.                                           (2)

All 17 other constants are independent. The positive rows of the WHOLE
sum must satisfy (1) and both faces. The residual identities remain

    R_t=sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')+kappa*[t=0]=0,
                  -7<=t<=10.                            (3)

H5 sections 2-5 prove this equivalence at the fixed scope; its rejected
all-n minor extrapolation is not used. Nothing below deletes R_-7,...,R_-1.

For completeness, rederive U3's load-bearing prefix. Put
S_0=sum A_k F^(k/6). If h_l v^-l is the first unmatched term of G-S_0,
the first bracket coefficient is

    -l(B^6)'h_l-12 B^6 h_l', in row 11-l.                 (4)

This follows by differentiating the two leading monomials; every other
product has lower v-degree. The homogeneous solutions are D B^(-l/2).
The simple zero of B at 0 rules out nonzero rational solutions for odd l;
for even l subtraction of D F^(-l/12) removes that leading coefficient.
Thus the ten homogeneous rows give five constants D_1,...,D_5 and

    S=S_0+sum_(i=1)^5 D_i F^(-i/6),
    [v^-l]S=g_-l (1<=l<=10), g_-10=0.                    (5)

The two endpoints still come from the SAME F. In particular all
coefficients of S of exponent >=-10 are regular at u=lambda, including
the positive ones by the marked membership condition. No rational mode
has been discarded on grounds that its constant might vanish.

Set N=2u(u-lambda)(2u-3lambda)/(3lambda^2). Differentiation gives
N'-(B'/2B)N=1. Equation (4) at l=11 has unique rational solution
h_11=kappa*N/(12B^6), so

    s_-11:=[v^-11]S=-kappa*N/(12B^6).                     (6)

The pole orders of s_-11 are 5 at 0 and 29 at lambda. With
delta=u-lambda and R=C[[delta]], its leading coefficient at lambda is
kappa/(18lambda^6). Consequently M*s_-11 has the nonzero leading term

    kappa/(18lambda^3) * delta^-14.                      (7)

All series below are formal expansions at v=infinity. Local regularity
means coefficient membership in R, never original polynomial descent.

## 2. Exhaustive b strata and the first cut

Let nu=ord_delta, with nu(0)=infinity. The faces and (1) give
f_11 in u^6 C[u], degree 34, leading coefficient -36c. If k=nu(f_11)<15,
the unique least-order term in [v^-1]S_0 is

    binomial(3/2,19) f_11^19/B^105, order 19k-525<0.       (8)

Here a binomial monomial in F^(h/6) corresponds to a partition of 2h+1.
Replacing r ones by one part r>=2 increases its lower order bound by
30(r-1)-rk>0. The all-ones term of mode h<9 has excess
(9-h)(55-2k)>0. The coefficient in (8) is nonzero; zero mode constants
only remove competitors. This proves k>=15 from the regular s_-1.

It follows that b=f_11/(2M) is polynomial, divisible by u^3, with degree
16 and leading coefficient -18c. Thus b is not the zero polynomial and

    q:=nu(b) in {0,...,13}, nu(f_11)=15+q.                (9)

This is an exhaustive stratification, not a saturation. Section 4 excludes
q=0 and q=1. The exact remaining strata q=2,...,13 are retained.

## 3. A regular-multiplier endgame criterion

Suppose a solution has H in R[v,v^-1] with highest term Mv^6, such that
E=F-H^2 has v-degree d<=2. Suppose also that the coefficients of modes

    K={8,7,5,4,2,1,-1,-2}                                (10)

in S vanish. These hypotheses will be PRODUCED in section 4 only for
q=0,1. Under them, with L=A_3,

    S=F^(3/2)+A_6 F+L F^(1/2)+A_0
                +D_3 F^(-1/2)+D_4 F^(-2/3)+D_5 F^(-5/6).

Multiplication by H and the defining binomial expansions give, through
v^-5 inclusive,

    H S=H^4+(3/2)H^2 E+(3/8)E^2+A_6 H F
         +L H^2+(L/2)E+A_0 H+D_3
         +D_4 H^(-1/3)+D_5 H^(-2/3)+O(v^-6).             (11)

This is a degree identity: the first omitted top term is E^3/H^2 with
degree <=3d-12<=-6; the square-root error E^2/H^2 has degree <=2d-12;
the D_3 error starts at E/H^2 of degree <=d-12. The corrections to the
two remaining fractional modes start still below v^-5. Negative powers
in H cause no problem, since its highest power is six.

All displayed terms except the last two fractional modes are regular.
At v^-2, the left side uses S only down to v^-8, hence is regular, whereas
the last terms contribute exactly D_4/B. Since B has order five, D_4=0.
At v^-4 the left side uses S down to v^-10; the remaining fractional term
is D_5/B^2, so D_5=0. At v^-5 the left side is M*s_-11 plus regular terms:
only the highest term of H can encounter s_-11. The right side is regular.
This contradicts (7). This criterion needs no translation of F, no division
by L, and no assumption that b is a unit.

## 4. Producing the criterion for q=0 and q=1

Put omega=15-q and T=6omega-15; (omega,T) is (15,75) or (14,69).
Substitute v=delta^-omega z. A monomial delta^a v^i has weight a-omega*i.
Faces below are Laurent series in 1/z with bounded below delta weight;
all uses of the binomial expansion have strictly positive relative error
weight. A coefficient of z^-l at weight W has delta order W-omega*l.

### 4.1. Initial square faces

For q=0 the leading face of F, at weight -2T, is a nonzero scalar times
z^12(1+alpha/z+eta/z^2), with alpha!=0. The unique leading contribution
to S is its 3/2 power. Regularity at v^-9 and v^-10 forces c_27=c_28=0
for (1+alpha*t+eta*t^2)^(3/2)=sum c_j t^j. Differentiating gives

    j c_j=alpha(5/2-j)c_(j-1)+eta(5-j)c_(j-2).            (12)

If eta=0, c_27=binomial(3/2,27)alpha^27!=0. Otherwise the two zeros
descend via j=28,...,6 to c_4=3(alpha^2-4eta)^2/128=0. Thus eta=alpha^2/4.
For H=Mv^6+bv^5 and E=F-H^2, deg_v E<=10 and nu(E_10)>=1.

For q=1, first suppose nu(f_10)=0 or 1. At weight omega=15 or 29/2,
respectively, the face is z^12(1+eta/z^2) with eta!=0; its c_28 is
binomial(3/2,14)eta^14!=0. All lower modes have strictly larger weight,
so s_-10 cannot be regular. Thus nu(f_10)>=2. At omega=14 the same
quadratic-face argument (12) applies, now giving nu(E_10)>=3.

In both cases H has face delta^-T h(z),

    h(z)=M_0 z^6(1+beta/z), beta!=0, M_0=[delta^15]M.

### 4.2. Monomial steps, including every fractional-mode tie

Inductively H is regular with this face and E=F-H^2 is regular of degree
<=j, 1<=j<=10. If E_j=0 skip it. Otherwise let r=nu(E_j)<omega.
For j=10 the initial cut says r>=2q+1. The E-face is the single monomial
epsilon*z^j, and its relative weight in E/H^2 is
2T+r-omega*j>0. Subtract the regular Laurent polynomial
H^3+(3/2)HE+A_6 F+A_3 H+A_0 from S. Its first top correction is

    (3/8) E^2/H, weight W=T-2omega*j+2r<T,                (13)

with face a nonzero scalar times z^(2j-6)/(1+beta/z). Later top binomial
terms are strictly later. The linear A_3 correction is later by
omega*j-r>0. The D_3,D_4,D_5 leading weights are T,4T/3,5T/3, all later.
The only other possible minimum faces are modes k in K, of distinct
weights -Tk/3 and faces proportional to h(z)^(k/3).

A correction of a nonzero mode cannot realise the minimum: its own
nonzero leading face occurs at strictly smaller weight. This explicitly
supplies the step requested in the U3 review, including at all ties.
At v^-9 and v^-10 every minimum under consideration has negative delta
order. The two main-correction coefficients have ratio -beta. A mode's
ratio is beta*(k/3-(2k+9))/(2k+10). Its first coefficient is nonzero,
as is the main one's. These ratios coincide only for k=-3, not in K.
Thus a unique minimum is impossible and a tie is impossible by the
nonzero two-row determinant. The full list of ties (j,r,k) is

    q=0: (2,5,-1), (4,10,1), (7,5,5), (9,10,7);
    q=1: (2,5,-1), (4,10,1), (7,6,5), (9,11,7).

No other constants are divided by: choose the minimum among NONZERO
modes, so every zero-constant stratum is included. We conclude r>=omega.
For q=0 this gives nu(E_j)>=15: replace H by
H+(E_j/(2M))v^(j-6), retain E=F-H^2 exactly, and descend in j. The added
coefficient is regular, the new errors have degree <j, and H's face is
unchanged. After j=10,...,1, E has degree <=0.

### 4.3. The nonunit boundary r=14, using positive-row regularity

For q=1 and j=10,...,2 it remains to exclude r=14. Its E-face is

e(z)=epsilon*z^j+eta*z^(j-1), epsilon!=0; lower terms are strictly later.
The main correction now has weight W=97-28j<T. This does not equal
any -23k, k in K. Other corrections are later as above. Ignoring the
nonzero common factor M_0, ordinary polynomial division gives

    e(z)^2/(z^6+beta*z^5)
      =epsilon^2*z^(2j-6)+(2epsilon*eta-beta*epsilon^2)*z^(2j-7)
        +(eta-beta*epsilon)^2*z^(2j-7)/(z+beta).           (14)

Unless eta=beta*epsilon its two negative tail coefficients are nonzero,
contradicting regularity at v^-9,-10. If eta=beta*epsilon, the tail
vanishes BUT the coefficient beta*epsilon^2 at exponent 2j-7 is nonzero.
Its delta order is W+14(2j-7)=-1. The exponent ranges from -3 to 13,
entirely inside the regular band of S. Thus this possibility is excluded
by an actual positive/middle row, not by falsely asserting a negative tail.
If a different mode has smaller weight, its own negative coefficient
already gives the contradiction; the absence of ties makes this exhaustive.

Hence nu(E_j)>=15 and the same regular absorption works for j=10,...,2.
At j=1 the monomial step gives nu(E_1)>=14 (including E_1=0); leave this
row unabsorbed. Now deg_v E<=1 and its total weight is >=0.

### 4.4. Mode vanishing and the new cut

For q=0 also E has weight >=0. In both cases the remaining top nonlinear
and square-root errors have weight >=T. If any k in K remained nonzero,
its largest k would contribute the unique smaller weight -Tk/3<T, with
a nonzero v^-9 coefficient of negative delta order. Thus all modes in
K vanish in these two strata. Section 3 applies: E has degree <=0 for
q=0 and <=1 for q=1. Both strata are empty when kappa!=0. With (8),

    f_11=u^6(u-lambda)^17 H_11(u),
    deg H_11=11, leading coefficient -36c.               (15)

This proves the new necessary cut. It does not assert local root collapse
or mode vanishing for any remaining stratum.

## 5. Retained periods, controls on the next step, and universal scope

U3 section 5 and its reviewed hypotheses give the five additional periods.
Writing epsilon=1/u, z=(u^2v)^-1 and F=u^12 z^-12 U(z,epsilon), they are

    P_h=[z^(h+1)epsilon^(h-1)]U^(h/12)=0, h=2,...,6;
    [z^0]U=(1-lambda*epsilon)^30,
    U(z,0)=(1-6cz+9c^2z^2-4c^3z^3)^6.                    (16)

P_1 vanishes identically. Each P_h has the unit pivot h/12 on the
coefficient [u^(35-3h)]f_(11-h); these are [u^29]f_9 through [u^17]f_5.
The checker rebuilds these polynomials, including
6P_2=b_(3,1)+30c*b_(2,1)+495c^2*b_(1,1)-178800c^3*lambda.
They remain constraints, not substitutes for any of (3). Together with
(15), these eliminate 22 of 270 F coordinates, leaving 248 BEFORE other
equations; this is a coordinate count, not the dimension of a solution set.

Why the first-correction argument stops: at b-order two take the LOCAL
algebra control H=delta^15 v^6+delta^2 v^5, E=delta^14 v^10+delta v^9.
Then E/H=delta^-1 v^4 and E^2/H=delta^13 v^14+v^13 is entirely regular.
The next correction E^3/H^3=delta^-3 v^12 is polar. This is NOT a supported
solution and does not prove emptiness of the whole order-two stratum:
other coefficients and mode corrections at that order are still unfixed.
It refutes extending (14)'s first-correction contradiction without further
work. In contrast, replacing delta^2 by delta and the lower E coefficient
by 1 recovers U3's control, now caught by the polar v^13 coefficient.

Instances of the proposed universal mechanism: (4)-(6) are the complete
resonance subtraction and exact sourced coefficient; (12)-(14) are
leading-weight/tied-face pole cuts with all modes; (11) is an equality-order
multiplier test with explicit root/mode hypotheses. The numbers 6,9,11,
15,29, the two-row recurrence, these two strata, and the 18-row window are
specific to this fixed d=6 calibration. No H9/H10 theorem is imported or
proved; section 3 has no claimed producer on the rest of the atlas.

## 6. Replay and provenance

The final standalone checker passes 144 checks in 17.31 seconds, exit 0,
with a 55-second deadline (SymPy 1.14.0). Its endpoint recurrence and direct
Laurent derivatives rebuild all 19 generic projection bases; every one of
the 18 canonical row hashes equals U3's independently partition-built
manifest, with 172248 exact Laurent monomials. This is before substitution
of the 270 supported F coefficients, not a sample or rank claim. A changed
row is rejected. Independent Newton sixth roots recover actual source
controls, and all 17 endpoint constants are also exercised separately.
Face coefficients, tied determinants, the boundary division, multiplier
coefficients and all five period pivots have definition-based checks.

Inputs: H5 fixed-case review `controller-uniform/reviews/h5-astra.md`;
U3 worker `0f0b20a067ebb390bf33a6a02e6b863bb960a00d` (initial reads), then
its integrated note and Opus review on the base above. U3 note blob there
is `3c217de0d716c74b1f2ca10d6a731b6950eba419`; review blob
`6279e5d773ec06ddc66ff529f5feb69ad9aa5a4f`. The cascade how-to was read;
its polynomial-chart builder and certificates are not Laurent proofs.
The reviewer-requested mode-minimum detail is explicit in section 4.2;
the requested translated constants are unnecessary here because no
translation is made. The new subresults have NOT had independent review.
Checker SHA256: `258ea9cffb0800365bc0d152fbc4cb9a1fabafca1f7c3298438d8423ce7e0720`.

Prediction differences: no executed exact identity contradicted its stated
prediction. An initial expanded-source control implementation hit the run
cap; it was replaced by checking the individually differentiated factors,
not by removing strata. The final bounded replay above succeeded. The
new cut and multiplier criterion were separately predicted before testing.
Shell cloning failed DNS. Repository reads and the two-file worker commit
use the GitHub connector; the repository-wide gate was not run. No existing
file, dashboard, graph, or protected branch is modified by this worker.

## First gap

**OPEN:** decide q=2,...,13, i.e. nu_lambda(f_11)=17,...,28, with every
condition (1)-(3),(16) retained. The first unsupported implication is that
these data produce regular H with deg_v(F-H^2)<=2 and vanishing of the
modes (10), or an adequate replacement endgame. The first-correction
argument alone is insufficient, as the explicit q=2 control shows.
No full-system certificate or solution was obtained.

## Controls

For every q=0,...,13 the checker constructs, in ORIGINAL variables,

    U=xy^2-1, L=y(x^2y^3-1)^2(x^2y^3-4),
    H_q=x^3 U^15+L^3-x^18y^30
             -18x^(16-q)y^(27-2q)U^q+18x^16y^27,
    P=H_q^2+1, Q=H_q^3.

It verifies support, both faces, J=0, and
f_11=-36u^(19-q)(u-1)^(15+q). Thus all b strata really survive these
support/composition tests; only nonzero kappa in (6)-(7) excludes the two
proved strata. Four representatives also undergo independent Newton-root
and all-row residual replay. These are not kappa!=0 solutions.
The two local controls above distinguish a vanishing negative tail from
coefficient regularity. The Abhyankar control has J(C,D)=C, checked from
its source definition; the square step here uses the fixed face, the
actual 3/2 mode, matched Jacobian rows and regularity, not a leading
coefficient alone. The Laurent automorphisms P=x+y^n,Q=y+P^2, n=2,3,
have chart J=-1 and are not excluded for their poles; their faces differ.
Completion f+alpha*w lacks descent, which (1)-(2) keep; max's finite-row
family lacks the fixed top; the near-Keller (32,48) and extreme-row
controls retain their nonzero J_11 and row-2 defects under the injective
chart. Those four historical scripts were NOT rerun, and are not claimed
as d=6 fixtures. No control is called a Keller counterexample.
