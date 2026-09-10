# Setup: the two chart ends ARE two places at infinity of the original source

10 September 2026. CONTROLLER SETUP for the one untried question. Elementary;
stated so workers can build on it or refute it. Not a result.

## 1. The observation

In the ramified chart x=z^beta, t=z^alpha y+k(z), the original source
coordinates are

    x=z^beta,    y=(t-k(z))/z^alpha.

Therefore BOTH ends of the coefficient line are at infinity of the ORIGINAL
affine source A^2:

    z -> infinity:  x=z^beta -> infinity;
    z -> 0:         y=(t-k)/z^alpha -> infinity for t != k.

The chart is the weight (-beta,alpha) direction, along which x^alpha y^beta
stays finite: setting x=tau^(-beta), y=c tau^alpha gives x^alpha y^beta=c^beta.
That is exactly the direction in which the common leading form of the two-line
sector is bounded, which is why the chart exists at all.

Consequently the "two-ended resonant escape" condition, which the repository
has so far treated as an algebraic condition on a Laurent branch, is a
statement about TWO PLACES AT INFINITY of the actual source of the actual
Keller map. That is the missing link between the forced normal form and the
plane boundary theory, and it is why the question below is worth asking.

## 2. The question nobody has asked

The repository describes the same object twice and has never matched the two
descriptions.

DESCRIPTION A, plane boundary theory (docs/normalization-boundary-budget.md,
docs/ramification-controls-normalization-singularities.md,
docs/simple-ramification-and-replicated-budget.md,
docs/unramified-boundary-refinement.md, docs/uniform-small-support-monodromy.md).
The boundary of the SAME finite normalization is a disjoint union of smooth
affine lines E_j, each with divisorial index e_j, residue degree f_j, local
degrees k_j(t), fiber lengths ell_j(t) and corrections b_j(t)>=0, at most one
cyclic quotient singular point per component, subject to

    mu = 1 + sum_j e_j f_j + sum_(j,t) b_j(t).

DESCRIPTION B, the two-line chart (research/pole-local-resonance-20260910/,
research/signed-weight-resonance-20260910/, research/scalar-tail-descent-20260910/,
research/residual-escape-globalization-20260910/bridge.md Section 4). Explicit
Laurent data with forced deck characters, descent divisibilities, the full
log-Jacobian equation, and two ends.

QUESTION. Match them. For a hypothetical counterexample in the two-line sector
with parameters (alpha,beta,p,q), determine which boundary components of
Description A the two chart ends of Description B correspond to, and compute
their e, f, k, ell and b in terms of those parameters. Then test the result
against BUDGET, against QS/SR/ZC/UR, against HS, and against the generic-fiber
identity rank Pic^0 = N + n_inf - nu_P - 1 >= 0 of
docs/generic-fiber-mordell-weil.md with its Xiao and elliptic caps.

## 3. Why this is not another restatement

Every refuted route this session was an algebraic condition compared with
another algebraic condition, or a property of an example compared with a
property of the plane. This is the repository's own forced normal form
compared with the repository's own plane-specific boundary theorems, on the
same normalization. Neither side is imported and neither is a reformulation of
the other: Description A was proved from Orevkov's endpoint chains, Palka's
contractible-curve classification and the analytic Mumford criterion;
Description B was derived from approximate roots and coefficient recursions.
They have never been evaluated against each other.

It may still fail. The honest failure modes, to be reported as such:
the two ends may lie on the same component, making the comparison vacuous;
the computed data may satisfy BUDGET for all admissible parameters, which
would refute this route exactly as the resultant squeeze was refuted; or the
correspondence may require information about the chart that the normal form
does not supply.

## 4. Load-bearing warning

Everything in Description A is author-proof, independent review pending, and
rests on quoted external theorems whose adapters are recorded but not
recertified. Everything in Description B is likewise unreviewed, and the
scalar-tail Section 7 that the two-ended language comes from passed exactly
one scoped audit. A contradiction derived from both would inherit both
statuses and would NOT be a proof of JC2 until each side is reviewed.

## 5. CORRECTION by the controller, before any lane built on Section 1

Section 1 is true as stated: both chart ends are places at infinity of the
original source. But it slid, without checking, into treating them as BOUNDARY
COMPONENTS in the sense of BUDGET. That extra step is FALSE in general, and the
condition deciding it is explicit.

BUDGET's boundary components are DICRITICAL places: those at infinity of the
source at which P and Q remain FINITE. At the z->infinity end the valuation is
the monomial weight v(x)=-beta, v(y)=+alpha, so

    v(P) = -max over supp(P) of (beta*i - alpha*j).

The corner (alpha p, beta p) lies ON the diagonal beta*i=alpha*j and contributes
0. A support point STRICTLY BELOW that diagonal, beta*i>alpha*j, contributes a
positive value and makes v(P)<0, i.e. P blows up and the place is NOT dicritical.
Hence

    the z->infinity chart end is a boundary component
      <=>  supp(P) and supp(Q) have NO point strictly below the diagonal.

Verified on explicit supports obeying the aligned rows: with alpha=1, beta=2,
p=2, adding the single monomial x (the point (1,0), strictly below) gives
v(P)=-2 and the place is not dicritical, while a support with points only on or
above the diagonal gives v(P)=0 and it is.

This meshes exactly with Theorem A of
research/resonance-regularity-reformulation-20260910/reformulation.md, from the
opposite side. That theorem's condition (ii), "every monomial satisfies
beta*i>=alpha*j", says every support point is ON OR BELOW the diagonal, and it is
equivalent to regularity of the chart coefficients. Dicriticality at
z->infinity says every support point is ON OR ABOVE it. The two conditions
therefore EXCLUDE EACH OTHER except in the degenerate case where every support
point lies exactly ON the diagonal; there P and Q both lie in C[x^alpha y^beta],
so they are algebraically dependent and the Jacobian vanishes.

CONSEQUENCE FOR THE LANES. The dichotomy must be handled, not assumed away:

(a) If some support point lies strictly below the diagonal, the chart ends are
    ordinary points of the divisor at infinity where the map blows up. The
    dicritical places lie elsewhere, at t->infinity in the chart, along the
    balancing directions t ~ z^delta. The dictionary then has to be built for
    THOSE places, not for the chart ends, and Section 2's question stands with
    that substitution.

(b) If no support point lies strictly below the diagonal, the chart ends are
    genuine boundary components and Section 2's question applies literally. In
    that case Corollary A' still forces a point strictly ABOVE the diagonal, so
    the configuration is not degenerate.

Determining which branch an actual counterexample in this sector must occupy is
itself a question worth answering, and it may be decidable from the strip bound
j-i <= (beta-alpha)p together with the aligned rows. Neither branch is assumed
here.

This correction is recorded rather than silently patched because Section 1 was
committed and the two lanes were dispatched against it.

## 6. OUTCOME: both lanes refuted the route, for one shared reason

Both lanes completed. Both refute the question of Section 2, independently and
by different methods, and their reasons agree.

DICTIONARY LANE (Theorem N, proved and script-verified). Neither chart end is a
dicritical place, for EVERY admissible (alpha,beta,p,q) — stronger than the
controller's Section 5 correction, which left it as a support-dependent
dichotomy. Three independent proofs: deck invariance forces every monomial of
A,B to satisfy r+alpha*s = 0 mod beta, and regularity at z=0 then makes the
z^(beta-alpha-1) coefficient of the bracket vanish, contradicting
[A,B]=c*beta*z^(beta-alpha-1); separately ord(dx^dy) at z=infinity is negative,
which would force a negative index; separately a dicritical z=0 makes the germ
the cyclic quotient 1/beta(1,alpha), where QS's conditions gcd(n,e)=1 and
q=-e mod n hold identically but n<e fails identically. Also proved: every
dicritical place has v(x)v(y)<0, and no monomial place is dicritical. So the
boundary components are infinitely-near places INVISIBLE to the toric picture,
and BUDGET/SR/ZC/UR/HS become untestable once the ends are gone. mu is only
bounded: 3 <= mu <= 2*alpha*beta*p*q - (alpha+beta)min(p,q).

GENUS LANE (Theorem F, proved and exhaustively verified). The generic-fiber
rank cap can never bite. A forced violation needs E(Delta) >= 4I(Delta)+6 for
the Newton polygon Delta, but E <= v <= 4I+5 always, using Scott's inequality.
Verified over all 1788530 convex lattice polygons with bounding box in [0,N]^2
for N=3..6, and over 2328 sector-admissible polygons. An explicit feasible
configuration exists for all eight minimal sectors. Scanning alpha+beta<=24,
6<=p<q<=60 with every recorded filter: 24162 sectors survive, ZERO excluded.
The exclusion never bites, so it does not even inherit the caps' QUOTED status.
The lane also handled the coordinate caveat properly (Lemma 0.1: P+bQ stays in
the sector shape) rather than ignoring that (MW) needs generic coordinates, and
it recorded a self-correction after its own script refuted a stronger claim.

THE SHARED REASON, which is the durable output. Both lanes say the same thing
from opposite sides: the two-line normal form controls the LEADING data — the
Newton polygon, the corner, the aligned rows — while the boundary of the
normalization is determined by the INTERIOR coefficients, which the rectangle
and aligned-row theorems deliberately leave free and which carry the entire
Puiseux data. That is why Descriptions A and B never met, and it explains this
session's pattern rather than adding another dead end to it.

POSITIVE BY-PRODUCTS RETAINED.
- Prop N6 (genus lane): a pole-free place, i.e. a boundary line, must lie over
  a valuation direction with alpha*u1+beta*u2<=0, the closed half-plane bounded
  by the chart direction (beta,-alpha), unless a facial polynomial of Q cancels
  exactly. So the chart direction is still the right one; it is the ENDS that
  are wrong, not the direction.
- Lemma G1 (genus lane): N+n_inf is the number of places at infinity of the
  generic fiber, so (MW) reads rank Pic^0 = n_aff - nu_P - 1 and N counts the
  places at infinity where Q stays finite. The first gap becomes exactly:
  show Q has a pole at EVERY place at infinity of the generic fiber of P,
  equivalently N=0.

WHERE THIS LEAVES THE ATTACK. The interior coefficients are now identified as
the load-bearing free data, by two independent routes. The one condition this
repository has that acts directly on them is that grad P vanishes nowhere, from
research/counterexample-target-20260910/critical-point-filter.md. That is the
proposal to pursue: impose nowhere-vanishing grad P on the normal form,
determine what it forces on the interior, and feed the result into N=0. It is
not one of the refuted shapes, and it is a proposal, not a result.
