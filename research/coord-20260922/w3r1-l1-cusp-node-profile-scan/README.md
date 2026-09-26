# L1 cusp+node profile scan: P2, P3 both excluded (abelian complement)

| Card | |
|---|---|
| Claim | P2=(t^3+at^2,t^4+bt^3) and P3=(t^4+at^3,t^5+bt^4), the minimal open cusp+node profiles for residual (a), both have pi_1(C^2\Gamma)=Z. Both are excluded as JC2 counterexample candidates by abelianness alone; no nonabelian-quotient stage was reached. |
| Status | EXACT-COMPUTATION-SCOPED (curve certification + pi_1=Z, both curves) |
| Base | fbceba9a. Writes only this directory. |
| Curves | P2 (deg 4, A_2 cusp + 2 nodes), P3 (deg 5, T(3,4)=E_6 cusp + 3 nodes); both smooth at infinity |
| Index bounds | N/A (excluded before the transitive-representation stage) |
| Cross-check | 2 rational seeds each (a,b)=(2,1),(3,-2) for curve certification and pi_1; P2 pi_1 additionally re-run after a coordinate shift x->x+y; control curve B_4 run through the identical pipeline and returns a genuinely nonabelian 3-generator presentation (rules out a pipeline bug forcing trivial output) |
| Survivors | None (both curves excluded) |
| First gap | Sage `zariski_vankampen.fundamental_group` is trusted as correctly computing pi_1(C^2\Gamma) by consistency with this project's existing pi1.sage/bm.sage scripts, but its output was not independently re-derived from the raw braid words by hand; P3's node transversality (ordinary vs. tacnode) was checked only via genus/delta bookkeeping, not directly re-verified after a solver timeout (see sec. 4). |

## 1. Purpose and scope

This packet is the counterexample-side search on the minimal open profile of
residual (a) (see PURPOSE in the task): an irreducible polynomial curve with
one unibranch cusp plus ordinary nodes and nothing else, at the two smallest
admissible parameters. Immersed curves are excluded by (4.2); purely cuspidal
curves by C/284. It is also intended as an independent behavioural oracle
for the same-tube stable-letter family
(`research/frontier-global-20260920/C/same-tube-stable-letter-boundary-obstruction-20260921.md`,
review 306, CONDITIONAL-ONLY: the adapter identifying an actual polynomial
curve's boundary marking with section 2/3 is missing). Both P2 and P3 are
excluded before reaching that adapter question, so this packet does not
supply the missing adapter; it only removes these two profile instances from
the search space.

The previous attempt at this class of scan
(`research/coord-20260922/edge-scan-graph-duals/README.md`) was blocked
because an exported GAP low-index presentation could not be traced back to
name which generator is the cusp meridian vs. the node meridians (all
conjugate, identical cycle type). This packet avoids that trap entirely by
computing the labelled braid monodromy and ZvK presentation directly from
the curve's own resultant with Sage's `zariski_vankampen` module (the same
module already used by `research/coord-20260922/unions-realize/pi1.sage` and
several `bm.sage` scripts in this tree), so strands are tracked through
actual local braids rather than reconstructed after the fact from an
anonymized quotient.

## 2. Curve certification (exact)

`verify_curves.py` computes, for two rational seeds per curve
((a,b)=(2,1) and (3,-2)):

- the order of vanishing (ord_t x, ord_t y) at t=0: (2,3) for P2 (A_2 cusp,
  delta=1), (3,4) for P3 (T(3,4)=E_6 cusp, delta=3);
- the implicit plane-curve degree via `resultant`: 4 for P2, 5 for P3
  (`bm_P2.sage`/`fg_P3.sage` recompute the same resultant independently and
  agree);
- the node locus, by symmetric-function reduction of
  (x(t1)-x(t2))/(t1-t2)=0, (y(t1)-y(t2))/(t1-t2)=0 to a single polynomial in
  s=t1+t2 (after eliminating p=t1 t2 from the linear-in-p equation for P2,
  resp. the analogous elimination for P3), then solving the univariate
  polynomial in s exactly. P2: s^2+2as+ab=0 after discarding the degenerate
  s=0 root, giving exactly 2 nonzero unordered pairs {t1,t2} for both seeds.
  P3: the analogous cubic in s gives exactly 3 nonzero pairs for both seeds
  (`fg_P3.sage`/hand check in session log; script not retained standalone,
  reproducible from the (s,p) reduction in this README section).

Cross-check (independent method, not the same algebra): genus/delta
bookkeeping. Arithmetic genus of a degree-d plane curve is (d-1)(d-2)/2: 3
for P2 (d=4), 6 for P3 (d=5). A rational parametrization forces
delta_total = p_a. Affine delta = delta(cusp) + #nodes exactly accounts for
this (P2: 1+2=3; P3: 3+3=6) with the point at infinity contributing 0,
consistent with the standard fact that a polynomial curve with
gcd(deg x,deg y)=1 has a smooth point at infinity. This matches the found
node counts exactly on both curves and both seeds, and is a genuinely
independent check (it does not touch the (s,p) elimination at all).

Transversality (ordinary node, not tacnode): verified directly for P2 on
both seeds via the tangent-vector cross product at each node pair (all 4
checked cases nonzero, i.e. transverse). For P3 the direct cross-product
check did not finish inside the 60s cap on the second solve step (quartic
resultant in s); only the indirect genus/delta argument was completed, which
is consistent with (but does not by itself force) ordinary nodes -- see gap.

## 3. Fundamental group (first checkpoint)

`fg_P2_raw.sage`, `fg_P3.sage`, `fg_B4.sage` (all run under `sage`, wall time
1-2s each). For each curve, `fundamental_group(F, simplified=False)` builds
the raw ZvK presentation (one generator per strand of the x-projection, one
relator per critical fibre), then `.simplified()` applies Tietze
transformations.

- P2 (a,b)=(2,1): 3 strands, 4 branch points (matches the cusp+1 vertical
  tangent+2 node x-values found in sec. 2) -> raw presentation 3 gens/4
  rels -> simplifies fully to the free group on 1 generator, 0 relations.
  Same result for (a,b)=(3,-2), and for (a,b)=(2,1) after the coordinate
  shift x -> x+y (4 strands there, still collapses to rank-1 free).
- P3: 4 strands, 6 branch points -> raw 4 gens/6 rels -> simplifies fully to
  the free group on 1 generator for both seeds.
- Control: B_4=(t^3-3t,t^4-2t^2) through the identical pipeline gives 3
  gens/3 rels raw, and **does not** collapse: `.simplified()` still has 3
  generators and two genuine braid-type relations (x1x2x1=x2x1x2,
  x1x0x1=x0x1x0) plus a commutation (x0x2=x2x0). This rules out a
  systematic pipeline bug that would force every curve to a free group; the
  method distinguishes abelian from nonabelian cases correctly on a known
  case. (This is a pipeline sanity check only, not a re-derivation of the
  S_4 quotient or of the edge-scan regression's chi(X\Z) numbers; those were
  not rerun here -- see CONTROLS below.)

**Verdict: pi_1(C^2\Gamma) = Z for both P2 and P3.** An irreducible curve
complement's abelianization is always Z (all meridians conjugate), so the
substantive content is that the full group already equals its
abelianization -- fully free-group-collapsible under Tietze moves, on 3
independent runs for P2 and 2 for P3. Since G is abelian, **both curves are
excluded outright** (task instructions: "then the curve is excluded
outright, since pi_1 is abelian"). The nonabelian-quotient / transitive
representation stage (LowIndexSubgroups, Theorem Sigma filter, etc.) was not
reached because neither curve produced a nonabelian G.

## 4. Controls

- B_4 regression: **not** rerun in the edge-scan-graph-duals sense (that
  script uses `sigma_check.py` against `pi1-lattice/covers.txt`, a different
  GAP-based pipeline). What *was* rerun is the present sage-based
  `fundamental_group` pipeline on B_4 as a pipeline sanity check only (sec.
  3); it is consistent with B_4 having a nonabelian pi_1 (as required for
  its known S_4 cover) but does not itself reproduce the mu, sum-Delta,
  chi(X\Z) table from the earlier regression.
- Keller-hypothesis-before-filter check: this packet's filter is "G
  abelian -> exclude", which uses no Keller/Jacobian hypothesis at all --
  it is a topological fact about any irreducible curve with the given
  singularity profile, Keller or not. It would therefore also fire on the
  RK D_4 control (`research/coord-20260922/r1-rk-controls-t123/`, S_G
  reducible) if that control's pi_1 happens to be abelian; this was not
  checked here (out of scope: the RK control's curves were not read). No
  later filter line (retained-sheet, Theorem Sigma, chi(X\Z)=1) was reached
  for either P2 or P3, so no comparison against the RK control's expected
  pass/fail pattern was possible this session.

## 5. Files

`verify_curves.py` (curve certification, sympy), `bm_P2.sage` (resultant +
braid monodromy, P2), `fg_P2.sage`/`fg_P2_raw.sage` (fundamental group, P2,
raw+simplified, 2 seeds + 1 coordinate shift), `fg_P3.sage` (fundamental
group, P3, 2 seeds), `fg_B4.sage` (control). All rerunnable; each sage
script completes in 1-3s wall time.

## 6. Exact first gap

Both curves are excluded by abelianness, so the intended next stage
(enumerate transitive rho, filter by cusp/Keller cycle type, Theorem Sigma,
chi(X\Z)=1, b1 vs. PB) was never reached and there is nothing to report
there. The actual open items are: (i) P3 node transversality not directly
re-verified (sec. 2, solver timeout) -- low risk given the genus/delta
cross-check, but not certified to the same standard as P2; (ii) whether
Sage's `fundamental_group` is itself correctly implementing ZvK was checked
only by consistency with prior in-repo usage and the B_4 nonabelian control,
not by an independent second implementation (e.g. Singular's `zeroset`/
`browder` route or a hand ZvK derivation) -- a genuine independent-method
cross-check of the pi_1=Z conclusion itself is the natural next step if this
result is to be relied on for excluding these two profile instances
permanently; (iii) larger members of the same profile family (higher
degree, e.g. P4=(t^5+..,t^6+..)) were not attempted -- no claim is made
about the family beyond n=4,5.
