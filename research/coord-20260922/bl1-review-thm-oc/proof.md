# bl1 review card: bb7 Theorem OC (full review in review.md, same directory)

- CLAIM REVIEWED: bb7 (O)-check, Thm OC (no twig divisor E1,E2,E3,N of the row-8c (N) leaf (3,7,4) lies over the central (2,3) node v_c of C_1=F(M)
  in any Keller realisation), Corollary (node-location forcing <=> leaf has no Keller realisation).
- STATUS: INDEPENDENT-PASS-WITH-SCOPE (fresh Opus reviewer, not the author) for (O) and OC(a)-(c); Corollary logic PASS; s.2(d) and the
  "source data alone" paragraph are unreviewed READINGS. Oracles: EXACT-COMPUTATION-SCOPED (check_o.py rerun, check_oc.py new).
- BASE: dd735ccc (author base 68f61227). CELL: FA/08 row 8c (b1), (N) leaf (3,7,4), AM-stuck.
- MECHANISM: (V) a(D) = o a(D') with JF const; v_c = (-2,-3)-monomial in (P,Q), a = -5; twig a = (2,-1,-4,-15); graded J at (6,9).
- DEPENDS-ON: NQ s.2(i) and (ii) (IPWS), 03 corner chart (0) with A0(0) != 0 (IPWS), cr1 (V) (QUOTED-CHECKED) and (T) (re-derived here).
- CONTROLS: graded C x C* (OC(a) void; OC(c) conclusion holds, not a counter-model); Danielewski (OC(a) line 1); fold (ord_D JF != 0, OC(b));
  Briancon (no F); 3D (no twig, no 2x2 grading, OC(b)-(c)); RK (no twig, OC(b)); Morrow/Ramanujam (J = 0, OC(c) Keller line).
- FIRST GAP: none in the proof. Wording: "NOT RETIRED: adjacency" is equivalent to emptiness of the leaf by OC's own converse (restatement
  of the RED cell, not a reduction). Ledger sentence: review.md s.8.
