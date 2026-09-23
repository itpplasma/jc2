# R7 (10,15) joint-reflection member: candidate build, member certification incomplete

- Claim: a candidate (10,15) joint-reflection member (m=5,k=3,N=7) was constructed with
  X(t^2) (deg X=5), y=t*H(t^2) (deg H=7) satisfying the LOCAL admissibility conditions of
  w7r2 Lemma R Step 2 (H squarefree, H(0)!=0, X'(root of H)!=0 at every root). No pi_1
  computation on this member was reached; the GLOBAL nodal certification (no double points
  beyond the 7 described ones) is unfinished.
- Status: OPEN (member not certified). Only the (6,9) control replay is EXACT-COMPUTATION-SCOPED.
- Base commit: d718d245.
- Depends on: w7r2 (Lemma R, AUTHOR-PROOF) and w8r1 (Lemma H, AUTHOR-PROOF for d=1 only);
  both left m>=5 / d>=3 OPEN, matching this checkpoint's outcome.
- Control (6,9): REPRODUCED. control_69_replay.log: pi_1(C^2\C_1) = <x0|> (1 gen, 0 rel),
  abelianization (0,) i.e. Z. Matches w7r2 exactly.
- Control C3 (docs/control-normalization.md): not run; fails structurally at Lemma R Step 3
  (no AMS for a C^3 surface), as recorded in w7r2/w8r1 — inherited, not re-derived here.
- Control punctured plane C*xC / RK (research/coord-20260922/unconventional/ideas.md s.3):
  named per task instruction: these pass group tests but fail (B) (chi(source) != 1);
  not re-run here, inherited from w7r2/w8r1.
- Control nonabelian (t^4+4t, t^6+6t^3+6t^2): ATTEMPTED, RESULT INCONSISTENT WITH EXPECTATION —
  sirocco fundamental_group returned <x0|>, abelianization Z (abelian), not the nonabelian
  group the task says this control "must" give. Not resolved; flagged as an open discrepancy,
  not used to certify anything.
- First gap: L-injectivity (no extraneous double points on the parametrized (10,15) curve
  beyond the N=7 pairs t=+-sqrt(s_j)) was not certified. The direct resultant test (below)
  is inconclusive within the compute budget.
- Files: build1015.sage/.log(inline), implicit1015.sage, sing_check.sage, node_check.sage,
  control_69_replay.sage/.log, control_nonabelian.sage/.log, SHA256SUMS.txt.

## 1. Candidate member (local admissibility only)

X(s) = s^5 - s^4 + 2s^3 - 3s + 1, H(s) = s^7 - s^5 + s^4 - 2s^2 + s + 3 (build1015.sage).
Verified exactly (QQ): deg X=5, deg H=7, H squarefree, H(0)=3!=0, 7 distinct roots of H,
X'(s_j) != 0 at every root (BAD list empty), H'(s_j) != 0 at every root (squarefree gives
this automatically). These are exactly w7r2 Lemma R Step 2's admissibility conditions on
(P,H); by that Step's argument the ONLY way two parameter values t1 != t2 give the same
point (x(t)=X(t^2), y(t)=t H(t^2)) is t2 = -t1 with H(t1^2) = 0 (7 pairs -> 7 nodes),
PROVIDED L (image of s -> (X(s), sH(s)^2)) is injective. That provision is the unproved part.

Implicit curve (implicit1015.sage, resultant elimination of t, QQ exact): degree 15 in x,
degree 10 in y, matching the (km, 2m) shape of the (6,9) template (there: 9 in x, 6 in y).
Full polynomial recorded in implicit1015.sage output (34 terms).

## 2. Node certification attempts (inconclusive)

sing_check.sage: mod p=32003, computed gcd(res(g,g_x,Y), res(g,g_y,Y)) as a candidate for
the x-coordinates of the full singular locus of the degree-15 implicit curve. Got degree 118,
factoring as (X+8559)^4 * (deg-7 poly)^2 * (deg-25 poly)^4. The deg-7 factor at multiplicity 2
is consistent with 7 simple nodes, but the other two factors were not diagnosed (could be
elimination artifacts from the projection - e.g. ramification of the x-projection unrelated
to singularities of the curve itself - or could be genuine extra singular/base points). Not
resolved: this computation alone does not certify "exactly 7 nodes and nothing else."

node_check.sage: direct test of L's injectivity, mod p=32003. Solved X(s1)=X(s2) and
s1 H(s1)^2 = s2 H(s2)^2 for s1 != s2 (removing the diagonal factor (s1-s2), which appeared
with multiplicity exactly 1 in gcd(F1,F2)). The residual resultant (eliminating s2) has
degree 52, factoring as const * (deg 2) * (deg 25) * (deg 25), i.e. NOT the zero polynomial.
This means naive squared-equation solutions with s1 != s2 exist mod p=32003; whether any of
them lift to genuine collisions of the (unsquared, sign-correct) t-parametrization was not
checked (needs testing t1 H(t1^2) = +t2 H(t2^2), the correct sign, against each candidate
root, and lifting mod-p roots to characteristic 0) — not done inside the time budget. This is
the first gap: either (a) this specific (X,H) pair is not admissible at the global level and
a different random choice is needed, or (b) the degree-52 residual is entirely a resultant
artifact (spurious common factors introduced by the two-step elimination) and the member is
in fact clean. Both are open.

## 3. Control reproduction

(6,9), rerunning w7r2's zvk69.sage verbatim in this directory (control_69_replay.sage):
sirocco zariski_vankampen.fundamental_group on C_1 directly, projection to x. Result:
1 generator, 0 relators, abelianization (0,) = Z. Matches w7r2 exactly (control PASS).

Nonabelian control attempt on C_* = (t^4+4t, t^6+6t^3+6t^2) (control_nonabelian.sage):
built the implicit curve exactly over QQ (degree 6: x^6+24x^5-2x^3y^2+...-2944y, see log),
ran sirocco fundamental_group. Result: 1 generator, 0 relators, Z — abelian, contradicting
the task's stated expectation that this control "must come out nonabelian." Not diagnosed:
possible causes are a wrong reading of the intended curve from the task text, a sirocco
default (e.g. `projective`/`puiseux` strategy) needing an explicit flag for this curve, or
the specific (t^4+4t, t^6+6t^3+6t^2) parametrization not actually being the intended
two-cusp example. This discrepancy is reported, not resolved, and nothing is claimed from it.

## 4. Non-claims

- No (10,15) member is certified as admissible; U1* is not tested on any m>=5 member here.
- No pi_1 route (a) or (b) was run on the (10,15) candidate: step (1) of the task (member
  certification) was not finished, so step (2) (pi_1 by two routes) was not reached.
- The nonabelian control did not reproduce the expected result; treat it as unverified, not
  as evidence for or against U1*.
- The (6,9) control PASS is a genuine, independent-of-this-task reproduction of w7r2's result
  using w7r2's own script, run fresh in this directory.
- No counterexample candidate, no new exclusion theorem: this checkpoint stops at the first
  gap in member certification, as instructed.
