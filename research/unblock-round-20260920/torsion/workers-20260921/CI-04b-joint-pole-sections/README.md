# CI-04b: joint pole-section incompatibility (skeleton, identities, abstract residual)

Fable/Claude frontier worker (Opus 5), 21 September 2026. AUTHOR/EVIDENCE
level; no promotion; no git operations performed by the worker (handed to
the coordinator). Scratch: `/mnt/storage/claude-scratch/jc2/CI-04b/`.

## Files

| file | content |
| --- | --- |
| `01-target-and-bridge.md` | EXACT TARGET, frozen inputs, FIRST UNSUPPORTED BRIDGE, falsification plan |
| `02-result.md` | Theorem S (skeleton), identity system incl. (★)/(★★) and Lemma 4.1, controls, enumeration, SCOPE/CONSUMER/MUTATION CONTROLS/RESIDUAL/NON-CLAIMS |
| `blowup_engine.py` | chart-level blow-up engine (joint resolutions from `P^2` or `P^1 x P^1`) |
| `joint_ledger.py` | roles, `A`, `B_Q`, `K`, `R`, lattice and Theorem S checks on a resolved surface |
| `check_controls_models.py` | M1 `(x+y^2,y)`, M2 `(x+y^2,y+(x+y^2)^2)`, M3 `(x,y+x^2)`, L2 localized Keller on `G_m x A^1` |
| `check_nonkeller_F2.py` | non-Keller `F_2 = (g^2+y, g^3)`, `g = x^3y+x`: interior ramification (resolution capped) |
| `abstract_search.py` | exact enumeration of role-labelled weighted trees (caps as arguments) |
| `check_det_formula.py` | Lemma 4.1 `det(L) = -disc(<A,B_Q>^perp)/mu^2` on M1, M2 and the `mu=3` candidate |
| `check_random_lattice.py` | mutation control: adjunction dropped, `mu | det` fails |
| `receipt.txt` | exact commands, outputs, sha256 of scripts, background-run logs |

## Provenance

Live SHA at start (shared checkout, `main`):
`bcf5756e13a2082aba2ad3ee6405ab617a98e853`. Git blob ids of the frozen
inputs (computed as `sha1("blob <len>\0" + content)`, no git command):

    4c17641063e62d4bf30692afa8d531e92c08f060  CI-04-infinity-structure/02-result.md
    8619dd73858f3d38662780106fd425c38089f6f0  CI-04-infinity-structure/review-fable-theorem-E-20260921.md
    67a138f11e813e972568dcc2ae53c581ac466d24  research/final-assembly-20260921/05-keller-to-divisor-interface.md
    acc3674bdce721b40bf807d64652a43c1327c39b  research/literature/bgv-2026-endomorphisms-dossier.md
    be44ed7b1118e00ccc5ed23d9c3d26a2cad2afb6  research/frontier-global-20260920/C/immersed-source-extension-20260921.md
    573706a21bfc5f6e89ec652bebf0b94db2ff3a23  R1-embedding-E-in-Y/02-result.md
    9e73a6b2ef2d1eb2cc5414c13b7bebadd72481d7  docs/literature-statements.yaml (CHAU99-THMA lines 381-390)
    de4fa08a07b74bb7659891830e1619e69a063f3c  docs/target.md
    7884479f8ad0d9e159b61f1ed820af4219a912ee  docs/agent/worker-preamble.md
    ca939625198a2629a1a493273cfdf13b4f750505  PLAN.md

Corrected Chau 1999 scope (see `CW-two-writings/02-result.md` section 4 and
its Luna review): after lawful tame target normalization a `mu>1` survivor
has `max(b_p,b_q)>=2`. Neither `b_p>=2` nor `b_q>=2` is separately forced in
the original ordering. The reported enumeration imposed both and therefore
covers only that explicit subcase.

## Handoff

    LIVE SHA: bcf5756e13a2082aba2ad3ee6405ab617a98e853 (start; not refreshed by the worker, no git commands)
    TARGET: joint pole-section incompatibility -- the boundary skeleton of a joint resolution of a
      Keller pair (P-pole sections, Q-pole sections, D-type dicriticals, corner tree, contracted
      clusters) with all pullback/adjunction/resonance/lattice identities is inconsistent for mu > 1.
    STATUS: NOT PROVED; bridge isolated (stopping rule 4). Skeleton and identity system proved at
      author level; exact enumeration finds no configuration inside caps; every local-identity
      survivor fails only unimodularity.
    NEW RESULT: (i) Theorem S: complete role/adjacency/attachment structure (sections disjoint,
      attached at reduced corners, D-types at corners with d_j = m_c, d'_j = n_c, private clusters;
      VP/VQ clusters contractible WLOG; VF clusters = resolution fibres of Y). (ii) Identity system
      (F_A),(F_B),(Adj),(Bud),(Glob); forced r_c = n_c (nonresonant corner next to every P-section in
      the joint model); per-corner identity (★) and its sum (★★). (iii) Lemma 4.1:
      det(L) = -disc(<A,B_Q>^perp)/mu^2 with an explicit basis. (iv) Explicit joint resolutions of
      (x+y^2,y), (x+y^2,y+(x+y^2)^2), (x,y+x^2) verifying (a)-(d) and all identities; L2 and F_2
      controls each violate a named hypothesis. (v) Enumeration: mu=2 dies at the corner stage;
      mu=3,4,5 (W=6,N=10,VF<=3) and mu=6 (W=5,N=10,VF<=2): 0 configurations; 352 lattice-stage
      candidates fail only det = +-1 (recorded determinants +-3, -30, -4, -3; printed samples have
      g = g' = 0).
    FIRST OPEN IMPLICATION: skeleton + (F_A),(F_B),(Adj),(★),(Bud) => |disc(<A,B_Q>^perp)| != mu^2
      for mu > 1 (equivalently det(L) != +-1). Unproved for general trees; the local ledgers cannot
      decide it (explicit mu=3 candidate satisfies all of them with det = -3).
    DOWNSTREAM CONSUMER: R19_FIBRE_AT_INFINITY (joint pole structure); H_B/H_A frontier (the
      abstract residual = exact numerical target of any source adapter); CI-07 (resonance defects at
      corners); CI-04 (E.2) repair made exact in the joint model.
    EXACT CONTROLS: M1/M2/M3 (mu=1, all identities PASS; search reproduces the M1 skeleton);
      L2 localized Keller (det=0, K^2 != 10-r, (D1) and Theorem E fail); F_2 non-Keller (interior
      ramification); random fibre-consistent trees without adjunction (mu | det fails, det=5 at mu=2);
      relaxed budget/b_p >= 1 (still no unimodular skeleton in that bounded
      run; not a universal repair of the omitted one-section cases).
    RESIDUAL CLASS: skeletons of 02-result.md RESIDUAL with |disc(<A,B_Q>^perp)| = mu^2, necessarily
      with r > 10 components, or a weight < -6, or a VF cluster of size > 3, or mu > 6.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CI-04b-joint-pole-sections/
      {01-target-and-bridge.md, 02-result.md, README.md, receipt.txt, blowup_engine.py,
      joint_ledger.py, check_controls_models.py, check_nonkeller_F2.py, abstract_search.py,
      check_det_formula.py, check_random_lattice.py}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Theorem S (S.2(i) use of the Theorem E covering
      argument; S.3 crossing exclusion; S.4(a) contraction WLOG), of the identity (★) and Lemma 4.1,
      and of the enumeration's constraint set (is any imposed constraint stronger than the reviewed
      facts? is any necessary constraint missing?); no promotion requested.
