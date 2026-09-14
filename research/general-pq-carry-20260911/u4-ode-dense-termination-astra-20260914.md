# U4: dense high-row matches and the unresolved middle block

Reviewed 14 September (Claude Opus, independent, three oracle scripts, 74/74 identities reproduced from the definitions with sqrt 3 symbolic; log `controller-uniform/reviews/u4-astra-opusreview.md`): PASS as an OPEN-status record of author-level identities and exact non-solution controls (the d = 4, mu3 = 0 control also obstructed at rows 5 and 6); nothing advances the terminal claim, whose gap is correctly located: prove the middle residual R of (3) nonzero whenever b c != 0, uniformly in d, on the full high-row/initial-condition matching locus. Status: PROVED HERE at scope for the identities; B2 OPEN.

14 September 2026. Astra worker. **Status: OPEN (terminal claim).**
The identities and controls below are author results, not independently reviewed.
There is no all-degree exclusion, new fixed-degree exclusion, or B>20 claim.

```text
TERMINAL CLAIM: For every d>=2, every polynomial solution of the corrected
  GGV-normalized system (1) has mu0=0, including both mu3 branches.
ESTABLISHED: ggv-ode-all-d-astra-20260914.md Sections 1--4: the support
  condition, full-Laurent resonances, both formal origin germs, and the
  redundancy of the two ordinary residues. ggv-b16-ode-opus-20260914.md
  Sections 1--3: factorization, corrected IC, residue, polynomial cascade.
FIRST GAP: On the complete high-row/initial-condition matching locus,
  prove that the middle residual R of (3) is nonzero whenever bc!=0,
  uniformly in d. Neither a Laurent-weighted residue nor a universal
  finite-jet first integral of the unrestricted local ODE supplies this.
FALSIFIER: An actual polynomial solution of every row with bc!=0 refutes
  the target. A high-row match is not such a solution. The controls in
  Sections 2--3 refute excluding bc!=0 from high rows and IC alone.
FORBIDDEN INFERENCES: fixed d -> all d; high-row/IC matching -> formal
  matching to every order; local formal -> polynomial; residues at two
  ends -> independent constraints; no-go for a specified local identity
  -> no possible global argument; division by mu3; y-translation;
  printed third IC; equation-only emptiness; transfer to the literal chart.
CHECK: check_u4_ode_dense_termination.py, original square-equation oracle,
  exact Bezout identities, symbolic identities and d=2..8 regressions,
  both control families and both mu3 branches; no Groebner computation.
```

## 0. Frozen inputs, equation, and evidence scope

Read on `chris@f4a7170e6306b43710bd112899dd394e81ff406e`: AGENTS,
packets/preamble.md, packets/u4-ode-dense-termination.md, the two notes
above and the Astra checker, `ggv-b16-ode-certificates-sonnet-20260914.md`,
and `docs/audits/b16-two-route-audit-20260914.md` Sections 3 and 8.
The target and main's PLAN/status were also read. Comparisons with main,
chris and max found no competing U4 deliverable; subsequent chris changes
through `60880171814b9dea67882dbd0ab000dec0ca2fed` did not change these inputs.
The primary source, arXiv:1310.8249v3, *A differential equation for
polynomials related to the Jacobian conjecture*, was checked in HTML
at (3.8) and Sections 3.1/3.5. The corrected necessary system, not the
printed iff or its erroneous third IC, is the scope throughout.

Put q=q1, m=mu3, b=mu2, c=[y^2]A. Over C, the system is

    B=mq/4-by/6,
    E=6(A-q^2/4+B)^2-4yAA'-6B^2+byq^2-3mu1 y^2q+6mu0 y^3=0,
    q monic, deg q=d>=2, q(0)=m, q'(0)=0, deg A=2d,
    A(0)=-m^2/4, A'(0)=b, m A''(0)=-6mu1.                 (1)

The reviewed low rows give mu1=-mc/3 and mu0=bc/3; hence mu0!=0
is exactly bc!=0 after these substitutions. This does not require m!=0.
Define

    L=3q^2-3mq+2by,
    V=3q^4/8-3mq^3/4+3byq^2/2-3mu1 y^2q+6mu0 y^3,
    F=A^2/y^3.  Then E=V-LA-2y^4 F'.                      (2)

All uses of the residue relation below are these explicit substitutions.
The leading coefficient a=[y^(2d)]A satisfies
f_d(a)=(6-8d)a^2-3a+3/8=0 (reviewed Opus note, Section 3).

## 1. What endpoint matching and Laurent-weighted residues actually say

**Lemma 1 (middle block).** Suppose all corrected IC and mu0=bc/3 hold,
and [y^j]E=0 for 2d<=j<=4d. Then

    E=y^4 R,   deg R<=2d-5.                              (3)

Indeed direct expansion gives the coefficients at y^0,...,y^3 as zero;
this uses q(0)=m, q'(0)=0 and both parameter substitutions. The degree
of E is at most 4d, so the high rows give deg E<=2d-1. These are exactly
(3). For d>=3, E=0 is now equivalent to its 2d-4 middle coefficients,
at powers 4,...,2d-1, being zero. For d=2 the degree bound forces R=0;
this is bookkeeping, not the existence of a high-row match with bc!=0.

**Lemma 2 (weighted rows, not new equations).** For every Laurent
polynomial h, with Res denoting the coefficient of y^-1,

    Res( h(V-LA)/(2y^4)+h'F )dy = Res hE/(2y^4) dy.       (4)

Proof: by (2), the difference of the integrands is (hF)', whose residue
is zero. In particular h=y^k makes (4) precisely [y^(3-k)]E/2. On the
locus of Lemma 1 the only possibly nonzero cases are
4-2d<=k<=-1: exactly the remaining middle block. The residue at infinity
is its negative, since the entire integrand is Laurent polynomial.
No summation or integration-by-parts step adds another equation.

This also explains a limitation of integrating the exact form between
0 and infinity. F has a pole at infinity of order 4d-3. At zero its pole
order is 3 if m!=0, and 1 if m=0 and bc!=0. Neither ordinary endpoint
value is finite. The finite parts obtained by subtracting the respective
principal parts are both [y^0]F; their difference gives no obstruction.
This statement concerns this Laurent-polynomial primitive and these
weights only, not all possible contours or weights with other poles.

## 2. A dense rational d=3 match with exactly two nonzero middle rows

Set

    m=-59/1375, b=-21/34375, c=348/6875,
    mu0=-2436/236328125, mu1=6844/9453125,
    q=y^3+y^2-59/1375,
    A=-y^6/4-3y^5/5-39y^4/100+37y^3/2750
                      +348y^2/6875-21y/34375-3481/7562500. (5)

**Proposition 3 (exact non-solution control).** This pair satisfies all
five corrected IC, mu0=bc/3!=0, and every high row y^6,...,y^12. But

    E=-6 y^4(2255y+538)/47265625 != 0.                    (6)

Here is a reproducible derivation, not a numerical fit. For
q=y^3+y^2+m, leading A=-y^6/4, the high triangular rows give

    A_{>=1}=-y^6/4-3y^5/5-39y^4/100+(-m/2-1/125)y^3
          +(3/250-9m/10)y^2+(-2b-9m/25-54/3125)y.

A1=b gives b=-3m/25-18/3125. The remaining resonant high row is
-3(1375m+59)/15625, forcing the value of m in (5). Set A0=-m^2/4,
mu1=-mc/3, mu0=bc/3. Substitution into the original square equation,
with no truncation, gives exactly (6); the checker independently does
this substitution and tests every IC and every high/low row.

This also exhibits the actual mismatch of the two formal germs.
At infinity the next unknown is a[-1]y^-1; its coefficient in row y^5
is -1, and that row forces

    a[-1]=-246/859375 != 0.                              (7)

At the origin, preserve A0,...,A3 from (5). The first new unknown has
coefficient m^2 in row y^4. Thus the formal solution's coefficient a4
is the polynomial coefficient in (5) plus 3228/87025, not that
coefficient. Both calculations use E(A+u/y) or E(A+u y^4), respectively.
The pair (5) is therefore NOT a solution of (1), nor an exception to
the reviewed d=3 exclusion. It strengthens the earlier high-row-only
control by also satisfying every corrected IC and the resonant row.

## 3. The m=0 branch: algebraic d=4 matches on both leading branches

The following exact finite construction avoids unwieldy radical
coefficients while specifying every polynomial uniquely.
Let K=Q(sqrt(3)), a=(-3+4sqrt(3))/52, and q=y^4+y^3+v y^2.
Define T8=a y^8 and, descending from j=7 to 0, define

    lambda_j=12(a-1/4)-4a(8+j),
    C_j(v,b)=-[y^(8+j)]E(T_{j+1},q;(0,0,b,0))/lambda_j,
    T_j=T_{j+1}+C_j(v,b)y^j.                             (8)

Here E's parameter order is (mu0,mu1,b,m), and C8=a.
Each lambda_j is a nonzero element of K. The top equation is
-26a^2-3a+3/8=0. The new coefficient at row 8+j is exactly lambda_j;
quadratic terms in the new coefficient have lower degree, since j<8.
Thus (8) solves every high row, with no division by a parameter.

C1(v,b)-b is linear in b with nonzero constant slope. Let beta(v) be
its unique zero, gamma(v)=C2(v,beta(v)), g(v)=C0(v,beta(v)), and

    p(v)=g(v)/lc_v(g),
    A_*(v,y)=T0(v,beta(v),y)-g(v),
    mu=(beta(v)gamma(v)/3,0,beta(v),0).                   (9)

**Proposition 4 (exact finite computation).** p has degree four. In
K[v], writing r_i=[y^i]E(A_*,q;mu), one has

    p divides r_i for i=0,1,2,3,8,9,...,16;
    gcd(p,v)=gcd(p,beta gamma)=gcd(p,r4)=gcd(p,r7)=1.     (10)

All corrected IC in (9) hold identically in v. Equations (8)--(10),
including the nonzero linear slopes, are checked from the original E
by `zero_branch_controls` in the deliverable. For each asserted gcd,
the checker computes f=remainder(value,p), an extended Euclidean
certificate U f+W p=1, and verifies that identity by exact re-expansion.
Every calculation takes place in the explicitly defined field K and
its univariate polynomial ring; no root sampling, modular inference,
or multivariate Groebner computation enters. This is a proof of this
fixed construction by exact computation, not of a uniform statement.

Every complex root v0 of p consequently gives a dense polynomial q,
all high rows and all IC, and beta(v0)gamma(v0)!=0. But r4(v0) and
r7(v0) are nonzero: the first unmatched origin row and the row forcing
the first negative infinity coefficient both obstruct this match.
Existence of a root uses only deg p=4 over C; its multiplicity is
irrelevant because of (10). Conjugating sqrt(3) to -sqrt(3) transports
(8)--(10) to the second leading root a=(-3-4sqrt(3))/52. The checker
also runs that branch directly. No division by m occurs anywhere.
These are controls, not polynomial solutions or new d=4 exclusions.

## 4. A narrow no-go theorem for universal local rational first integrals

**Theorem 5.** At ordinary points yA!=0, let q be freely prescribed.
The ODE E=0 has no nonconstant rational first integral of the form
I(y,A,q,q',...,q^(N)) that holds identically for all such local solutions,
with its parameters fixed as constants. Parameter-only constants are
allowed. The statement also holds after mu1=-mc/3, mu0=bc/3 is imposed.

Proof. Solve the original E for A':

    A'=f=(6A^2-LA+V)/(4yA),   [q^4]f=3/(32yA).          (11)

Write q_j=q^(j). The total derivative of a proposed rational I is
I_y+f I_A+sum_{j=0}^N q_{j+1} I_{q_j}. The coefficient of the independent
highest jet q_{N+1} forces I_{q_N}=0. In characteristic zero a rational
function with zero partial derivative is independent of that variable.
Descending gives independence of every q_j. The coefficient of q_0^4
in the remaining identity is then 3I_A/(32yA), so I_A=0, and I_y=0.
This is an identity of rational functions, so no solution stratum is
lost by checking it on the ordinary-point open set. QED.

Restricting q to normalized monic polynomials of unbounded degree does
not rescue such an equation-level identity of a *fixed* jet order N.
For d>=N+4, the allowed variations y^2,...,y^(N+3) freely vary q_0
through q_{N+1} at any nonzero y. With n=N+2 their jet determinant is

    det((d/dy)^i y^(j+2))_{0<=i,j<n}
                        =(product_{i=0}^{n-1} i!) y^(2n) != 0. (12)

Factor powers of y from columns and rows; the remaining entries are
(j+2) falling i. These monic polynomials of degrees i have the
Vandermonde determinant at 2,...,n+1, namely product i!, proving (12).
Local solutions allow an independent initial A at an ordinary point.

**Scope limitation is essential.** This theorem does not exclude an
identity valid only on the global polynomial-solution locus, identities
using all coefficients in a degree-dependent way, nonlocal integrals,
or special prescribed q. It is NOT an impossibility theorem for the
user's requested proof. For example q=y^3, all mu=0, has the specialized
first integral

    I=(A+y^6/4)^3(A-y^6/12)/y^6,
    y^7 I'=-E*(A+y^6/4)^2.                               (13)

The checker differentiates (13) directly. There is no conflict: q is
not free there. Likewise the full-Laurent resonances at d=3t^2 from
the reviewed Astra note Section 2 survive, including d=12 and 27.

## 5. Two further candidate mechanisms, and their exact limitations

A direct sign induction does not follow even for real positive b,c.
On m=0, q=t y^2+O(y^3), coefficient extraction at y^4 and y^5 gives

    a3=-c^2/(3b),   a4=4c^3/(15b^2)-3t^2/20.             (14)

To derive this, substitute A=by+cy^2+a3 y^3+a4 y^4+O(y^5) into E;
the two rows have nonzero new-coefficient factors -6b and -10b.
Terms of q beyond t y^2 cannot enter these rows. At b=c=1, take
q=y^3+t y^2. The values t=1,4/3,2 give a4=7/60,0,-1/3. All extend to
formal origin solutions with mu0=1/3 by the reviewed recurrence.
This defeats a fixed-sign/nonvanishing argument on a4, not every
possible positivity argument. For m!=0, a3 is already a free origin
parameter (reviewed Astra note, Lemma 3).

The quadratic remainder on the right of the original square equation,
after subtracting 4yAA', does have a small discriminant. Explicitly

    6(A-q^2/4+B)^2=4yAA'+D,
    D=(3m^2/8-by)q^2-my(b/2+cy)q+b y^2(b/6-2cy),
    disc_q(D)=y^3((2b^3+12bc m^2)/3+(c^2m^2-8b^2c)y).    (15)

Expansion of the discriminant of this displayed quadratic proves (15)
on all parameter strata, including a vanishing leading coefficient.
Generic factorization of V itself did not reveal a useful product;
that experiment is not an irreducibility proof. Neither (15) nor A|V
makes V a fourth power or forces a parity for all its roots. No refined
root-count inequality closing the middle block was obtained here.

## 6. Checks, prediction record, and delivery limitations

Predictions were recorded before each exploratory computation and are
reproduced as P1--P7 in the checker. The rational d=3 and algebraic d=4
controls, nonzero middle rows, weighted identity, finite-jet coefficient,
jet determinant, sign variation and all surviving families matched.
The exploratory discriminant prediction was y^3 times a polynomial of
degree at most two; the result was the sharper affine polynomial (15).
No mathematical prediction failed and no checker run reported FAIL.
The final checker runs 92 checks, 0 FAIL, about 7.3 seconds locally.
Its finite tests support only their stated finite scopes; the universal
identities and Theorem 5 are proved above, not inferred from d=2..8.

Direct git clone failed on DNS. Inputs and delivery use the connected
GitHub API; no full local clone was available and the repository-wide
gate was NOT run. Only this note and its new checker are delivered in
one worker commit. Controller review, graph registration and frozen-gate
integration remain outstanding. No existing file or main/max ref is edited.

## First gap

For every d and both leading roots, on the *entire* polynomial high-row/IC
matching locus with bc!=0, prove R!=0 in (3), retaining dense support
and both m branches. Equivalently, some middle coefficient must fail.
The matched non-solutions above show that the high rows and all corrected
IC do not already give the contradiction; their failure rows cannot be
extrapolated to arbitrary d. The finite-jet theorem is deliberately not
asserted on the global polynomial-solution locus. No argument excluding
that locus for all d, and no genuine solution with mu0!=0, was obtained.
The smallest still-uncertified dense fixed-degree chart in the frozen
inputs is d=5, [y^4]q!=0 (the Sonnet certificate note, Sections 2--3,
keeps it and two d=6 charts PENDING). Nothing here advances that milestone.

## Controls

- q=y^d, A=a y^(2d), all mu=0 survives for both roots of f_d and every d;
  the checker tests d=2..8. The full-Laurent resonances are not erased.
- GGV 3.5: q=y^3+t, A=-(y^3+t)^2/4, mu=(0,0,0,t) satisfies every
  equation and IC. The actual source bracket is x^4y+t x^3, checked.
- GGV 3.1: q=y^3+2, A=1-y^3-y^6/4, mu=(2,0,0,2) satisfies E=0 but
  A(0)=1!=-1. It survives the equation-only test and fails normalization.
- Edge cases: constant q=m forces deg A<=1, since for deg A=N>=2
  the otherwise unmatched top coefficient of E is (6-4N)a_N^2. Thus
  c=0 and mu0=0. The affine family A=-m^2/4+by actually survives.
  Degree-one q contradicts q'(0)=0. If A=0, IC forces m=b=mu1=0;
  then q is divisible by y^2 and [y^3]E=6mu0 forces mu0=0.
- Abhyankar C=x^2 y(y+1)^3, D=xy(y+1) has J=C, checked by differentiation.
  No perfect-power or transfer-to-(1) inference is made. Automorphisms
  P=x+y^n,Q=y+P^k have J=1; compositions H^2,H^3 have J=0, also checked.
- Completion f+alpha*w, max's finite-row family, the (32,48) near-Keller
  and extreme-row controls belong to the chart system; no map to (1)
  is asserted, and they are not rerun as ODE examples. In particular
  their missing descent/leading form/J_11/row-2 conditions are never
  discarded to draw a chart conclusion. The new dense controls provide
  an explicit ODE analogue of the danger of using incomplete rows.
