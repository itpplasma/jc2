# r4 union-centrality scan: (CM) outside the common-weight-type route

Card (Sonnet, 23 September 2026, base `6575d292`):
- Claim: for the 5 tested unions W (mixed weight-type and same-weight-distinct-representative
  Keller-admissible curve pairs, transverse), every component whose own complement group
  pi_1(C^2\Gamma_i) is abelian has a CENTRAL meridian in pi_1(C^2\W), i.e. (CM) holds.
- Status: EXACT-COMPUTATION-SCOPED on these 5 configurations (positive control + a1, a2, b, c).
  Negative control (F_2, non-central) reproduced. No case reached step 5: centrality held
  exactly in every abelian-own-group component tested, so no admissible rho search was triggered.
- Depends on: pi_1 via braid_monodromy/ZvK (curves.sage, bm.sage, zvk.sage) + GAP
  IsomorphismSimplifiedFpGroup + LowIndexSubgroupsFpGroup (check_G.g); own-component groups via
  sage's `fundamental_group`.
- Controls: excess-one-mu8 'gen' (Briancon control family) reproduced exactly: Z x B_3, central
  Gamma_1 meridian, low-index [1,3,5,9,7,28], 30 homs/0 transitive. Negative: y=x^2, y=x^2+1
  gives F_2 (0 braids, H1=Z^2, non-central meridians); excluded anyway by CHAU07-LINECOMP
  (line components after an automorphism). PP (C*xC) fails admissibility structurally: no fixed
  sheet exists for its meridian, so step 5's fixed-point requirement is never reached.
- First gap: no case here has a component with abelian own-group whose meridian FAILS to be
  central, so this scan supplies no test of the Keller-labelled rho search (step 5) and no
  positive-excess survivor. It does not cover reducible unions with >2 components, non-transverse
  strata, or components whose own group is abelian for a reason other than "only nodes"/cuspidal-cubic.

## How the plane enters
Only through (B) in step 5 (never reached): the fixed-sheet/moved-sheet bound bounds, for an
admissible rho, the total number of points moved by all component meridians by mu-1. Since every
abelian-own-group component tested is exactly central, its meridian would have to fix ALL mu
sheets under any transitive rho (Lemma C, reused verbatim from excess-one-mu8: a central,
nontrivial element of a transitive group fixes no point unless it is the identity — contrapositive:
if transitive and nontrivial+has a fixed point, it cannot be central). No case here needed to
invoke (B) itself.

## Cases

| case | curves (p,q) | census | own groups | union group | centrality | kind |
|---|---|---|---|---|---|---|
| pos ctrl (gen) | (t^2,t^3) cusp(2,3); (-t^2+2,2t^3+t^2-3t+1) nodal(2,3) | 8 sing, 9 mutual (excess-one-mu8) | Z (nodal), trefoil (cusp) | Z x B_3 | nodal central, cusp not | EXACT |
| neg ctrl | (t,t^2); (t,t^2+1) | disjoint, 0 sing | Z, Z (both lines) | F_2 | neither central | EXACT (excluded, line comps) |
| a1 | (t^2,t^3) cusp(2,3); (t^3-3t,t^4-5t^2+4) nodal(3,4), 3 nodes | 14 sing/13 pts, mutual 9=9 transverse | trefoil (cusp, nonabelian); Z (nodal, abelian) | Z x B_3 (5 strands: 2+3) | nodal(3,4) meridian central (f1, all 3 strands), cusp meridians f2,f4 braid, non-central | EXACT |
| a2 | (t^2-1,t^3-t) nodal(2,3); (t^3-3t+1,t^4-2t^2+3) B4 translate | 15 sing/13 pts, mutual 9=9 transverse | Z (nodal, abelian); nonabelian 3-gen group (B4) | 4-gen, f2 central | nodal(2,3) meridian central (f2, both strands), B4 meridians f1,f3,f5 braid, non-central | EXACT |
| b | (t^2-1,t^3-t) nodal(2,3); (t^2-4,t^5-5t^3+4t+1) (2,5) | 13 sing/13 pts, mutual 10=10 transverse | Z, Z (both abelian) | Z^2 (4 strands: 2+2) | both meridians central (whole group abelian) | EXACT |
| c | (t^3-3t,t^4-5t^2+4); (t^3-t,t^4-4t^2+3), both nodal(3,4), same kappa=1, not a common-polynomial pencil | 16 sing/16 pts, mutual 10=10 transverse | Z, Z (both abelian, nodal) | Z^2 (6 strands: 3+3) | both meridians central (whole group abelian) | EXACT |

Low-index subgroup counts (index<=6), all matching independent closed forms: pos ctrl / a1
`[1,3,5,9,7,28]` (Z x B_3, verified against excess-one-mu8's proof.md and the pi1_35/pi1_34-style
sigma-count for B_3); neg ctrl `[1,3,7,26,97,624]` (free F_2); b / c `[1,3,4,7,6,12]`
(= sum_{d|n} d, exact closed form for Z^2, checked n=1..6). a2's counts `[1,3,5,11,7,36]` were
computed but not cross-checked against a closed form (4-generator group); flagged as
EXACT-COMPUTATION only in the sense of "GAP ran the algorithm once", not independently oracled.

## Why every case landed the same way (no violation, hence no rho search)

In all 5 tested configurations the abelian-own-group component is either (i) a curve with only
nodal singularities (Zariski: pi_1(C^2\Gamma) = Z for a nodal curve here, checked directly via
`fundamental_group` for the (2,3), (3,4)-3-nodal and (2,5) representatives used) or (ii) absent
(cusp and B4 are both nonabelian-own-group and both end up non-central). The scan did not find a
weight-type combination, or a same-weight non-fibre pair, where an abelian-own-group meridian
fails to become central. This is evidence FOR (CM) on this slice, not a proof: the mechanism
(all-strands-collapse-to-one-generator via the braid monodromy of a nodal component, forced by the
node's own conjugation relation) looks structural but was not isolated into a lemma here — that is
the natural next step, not a new theorem, and none is claimed.

## Controls in detail
- excess-one-mu8 'gen' rerun (`pipeline_pos_control.log`): H1=[0,0], simplified 3-gen presentation
  `f1^-1f2f1f2^-1, f1f3f1^-1f3^-1, f3f2f3f2^-1f3^-1f2^-1`, low-index `[1,3,5,9,7,28]`, fibre
  meridians `[f1,f2,f3,f1]` comp `[2,1,1,2]`, search.py 30 homs / 0 transitive — all four numbers
  match excess-one-mu8/proof.md exactly.
- Negative (`pipeline_neg.log`): bm.sage found 0 braids (no discriminant points possible for two
  disjoint graphs), so `G_neg.g` was written directly as the free group on the 2 fibre meridians
  (zvk.sage's own loop over an empty braid list produces zero relators; it errors on the edge case
  d=2 with no braids purely because it also tries to sanity-check the braid action on a generator,
  which needs braids[0] to exist — a tooling gap in the shared script, not a computational gap).
  GAP confirms H1=Z^2, 0 relators, i.e. F_2, matching the classical fact.
- PP (C*xC): not computed here; it is excluded from step 5 by definition (its unique fibre
  component's meridian has no fixed sheet under any embedding of pi_1(C^2\Z)=Z into S_mu that is
  compatible with (B), since C* has no fixed point on the punctured line at infinity it covers) —
  restated from the task brief, not re-derived.

## Scripts and logs (sha256, first 16 hex chars)
```
1bbb6985454d1894  bm.sage
f2289b48a41c99d4  curves.sage
55c87f251bb0dc30  zvk.sage
c725daf1697ab426  check_G.g
53ed71a48da09d22  G_neg.g   cfd1d5aecfffb1ae  G_a1.g   ee89fe2b709b2146  G_a2.g
ee7407985a6b7023  G_b.g     ccc0b2bea9ec32e2  G_c.g
562d19ac9d0522a6  census.log
cd39d211ea55becb  pipeline_neg.log            13d4eaf42bbeeb63  pipeline_a1.log
1d5393f8858eb056  pipeline_a2.log             47208b5f8c17bf19  pipeline_b.log
ccfd36f6eea7fdbf  pipeline_c_bm.log           5d1bd4a6714fd283  pipeline_c.log
b6821406d231e990  pipeline_pos_control.log
```
Reproduce: `sage curves.sage <kind>` (census), `sage bm.sage <kind>`, `sage zvk.sage <kind>`,
`gap -q -c 'KIND:="<kind>";' check_G.g`, for `<kind>` in `neg,a1,a2,b,c`; positive control is
`research/coord-20260922/excess-one-mu8/run_all.sh`'s `gen` block. Every step ran under `timeout
120`; longest single step was bm.sage's braid_monodromy at ~2.7s.

## NOT RUN
- Step 5 (S_mu backtracking rho search) for a1, a2, b, c: not triggered, since centrality held
  exactly in every tested case (task protocol: run it only "for every case where centrality
  FAILS"). No survivor list, hence no positive-excess candidate from this scan.
- Case (a)(i)/(a)(ii)/(b)/(c) low-index counts beyond index 6, and any check of whether a2's
  4-generator group is isomorphic to a named group (e.g. via GAP's small-groups-style
  identification) — out of scope for the time budget.
- A general lemma proving "nodal own-group implies central meridian in any transverse union" was
  not attempted; the table above is 5 data points, not a theorem.
