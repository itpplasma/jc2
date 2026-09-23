# Literature QC: A1-fibration toolkit for row 8c deck route (w10r2, checkpoint 1)

- CLAIM: none (QC task). Purpose: remove RECALLED status from the Miyanishi-Sugie-Fujita
  A1-fibration toolkit that w10r1 s.4-5 imports for its next decisive test.
- STATUS: OPEN. No item reached QUOTED-CHECKED this session (all primary sources paywalled
  or scanned-image PDFs; time budget exhausted before OCR/purchase route). Bibliographic
  identity of items (1) and (6) confirmed independently (two web sources agree); no verbatim
  theorem text obtained for any item. Item (3)/(4)/(5)/(7): NOT ATTEMPTED (ran out of budget).
- BASE: 5b5f2f8626559ad1eae09829916000134e4ea021 (checked at task start; shared tree may have moved).
- DEPENDS-ON: w10r1 s.4-5 (its "next decisive test" cites Miyanishi-Sugie-Fujita, RECALLED).
- CONTROLS: none computed (pure literature QC); the one substantive control found is a
  HYPOTHESIS gap in w10r1 itself, reported below.
- FIRST GAP (substantive, not just bibliographic): w10r1 s.4 proposes pulling back the
  Miyanishi-Sugie-Fujita A1-fibration for V := U/<sigma>, and its own s.5 next-test line says
  "assume V is affine" — i.e. affineness of V is an ASSUMPTION, not a proven fact. w10r1's
  Lemma V (s.4) only establishes: V smooth, kappa-bar(V) = -oo, K_V trivial, pi_1(V) = Z/p,
  V -> C^2 etale. It never shows V is affine. Every version of the A1-fibration existence
  theorem I could bibliographically locate (Miyanishi-Sugie 1980, item 1) is stated for
  SMOOTH AFFINE surfaces. If V is not affine, item (1) does not apply and the relevant
  source becomes the non-affine case (item 2, Miyanishi-Tsunoda 1984 / Miyanishi's CRM
  monograph), which is exactly the "exceptional Platonic A1_*-fibred surface A^2\{0}/G" case
  the task's control asks about — and V = U/<sigma> with pi_1(V) = Z/p, K_V trivial,
  kappa-bar(V) = -oo is structurally a close cousin of that Platonic family (A^2\{0}/mu_p has
  the same three invariants). I could not read item (2)'s primary source this session, so I
  cannot say whether the quoted exception covers A^2\{0}/mu_p or whether it excludes it (the
  literal control the task asks for). This is the load-bearing open point for w10r1's next test.

## Item (1): Miyanishi-Sugie 1980 / Fujita 1979 -- A1-fibration for kappa-bar = -oo

VERDICT: NOT FOUND (verbatim); bibliographic identity confirmed.

- Web search (two independent queries) converges on: M. Miyanishi & T. Sugie, "Affine
  surfaces containing cylinderlike open sets", J. Math. Kyoto Univ. 20 (1980), 11-42,
  DOI 10.1215/kjm/1250522319 (now indexed as Kyoto J. Math., Project Euclid). This matches
  the task's citation exactly (title/journal/volume/year), independent of any repo file.
- WebFetch of the Project Euclid abstract/landing page twice: no readable theorem text
  returned. First attempt: page states "There is no online version at this time. Please
  download the PDF instead." Second attempt (guessed direct-download URL) returned an
  UNRELATED PDF (Chu-Zhang, "Extended mean values are Schur-convex/concave", 2008) — the
  guessed URL pattern was wrong; I did not retry with a corrected URL because of the time
  budget. No PDF of this paper exists in `literature/`.
  Verdict for the sub-claim in the task ("smooth affine surface with kappa-bar = -oo has an
  A1-fibration"): title and venue MATCH the task's citation; exact theorem number, page, and
  hypothesis list (e.g. whether "affine" there also requires normal / connected boundary)
  are NOT FOUND this session.
- Fujita 1979 (Proc. Japan Acad.) alternative primary source: NOT ATTEMPTED (no time).
- docs/literature.md l.343 lists a DIFFERENT 1980 Miyanishi-Sugie paper: "Osaka J. Math. 17,
  339-362 ... Generically rational polynomials" (marked "Not read"). This is not the same
  paper as the Kyoto J. Math. 20 one above (different journal, volume, page range, title) —
  Miyanishi and Sugie published more than one 1980 paper. Flag for the registry: do not
  conflate the two when citing "Miyanishi-Sugie 1980" going forward; the A1-fibration result
  is the Kyoto J. Math. 20 paper, not the Osaka J. Math. 17 one already in literature.md.

## Item (3): fundamental group of an A1-fibred smooth surface

VERDICT: NOT FOUND this session (ran out of time before reading the scanned PDF).

- `literature/fujita-1982-noncomplete.pdf` exists (64 pp, likely the primary source per the
  task) but is a SCANNED image PDF (`helpy_pdf read mode=text` returns `status: image_only`
  for pp.1-2, `returned_runes: 0`); reading it needs page-by-page `mode=image`/OCR, which the
  2-minute-per-call and overall time budget did not allow this checkpoint.
- Secondary, non-primary datapoint actually read: `literature/gurjar-miyanishi-2005-...pdf`
  (Gurjar-Miyanishi, "Automorphisms of Affine Surfaces with A1-Fibrations", Michigan Math. J.
  53 (2005), has a real text layer, pp.33-35 read in full). It defines pi_{1,infinity}(X) via
  Mumford's presentation (citing Ramanujam) and states (their Lemma 2.2, cf. their [16])
  general properties of singular fibres of an A1-fibration, but this is a DIFFERENT statement
  from the task's item (3) (orbifold pi_1 of the base with gcd multiplicities of the fibres,
  attributed to Fujita 1982/Gurjar-Miyanishi survey). It is not a substitute citation for
  item (3) and I am not quoting it as one.

## Item (6): Abhyankar-Moh-Suzuki -- general A1 fibre implies variable

VERDICT: NOT FOUND (verbatim); bibliographic identity of Suzuki 1974 confirmed, but the
attribution itself looks SUSPECT and needs a real check before use.

- Suzuki 1974: confirmed as M. Suzuki, "Propriétés topologiques des polynômes de deux
  variables complexes, et automorphismes algébriques de l'espace C^2", J. Math. Soc. Japan
  26(2) (1974), 241-257, DOI 10.2969/jmsj/02620241 (Project Euclid) -- matches docs/
  literature.md l.236 exactly (already flagged there as "bibliographic record only,
  paywalled"; confirmed again here). WebFetch of the landing page returned only metadata,
  no abstract/theorem text (paywalled, $25).
- I could NOT verify that "a polynomial on A^2 with general fibre A^1 is a variable" is
  literally a theorem stated in Suzuki 1974 or in Abhyankar-Moh 1975 as such. My own
  background knowledge (not sourced this session) is that AM 1975 proves the EMBEDDING LINE
  theorem (a single fibre isomorphic to a line, as an embedded curve in A^2, is rectifiable),
  and that the GENERAL-FIBRE version is a related but logically separate statement, closer to
  results built on Abhyankar-Moh-Suzuki theory (this is closer to what item (7), Kaliman, is
  about for C*-fibres, and to Abhyankar-Moh-Sathaye-type extensions). I record this as a
  possible MISMATCH between the task's item-(6) description and the actual content of the
  two named papers, not a confirmed one -- the primary text was not read either way. This
  needs a dedicated primary-source pass before any node cites "Abhyankar-Moh-Suzuki" for the
  general-fibre statement.
- `literature/abhyankar-moh-1973-I.pdf` and `-II.pdf` are in the repo but per docs/
  literature.md l.42 concern Newton-Puiseux/approximate-root apparatus, not this statement;
  not reopened this session (would not settle the question above; AM 1975 is the candidate
  primary source and is not in `literature/`).

## Items (2), (4), (5), (7)

NOT ATTEMPTED this checkpoint (time budget exhausted after items 1/3/6). In particular the
task's explicit CONTROL -- whether the Platonic surface A^2\{0}/mu_p (K trivial, pi_1 = Z/p,
kappa-bar = -oo) is covered by the "exceptional Platonic A1_*-fibred surface" exception in
Miyanishi-Tsunoda 1984 / Miyanishi's CRM monograph -- is OPEN. Given the structural match
between A^2\{0}/mu_p's invariants and V = U/<sigma>'s invariants (Lemma V, w10r1 s.4), this
control should be the FIRST thing the next QC pass on this cell resolves, since it decides
whether the "next decisive test" w10r1 proposes is even well-posed (V affine vs. the
Platonic-exception non-affine case).

## Sources tried and exhausted this session

Zotero (`~/Zotero/zotero.sqlite`, read-only): title search for all 8 author names returns
zero physics-database hits except one unrelated Fujita plasma-physics PDF and unrelated
common-surname creator hits (Sugie, Fujita, Suzuki) -- confirmed NOT a math-literature
Zotero library for this topic. `docs/literature.md`: grepped, see per-item notes above.
`literature/`: listed, see per-item notes. WebSearch/WebFetch: two searches + three fetches,
see per-item notes (Project Euclid pages served metadata only, no PDFs accessible without
purchase or a correct direct-download URL I did not have time to find).
