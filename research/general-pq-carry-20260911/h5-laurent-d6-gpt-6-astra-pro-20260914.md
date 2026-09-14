# H5, d=6: two-ended Laurent reduction and the exact negative-block certificate

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/h5-astra.md`; the final verdict, which replaced an intermediate draft the controller had read first): FAIL as literally stated, on two sentences only, both scoped at integration: the all-n extrapolation "Generally the same counting gives rank (3n-1)^2 and 3n-1 constants" after the n=3 certificate (11), and section 6's "uniform in m,n" for (11), are fixed-case statements (n=3, m=2), not proved for general n; with that scope, and the explicit p = 4m -> 6m rescaling of the cited support input as a hypothesis, the polygon and chart dictionary, the cover Jacobian and Euler corrections, the high-row normal form over C(u) with all sixth-root modes, the negative-block induction with the 64-pivot certificate, the residual system (12)-(13) and the Laurent moment equivalence (15) over C(u, sqrt B), and the first-moment primitive (16) are PROVED HERE at that scope; the (2,3) decision is OPEN as the note states. Status after review: PROVED HERE (reduction), decision OPEN; next packet `packets/u3-h5-solve-23.md`.

14 September 2026. GPT-6 Astra Pro. **OPEN: the terminal (2,3) decision is
not obtained.** Sections 1--6 give author proofs of the reductions stated
there; they are not an emptiness certificate or a status promotion.
Base: `chris@d6a9a05e02595e3f8e7378105aa688781be3f752`.

## Working packet

TERMINAL CLAIM: the four obligations of `packets/h5-laurent-d6.md`, including
an exact decision of the complete (m,n)=(2,3), d=6 Laurent system, with
c, lambda, kappa nonzero. No unrestricted JC2 conclusion.
ESTABLISHED: the scoped Type II source polygon and polar face in
`alpha-greater-than-one-cover-chart-test.md`, sections 1, 2, 5 (replace
p=4m there by p=6m); the corrected d=6 right face in
`ggv-corner-tables-beyond-table-two.md`, "(3,5) face table" and its review
addenda; the symplectic map in `g2-delta2-higher-root-reduction.md`, section 6.
FIRST GAP: compatibility of the two endpoint expansions with the complete
middle Laurent rows and original polynomial support, not endpoint existence.
FALSIFIER: a full supported pair with J=-kappa, kappa nonzero; a missing
fractional mode or negative row; any division by an unspecified coefficient.
FORBIDDEN INFERENCES: Laurent regularity from integrality; polynomial-only
moment equivalence; square-root modes alone; generic rank as exact rank;
finite regression as universal proof; mod-p evidence or timeouts as emptiness.
CHECK: `check_h5_laurent_d6.py`, with source-defined coefficient equations,
an independent symbolic pivot minor, finite binomial/recurrence oracles,
direct source derivatives, and hostile controls. No Groebner computation.

Only the named packet and required input sections were read, plus the cited
`chart-system-two-three-certificate.md` for historical control defects.
The H4 orientation note named in the packet was unavailable at the pinned
commit (404); no result from it is used. `finite-moment-coordinates-all-m.md`
sections 1, 2, 4 and `external-uniform-finite-tail-and-toric-chart-reduction.md`
sections 2, 3, 5 motivate, but do not substitute for, the Laurent proofs below.

## 1. Complete support, both faces, and exact weighted equation

Let n>m>=2, gcd(m,n)=1, p=6m, q=6n. For h=m,n the source support is

    E_h={(a,b) in Z_{>=0}^2: 2a-b<=6h, 2b-3a<=6h}.             (1)

Its polygon has vertices (0,0),(3h,0),(18h,30h),(0,3h).
The prescribed faces are respectively

    [x^3(xy^2-lambda)^15]^h,
    [y(x^2y^3-c)^2(x^2y^3-4c)]^(3h).                          (2)

All other coefficients, including constants, remain arbitrary. The two
faces intersect only at the monic top vertex, so their prescriptions agree.
These are necessary scoped source inputs, not existence assertions.

Use u=xy^2, v=1/y, inverse x=uv^2, y=v^-1. A monomial maps by

    (a,b)->(i,j)=(a,2a-b), inverse (a,b)=(i,2i-j).              (3)

Injectivity proves exact original polynomial descent: i>=0 and j<=2i.
Together with (1), this is precisely

    -3h<=j<=6h,
    max(0,ceil(j/2))<=i<=6h+2j.                               (4)

For example, the bound i<=6h+2j is just 2b-3a<=6h. Conversely
(4) implies both original nonnegativities and both half-planes. Thus no
leading-form truncation or cancellation argument is hidden in (4).
Write F=P(uv^2,v^-1), G=Q(uv^2,v^-1), and set

    B=u(u-lambda)^5, e=-4c^3,
    L=v^-1(u^2v-c)^2(u^2v-4c).

Then f_(6m)=B^(3m), g_(6n)=B^(3n), and the entire polar faces are
L^(3m), L^(3n). In particular f_(-3m)=e^(3m), g_(-3n)=e^(3n)
are nonzero CONSTANTS in u. The chart determinant is -1, so J_uv=-kappa.
For F=sum f_i v^i, G=sum g_j v^j all equations are exactly

    sum_(i+j=t+1)(j f_i' g_j-i f_i g_j')=-kappa*[t=0].          (5)

The exponent sets (4) bound every row and every coefficient of (5).
Primes throughout denote d/du, except where another variable is stated.

Set a=3m, b=3n, U=v^a F, V=v^b G. Direct product differentiation gives

    v J(U,V)+a U V_u-b U_u V=-kappa v^(a+b+1).                (6)

These Euler terms must not be dropped. At (2,3), U,V have v-degrees
18,27 and the forcing is -kappa v^16. The cyclic-cover dictionary is
u=r/w, v=w^3; hence x=rw^5, y=w^-3. Its rows are -9h..15h, all exponents
satisfy i+j=0 mod 3, J_rw=-3kappa w, and its leading form is
[r^3(r-lambda w)^15]^h. Clearing cover poles with a=9m,b=9n gives
w J(U,V)+a U V_r-b U_r V=-3kappa w^(a+b+2).

## 2. High rows: retain sixth roots at (2,3), not just square roots

Work over K=C(u). Put s=6m, a=3m and select F^(1/a) at v=infinity
with leading term B v^2. Define

    T_k=[F^(k/a)]_(v>=0 at infinity), 0<=k<=3n.               (7)

These are finite polynomials in v OVER K; polynomiality in u is not
asserted. The omitted tail starts at v^-1, so differentiation shows
J(F,T_k) has v-degree at most s-2. This uses only the upper degree s
of F, and remains true when F has negative rows. Similarly J(F,G_-)
has degree at most s-2 for every negative Laurent polynomial G_-.

Conversely, the highest remaining term d(u)v^j of G_+ contributes

    j(B^a)'d-s B^a d'

to row s+j-1. Its vanishing gives d'/d=(j/2)B'/B when d!=0.
At the simple zero u=0 of B, the order of a rational d is j/2;
therefore j is even. All rational solutions are d=C B^(j/2): the
quotient has derivative zero. Subtract C T_(j/2) and descend in j.
This finite induction includes the constant term. It proves

    rows t>=6m-1 vanish iff
    G_+=sum_(k=0)^(3n) A_k T_k, A_(3n)=1, A_k in C.          (8)

The leading face fixes the top coefficient to one; every lower A_k,
including zero, is retained. The relevant gcd is

    gcd(6m,ord_0 B^(3m),ord_lambda B^(3m))=3m,

so the root denominator is 3m, not m. On the cover the top step is 5,
with the same denominator 3m. No use of gcd(m,n)=1 can erase these
actual rational kernels. At m=2, T_1 has v-degree 2; square-root-only
modes have degrees divisible by 6 and miss this kernel.

## 3. The negative block is exactly solvable for every fixed F

Select instead F^(1/a) at v=0 with leading term e/v, and set

    N_k=[F^(k/a)]_(v<0 at zero), 1<=k<=3n.                    (9)

Each N_k has lowest term e^k v^-k. Its omitted nonnegative series
has bracket with F of lowest possible degree -a-1. Thus all rows
below -a-1 of J(F,N_k) vanish. The same is true for J(F,G_+).

For the converse, let d(u)v^-k be the lowest remaining term of G_-.
The lowest bracket coefficient is a e^a d', in row -a-k-1.
If that row is below -a-1, d is constant. Subtract d/e^k times N_k
and ascend through the finitely many negative rows. This proves

    rows t<-3m-1 vanish iff
    G_-=N_(3n)+sum_(k=1)^(3n-1) C_k N_k, C_k in C.           (10)

This is a linear absorbing block for FIXED F, with all its homogeneous
constants displayed. It imposes no extra condition on F at this stage.

There is no hidden descent obstruction in (10). Indeed
F=e^a v^-a(1+sum_(ell=1)^(9m) h_ell(u)v^ell), with
h_ell polynomial and deg h_ell<=2ell by (4). Every coefficient of
its rational unit power at order ell has degree at most 2ell, by finite
binomial expansion; its only parameter denominators are powers of e.
Consequently [v^j]N_k has u-degree at most 2(j+k)<=6n+2j.
For j<0 the lower bound in (4) is zero. The highest u-degree at each
negative row of N_(3n) is obtained by taking the polar face alone, hence
is the prescribed coefficient of L^(3n). All lower N_k have strictly
smaller u-degree and do not change that face. Thus (10) obeys the entire
negative-row support and prescribed polar data for every allowed F.

### Exact symbolic rank certificate, including all coefficient strata

At n=3 the negative rows have 81 coefficient entries, nine fixed by the
polar face, leaving 72 unknowns. For ell=1,...,8, j=-9+ell, use as pivot
unknowns [u^i]g_j for i=1,...,2ell-1. Choose equations
[u^(i-1)v^(j-7)]J(F,G)=0 in this order. Terms involving the current or
higher unknown rows come only from f_-6=e^6; all other terms use already
lower g rows. Thus this 64 by 64 coefficient minor is lower triangular,
with diagonal 6 e^6 i and determinant

    (6e^6)^64 product_(ell=1)^8 (2ell-1)! != 0.              (11)

The checker independently extracts this minor from ORIGINAL source
monomial derivatives, rather than assuming the triangular formula.
The eight independent solutions N_1,...,N_8, with distinct bottom
exponents, and the particular solution N_9 prove that the full block
has rank EXACTLY 64. Equation (11) is valid for every c!=0 and every
retained F coefficient, not just a generic point or a modular sample.
Generally the same counting gives rank (3n-1)^2 and 3n-1 constants. [Scoped at integration, from the review: only n = 3 was certified by (11) here; the all-(m,n) pivot proof is section 6 of `u1-universal-laurent-r4-gpt-6-astra-pro-20260914.md` (reviewed), which closes this point.]

## 4. The complete finite residual system and explicit sizes

Combine (8) and (10):

    G(F,A,C)=sum_(k=0)^(3n) A_k T_k
              +N_(3n)+sum_(k=1)^(3n-1) C_k N_k.             (12)

Retain the following two sets of conditions:
(1) Every nonnegative row of (12) belongs to the polynomial space
specified by (4) for h=n, with every coefficient prescribed by EITHER
face (2) on these rows (not just the right face).
(2) All rows of (5) with

    -3m-1<=t<=6m-2                                           (13)

hold. There are exactly 9m Laurent row identities, independent of n.
Sections 2--3 prove both directions of this reduction. In particular,
(12) is not a recipe to manufacture a solution by choosing independent
tails: both endpoint expansions are computed from the SAME F.

Condition (1) is an actual rational-function membership test. Individual
T_k can have poles at u=0 or u=lambda; cancellation and the stated degree
bounds must be checked for the full sum. Clear denominators as rational
identities, not by deleting their zero loci or assuming generic parameters.
This condition is not replaced by Laurent membership or by integrality.

Everything in (12)--(13) uses finite arithmetic. After factoring the
leading term at either end, the normalized unit has degree at most 9m.
For T_k its power needs only coefficients through order 2k; for N_k only
through k-1. They can be computed by finite binomial expansion or the
recurrence from U H'=q U' H, q=k/(3m), in the corresponding unit variable.
No later unit coefficient can affect the indicated projection. Direct
bracketing of those projections then uses only the finite ranges (4).

For (2,3) the numbers are:

| Object | F | G |
|---|---:|---:|
| Original ordinary degree | 96 | 144 |
| Symplectic v rows | -6..12 | -9..18 |
| Cover w rows | -18..30 | -27..45 |
| All support entries | 319 | 694 |
| Free entries after both faces | 270 | 621 |

In general (4) has 72h^2+15h+1 entries, of which 9h^2 are negative;
the fixed face union has 24h+1 entries. Summing the interval lengths
in (4), or enumerating (1), proves these formulas. The raw (2,3)
source derivative encoding has 1844 coefficient slots, with 218608
nonzero bilinear monomial-derivative contributions before cancellations.
Its conservative v-row range -16..29 sharpens to -15..29 because both
bottom coefficients are constant. This is not the number of independent
equations after substituting the faces.

After both endpoints there are 270 F coefficients, nine A_0,...,A_8,
and eight C_1,...,C_8: 287 coordinates, or 290 including c,lambda,kappa,
BEFORE the remaining equations. This is a parameter count, not a dimension
claim. The remaining rows are all 18 identities t=-7,...,10. For an
entirely polynomial encoding, adjoin eta*c*lambda*kappa-1=0; no other
coefficient is saturated. The checker's RawSystem.equations() supplies
all original equations from the source derivative definition, and
chart_equations() supplies their exact symplectic images.

## 5. A complete Laurent moment system, not the polynomial-only subset

This section proves a uniform replacement for the moment wall. Let
E=C(u,sqrt(B)), s=6m, a=3m, and choose the formal powers at v=infinity.
For every integer j=-a,...,s-1 put

    I_j=Res_v(G F_v F^(-j/s)),
    Res_v=[v^-1] at infinity, without the geometric minus sign. (14)

These are elements of E, obtained from finitely many coefficients.
The product rule, valid also for Laurent F,G, gives

    d_u(G F_v F^q)-d_v(G F_u F^q)=-F^q J_uv(F,G).

A Laurent derivative has zero v^-1 coefficient. Therefore the desired
Jacobian implies I_j'=kappa Res_v F^(-j/s).
Conversely, after (8),(10), Q=J_uv(F,G)+kappa is supported in (13).
The j-th pairing Res_v F^(-j/s) Q is B^(-j/2) times the coefficient
of v^(j-1) in Q, plus terms from strictly higher v exponents, since
F^(-j/s)=B^(-j/2)v^-j(1+O(v^-1)). Its matrix on the monomial basis
v^(-a-1),...,v^(s-2) is triangular with nonzero diagonal B^(-j/2).
Thus all 9m pairings vanish iff Q=0. This proves the exact equivalence

    (13) iff I_j'=kappa Res_v F^(-j/s), -a<=j<=s-1.           (15)

It holds over E; descent to the original source still remains condition
(1) of section 4. Positive-index moments alone are insufficient:
Q=v^-1 is invisible to every j>0, but detected by j=0. At (2,3) all
18 moments j=-6,...,11 are needed for this complete pairing argument.

## 6. What survives of the m=2 mechanism, and what does not

The endpoint proofs, finite bounds, (11), and (15) are uniform in m,n.
The actual nonlinear compatibility and its coefficient sizes vary with
the pair. The audited alpha=1 theorem in
`uniform-two-n-emptiness-author-proof.md`, sections 4--6, first proves
quadratic spectral collapse and only then uses F=s^2+D and its residue
and pole-order suffix. No such collapse is proved here: in this chart
F,G have u-degrees 36,54 at (2,3), and top kernels have denominator six.
Consequently A linear, a quadratic completion, and the cubic M residue
argument cannot simply be copied from that theorem.

In fact the first sourced moment of (15) gives no residue contradiction:
I_1'=kappa/sqrt(B). On the quadratic coefficient cover put

    t^2=u/(u-lambda), u=lambda*t^2/(t^2-1),
    sqrt(B)=lambda^3*t/(t^2-1)^3.

Then direct differentiation yields

    du/sqrt(B)=d[2(t-t^3/3)/lambda^2].                       (16)

Equivalently, with N=2u(u-lambda)(2u-3lambda)/(3lambda^2),
N'-(B'/2B)N=1, so (N/sqrt(B))'=1/sqrt(B). In (14), I_1 changes sign
under sqrt(B)->-sqrt(B); its integration constant is therefore zero.
An actual solution must satisfy I_1=kappa N/sqrt(B). This is a concrete
necessary self-moment equation, not a construction of G or an emptiness
argument. It pinpoints why the tempting first-residue shortcut fails.

## 7. Exact replay and deviations from predictions

The standalone checker passed 51 blocks in 9.81 seconds with SymPy 1.14.0,
using exact arithmetic and a 55-second deadline. It checks the full source
support and derivative dictionary, symbolic pivot minor (11), Euler terms,
and two independent finite-root implementations. Two full-corner fixtures
are differentiated directly in the original source; all their G rows and
brackets are independently recovered at u=2,3 with exact first derivative
jets. Those evaluations are regression tests, not universal certificates;
sections 2--5 supply the universal proofs. Both a composition fixture and
a noncommuting fixture are included; neither has constant nonzero J.

The 18-moment pairing is independently built by finite binomial arithmetic.
Equation (16) and its polynomial numerator identity are checked symbolically.
No candidate Keller solution, emptiness certificate, Groebner basis, or
modular emptiness inference was produced. The repository-wide gate was not
run: shell cloning failed DNS, so inputs and the commit handoff use the
GitHub connector. The controller retains the integration gate and review.

Prediction deviations: the conservative raw lower row -16 is identically
zero, so the generated range begins at -15. The packet's shorthand F^(k/m)
requires correction to F^(k/(3m)) here, and polynomial-only moments require
replacement by the full Laurent interval. These corrections were predicted
before the corresponding checks and confirmed. No executed test contradicted
a recorded exact prediction. There was no prediction that a finite probe
would establish emptiness. The unavailable H4 orientation input was not used.

## First gap

OPEN: decide whether all 18 rational row identities (13), together with
positive-end polynomial support in section 4, can hold for the same 270
F coefficients and 17 endpoint constants when c*lambda*kappa!=0.
The negative block is eliminated exactly, but its connection to the top
resonances is not resolved. No complete certificate or solution is known
from this run. In particular the packet's terminal (2,3) decision is NOT
claimed, and neither quadratic collapse nor the alpha=1 pole suffix has
been established for this Laurent corner.

## Controls

The full-corner composition fixture has both faces, descent and poles,
but J=0; it survives both endpoint reductions, including the k=1 mode.
The noncommuting fixture has both faces and passes both endpoints, but its
explicit nonconstant Jacobian survives in the retained middle rows. These
show that endpoint absorption by itself is not residual emptiness.
The automorphisms P=x+y^n,Q=y+P^2 (n=2,3) are checked directly: their
Laurent transforms have J=-1, and are not excluded for having negative rows.
They do not satisfy the d=6 faces. The Abhyankar control is checked exactly:
J(x^2*y*(y+1)^3,x*y*(y+1))=x^2*y*(y+1)^3, not a nonzero constant.
No perfect-power conclusion is drawn from its leading coefficient.

The historical completion f+alpha*w lacks original descent; section 4 keeps
that condition. Max's finite-row family lacks the fixed leading form;
(1)--(4) are indispensable and no cutoff is applied outside them. The
(32,48) near-Keller and extreme-row controls have the recorded defects
J_11!=0 and row 2!=0, respectively; an injective monomial chart does not
erase a nonzero Jacobian defect. They are not d=6 supported fixtures.
Those four historical scripts were NOT replayed; only their recorded
failure mechanisms were classified against the present proof. The new
checker explicitly reports this limitation rather than claiming full
historical replay. No control is promoted to a counterexample.
