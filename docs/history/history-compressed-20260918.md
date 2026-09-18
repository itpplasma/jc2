# Compressed history, 8-18 September 2026

Written 18 September 2026 from the commit log, the ledger, the archived
dashboards and the integration notes, by a read-only historian agent, then
edited by the controller. History only: `PLAN.md` is the dashboard,
`docs/route-ledger.md` holds the controls. About 3,120 commits in ten days.

## Timeline

- **8 Sep.** Initial commit; boundary-carrier and rank-three control attempt.
- **9-10 Sep** (205 commits). Direct route: finite normalization implies no
  poles, Stafford transfer, half-sheet monodromy, Galois shortcuts, operator
  and characteristic-p boundary arguments. All refuted with explicit witnesses
  by 14 Sep (`docs/obstructions.md`). The decision log records an evidence
  near-miss: a pushed commit carried a script revision different from the one
  executed, caught by hash comparison.
- **11-13 Sep** (609). Corner machine R1-R6 at the `d=4` corner: front end,
  GGV starting corner, adapted chart, root-projection normal form, residual
  emptiness for `m=2` and `m=3`. `docs/hard-blockers-20260914.md` rates the
  general-`m` closure unreachable with present methods.
- **14 Sep** (311). Residual, pole-mass and descent work; B16 skeleton;
  external two-route audit consumed.
- **15 Sep** (893, the peak). Parallel lanes R4-R11 on many worker branches;
  heavy msolve probing; H10 emptiness reviewed CONDITIONAL-PASS.
- **16 Sep** (656). R9/R10 integrated (`docs/r9-r10-integration-20260916.md`,
  no promotion); R11 Gordian-knot lanes, one of which refuted its own top
  route; R12, R15, R16 begin.
- **17 Sep** (317). Pivot. `docs/critical-review-20260917.md`: the R1-R16
  apparatus is weight-homogeneous and cannot terminate; Heitmann's
  `gcd>=16` and GGV's shape classification applied to RNS for the first time;
  the whole CAS corpus shown to live in an excluded region. R17-R21 follow
  (RNS structure, residue method, approximate-root frame, Faber scalarity),
  then R22 (last independent review), R23 (shared face, nonsplitting), R24
  (global approximate root; target membership refuted the same day), R25
  (nodal survivor, monodromy, braid-at-infinity frontier).
- **18 Sep** (124 by 07:22). R25 six-sheet work, then R26: external GGHV
  import, `(72,108)` audit, `(75,125)` F2 chain of 23 packets, seven dashboard
  retargets. Demoted at 09:00 by `docs/critical-review-20260918.md`; R27
  uniform lanes opened.

## Routes and what killed them

| Route | Dates | Outcome | Killer or status |
|---|---|---|---|
| Finite normalization implies no poles | 9 Sep | REFUTED | three-variable control with a pole |
| Stafford transfer | 9 Sep | REFUTED | actor algebra logarithmic, not simple |
| Half-sheet and Galois shortcuts | 9-10 Sep | REFUTED | `S_3` cubic and `PGL_2(F_3)` exceptions |
| Gradient/support filter | to 11 Sep | REFUTED | Oka's question answered by Briancon 1985 |
| Two-ended squeeze | 10 Sep | FALSIFIED | 0 of 323,718 sectors excluded |
| Counterexample property mining | 10 Sep | REFUTED | second higher-dimensional example |
| Corner machine R1-R6 | 11-15 Sep | partial, fixed `d=4` | general `m` out of reach |
| Simultaneous stripping | R17 | REFUTED | normal-cofactor rigidity |
| Edge/row-only RNS closure | R9, R11, R17 | REFUTED three times | rational Kummer control |
| Slope-one sector | R17 | INDEPENDENT-PASS | not new: GGV Cor. 1.6 |
| Global approximate root, target membership | R24/R25 | REFUTED | Abhyankar-Moh degree divisibility |
| Nodal cubic as sole branch component | R25 | EXCLUDED | complement `pi_1=Z` versus support |
| Abstract monodromy closure | R25 | REFUTED | `S_(2e)` permutation family |
| R26 fixed-degree F2 | 18 Sep | DEMOTED | uniformity filter; unreviewed |

## Recurring failure patterns

1. Weight-homogeneous identities mistaken for producers (R9-R16, R26).
2. Local property promoted to global closure, refuted by an explicit
   construction (nineteen blocked inferences by R17, twenty-four now).
3. The same idea retried under a new route name without citing the earlier
   kill (edge/row closure three times; B16 `m_0` strata across R9, R11, R12).
4. Classical bounds applied late: Heitmann and GGV entered after about 2,000
   commits.
5. Review lag: every status since R22 is author-only.
6. Dashboard thrash: seven retargets in seven hours on 18 Sep.
