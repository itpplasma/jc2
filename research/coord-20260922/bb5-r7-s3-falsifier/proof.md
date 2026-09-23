# R7 S3 falsifier: m_i cannot be pinned from the fixed-core construction; a transcription bug in bb4's table

- Claim: (1) the connector's fixed-core theorems (Theorem A/B,
  `research/connector-20260923/multi-active-fixed-core/proof.md`) cannot
  supply the local branch multiplicities m_i that Theorem L / the note-19-
  style cycle-type filter needs for S3, because those theorems are keyed to
  a common FINITE target fibre (Theorem A) or to global generic-meridian
  support size w_i (Theorem B), neither of which is Theorem L's local m_i,
  and S3 provably has no common finite fibre at all (bb3's degdrop.py).
  This is a structural non-applicability, not a computational gap. (2) A
  fresh, independently-written third method (row-HNF Smith-normal-form
  enumeration in native GAP, no reuse of bb4's code) reproduces bb4's
  underlying rho_order_filter.g computation exactly, but catches a
  TRANSCRIPTION error in bb4's proof.md summary table: (m_i=4, mu=8) is
  1/15 survivors, not the "0/15" printed there. Rerunning bb4's own script
  verbatim confirms 1/15 -- the script was always right, only the written
  table was wrong. This does not change the substantive verdict (no m_i in
  {2,3,4} empties the survivor list across mu<=8 either way).
- Evidence status: CLAIMED-EXCLUSION is NOT reached. Part (2) is
  EXACT-COMPUTATION-SCOPED (two independent GAP runs -- bb4's script rerun
  verbatim, and a fresh from-scratch script using a different algorithm --
  agree). Part (1) is AUTHOR-PROOF (a scope argument about what the cited
  theorems do and do not supply), unreviewed.
- Base commit: 3a5be80d.
- Cell: R7(i)/(v), attack 5 of FA/12 s.5 item 5, finishing the "pin m_i"
  gap left open by bb4-r7-s3-s4-falsifier and bb3-r7-cex-search-finish.
- Mechanism: read connector Theorem A (needs ONE finite target point a with
  p_i^{-1}(a) a SINGLETON for every active component) and Theorem B (w_i =
  mu - d_i, the GLOBAL support of one generic meridian, built from local
  factors summed over ALL ramification points of B_i, not a single marked
  point). Theorem L's m_i (excess-cost/proof.md) is instead the LOCAL cycle
  length at one marked singular point p of the hypothetical source's
  critical curve. w_i = m_i only in the special case of a single
  ramification point with r_x=1, eps_x=0 on that component -- an extra
  hypothesis the connector packet neither assumes nor derives for S3.
  Checked S3 against Theorem A's own hypothesis directly: components
  C1=(t^2,t^3+t), C2=(t^2+t,t^3); p_1(t)=t^2, p_2(t)=t^2+t. p_1^{-1}(a) is
  a singleton only at a=0 (t=0, r=2); p_2^{-1}(a) is a singleton only at
  a=-1/4 (t=-1/2, r=2). No common a. This reconfirms (does not newly
  discover) bb3's degdrop.py finding by a direct algebraic check on the
  named coordinates. Since Theorem A's premise fails and Theorem B never
  produces a per-point m_i, the fixed-core packet supplies no numeric input
  to the cycle-type filter for S3 at all.
- Depends on: bb3-r7-cex-search-finish (pi_1(S3)=Z^2); bb4-r7-s3-s4-falsifier
  (cycle-type filter table, rho_order_filter.g, independent_check.py);
  connector Theorem A/B (AUTHOR-PROOF, unreviewed, read here for scope only,
  not extended or re-derived).
- Controls: punctured-plane C*xC pairs -- fails at the b=0 identity locus
  only (bb3 s.1: S1/S2 share a fibre there; S3/S4 do not, at any locus).
  Danielewski A^2->Y_(l+1) -- N/A, different map type, not exercised.
  Fold cusp W=(z^3+wz,w) -- fails budget (B) only (chi(CxC*)=0), the exact
  source of the m_i/cycle-type filter's wording (excess-cost calibration);
  not re-run here. Briancon (no mate) -- not tested. 3D control
  docs/control-normalization.md -- N/A, 2D computation, no A1-normalized
  active-curve incidence data supplied for it (connector proof.md s.7,
  explicit). RK maps -- not tested.
- First gap: no route in the current toolkit computes m_i for a support
  that is only a candidate (no actual Keller map constructed on it); the
  connector's own scope note (s.4/s.7) already flags this as "does not
  prove every active support admits such a fibre" and "does not produce a
  twist representation for every residual curve" -- S3 is exactly such a
  residual curve outside both scopes.

## 1. Why Theorem A does not apply to S3

Direct check on S3 = {(t^2,t^3+t), (t^2+t,t^3)} (bb2/bb3 naming): the two
finite-coordinate projections are p_1(t)=t^2 and p_2(t)=t^2+t, both degree
2. Theorem A needs ONE a in C with p_1^{-1}(a) and p_2^{-1}(a) EACH a
singleton (i.e. both branch points of the respective double covers). p_1
branches only at a=0; p_2 branches only at a=-1/4 (discriminant of
t^2+t-a is 1+4a, zero at a=-1/4). These values differ, so no single a
puts both preimages at a single point. This matches the pure-power ideal
computation in `bb3-r7-cex-search-finish/degdrop.py` (S3: "NO common
fibre, a1=0 != a2=-1/4") exactly, confirmed here independently via the
elementary discriminant computation rather than the Groebner-basis route.
Theorem A is therefore inapplicable to S3 as given -- consistent with the
task statement that S3's shared end at infinity, not a shared finite
fibre, is what makes SP/product theorems fail here.

## 2. Why Theorem B does not supply m_i either

Theorem B's w_i (`research/connector-20260923/multi-active-fixed-core/proof.md`
s.1-2) is defined as mu-d_i, the size of the support of ONE GENERIC
meridian, and is shown (eq. (2)-(3) there) to equal the SUM sum_(p,beta)
of local branch-factor supports over every singular point p and branch
beta of B_i -- a global invariant aggregating (possibly many) local
contributions. Theorem L's m_i is the cycle length at ONE marked such p.
The connector packet gives no decomposition of w_i back into per-point
m_i's for an unspecified (not-yet-realized) source; doing so needs the
actual critical curve of a Keller map with support S3, which is precisely
the open existence question. Pinning m_i by fiat (e.g. setting m_i=w_i,
assuming a single ramification point) would silently assume S3 already has
a Keller realization with a specific ramification pattern -- circular for
a falsifier task whose job is to test whether such a realization can
exist at all.

## 3. Fresh third-method GAP cross-check, and the table correction

`independent_gap_check.g`: enumerates index-mu (mu=1..8) sublattices of
Z^2 in row-HNF form (a,b;0,d), a*d=mu, 0<=b<d, computes ord(e_1 mod L) and
ord(e_2 mod L) by direct integer solve (no FpGroup, no LowIndexSubgroupsFpGroup,
independent code path from both of bb4's methods). Result reproduces
bb4's table for every (m_i,mu) pair EXCEPT (m_i=4,mu=8), where it gives 1
survivor, not bb4's written 0. Verified by hand: L = row-span{(2,2),(0,4)}
has index 8; smallest n with n*(1,0) in L is n=4 (p=2,q=-1: (4,4-4)=(4,0));
smallest n with n*(0,1) in L is n=4 (p=0,q=1: (0,4)). Both orders exactly
4, confirming a genuine (m_i=4,mu=8) survivor.

Rerunning bb4's own `rho_order_filter.g` verbatim (unmodified, this
session) reproduces "mu=8: 1 of 15 survive ord(a)=ord(b)=4" in its raw
per-subgroup listing -- the SCRIPT was correct all along; only the summary
table typed into bb4's proof.md read "0/15" where the script's own output
says 1/15. This is a documentation bug, not a computation bug: bb4's two
methods (GAP FpGroup, Python HNF) both independently compute the correct
value; the error is in the hand-transcribed markdown table only. It does
not change bb4's verdict (no m_i empties the survivor list across mu<=8
either way, since m_i=2 and m_i=3 already had nonzero survivors at small
mu, and m_i=4 already had survivors at mu=4).

## 4. Verdict and checkpoint

**S3**: still not excluded at mu<=8 for m_i in {2,3,4} (verdict unchanged
from bb4, table corrected). The connector's fixed-core construction, read
on its own stated scope, structurally cannot supply the m_i this filter
needs for S3: Theorem A's common-finite-fibre hypothesis fails on S3 by
direct check (s.1), and Theorem B's w_i is a different, aggregate,
source-dependent quantity that is not computable without first assuming a
Keller realization (s.2) -- exactly the object under test. This retires
attack-5's "pin m_i from the fixed-core construction" sub-step as
currently stated: it needs either an actual candidate Keller map on S3
(not merely its target-side support curves) or a genuinely different,
target-side-only argument bounding m_i, neither of which this session
produced. Flag: no-progress on exclusion, but a genuine (small) correction
to the record and a clean scope boundary for future attempts. Not reached:
extending the filter past mu=8; a source-side construction attempt for S3;
review of this file.

## Files

`independent_gap_check.g` (part 3, fresh third method, native GAP,
row-HNF), `debug.g` (hand-verification trace for the mu=8 discrepancy),
both run under `timeout 60` (well inside the 120s budget; each completes
in under 2s).
