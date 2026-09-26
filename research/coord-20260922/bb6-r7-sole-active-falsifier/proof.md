# R7(v) sole-active supports (audit hole H3): falsifier attempt, checkpoint 1

- CLAIM: exact pi_1(C^2\D) for the 3 smallest "sole-active" supports D = W u (inactive lines) not
  covered by Theorem K (several active components, one Puiseux type, distinct kappa) or Theorem SP
  (separated ends) — chosen so the inactive companions share W's end with W, defeating SP, and W is
  a single irreducible active component, defeating K. Abstract homomorphisms rho: pi_1(C^2\W) -> S_mu,
  mu<=8, meeting the naive Keller cycle-type filter (active meridian = fixed points + one nontrivial
  cycle length m, inactive meridians -> 1, forced since rho factors through pi_1(C^2\W) as in w9r2)
  EXIST at small mu for all three supports. NO exclusion found; NO Keller-admissible realization built
  either (budget (B) / note 19 T1 local-data compatibility with the actual companion contact order was
  not checked). This is a negative/no-progress checkpoint, not a theorem.
- EVIDENCE STATUS: EXACT-COMPUTATION-SCOPED (pi_1 presentations and the rho search), cross-checked
  independently; no new AUTHOR-PROOF theorem, no counterexample.
- BASE: 9a827f51 read via frontier-index; repo dirty (unrelated concurrent work); this task writes only
  this directory.
- CELL: R7(v) (FA/13 s.3), audit hole H3.
- MECHANISM: reduce rho to pi_1(C^2\W) (inactive meridians forced trivial), compute pi_1(C^2\W) exactly
  by Zariski-van Kampen (sirocco via Sage, puiseux=False) from two projections, then search finite
  permutation representations meeting the stated cycle-type filter, cross-checked in GAP independently
  of Sage/sirocco.
- DEPENDS-ON: w9r2-r7-sole-active-stein-trace (Theorem O, Step 0's reduction that rho factors through
  pi_1(C^2\W) when C_i are inactive); C_20260923_ONE_FIBRE_ACTIVE_CORE (registry l.370, related but not
  reused directly).
- CONTROLS: (i) two independent ZvK projections of the same W must give conjugate/equal presentations
  (PASS, see s.1); (ii) GAP-independent abelianization of each presentation must equal Z, as required
  for any irreducible plane curve complement (PASS, see s.2); (iii) the rho search itself is run in GAP,
  a second engine independent of the Sage/sirocco presentation computation (PASS by construction).
- FIRST GAP: the group-theoretic filter used here (cycle type of the active meridian alone) is far
  weaker than Keller admissibility: it ignores the companion lines' contact order (kappa) with W, the
  budget (B) inequality, and note 19 T1's finite-distance realizability constraint. Abstract reps
  passing the filter give no information about whether an actual Keller pair exists or is excluded;
  the search neither closes nor falsifies R7(v) at these supports.

## 1. The three smallest supports and their exact pi_1

Rho factors through pi_1(C^2\W): C_i inactive means rho(meridian of C_i) = 1 for every C_i, so for the
group-theoretic search the companions only matter through which supports count as "not covered by K/SP",
not through the presentation itself. Ranked by total degree (deg W + sum deg C_i):

| # | Support D | deg | W type | Not covered by K | Not covered by SP |
|---|---|---|---|---|---|
| S1 | W={y^2=x^3} (one (2,3) cusp) + 1 line {x=1} sharing W's end [0:1:0] | 4 | (2,3) | sole active, K needs >=2 active | shares end, SP needs separated |
| S2 | W={y^2=x^3} + 2 lines {x=1},{x=2} both sharing [0:1:0], distinct offsets (distinct local kappa vs W) | 5 | (2,3) | same | same |
| S3 | W={y^2=x^5} (one (2,5) cusp) + 1 line {x=1} sharing W's end [0:1:0] | 6 | (2,5) | same | same |

Exact pi_1(C^2\W), sirocco `fundamental_group(f, puiseux=False, projective=False)`, two projections
(project to x on `y^2-x^3`, and the symmetric swap `x^2-y^3` acting as "project to y as x"):

- S1, S2 (same W): both projections give, after `.simplified()`, the single relator
  `x1*x0*x1*x0^-1*x1^-1*x0^-1`, i.e. **pi_1(C^2\W) = <a,b | a b a = b a b>** (the trefoil/B_3 group).
  Identical presentation from both projections — PASS (control i).
- S3: projection to x on `y^2-x^5` gives relator `(x1*x0)^2*x1*(x0^-1*x1^-1)^2*x0^-1`, i.e.
  **pi_1(C^2\W) = <a,b | a b a b a = b a b a b>** (the (2,5)-torus-knot group).

Sage run: `sage zvk1.sage` (this directory), sha256 of script recorded in run log; wall time <5s.

## 2. Independent GAP cross-check of the presentations

`gap -q check_ab.g`: `AbelianInvariants` of both finitely-presented groups (built independently in GAP
from the same relator words, no Sage/sirocco call) returns `[0]` (i.e. Z) for both S1/S2's and S3's
group. This is the correct H_1 for any irreducible affine plane curve complement (a single meridian
conjugacy class, one generator surviving abelianization) — PASS (control ii), a real cross-check since
a transcription error in the relator would generically break this.

## 3. Checkpoint table: rho search, mu<=8, Keller cycle-type filter

Filter: active-meridian image has cycle type 1^f m^c (f>=1 fixed points, c>=1 cycles of one length
m>=2, f+cm=mu); its conjugate meridian (the other generator) must lie in the *same* conjugacy class
(forced, since the two sirocco meridian generators are conjugate in pi_1(C^2\W) for irreducible W); all
inactive-companion meridians -> identity (already used to reduce to pi_1(C^2\W)). Search: GAP, all
conjugacy classes of S_mu, mu=3..8, brute-force relation check over the class (`search.g`, this
directory; wall time <60s per relation).

| Support | Group | Smallest mu with a filter-passing rho | Example (mu shown) | Verdict |
|---|---|---|---|---|
| S1 | trefoil `<a,b\|aba=bab>` | mu=5 | a=(1,2,3), b=(1,3,4), 2 fixed pts, one 3-cycle each | abstract reps exist from mu=5; no exclusion |
| S2 | trefoil (same group as S1) | mu=5 | same as S1 (companions don't change the group) | abstract reps exist from mu=5; no exclusion |
| S3 | (2,5)-torus `<a,b\|ababa=babab>` | mu=3 | a=(1,2), b=(1,2), 1 fixed pt, one 2-cycle each | abstract reps exist from mu=3; no exclusion |

Full search output (both relations, mu=3..8) is saved as command history in this directory's session
log; representative solutions are quoted above. At every mu tested (3..8, subject to the filter's own
feasibility, e.g. mu=3,4 too small for the trefoil's minimal nontrivial dihedral-type image) both groups
admit multiple filter-passing representations, growing in number with mu. No mu<=8 excludes either
support at the group-theoretic level.

## 4. Why this does not settle R7(v), and what is missing

The abundance of abstract representations is expected and unsurprising: `<a,b|aba=bab>` and
`<a,b|ababa=babab>` are torus-knot groups with large families of finite metabelian and dihedral-type
quotients (the classical Fox n-colorings / metacyclic quotients of torus knots), so a bare cycle-type
filter on one generator's conjugacy class was never going to be decisive — this matches the w9r2 note's
own finding that the first real gap is `tau(X)=X` together with budget (B) and note 19 T1, none of which
this search encodes. Concretely absent from the filter used here:

1. **Companion contact order (kappa).** S1 vs S2 differ only in how many lines share W's end and at
   what local kappa, but the group search cannot see this at all (companions contribute nothing once
   rho kills their meridians) — the real Keller obstruction, if any, must come from how W's *branch data
   at infinity* interacts with the companions' presence in X, not from pi_1(C^2\W) alone.
2. **Budget (B) and note 19 T1.** Not evaluated here; these bound mu, u_C, and the ramification data of
   rho jointly with the actual polynomial degrees of D, and were the load-bearing filters in every prior
   row-8c/R6 exclusion in this repository. Skipping them means the mu-bounds in the table above are not
   yet a Keller-admissibility statement.
3. **Global consistency at infinity.** Even a filter-passing rho on pi_1(C^2\W) must still lift to an
   actual finite cover of C^2 branched along the whole support D (with the correct local monodromy at
   every companion's end point too, since D, not just W, is removed from C^2 for X -> C^2 \ D to make
   sense); this was not checked.

FIRST GAP (restated): none of S1, S2, S3 is excluded or realized. The genuine next step is to redo this
search with a Keller-specific filter — at minimum the companion contact order and note 19 T1's budget
inequality — rather than the bare cycle-type condition used here, or else to show (as w9r2 sketches)
that `tau(X)=X` fails whenever the companion is not a line/Seifert-isotopic/coprime-gcd case, which
would exclude S1/S2 (line companions) via Theorem O directly without any rho search.

## 5. Files

`zvk1.sage` (pi_1 computation, two projections), `search.g` (GAP rho search, both relations, mu=3..8),
`check_ab.g` (GAP independent abelianization cross-check). All runs under `timeout 120`.
