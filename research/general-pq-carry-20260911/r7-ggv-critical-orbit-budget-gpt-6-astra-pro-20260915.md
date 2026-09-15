# R7 continuation: a critical-orbit budget beyond Riemann-Hurwitz

15 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, using
Epstein's cited preprint theorem at the exact scope in section 1.
The arbitrary c=0,b!=0 sector remains OPEN. Here c=[y^2]A, not the miner's m.

```text
TERMINAL CLAIM: exclude every corrected normalized c=0,b!=0 scalar GGV lift.
ESTABLISHED: full m=0 ramification dictionary and residual polynomial G;
  exact rational-profile recognition in both m strata on this worker branch.
NEW CLAIM: marked parabolic fixed points need infinite critical-orbit tails;
  fixed critical points and poles cannot pay that budget. This proves a
  stronger degree inequality and an unbounded-location family exclusion.
FIRST GAP: profiles with enough remaining infinite critical tails survive
  this necessary inequality; m!=0 is not transferred from the m=0 dictionary.
FALSIFIER: a full m=0 lift violating (8), or a missed finite critical point.
FORBIDDEN: count ramification multiplicities as distinct infinite tails;
  assume contact residues or roots real; identify -Z and Z as dynamical maps;
  call a count-admissible tuple a solution; discard the full residual.
CHECK: check_r7_ggv_critical_orbit_budget.py; predictions stated before execution.
```

## 0. Provenance and scope

Own branch: worker/r7-ggv-global-divisor-connection-gpt-6-astra-pro-20260915.
Start head d3e71e0920c571756d53936cf3e377baa47fa8b6; main and max were
4a7add6104d021c2f2f3b0e903f66d15096b56c9. All current R7 branch heads
were inspected, and every nontrivial R7 continuation compared with main.
The temp branches equal main and have no mathematical delta. The two
R8 mixed-full-residual continuations were inspected: their origin lifting
and delayed-CRT construction do not supply the dynamical assertion below.
AGENTS.md, PLAN's current Route B/structure lines, the packet preamble and
original target were read. No controller dashboard or prior note is changed.

References, relative to this research directory:
[R] r7-ggv-ramification-defect-gpt-6-astra-pro-20260915.md, sections 1--5,
  checkpoint 2a2fbc72eb89bb6ae3ec7b462473566033479a29 (AUTHOR PROOF).
[Z] r7-ggv-odd-critical-map-gpt-6-astra-pro-20260915.md, sections 1--3.
[I] r7-ggv-infinity-rigidity-gpt-6-astra-pro-20260915.md, Theorems 1--2.
[R6] r6-mixed-moment-full-bounds-gpt-6-astra-pro-20260915.md, Theorem 3,
  and controller-uniform/reviews/r6-mixed-moment-astra-opus.md.
[C2] r3-resj-uniform-astra-c2-20260914.md, contact lemma in section 1.
These sources retain their existing evidence status; this note is not a review.

Throughout the new theorem assume the FULL scalar system with m=c=0,
b!=0, monic q of degree d>=3, deg A=2d, and its corrected initial conditions.
Set q=y^k HJ, k>=2. H contains all nonzero contacts with their complete
q-multiplicities; J contains all noncontacts with theirs. Set

 h=deg H, t=deg rad H, j=deg J, u=deg rad J,
 S=the squarefree simple-A subfactor of J, s=deg S,
 P=H^2 S, ell=2h+s, T=N/P, D=P-2yN, theta^2=d/3.

We treat the mixed case h>=1. All locations and coefficients may be complex.
From [R], with G monic and Q_J=2y(N'P-NP')+NP+2yN^2,

 Q_J=theta(2theta-1)y^(2k-2) J^2/(rad J) G,
 gcd(G,yHJ)=1, deg G=Delta=6h+2s-2d+u+1.                 (1)

This exact full-equation identity is an input, not a consequence of a
polynomiality-only CRT profile.

## 1. External theorem, with applicability checked

[E] A. L. Epstein, *Infinitesimal Thurston Rigidity and the Fatou-Shishikura
Inequality*, Stony Brook IMS Preprint 1999/1, arXiv:math/9902158v1,
Theorem 1 and the definitions immediately preceding it, PDF pages 1--2.
Source checked directly, including the rendered first two pages:
https://arxiv.org/abs/math/9902158 ; https://arxiv.org/pdf/math/9902158 .

For a rational map f of degree >1, [E] bounds its weighted count gamma(f)
of nonrepelling cycles by delta(f), the number of independent INFINITE
critical-orbit tails. An attracting, nonsuperattracting cycle weighs one;
a superattracting or repelling cycle weighs zero. For a multiplier-one
parabolic fixed point of multiplicity nu+1, its weight is nu, with one
additional unit when the real part of its iterative residue is nonpositive.
The iterative residue is (nu+1)/2 minus the holomorphic fixed-point index.

We use the theorem for an ordinary complex rational map of degree 2ell>=6.
It has parabolic fixed points, so is not a Lattes exception even in the
injectivity proposition used in [E]'s proof. No Newton-map-specific theorem,
polynomial-only theorem, real-root hypothesis or genericity is imported.
The fixed-point index is Res dx/(x-f(x)); the sign convention agrees with
[E]'s local form z -> z+z^(nu+1)+alpha*z^(2nu+1)+..., whose index is alpha.

## 2. Use f=-Z, not Z

Define the odd rational self-map of the x-sphere

 f(x)=-D(x^2)/(2xN(x^2))=x-1/(2xT(x^2)).                 (2)

[Z] proves reducedness and degree 2ell. Its critical divisor is that of Z,
but its fixed points are different; changing the sign is load-bearing.
Every finite fixed point lies over a root of P, since

 x-f(x)=P(x^2)/(2xN(x^2)).                               (3)

At a contact alpha of multiplicity e, either lift x0 has
f(x)=x+O((x-x0)^(2e)), with first nonzero difference of exact order 2e.
It is therefore a multiplier-one parabolic fixed point with nu=2e-1.
At a simple-A noncontact, each lift is superattracting: [R] gives critical
order 2f_beta-1>=1 there. Infinity is fixed and has multiplier

 lambda_infty=2theta/(2theta-1).                         (4)

Thus infinity is attracting and not superattracting if theta<0, and
repelling if theta>0. Both signs are real because theta^2=d/3, not because
any other coefficient or root is assumed real. The marked x=0 is a pole,
so has the finite orbit 0 -> infinity -> infinity.

Write i_alpha=Res_alpha T(y)dy. The fixed-point index at either lift of a
contact is i_alpha: equation (3) gives

 dx/(x-f(x))=2xT(x^2)dx=pi^*(T(y)dy), pi(x)=x^2,

and pi is unramified at that contact. Its iterative residue is therefore

 B_alpha=e_alpha-i_alpha.                               (5)

Let a_bad be the number of distinct contact locations with Re B_alpha<=0.
Each such location contributes two additional units in [E]'s count. Since
all other cycles have nonnegative weight, (2)--(5) give

 gamma(f) >= 2(2h-t+a_bad)+epsilon,
 epsilon=1 if theta<0, and 0 if theta>0.                 (6)

This lower bound does not claim that all periodic cycles have been listed.

## 3. Which critical points can have infinite tails?

Let v be the number of distinct REGULAR noncontact roots beta of q at
which N(beta)=0. Define

 G_pole=gcd(G,N), G_fin=G/G_pole,
 g=deg rad(G_fin).                                      (7)

These definitions keep repeated N and repeated G. At a root of N away
from yq=0, [R] gives ord G=ord N-1; hence G_fin and N are coprime.
The complete critical classification in [R] gives the following exhaustive
list. x=0 and every critical pole of f map to infinity in one step, so
have finite orbits. The simple-A noncontact lifts are critical fixed points,
so also have finite orbits. The only remaining possible sources of infinite
critical tails are the two lifts of each of the u-s-v regular noncontacts
with N!=0, and the two lifts of each root of G_fin.

Consequently delta(f)<=2(u-s-v+g). Different eligible critical points may
share a tail or be preperiodic; this only decreases delta. A repeated
critical point is counted ONCE, regardless of its ramification order.

**Theorem 1 (critical-tail budget).** Every full mixed m=0 solution obeys

             2h-t+a_bad+epsilon <= u-s-v+g.              (8)

Proof. Combine (6), the preceding upper bound and [E]. When epsilon=1,
round the integer inequality 2(2h-t+a_bad)+1<=2(u-s-v+g) upwards.
When epsilon=0 no rounding is needed. QED.

This is stronger than an unweighted ramification count: finite critical
orbits cannot support parabolic petals or the noncritical attracting infinity.
In particular f cannot be postcritically finite on any full contact solution.
The theorem concerns existence of infinite tails, not numerical iteration.

## 4. Degree-only consequences and genuinely new excluded families

Since g<=deg G_fin<=Delta, (8) implies

 2d <= 4h+s+2u+t+1-a_bad-epsilon-v.                     (9)

No lower bound on g is assumed; (8) is the more precise theorem.
The older R6 inequality was 2d<=6h+2s+u+1. Neither inequality dominates
for every profile. In particular when u<h+s and t=h, (9) is strictly
stronger, even after omitting a_bad, epsilon and v.

The ordinary residue theorem supplies one optional sign-free trigger.
The only finite poles of T are H and S, with residue one at S; hence
sum_contacts i_alpha=theta-s. Thus

 sum_contacts B_alpha=h+s-theta.

If theta>=h+s, at least one B_alpha has nonpositive real part, so a_bad>=1.
No individual contact residue is asserted real.

**Corollary 1 (arbitrarily many contact locations).** Fix integers n>=1
and j>=1. There is no full solution in the profile

 q=y^2 H(y)(y-beta)^j,
 H monic squarefree of degree n, H(0)!=0,
 beta H(beta)!=0,

where every root of H is a contact and beta is a simple zero of A, whenever

 j>floor(3n/2) for theta>0,
 j>floor((3n-1)/2) for theta<0.                          (10)

Proof. Here k=2,h=t=n,u=s=1,d=n+j+2, v=0. Omit only the nonnegative
term a_bad in (9). It becomes 2j<=3n-epsilon. QED.

For every n>=2, the entire positive-sign range floor(3n/2)<j<=2n passes
the R6 degree bound and the recorded origin, distinct-root and contact
multiplicity budgets, but is ruled out by (10). The total number of
nonzero locations is n+1 and is unbounded. These are excluded type profiles,
not constructed polynomial solutions and not another fixed-d CAS scan.
They are different from the earlier three-location theorem (one simple
contact, one simple-A noncontact, one regular noncontact).

**Corollary 2 (saturated residual).** If G=1, all remaining regular
noncontact roots with N!=0 must number at least 2h-t+a_bad+epsilon.
In particular G=1 is impossible when every noncontact is simple-A or a
zero of T. This closes that entire equality stratum, without bounding h.
It does not exclude every G=1 profile with regular noncontacts.

## 5. Hostile controls, limitations and first gap

The argument consumes the exact FULL m=0 ramification dictionary (1).
Large-degree CRT controls have many noncontact roots but a small-degree
Q_J, so they already fail that dictionary. They must not be used as full
lifts in (8). The earlier exact T-only checker also detects the fixed
48/243 profiles through u_1!=0, for both m strata; that test is retained,
not replaced by an assertion that (8) alone detects every non-solution.

A local residue-one pole of T need not have high critical order: the
2f_beta-1 order uses the full GGV residual. Likewise an arbitrary pole of
f can be critical yet have finite orbit. The checker explicitly tests
both hazards. Squarefree N is NOT assumed. The theorem does not use
real locations, drop a leading sign, or transfer the m=0 ramification
orders to m!=0. The other scalar and chart controls retain the exact
scope of [I]: no new chart-admission or perfect-power inference is made.

**First gap:** the inequalities leave profiles with sufficiently many
regular noncontacts or enough distinct roots of G_fin. No argument here
forces all their critical tails finite or makes their supply smaller than
(8). Arbitrary mixed-sector emptiness, the m!=0 sector, B16 and JC2 remain
OPEN. A further critical-orbit relation or a stronger algebraic restriction
from beta_T being constant is needed; it is not supplied by degree alone.

## Verification record

The companion checker derives the rational derivative and fixed-point-index
identities from definitions, checks the local charts including critical
poles, verifies the new arithmetic against the older inequalities, and
retains both signs. Its finite tests are regressions; the universal proof
is (1)--(9) plus the sourced theorem [E]. It cannot certify [E] by finite
computation. No independent referee or repository-wide gate is claimed.

Local verification: **114 PASS, 0 FAIL, 1.575 seconds**. All frozen
predictions matched. The theorem and its checker are committed together.
