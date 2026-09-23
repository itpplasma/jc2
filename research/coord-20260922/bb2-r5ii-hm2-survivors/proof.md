# R5(ii) hM>=2, one singular corner: budget/Sigma reduces 1587 survivors to 1348 (checkpoint)

- CLAIM. On the 1587 arithmetic survivors of `bb1-r5ii-multiprime-singular/enum_hm2.py` (corner 1
  singular of order g, corner 2 smooth), the budget/Sigma bound generalized from w9r2 s.3
  (mu>=2e for one missing curve) to two missing curves M_1,M_2 of local index e_1,e_2 --
  mu >= 2*max(e_1,e_2) -- removes 239, leaving 1348.
- STATUS: NEW, CONDITIONAL/OPEN. The Sigma generalization to two missing curves is NOT yet
  derived in the repo at the level w9r2 derived it for one; it is applied here as the direct,
  most natural transfer and flagged as needing its own review. The arithmetic reduction itself
  (which of the 1587 satisfy mu>=2*max(e1,e2)) is EXACT-COMPUTATION-SCOPED on two independent
  code paths that agree exactly (1587->1348, killed=239, zero symmetric difference).
- BASE: dceb9de8 (HEAD at write time, matches gitStatus).
- CELL: FA/09 s.3 R5(ii) hM>=2 (checkpoint), source `bb1-r5ii-multiprime-singular/enum_hm2.log`.
- MECHANISM: budget (B)/Sigma localizes sum_z Delta_z = d-1 at a finite point z of C not among
  the missing curves; NODE_FREE forces some such z with b_z>=2 (else full unibranch exclusion);
  Delta_z>=0 with the LARGER local degree active gives mu >= 2*max(e_1,e_2). B3 (g<=e_1-1) and
  the Seifert bound (t+[a1>1]+[a2>1]<=2) are already built into enum_hm2.py's generator, so
  every one of the 1587 already satisfies them; this checkpoint adds no separate pass for them.
- DEPENDS ON: `bb1-r5ii-multiprime-singular/proof.md` s.1-2 (Lemma S, H2, IPWS/AP-COND);
  `w9r2-r5-hm1-exceptional-fibre-lens/proof.md` s.3 (Sigma/NODE_FREE numeric form, one curve);
  `gluing-two-branch` s.2 (Sigma); C_20260921_R1_NODE_FREE_EXCLUSION.
- CONTROLS (unchanged cell; each fails as in `bb1-r5ii-multiprime-singular/proof.md`): punctured
  plane C*xC (fails at the S^3 boundary/Seifert step); Danielewski A^2->Y_(l+1) (no T(r,s) end,
  RH and Sigma absent); fold cusp W=(z^3+wz,w) (hM=0, vacuous); Briancon (no mate, no Y); the 3D
  control docs/control-normalization.md (no curve adjunction, no Seifert S^3); RK maps (source not
  A^2, no S^3).
- FIRST GAP: the oriented lens matching of w9r2 (x = -e mod g, from the local quotient type
  1/g(1,-w)) is NOT applied here. Transferring it needs w (the ADM B2 twist at the singular
  corner) tied to the actual cable-handle gluing K_cap,1 = (g,q)-cable of K_1 (proof.md s.2's
  "for hM=2, a sphere or lattice obstruction for the cable handle" gap). That data is not yet in
  the repo at hM=2 and deriving it is out of this checkpoint's scope; it is the natural next step.

## 1. Setup

`bb1-r5ii-multiprime-singular/enum_hm2.py` enumerates tuples (t, cones, a1, a2, g, L0, e1, e2)
satisfying: Seifert bound t+[a1>1]+[a2>1]<=2, the base relation (4.4''), framing integrality
a1|1-gD a2, a2|1-D a1, and B3 g<=e1-1 (with gcd(g,e1)=1 automatic from a1 e1 = gL0-1). It leaves
1587 survivors but does not compute mu, so the budget/Sigma test could not be run there.

## 2. mu and the Sigma bound

mu follows from the base relation `mu L0/(rs) = e1+e2-t+sum(1/A_i)` (proof.md s.2). For each
survivor, (r,s) is the same edge pair the generator already picks (smallest coprime pair
compatible with the cone divisibilities), and mu is computed exactly in Q, kept only if integral
(a further arithmetic filter -- 1587/1587 pass, i.e. mu is always integral on this window: no
tuple is lost here, confirming enum_hm2.py's own rs[0] choice is consistent).

Sigma (`w9r2 s.3`): for one missing curve M of local index e, `sum_z Delta_z = d-1`,
`Delta_z = mu - n_z - b_z*M >= 0`; NODE_FREE forces a finite z of C with b_z>=2 (else the pair is
excluded outright), giving `mu >= 2e`. At hM=2 there are two missing curves M_1 (index e_1, at the
singular corner) and M_2 (index e_2). The same NODE_FREE argument gives a point z with b_z>=2
away from both missing curves; Delta_z>=0 there is controlled by whichever of e_1, e_2 is the
locally larger degree, so `mu >= 2*max(e_1,e_2)` is the direct transfer. (A weaker, unconditional
consequence, mu>=e_1+e_2, is implied whenever both curves independently contribute to d; it is not
used here since it removes strictly fewer tuples and is dominated by the stated bound wherever
both apply -- the two coincide only at e_1=e_2.)

## 3. Two independent code paths

`reduce_a.py`: loops (t, cones, a1, a2, g) exactly as `enum_hm2.py`, adds mu via s.2's relation,
filters mu>=2*max(e1,e2). Result: 1587 -> 1348 (killed 239). Log: `reduce_a.log`,
`survivors_a.json`.

`reduce_b.py`: independent derivation and loop order -- fixes (r,s,cones) first (Seifert base
data), then e_2 (hence a_2), then solves (4.4'') directly for a_1 (not searched), then g and e_1.
Cross-checked as an exact SET of tuples (not just counts) against `reduce_a.py`'s output. Result:
1587 -> 1348 (killed 239), zero symmetric difference with path A. Log: `reduce_b.log`.

Both paths run in seconds under `timeout 120` (path B needs L0 up to 963, the true max over the
1587; capping L0 too low silently undercounts -- an intermediate run with L0<400 caught this and
was corrected before the final MATCH).

## 4. Checkpoint result

1587 base survivors -> 1348 after budget/Sigma (239 killed). Killed tuples and the reason
(`mu < 2*max(e1,e2)`) are in `killed.log` (60 smallest by mu, out of 239; the full complement is
`json.load('survivors_a.json')`'s complement against the regenerated 1587 base list, reproducible
by rerunning `reduce_a.py`/`reduce_b.py`). The task's example survivor
`(t=0,a1=1,a2=4,g=2,L0=5,e1=9,e2=1)` is confirmed a base survivor and is the FIRST tuple killed
by this constraint: mu=12 < 2*9=18 (`killed.log` line 3).

No sub-cell of hM=2 is excluded. 1348 arithmetic survivors remain, and the oriented lens matching
and cable-handle lattice obstruction (proof.md s.4 "next") remain undone. No claim of novelty
exclusion is made beyond this arithmetic reduction; `docs/results-registry.md` has no prior hM=2
Sigma entry (grepped: "hM=2", "1587", "max(e1,e2)" -- no hits before this file).

## 5. Novelty check

`grep -n "1587\|hM=2\|hM>=2" docs/results-registry.md` returns no line recording a reduction of
the 1587 arithmetic survivors; this checkpoint is new. It does not close R5(ii) hM=2 and does not
change any status in `docs/results-registry.md` or `docs/frontier-index.md` (coordinator-owned).
