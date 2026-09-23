# bl2 review card: FA/16 s.1 coordinator combination (row 8c (b2), in-chart first cell)

- CLAIM (reviewed): TD(iv)+T+HEIT90+GGHV22+ABH94 => in-chart survivors G=36 or composite G>=42, first cell d=18 (72,108), d=8 empty.
- EVIDENCE STATUS: REFUTED as stated (review FAIL at (c)); scope that holds: EXACT-COMPUTATION-SCOPED table on IPWS inputs, first cell d=8,G=16,(32,48).
- BASE: 0e45682c7cd22def94ad3639b283b066cdb3e710.
- CELL: FA/08 row 8c, (N) leaf (3,7,4), (b2) exact bb2 chart (FA/16 s.3 Row 8c (b2)).
- MECHANISM: literature-scope audit. GGHV22 Thm 2.1 literal per-pair reading is refuted by the shear (P0+Q0,Q0) (it would close (72,108), which the authors leave open);
  its proven route (GGV17 Prop 4.7, p.16-18) preserves degrees only for minimal pairs (gcd=B).
- DEPENDS-ON: TD(iv) (Opus IPWS chart), Thm T + Lemma S (Opus+Luna IPWS chart), pole-degree transfer (Luna IPWS), HEIT90-T223, ABH94-T36 (QC per pair).
- CONTROLS: (P0+Q0,Q0) realises every hypothesis of literal Thm 2.1 (review s.3.2); C*xC fails Lemma S (Laurent support); Danielewski and fold: J nonconstant (s.2 void);
  Briancon: no mate; 3D control: plane-only degree theorems; RK: source not A^2. Details: review.md s.7.
- FIRST GAP: whether [5]=arXiv:1708.07936 tables hold for every (m,n)-pair (H5). Under (H5): G in {36,38,39,40} or composite >=42, first cell still d=18.
- RETIRED: the unconditional combination (and the GGHV s=3,5,7 step of C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR) until (H5) or minimality is supplied.
- FILES: review.md (verdict and details), survivors.py, survivors.log (own brute-force oracle, exit 0).
- NON-CLAIMS: no graph status change; no JC2 statement; (H5) and the non-minimal Prop 4.7 reduction are unverified reviewer readings.
