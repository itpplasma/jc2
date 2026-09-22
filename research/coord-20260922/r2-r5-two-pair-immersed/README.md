# E=0 residual: is O(S_F) abelian for two-Puiseux-pair immersed curves violating (M)?

- Claim: for one certified immersed (all-branches-smooth) polynomial curve
  with two Puiseux pairs at infinity in the (M)-violating regime identified
  by `r3-nn-scope`, the exact group O(S) = pi_1(C^2\C) has abelianization Z
  and no nonabelian permutation quotient of degree <=8; this is evidence
  (not proof) that O(S) is abelian for this instance, i.e. NN's sufficient
  condition (M) failing does not, by itself, produce an E=0 survivor here.
- Status: EXACT-COMPUTATION-SCOPED to the one tested curve (immersion,
  irreducibility, pi_1 presentation, low-index-subgroup scan all exact);
  the abelian verdict itself is scoped to index <=8 (not a full proof G=Z).
- Base: d1be5758. Depends on: `research/coord-20260922/r3-nn-scope/proof.md`
  ((M) fails for (2,3),(2,3)); `research/coord-20260922/r4-union-centrality-scan/`
  ZvK pipeline (bm.sage/zvk.sage pattern, reused not modified);
  `research/coord-20260922/excess-cost/proof.md` G0 (E=0 iff all branches
  smooth).
- Controls: positive (one-pair nodal curve, (M) holds, O abelian) — enters
  via r3-nn-scope section 2 (n=1 always satisfies (M)), not recomputed here,
  time did not permit; negative (y=x^2, y=x^2+1 gives F_2) — pipeline
  sanity already in r4-union-centrality-scan 'neg' config, not rerun;
  PP (C*xC): (B) has no fixed sheet, inapplicable here since this whole
  task branch is upstream of (B) (only reached if O nonabelian, step 4,
  NOT REACHED).
- First gap: (M)-failure independent cross-check (step 1) used a closed-form
  algebraic re-derivation of NN's own recursion, not a fully independent
  method (Puiseux series / EN linking-number formula) — flagged as
  incomplete, see proof.md section 1. Step 4 (rho search, mu<=8) not
  reached: not needed, since step 3's checkpoint result found no evidence
  of nonabelian O for the one tested curve.

See `proof.md` for the full card and computations; scripts and logs are in
this directory (`step*.sage` inputs recreated in `/tmp`, outputs saved here
as `G_r2r5.g`, `check_G*.g`).
