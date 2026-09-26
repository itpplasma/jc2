# General bottom-row exclusion and the exact resonant escape

RESULT: a uniform theorem for arbitrary negative depth, plus exact controls
showing where its normalization ceases to apply. This worker evidence does
not promote any status. It extends the independently reviewed fixed-bottom
result, rather than repeating a mate search already excluded by that result.

## The general theorem

Let k be an algebraically closed field of characteristic zero, and equip
L=k[w][q,q^(-1)] with {F,G}=q^2(F_qG_w-F_wG_q). Let F have exact least
q-exponent -a, a>=1, and nonzero coefficient H(w). If H is nonconstant,
write its distinct-root multiplicities as e_1,...,e_s and put

    d = gcd(a,e_1,...,e_s).

There is no G in L with nonzero constant bracket with F under either of
the following hypotheses:

* a>=2, deg H>=2, and d=1;
* a=1 and H is any nonconstant polynomial.

Every coefficient of F above its least row is arbitrary. No upper or lower
mate-support bound is assumed. The conclusion automatically applies to the
native subring B2, whenever F is native. Extension from C to the stated
characteristic-zero field is harmless; C is the project application.

Proof. Normalize a nonzero constant bracket to one. For a nonzero G let
n be its least exponent and g its nonzero coefficient. The least possible
bracket exponent is n-a+1, and its coefficient is uniquely

    -a H g' - n H'g.                                      (1)

If n>a-1, no constant row occurs. If n<a-1, (1) must vanish.
At each root z_j, compare its lowest local coefficient to get

    a ord_(z_j)(g) + n e_j = 0.                           (2)

Because H has a root and g is polynomial, n<=0. The integrality conditions
a | n e_j for all j, together with d=1, imply a | n. Set k=-n/a>=0.
The differential equation (1)=0 gives (g/H^k)'=0, hence g=cH^k.
Replacing G by G-cF^k preserves the bracket and raises its least exponent
strictly. It stays finite, and stays native when G and F are native.
Repeat. Starting at n_0<a-1 there can be at most a-1-n_0 such strict
integer increases before reaching n>=a-1. A zero remainder already
contradicts bracket one. Growth of greatest exponents is irrelevant.

At n=a-1 the constant row would read

    -aH g' -(a-1)H'g = 1.                                (3)

For a>=2, put D=deg H>=2 and s=deg g>=0. The left side has degree
D+s-1>=1 and nonzero leading coefficient
`-[a s+(a-1)D] lc(H)lc(g)`, a contradiction. For a=1, (3) is
-H g'=1, impossible for nonconstant H. This proves the theorem.

There is no separate gcd restriction when a=1: it is automatic. The
degree conditions cannot be dropped for this general Laurent-ring theorem.
For a>=2 and H=alpha*w+beta, alpha!=0, the exact pair

    F=H/q^a,   G=-q^(a-1)/((a-1)alpha)

has bracket one. If H=c is constant and nonzero, every a>=1 has the pair
F=c/q^a, G=-w*q^(a-1)/(a*c). These controls lie outside native B2 because
their negative coefficient fails its endpoint divisibility.

## Both native endpoints and the full resonant kernel

In B2=C[q,w,r]/(q^2r-T), T=w(w-1), a coefficient at q^i must belong to
T^max(0,ceil(-i/2)) C[w]. This follows directly from q^u r^v=q^(u-2v)T^v.
Thus a native bottom H at depth a has

    e_0=ord_0(H)>=ceil(a/2),
    e_1=ord_1(H)>=ceil(a/2).                              (4)

In particular deg H>=2, so the theorem's degree premise is automatic.
At a cancellable nonresonant row n=-ak, the coefficient H^k has endpoint
orders k e_0 and k e_1, each at least ceil(ak/2). The subtraction is
therefore compatible with both endpoints literally, including odd a.

For general d>1, the homogeneous equation has an exact classification.
Choose h with H=h^d, absorbing a d-th root of its scalar into h, and write
a=d*a0. From (2) and Bezout, a0 divides n. All nonzero polynomial solutions
are precisely

    n=-a0*j,  g=c h^j,  j>=0.                            (5)

Necessity follows from the local orders and absence of roots away from H;
sufficiency follows by differentiation. The primitive bottom expression

    U=q^(-a0) h

is itself native. Indeed e_0/d and e_1/d are integers and (4) implies
each is at least ceil(a/(2d))=ceil(a0/2). The same argument places every
U^j in B2. Hence requiring BOTH endpoint memberships does not suppress
any of the d homogeneous residue classes j modulo d.

Integer powers of F can remove only j divisible by d. For another class,
the leading coefficient is a fractional power of H with an allowed native
exponent, but no integer power of F has that exponent. Replacing F by a
formal root requires new control of all rows and of finite termination;
the primitive bottom U need not Poisson commute with the full F.
This is the precise first failed implication if the d=1 proof is extended
without its hypothesis. It is not a counterexample to any no-mate theorem.

## Exact resonant controls and boundary scope

At a=4,H=T^2, d=2 and U=T/q^2=r. For F=r^2, the finite native kernel
element G=r has least exponent -2. Every nonconstant integer F^k has
least exponent -4k, so powers of F cannot cancel this row. Of course
{F,r}=0, not one, and F=r^2 independently has no constant-bracket mate:
{r^2,G}=2r{r,G} vanishes at any point with r=0.

The mutation F=r^2+q retains the same least row, but

    {r^2+q,r}=2w-1 != 0.

Thus subtracting the native root of the lowest row changes the bracket
in general. This is an exact failure of the proposed repair, not merely
a missing formal argument. This two-layer control is not a new candidate.

The adjective "first" must be qualified. Along the minimal membership
profiles H=T^ceil(a/2), d is one for odd a and equals a/2 for even a.
Thus a=4 is their first resonance. It is NOT the first native resonance
without that minimal-profile condition: already a=2,H=T^2 gives d=2,
U=T/q=qr, and F=(qr)^2. The same noncancellation occurs at bottom -1.

Changing only multiplicities does not escape the separately reviewed
boundary gate at depth two. The following consequence of that reviewed
gate must be applied to the entire pair, not just its first restriction.

If f(r)=F|L1 is constant and g(r)=G|L1, the boundary bracket equation in
local coordinates (q,r) is

    F_q|L1 * g'(r) = c != 0.

A product of polynomials is a nonzero constant only when each factor is
a nonzero constant. Thus g is affine with nonzero slope, contradicting the
reviewed boundary-injectivity gate. If f is already nonconstant affine,
that gate applies directly. On L0 the bracket has the opposite sign and
the same conclusion holds. Consequently every member F of a native
nonzero-constant-bracket pair must have degree at least TWO on BOTH
boundary lines. This deduction uses the reviewed boundary theorem; the
bottom-row theorem above has no external-theorem dependency.

For a native F with least weight -a, only its even negative rows contribute
on the boundary. A row q^(-2j)T^j h(w) becomes r^j h(w); an odd negative
row q^(-2j+1)T^j h(w) becomes q r^j h(w) and restricts to zero. Therefore

    deg_r(F|L0), deg_r(F|L1) <= floor(a/2).

The combined gates exclude every negative depth a<=3. At a=4, boundary
degree at least two forces ord_0(H)=ord_1(H)=2 exactly: only the -4 row
contributes r^2. Then d=gcd(4,all multiplicities) is either one or two.
The bottom theorem excludes d=1. Thus every depth-four endpoint escaping
these combined necessary tests has precisely the form

    H=c [T J(w)]^2,  c!=0,  J(0)J(1)!=0.                 (6)

This is necessary, not sufficient. It explains the special role of the
a=4,H=T^2 control without incorrectly calling a=4 the first resonance.

An exact changed-endpoint template escaping the present theorem and the
first-coordinate affine-boundary obstruction is

    F_new=lambda r^2+[q(w-v)+(alpha*w+beta)]^2+C(w),
    lambda!=0.

Its least row is q^(-4)lambda T^2. Its two restrictions are lambda r^2
plus constants, hence are quadratic and noninjective as functions of r.
This observation only defeats the sufficient test based on F alone:
the full restriction pair, or a polynomial combination of both restrictions,
may still trigger the reviewed boundary theorem. The template is unadmitted;
no critical-point, mate, or recorded-excluded-family survival is asserted.

A change at the original depth that escapes ONLY the bottom theorem is
obtained by replacing multiplicities (3,1) by (2,2), taking H=lambda T^2 and

    F_new2=lambda(qr)^2+[q(w-v)+(alpha*w+beta)]^2+C(w).

Here d=2 and the primitive bottom is a scalar multiple of qr. Its L1
restriction is the constant (alpha+beta)^2+C(1), so the constant-boundary
corollary above excludes a native mate. At q=0 the surface
has local coordinates (q,r) on each of w=0,1, with dw/dq=dw/dr=0.
The q derivatives of F_new2 on those two lines are respectively -2beta*v
and 2(1-v)(alpha+beta). Thus both entire boundary lines are regular if
beta*v*(1-v)*(alpha+beta)!=0. This illustrates that boundary regularity
alone does not evade the global boundary-pair obstruction. This same-depth
template is excluded, not an admission or a newly authorized search.

## The original rational-time control and the zero row

For the dispatched H=lambda w^3(w-1), the exceptional coefficient equation
at mate minimum n=1 has the rational solution

    g=-1/(lambda w^2),    G=qg,
    {-2-row F=H/q^2, G}=1.

Writing h=-2Hg transforms that row into

    h'-(H'/(2H))h=1,

and h=2T solves it exactly. The numerator 2T vanishes at BOTH 0 and 1,
but reconstructing g=-h/(2H) gives ord_0(g)=-2 and ord_1(g)=0.
The coefficient therefore fails polynomial membership at 0. It does not
fail at 1; both valuations have been retained. This rational solution is
unique in C(w), because a nonzero homogeneous rational solution would be
c/sqrt(H), impossible at the simple root w=1.

This control applies to the single-row F only. Adding arbitrary higher
rows introduces further bracket terms for this rational G; rational mate
existence for the full F is not inferred. For the native no-mate theorem,
an independent zero row C(w) cannot alter either the lowest homogeneous
equation or the exceptional row after the finite subtraction. It is fully
preserved as part of F and its powers, rather than dropped by truncation.

## Evidence and handoff

Inputs: the dispatched capsule, the frozen proposal, and the fresh Luna
`review-luna-boundary-bottom/review.md` and its frozen bottom statement.
Their exact content hashes and repository base are in freeze.json. The
previous square-resonance-review packet was left unchanged.

The compact certificate independently differentiates the controls, checks
the rational-time identity and endpoint orders, and checks native primitive
roots for both a=2 and a=4. A mutated rational mate and an incorrect claim
that the primitive bottom root centralizes r^2+q are rejected. These checks
verify identities and scope boundaries; the arbitrary-depth theorem is
proved above and is not inferred from a finite sample.

FIRST GAP: none in the stated nonresonant theorem. At resonance the failed
step is exactly `homogeneous bottom coefficient => integer power of F`.
The full-root subtraction repair is not justified by the bottom root alone.

NON-CLAIMS: no universal native no-pair theorem, no arbitrary plane-mate
exclusion, no admission of F_new, and no JC2 conclusion. The generalization
requires fresh review; the fixed original bottom has already passed Luna.

NEXT DISTINCT TEST: for a proposed genuinely mixed depth-four endpoint
of form (6), retain both residue classes through the finite native recurrence
and test the full boundary restriction pair. For the exact original
depth-two H, all changes confined to higher rows are already excluded.
