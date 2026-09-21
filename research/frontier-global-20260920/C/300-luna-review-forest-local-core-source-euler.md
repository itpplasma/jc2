# Independent review: forest local-core source Euler theorem

21 September 2026. Frozen `main@09a9dcc0f676ead3d07b7465e78f2243a6c2c343`.
Candidate SHA-256 `bace602c578ce2d35788893056cd5ed50513f3450eb9f31c39322e3dba8a75de`;
checker SHA-256 `9839769323e2c9b3dc6e634da87b7b015357f44b95752dbfff812d9fdb614273`.

**VERDICT: PASS, precisely scoped.** The checker replay passed 6,562 exact
finite-set instances and the repeated-cost, cycle, holonomy, rewhiskering and
intrinsic-multibranch controls.

Assume the selected component-point incidence graph is a forest, every
selected point is component-simple, all occurrences of a component use its
same actual normal tube, and the reviewed C31/C126 actual-source and branch
separation hypotheses hold for a complete divisor with `A1` normalizations.
Rooting each tree then aligns every occurrence of component `i` with one
retained set `R_i`; repeated occurrences cost `e_i` only once. The exact
decomposition

    Omega\A_y = (disjoint union_(i in I_y) E_i) disjoint_union V_y,
    |V_y|=Delta_y,

and global ledger `sum e_i + sum_(y in S) Delta_y = mu-1` give

    |intersection_(y in T) A_y|
      >= 1 + sum_(z in S\T) Delta_z.

Thus the selected local groups share a fixed sheet, and contradict a
nontrivial transitive action if they jointly generate in these same frames.

Cycles have genuine holonomy and cannot be aligned by incidence counting;
an intrinsic multibranch point of one component cannot be replaced by one
component vertex. The theorem does not produce joint generation. That exact
based geometric producer remains open.
