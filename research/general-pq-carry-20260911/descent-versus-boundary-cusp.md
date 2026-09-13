# Descent versus a boundary cusp in the cubic chart

13 September 2026. **PROVED HERE at the literal triple-root chart scope;
independent Sol audit PASS after one scope repair (the unsupported
implication T3 is stated for the triple-root chart only), recorded in
`chris-wave-independent-reviews-20260913.md`.** Outcome of the bounded question
"does original polynomial descent force the cusp multiplier L to vanish":
NOT PROVED; the exact first unsupported implication is recorded (section
"First unsupported implication"). The durable content is an obstruction:
descent adds no local condition at the boundary cusp, and the descended
polynomials W_N=w(1-(-rw/c)^N) agree with w to any prescribed order, so no
finite-row or local argument can force L=0; the remaining argument must be
global. Two bounded family exclusions are proved. JC2 remains OPEN.

Frozen candidate SHA256 `d476f3f6bb3e0b057995f1441931fbee46fccbc36ad506b2ff8d6593cae6a542`. Companion checker:
`check_descent_versus_boundary_cusp.py` (307 exact replays and controls).

Started 2026-09-13 17:19:57 UTC. Bounded task: at most 40 minutes.
Repository inputs are read-only; all task output is confined to this directory.
Requested input revision: branch `chris`, commit `b48be23`.

## Working packet

TERMINAL CLAIM: For original polynomials represented by F,G in
A = C[r,rw,w(c+rw),w^2(c+rw)], c != 0, with chart Jacobian
J(F,G) = -kappa*w, kappa != 0, determine whether the prescribed leading data
force gcd(F_0',G_0') = 1. A bounded task may instead deliver an exact first
unsupported implication, with complete low-row descent couplings (T3).

ESTABLISHED: The supplied local cusp lemma and exact weightwise description
of A; these will be checked against the required repository inputs before use.

FIRST GAP: Whether the full, diagonally coupled polynomial descent conditions
contradict nonzero L at a common root of f' and g'.

FALSIFIER: An actual descended constant-Jacobian pair with a boundary cusp;
for intermediate implications, a descended finite jet satisfying the claimed
local equations with a cusp. The latter is not a polynomial Keller pair.

FORBIDDEN INFERENCES: No finite verification as universal proof; no truncating
unproved higher rows; retain zero strata; J=0 composition controls do not obey
the kappa != 0 hypotheses; polynomial chart membership differs from descent.

CHECK: Derive exact weightwise equations and Jacobian coefficients, compare
them with original-coordinate substitutions, and test named hostile controls
using SymPy. Separate proofs from bounded symbolic checks.

MODE: DISCOVER, followed by FALSIFY of the first proposed bridge.

## Prediction recorded before computation

I expect the local cusp lemma together with finitely many low-row descent
equations **not** to force L=0: descent mixes a low row with higher rows of the
same weight. I do not predict an actual polynomial Keller pair with a cusp.
Whether the complete descent and complete Jacobian system force immersion
remains the substantive question.

Full-system expectation, made explicit before testing the additional bounded
families below: I expect the complete original Keller hypotheses to exclude
cusps in the intended sector, but I have no proof of that expectation. The
testable initial prediction above concerns the proposed inference from the
local rows; its failure would not produce an actual Keller counterexample.

## Reading and derivation log

The input revision at the initial read was exactly
`b48be233c12c782a7749afa31aa955003c475d46` on `chris`. I did not read,
edit, or remove the pre-existing untracked `review.md`.
All five requested passages have been read, together with the exact target,
relevant proof-graph nodes, local cusp checker, and route handoff audit.
The reader is a research colleague auditing the first descent implication.

The pure triple-root bounds apply after depression: F is monic of r-degree p,
its r^(p-1) coefficient is independent of w, and deg_r F_k <= p-2 for k>0.
The corresponding G bound is deg_r G_k <= q-2 for k>0. A w-dependent
translation used to obtain these bounds must not silently be assumed to
preserve the literal descent ring. Every theorem below will state when the
bounds hold in the literal chart. The squarefree chart has nonconstant
leading coefficients; its coefficient-cover normalization does not authorize
applying a literal-ring degree argument to normalized rows.

## Exact diagonal descent equations

Write H = sum_(k>=0) H_k(r) w^k, and h_(k,i) = [r^i]H_k, with missing
coefficients zero. For h>=1, its weight -h component is

    w^h phi_h(t),  phi_h(t) = sum_(i>=0) h_(i+h,i) t^i,
    t = r*w,  e_h = ceil(h/2).

The exact, necessary and sufficient descent equations are

    sum_(i>=j) binom(i,j) (-c)^(i-j) h_(i+h,i) = 0,
    h>=1,  0<=j<e_h.                                      (D)

These are the Taylor coefficients of phi_h at -c. No term with row index
larger than three may be omitted just because the question concerns F_1.
In particular:

    weight -1: h_(1,0) - c h_(2,1) + c^2 h_(3,2)
                    - c^3 h_(4,3) + ... = 0;
    weight -2: h_(2,0) - c h_(3,1) + c^2 h_(4,2)
                    - c^3 h_(5,3) + ... = 0;
    weight -3: h_(3,0) - c h_(4,1) + c^2 h_(5,2)
                    - c^3 h_(6,3) + ... = 0;
               h_(4,1) - 2c h_(5,2) + 3c^2 h_(6,3)
                    - 4c^3 h_(7,4) + ... = 0.

Among rows w^1,w^2,w^3, the only negative-weight coefficients are
h_(1,0); h_(2,0),h_(2,1); h_(3,0),h_(3,1),h_(3,2).
All other coefficients in these rows have nonnegative weight and impose no
descent condition of their own. The displayed ellipses are finite sums in
each polynomial, not unproved zero tails.

Proof of sufficiency in original coordinates: a nonnegative weight ell term
is r^ell psi(t), hence polynomial after r=xy^3-cy, t=xy^2-c. A negative
weight term divisible by (t+c)^e_h becomes

    y^(-h) (xy^2)^e_h psi(xy^2-c)
      = x^e_h y^(2e_h-h) psi(xy^2-c),

which is polynomial. Conversely, use the original grading wt(x)=-2,
wt(y)=1. Distinct chart weights stay distinct, so Laurent pole terms cannot
cancel between weights. Within weight -h, Taylor expansion at -c yields
x^j y^(2j-h) phi_h^((j))(-c)/j!. Absence of negative y powers requires
exactly phi_h^((j))(-c)=0 for j<ceil(h/2). This also proves necessity
without sampling.

## Hostile-control prediction

For P=R^6+1, Q=R^9+R^8, with R=xy^3-cy, predict exact descent and
J_xy=0. The boundary is **not immersed**:

    f'=6r^5,  g'=r^7(9r+8),  gcd(f',g')=r^5.

The local orders are (5,7), consistent with failure of the hypothesis
kappa!=0. No nonzero-Jacobian conclusion will be applied to this pair.

## Low Jacobian rows and their descent coupling

To avoid confusing the ring A with a first-row polynomial, put

    a=F_1=L U, b=G_1=L V, C=F_2, D=G_2, E=F_3, H=G_3,
    I=F_4, K=G_4;  f'=dU, g'=dV, S=U'V-UV'.

The Jacobian coefficients, derived by differentiating, are

    J_0 = f'b-a g' = 0;
    J_1 = 2f'D+a'b-ab'-2Cg' = -kappa;
    J_2 = 3f'H+2a'D+C'b-aD'-2Cb'-3Eg' = 0;
    J_3 = 4f'K+3a'H+2C'D+E'b-aH'-2CD'-3Eb'-4Ig' = 0.

Equivalently, keeping every term,

    kappa+L^2 S = 2d(CV-UD),                         (J1)
    T2 = 3d(VE-UH),
    T3 = 4d(VI-UK),                                 (J23)
    T2 = 2(LU)'D+C'LV-LU D'-2C(LV)',
    T3 = 3(LU)'H+2C'D+E'LV-LU H'-2CD'-3E(LV)'.

For each of the two components, weight -1 and weight -2 now say

    (LU)(0) - c C'(0) + c^2 [r^2]E
       + sum_(i>=3) (-c)^i [r^i]F_(i+1) = 0;
    (LV)(0) - c D'(0) + c^2 [r^2]H
       + sum_(i>=3) (-c)^i [r^i]G_(i+1) = 0;
    C(0) - c E'(0)
       + sum_(i>=2) (-c)^i [r^i]F_(i+2) = 0;
    D(0) - c H'(0)
       + sum_(i>=2) (-c)^i [r^i]G_(i+2) = 0.       (D12)

Weight -3 imposes two additional equations for F,

    E(0)-c I'(0)+sum_(i>=2)(-c)^i [r^i]F_(i+3)=0;
    I'(0)+sum_(i>=2)i(-c)^(i-1)[r^i]F_(i+3)=0,   (D3)

and the same pair with E,I,F replaced by H,K,G. Descent tests the expansion
t+c=xy^2 at y=0; the locus t=-c also contains x=0 in original coordinates.
These coefficient-at-r=0 formulas are not evaluations at an arbitrary cusp
r=rho.

At a root rho of d, the local necessary condition is

    L(rho)^2 S(rho)=-kappa,  L(rho)S(rho)!=0,

with the full multiplicity encoded by d | (kappa+L^2 S). Equations (D12)
relate coefficients across all rows. They do not say L(rho)=0, C(rho)=0,
D(rho)=0, or that L(r)w lies separately in A. This is the proposed bridge
to test, rather than assume.

## A finite-jet descent repair: prediction and proof

Prediction before symbolic verification: for every integer N>=1,

    W_N = w*(1-(-r*w/c)^N)

belongs to A and agrees with w modulo w^(N+1). Its original polynomial is

    B_N(x,y) = (x*y/c) sum_(j=0)^(N-1) (1-x*y^2/c)^j.

This is an exact identity: the geometric sum gives
y^(-1)*(1-(1-x*y^2/c)^N), whose apparent denominator cancels.
The only negative-weight component of W_N has weight -1, and its coefficient
1-(-t/c)^N vanishes at t=-c, proving descent directly.

Consequently A -> C[r,w]/(w^(N+1)) is surjective: replace w by W_N in an
arbitrary polynomial representative. The resulting polynomial lies in A
and has the same jet. This is a universal algebraic proof about finite
jets; it asserts no exact constant-Jacobian lifting.

For any N>=1 and p>=N+2, choose an arbitrary centered monic polynomial
d(r) of degree p-1, with all repeated-root strata allowed, and put q=p+1,

    f=p integral d(r) dr,  g=q integral r*d(r) dr,
    F_N=f+lambda*W_N, G_N=g+lambda*(q/p)*r*w,
    lambda!=0, kappa=lambda^2*q/p.

Then F_N,G_N belong to A, are monic of r-degrees p,q, have the stated
depressed positive-row bounds, and keep the exact boundary derivative gcd d.
Their complete determinant is predicted to be

    J(F_N,G_N) = -kappa*w
       + lambda*q*(N+1)*(-1/c)^N*r^(N+1)*d(r)*w^N
       + kappa*(-1/c)^N*r^N*w^(N+1).               (Jrepair)

Thus all Jacobian coefficients of orders m<N agree with -kappa*w. For N>=2
the first-row cusp multiplier is L=lambda/p, nonzero at every cusp; for
N>=4 all four displayed low Jacobian rows agree. Both original polynomials
are explicit:

    P_N=f(R)+lambda*B_N(x,y),
    Q_N=g(R)+lambda*(q/p)*(x*y^2-c), R=xy^3-cy.

The remainder in (Jrepair) is nonzero. These pairs are therefore descended
finite-jet hostile controls, **not** T2 Keller pairs. They prove that no
fixed, degree-independent number of low Jacobian rows plus exact descent
and these monic degree bounds can establish immersion for all p,q. Their
boundary degree pair is (p,p+1), outside the noncoprime residual sector;
no residual-sector obstruction or residual counterexample is claimed.

The same construction retains every local first-row stratum: d may have
zero or nonzero repeated roots, so the unequal case at r=0 and equal case
at nonzero roots both survive whenever present. A determinant-one target
interchange yields the opposite unequal zero stratum, without claiming
that the ordered degree convention remains unchanged by that interchange.

## Family theorem with transverse r-degree at most one

**PROVED HERE (bounded family; author proof, self-audited).**
Let c!=0 and let f be any polynomial of degree at least two. Every original
polynomial of the form

    P(x,y)=f(x*y^3-c*y)+x*B(y),  deg B<=2,           (Pthin)

has a critical point in C^2. In particular it has no polynomial Keller mate.
All zero and repeated-root strata of B are included.

Consequently, if F belongs to A, deg F_0>=2, and deg_r F_k<=1 for every
k>=1, then F has no original polynomial Keller mate. In the literal cubic
chart this excludes every monic depressed p=2 or p=3 family, for arbitrary
degree of G. It makes no claim for a depression performed only after a
w-dependent coordinate change that does not preserve A.

To pass between the two statements, exact descent and the r-degree bound
give

    F=f(r)+alpha*r*w+beta*w*(c+r*w)+gamma*w^2*(c+r*w).

Indeed, a negative-weight coefficient polynomial has degree at most one;
it is zero if ceil(h/2)>1, and otherwise is a multiple of t+c. The only
positive-row nonnegative-weight monomial is rw. Substitution yields
(Pthin) with B=alpha*y^2+beta*y+gamma, after absorbing -alpha*c into f.

Proof of the critical-point assertion. Put n=deg f'>=1 and

    R=xy^3-cy, B=alpha*y^2+beta*y+gamma,
    D=3B-yB'=alpha*y^2+2beta*y+3gamma,
    E=2B-yB'=beta*y+2gamma.

Direct differentiation gives the exact polynomial identity

    y^4 P_y-(3R+2cy)P_x = -R D-cy E,              (C1)
    P_x=y^3 f'(R)+B.

First suppose gamma!=0 and B is squarefree (nonzero constants included).
Every zero a of D is nonzero, and E(a)!=0: otherwise D(a)=E(a)=0 would
give B(a)=B'(a)=0. Form the polynomial

    H(y)=y^3 D(y)^n f'(-cy E(y)/D(y))+B(y)D(y)^n. (C2)

The displayed expression is polynomial after multiplying out, even at
zeros of D. H(0)=gamma*(3gamma)^n!=0. If a is a root of D and a_n is the
leading coefficient of f', then

    H(a)=a^3 a_n*(-ca E(a))^n != 0.               (C3)

Furthermore H is nonconstant. Since its first summand is divisible by y^3,

    [y]H = beta*gamma*(3gamma)^(n-1)*(3+2n).

This is nonzero if beta!=0. If beta=0 and alpha!=0, then

    [y^2]H = alpha*gamma*(3gamma)^(n-1)*(3+n) != 0.

If alpha=beta=0, D and E are nonzero constants and H has degree n+3.
Thus H has a complex root y0, with y0 D(y0)!=0. Set

    R0=-c y0 E(y0)/D(y0), x0=(R0+c y0)/y0^3.

Equation (C2) gives P_x(x0,y0)=0, and (C1) then gives P_y(x0,y0)=0.

If gamma!=0 and B has a repeated root y0, that root is nonzero. Take any
root R0 of f' and set x0=(R0+c y0)/y0^3. Since B(y0)=B'(y0)=0, both
partial derivatives vanish.

The remaining zero strata are explicit. If gamma=0 and beta!=0, use
y0=0 and x0=c f'(0)/beta. If gamma=beta=0 and alpha!=0, either f'(0)=0
and any point on y=0 is critical, or use

    y0=-alpha/f'(0), R0=0, x0=c/y0^2.

Finally, if B=0, any point with R a root of f' is critical; R is surjective
by fixing y=1. This completes the proof without dividing by an unproved
nonzero coefficient. At a critical point every J_xy(P,Q) is zero, so a
nonzero constant Jacobian is impossible.

Prediction before computing: the checker will confirm (C1), the cleared
polynomial formula (C2), the coefficients just used, and explicit critical
points in every zero/repeated-root stratum. This theorem uses global
original polynomiality; it does not follow from local cusp equations alone.

## The smallest cusp and a degree-(4,6) discriminator

The smallest exact cusp chart pair is

    F=r^2+lambda*w, G=r^3+(3lambda/2)*r*w,
    J=-3lambda^2*w/2.

Its F fails descent, while G descends. The original F is
R^2+lambda/y, exhibiting the precise pole. The transverse-degree-one
theorem is not applied to this nonpolynomial original F.

The following is a bounded boundary-family exclusion, not a claim about the
whole degree pair (4,6). Fix delta,ell,c!=0 and suppose the literal rows have

    f=r^4-4delta*r, g=r^6-2delta*r^3,
    d=r^3-delta, U=4, V=6r^2, L=ell*r,
    deg_r F_k<=2 for k>0.

The prediction, recorded before computing this discriminator, is that rows
0 through 3 and weight -1 descent already contradict these data. The common
derivative zeros are all simple and nonzero, with equal orders (1,1), and
both first-row components are nonzero at them.

Proof. The first-row congruence forces kappa=48ell^2 delta and gives

    D=(3/2)r^2 C+6ell^2.

Row 2 modulo d is

    T2=48ell^3-36ell*r^2 C = 0 mod d.

Since r^3=delta modulo d and deg C<=2, this forces, uniquely,

    C=(4ell^2/(3delta))*r,
    H=(3/2)r^2 E+4ell^3/delta.

After these substitutions, row 3 modulo d is

    T3=-48ell*r^2 E+64ell^4/delta
                       -(32ell^4/(3delta^2))*r^3 = 0 mod d.

Again uniqueness in degree at most two gives

    E=(10ell^3/(9delta^2))*r.

But weight -1 descent for F has no terms with i>=3, by the stated bound.
It reads

    [r^0]F_1-c[r^1]F_2+c^2[r^2]F_3
       = -4c ell^2/(3delta) = 0,

a contradiction. Every division used here is by a stated nonzero constant;
no root or coefficient stratum has been discarded. These boundary data are
an explicit subfamily at gcd(4,6)=2, outside the residual gcd>=4 sector.

The exclusion also holds after adding arbitrary constants to f,g and after
replacing (g,G_1) by (g+mu*f,G_1+mu*F_1), for any mu in C. Subtracting
mu*F from G preserves both descent and the Jacobian and restores the
displayed data. This extension includes the zero first-row component when
6rho^2+4mu=0 at a root rho of d; no division by that quantity is used.

## Local equality of rings and the finite degree budget

**PROVED HERE.** Descent supplies no extra local ring condition at any point
(r,w)=(a,0). Put z=w(c+rw) and t=rw. Then

    A[(c+t)^(-1)] = C[r,w][(c+t)^(-1)],
    w=z/(c+t).

At the entire boundary w=0, c+t=c!=0. Thus the two localized coordinate
rings, and hence their local rings at a cusp, agree. The obstruction must
couple this boundary to the original finite-plane locus represented by
t=-c, rather than follow from a new local restriction at (a,0).

There is nevertheless a finite, degree-dependent full system. For n>=0,
the subspace of A with r-degree at most n has the following basis:

    r^ell*t^j,  ell,j>=0, ell+j<=n;
    w^h*(t+c)^ceil(h/2)*t^j,
        1<=h<=2n, 0<=j<=n-ceil(h/2).               (BASIS)

Different weights are independent, and division by the required factor
gives a basis within each negative weight. In particular deg_w H<=3n.
The dimension is (n+1)(3n+2)/2. For the literal depressed bounds, write
F=f+(F-f) with deg_r(F-f)<=p-2 and similarly for G. It follows that

    deg_w F<=3(p-2), deg_w G<=3(q-2).

Thus the complete Jacobian identity can be checked in finitely many rows
for each fixed pair, up to m=3(p+q-4)-1 (when the bound is nonnegative).
The finite-jet hostile family disproves a degree-independent low-row cutoff;
it does not disprove using the complete degree-dependent system.
For example, the weight -1 equation for F ends at F_(p-1), weight -2 at
F_p, and weight -3 at F_(p+1); their last possible r-exponent is p-2.
The corresponding endpoints for G are q-1,q,q+1.

## First unsupported implication in the remaining sector

**T3: OPEN.** For arbitrary residual p,q in the literal triple-root chart,
the unsupported step is

    full diagonal descent (D) + all Jacobian rows + the prescribed finite
    degree/leading budget  ==>  no nonconstant d with d | kappa+L^2 S.

The squarefree leading stratum has an analogous open immersion problem,
but its chart-specific descent and coefficient-cover conditions and its
nonmonic leading budget have not been formulated or solved here; the
diagonal system (D) and the literal degree budget above belong to the
triple-root chart (scope repair requested by the independent audit).

Equations (J1), (D12), and (D3) specify the first coupling exactly. More
explicitly, if M=(kappa+L^2 S)/(2d) is polynomial and sU+t0V=1, then all
polynomial second-row solutions are

    C=M*t0+U*T, D=-M*s+V*T, T in C[r].             (SECOND)

Their degrees, the diagonal descent equations, and rows (J23) still need
to be imposed. No value of T, no higher row, and no zero coefficient is
discarded. Replacing (SECOND) by C=D=0 would be an unsupported restriction.

In particular, the inference "the weight -1 component lambda*w of the
bare cusp family fails descent, therefore every admissible L vanishes" is
false as an inference about these local rows: higher-row terms in the same
weight can repair the failure, as (Jrepair) proves for every finite cutoff.
It remains necessary to prove that *every* such repair fails somewhere in
the **full fixed-degree** Jacobian system, or to construct a genuine
reduction from a surviving complete pair. No such general argument has
been supplied here. The thin transverse family and the specified (4,6)
boundary family are the proved exclusions; they are not promoted to an
unrestricted or residual-sector immersion theorem.

## Automorphisms and the exact scope of the controls

Every actual original polynomial automorphism has chart Jacobian -kappa*w
by the chain rule. Its two transforms cannot both belong to C[r,w]: a
polynomial inverse expressing y in terms of P,Q would then express 1/w
as a polynomial in r,w. Thus these automorphisms are retained as Laurent
chart controls and do not contradict any theorem stated above.

The composition control lies in A and is nonimmersed, but has kappa=0.
The finite-jet repair pairs lie in A and satisfy every requested finite
local row when N is large enough, but have a nonconstant original Jacobian.
The smallest pure cusp pair has the complete required chart Jacobian but
fails original descent. Each failed hypothesis is checked separately.

No T2 pair has been found. No result is asserted about the general
squarefree strata, arbitrary cusp divisors of small degree, or the complete
residual sector. The bound on positive r-degrees is stated in the literal
chart wherever it is used.

## Verification and final result

`check.py` completed with exit status zero under SymPy 1.14:
**PASS: 307 checks; 0 failures.** The full output is `check.log`.
The tests compare weightwise descent with independent original-coordinate
substitution, and compare the row formulas with full differentiation.
They also check the exact repair remainder, original Jacobians, all
exceptional critical-point strata, the (4,6) linear systems without
discarding zero strata, and the specified hostile controls. These are
symbolic identities and bounded controls, not computational proofs of the
universal claims. The family claims rest on the written arguments above.

Final outcome: **T3 for the general question, with two restricted family
exclusions.** The first is uniform in deg f and in the degree of a proposed
mate, under deg_r F_k<=1 for k>0. The second has the explicitly displayed
(4,6) boundary and multiplier data. The universal finite-jet repair and
the equality of local rings explain the failed low-row implication.
Neither supplies a complete Keller pair, and neither excludes the full
noncoprime residual sector. No independent reviewer or other model was
invoked; the proofs received a self-audit only.

Read-only reproducibility note: inputs were read at the requested commit
`b48be233c12c782a7749afa31aa955003c475d46`. A later read-only query observed
a concurrent checkout advance to `ec366795d8ea931e36a011563a1bac9c1a74dd4d`.
The local-cusp source change added explicit finite-order and full-depression
scope qualifications, both already respected here. This run performed no
state-changing git command and wrote no repository file. All task artifacts
are in the specified `gpt-A4` scratch directory.
