# Card (see README.md for full write-up, per-layer table and scripts)

- Claim: exact next-t-layer Keller test on row-8c's first-free carrier
  (m=2,c=1, r_P=6, r_Q=9, section-5 leading data). A generic degree-capped
  ansatz for layer 1 (n=-14) is consistent but underdetermined at every
  tested cap (no forced bound). The section-5 control's ACTUAL P,Q pass
  layers 1-3 (n=-14,-13,-12) trivially (all zero, by support sparsity) and
  fail first at K-sum index n=-6 (t-order -7 of the full Jacobian, an
  order-7 pole at D0), coefficient 18*B^8*(B-1)^5*(2B-1).
- Evidence status: EXACT-COMPUTATION-SCOPED (exact rational-function sympy
  algebra; two independent cross-checks included).
- Base: origin/main 18ce45e3.
- Cell: row 8c, ADMISSION, multi-root nonmonomial faces (FA/08 RED set).
- Mechanism: full-J Laurent equation (K) expanded order by order in t on the
  original-support cone (CONE) plus E-pole-(2,3) bound (E), distinct from
  the connector's theoretical multi-root GI extension.
- Depends on: research/autonomous-20260923/row8c-nonmonomial-poleone-max/
  proof.md (Theorem GI, Corollary V, check.py); row8c-multichart-support-low/
  proof.md (CONE, (E), (M), (K)).
- Controls: genuine automorphism trivially passes (J globally constant,
  already covered by check.py's P_auto=x+y^2,Q_auto=y); section-5 control
  FAILS, located exactly at n=-6 (see above), well past the requested
  layers 1-3, which are all identically zero for it because Q's actual
  Laurent support skips k=-5,-4. Fold cusp / Briançon / 3D control /
  RK maps are not engaged by this carrier-specific task.
- First gap: no global bound on positive-k layers exists yet (same gap as
  row8c-multichart-support-low); the generic layer-by-layer scan alone
  cannot decide consistency past a bounded cap, and it is only evidence, not
  a class theorem, that the section-5-style failure at n=-6 recurs for other
  GI-surviving leading data.

Full method, per-layer tables, the two additional GI-family (D,n) instances
(D,n)=(6,6) and (12,1) for r=6, and all four scripts
(`layer1.py`, `locate_control_failure2.py`, `gi_family.py`, `cross_check.py`)
with their independent cross-checks are in `README.md` in this directory.

No inconsistency at layers 1-3 was found for either the generic ansatz (at
any tested degree cap) or the section-5 control (trivially, by support
sparsity); the control's real failure is deeper (n=-6) and is now pinned
down exactly rather than left as "J is non-constant somewhere." This is a
hint toward, not a proof of, a theorem that GI-surviving multi-root faces
generically fail at a specific later K-sum layer; the argument is not yet
fully symbolic in the family parameters (m, r_P, r_Q) beyond the one tested
instance, so no exclusion theorem is claimed here.
