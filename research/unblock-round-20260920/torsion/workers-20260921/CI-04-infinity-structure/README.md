# CI-04-infinity-structure: worker packet (Fable/Claude, Opus 5, 21 Sep 2026)

Queue item Q5 / contract CI-04. The repaired theorem now has a fresh
independent PASS at its exact scope in `review-fresh-20260921/review.md`.
It does not exclude a source sector or prove the residual R1--R4
incompatibility. The original worker performed no git write operations.

## Provenance

* Live main at start: `f722792290bc7e65c05bffe755ed9c5e4664a112`; at the
  end of the run (shared checkout, CI-03 retirement landed meanwhile):
  `fdf2434e82d11b8590d3d1642e4152945b0dbc01`.
* Blob ids (at `f7227922`) of consumed files:
  `docs/target.md de4fa08a`, `docs/agent/worker-preamble.md 7884479f`,
  `docs/agent/research-workflow.md ad178ac3`, `PLAN.md 249570bb`,
  `BP23-2cfa527e/CI-ideas.md 49cfa025`, `BP23-2cfa527e/literature.md e531a104`,
  `docs/literature-statements.yaml 91c6eb73`,
  `R1-embedding-E-in-Y/02-result.md 573706a2`,
  `hb-universal-87a96fd9-astra/README.md 7ded4801`,
  `CA-663c97d4-astra/02-two-traces-and-pole-order.md aaf17185`,
  `r30-general-polar-rules/time-pole-degree-and-missing-sheet-budget-20260919.md 4eccff2c`;
  CI-03 packet read at `fdf2434e` (`CI-03-pencil-keller-field/02-result.md`).
* Primary text read (statement level): `literature/le-weber-1994.pdf`
  (untracked in git; sha256 `a12ff5c9...` in `receipt.txt`), pages 1--8.
* Scripts: `check_local_orders.py`, `check_graph_ledger.py`,
  `check_controls.py`; sha256 and full outputs in `receipt.txt`
  (100 PASS, 0 FAIL). Python 3.14.6, SymPy 1.14.0. No sage/GAP run needed.

## Files

* `01-target-and-bridge.md`: EXACT TARGET, dependencies, FIRST UNSUPPORTED
  BRIDGE, falsification log.
* `02-result.md`: Theorem A (local dictionary and resonance ledger),
  Theorem B (global ledger, identification with reviewed R30/Chau, the
  tree-computable mate-forced invariant N1--N4), Lemma C (corner lemma),
  Theorem E (pole-type dicriticals are sections; trivial pole-end family;
  reduced components of `P_oo`; `Q`-bounded localization of all infinity
  topology), Proposition D (generic P-only ledger route refuted by
  `x + x^{1+bm} y^b`),
  hand-derived resolutions, SCOPE / CONSUMER / MUTATION CONTROLS /
  RESIDUAL / NON-CLAIMS.
* `repair-note-20260921.md`: implementation record for the accepted review
  repairs, the weaker E.2 scope, and post-repair validation.

## Handoff

    LIVE SHA: f722792290bc7e65c05bffe755ed9c5e4664a112 (start),
              fdf2434e82d11b8590d3d1642e4152945b0dbc01 (end of run)
    TARGET: CI-04 full-infinity mate constraint: from the resolution of P
              at infinity, list every place of every fibre G_a with its
              Q-behaviour and derive a configuration prohibited for mu>1,
              or isolate the first obstruction.
    STATUS: target NOT reached; P-only version REFUTED by exact control;
              first obstruction isolated; one new structural theorem
              (author level) frozen for review.
    NEW RESULT: (i) exact dictionary lambda_E = ord_E(dx^dy)+1 (tree-
              computable) <-> Q-behaviour at every place of every fibre,
              with the resonance ledger rho_E >= 0 whose first entry is the
              classical leading-form relation; (ii) Theorem E: every
              P-dicritical along which Q has a pole is a SECTION of phi, so
              every fibre has the same b_p pole ends with the same orders
              (sum = mu), each attached to a reduced component of P_oo, and
              all atypical topology of P lives in the Q-bounded region;
              (iii) Proposition D: P_{b,m} = x + x^{1+bm} y^b (b,m>=2) is
              critical-point-free, satisfies every generic-fibre/ledger
              condition a mate forces (N1-N4; e.g. nu=4, 4-punctured
              rational fibre for (3,2)), and has NO polynomial mate (the
              fibrewise time has a pole along 1 + x^{bm} y^b = 0).
    FIRST OPEN IMPLICATION: joint impossibility of (R1) pole sections +
              D-type dicriticals with the genus ledger, (R2) the resonance
              ledger on the corner subtree, (R3) Q-bounded atypical data,
              and (R4) regularity of the fibrewise time on the plane
              (02-result.md RESIDUAL). Not a P-only topological invariant.
    DOWNSTREAM CONSUMER: R19_FIBRE_AT_INFINITY (pole branch count of every
              fibre = b_p sections, >= 2 for a counterexample via CHAU99-
              THMA); CI-03 dictionary / CT / EN (trivial pole-end family,
              localization of vanishing cycles at infinity); H_B residue
              gate (missing sheets m_{(a,v)} = sum e_beta on every line);
              CI-07 (rho_E ledger).
    EXACT CONTROLS: automorphism (x+y^2,y): one pole section, mu=1;
              non-Keller F_2: interior zeros of dP^dQ, P has critical
              points (dictionary hypothesis fails); localized Keller on
              G_m x A^1: vertical line in D, pole curve of degree a>=2
              (Theorem E hypothesis (D2) and conclusion both fail);
              x + x^k y: budget fails by equality; y + x^2 y^2: lambda=0;
              P_{b,m}: all ledgers pass, no mate. receipt.txt: 100 PASS.
    RESIDUAL CLASS: Keller pairs with mu>=4, b_p>=2 pole sections
              (lambda=-n_i, sum n_i = mu), D-type dicriticals with
              1<=e_j<=mu-1 and sum d_j(e_j-1) = mu+2g+b_p-2, resonance
              ledger on the corner tree, and a plane-regular fibrewise time.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/
              CI-04-infinity-structure/{01-target-and-bridge.md,
              02-result.md, README.md, receipt.txt, check_local_orders.py,
              check_graph_ledger.py, check_controls.py}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Theorem E (proof in 02-result.md
              section 4: covering structure over Delta x {|V|>R}, Riemann
              extension of w = Q^{-1/n}, properness and ZMT for rho, degree
              one of phi|_E), of Lemma C, and of Proposition D(iv) (the
              descent argument Q + kappa R = h(P)); adjacent registry note:
              LEWEBER94-HYP caveat is inaccurate (Keller => no critical
              point), coordinator to correct.

## Review-repair implementation

On 21 September 2026 the accepted repairs from the Luna review and the
independent Fable review were applied to `02-result.md` only. The repaired
proof now states the path-avoidance component lemma, bounded Riemann extension,
sequential properness, Stein factorization/Zariski's main theorem, generic
versus exceptional local orders, the full `CHAU04-C2` use in Lemma C, the
minimal-`P` adapter, and the local-disc scope of (E.4). Proposition D(iv) is
proved for every `b,m >= 2`.

The Fable review supersedes the stronger local-Luna E.2 wording: only the
reduced adjacent component, leaf statement, and
`n_{E'} = (j+1)n_E + rho_{E'} >= n_E` are retained; `E^2 = -1`, equality of
orders, and nonresonance are not claimed in general. No registry, PLAN,
proof-graph, route-ledger, commit, or promotion was changed by the repair
worker. The repaired theorem is independently passed at its exact scope;
details are in `repair-note-20260921.md` and
`review-fresh-20260921/review.md`.
