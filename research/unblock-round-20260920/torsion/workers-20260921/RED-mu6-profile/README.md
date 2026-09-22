# RED-mu6-profile — passport decision of the smallest undecided H_C profile

Fable/Claude worker (Opus 5), 22 September 2026. Author/evidence packet;
no promotion; no git operations by this worker (COMMITS: none, handed to the
coordinator). Writes only inside this directory; scratch in
`/mnt/storage/claude-scratch/jc2/RED-mu6-profile/`.

## Files

* `01-target-and-bridge.md` — EXACT TARGET, FIRST UNSUPPORTED BRIDGE, plan.
* `02-result.md` — result, SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL /
  NON-CLAIMS, first open implication.
* `passport_search.py` — exhaustive passport enumeration (tube, forest and
  loose frames; every condition toggleable; drop-one; `mu = 5` and CC
  `mu = 7` controls). `sha256` of its JSON: `423d1148...`.
* `line_passport.py` — exhaustive `S_6` line passports, generic-line count,
  tangent/bitangent deficits. JSON `sha256 867ec7dc...`.
* `geometric_test.py` — exact sympy: `m = 1` double-point counts (semigroup
  `<d,e>`), the explicit `(6,9)+(2,3)` pair and its bitangent lines.
  JSON `sha256 8ab1b67d...`.
* `receipt.txt` — literal commands and outputs (Python 3.14, sympy 1.14.0),
  script `sha256sum`s.

## Provenance (live `main` at start: `d61389352c380d24675088dfed67eca81696e42f`)

Consumed inputs (path, blob id at that HEAD):

| Input | Blob |
|---|---|
| `research/unblock-round-20260920/torsion/workers-20260921/RED-overlap-credit/02-result.md` | `6656452a` |
| `.../RED-two-point-cycle/02-result.md` | `1ec515ff` |
| `.../RED-cycle-linking/02-result.md` | `c4576e15` |
| `.../CW-two-writings/02-result.md` | `2aace239` |
| `.../ADM-singular-residue/02-result.md` | `88a5fbb9` |
| `research/frontier-prompts-20260921/CYCLE-LEAKAGE/session-2438a849-astra/proof.md` | `ddbe8589` |
| `.../CYCLE-LEAKAGE/review-signed-incidence-4502b212/review.md` | `0b097203` |
| `research/numerics-20260921/hc-cycle-joint/README.md`, `search.py` | `ede88a1e`, `75bce2f5` |
| `research/frontier-global-20260920/C/31-...`, `126-...`, `287-...`, `288-...`, `300-...`, `273-...` | `63a86c53`, `ee7313cd`, `0cdd83cc`, `db6f86ea`, `5fe30b6d`, `e32ce42f` |
| `docs/literature-statements.yaml` (CHAU04-T1/C1/C2/LEAD, CHAU07-LINECOMP) | `dbd4723b` |
| `docs/agent/worker-preamble.md` | `7884479f` |

Evidence levels: computations = evidence only; Lemma F, Lemma T, Theorem G,
Corollaries G1/E1 and the exclusion of the example = AUTHOR-PROOF; nothing
reviewed; Prop. 5 (RED-overlap-credit) remains author-level and its novelty
unverified.

## Handoff

    LIVE SHA: d61389352c380d24675088dfed67eca81696e42f at start; ce2a687b470bd33c12d10d7a5e76042d0f764e18 at handoff (consumed input blobs unchanged; no worker commits)
    TARGET: decide the mu=6 profile ((2,1),(1,1)) at passport level; run the
      geometric test on survivors (01-target-and-bridge.md).
    STATUS: DECIDED at passport level (undecided by reviewed finite conditions:
      passports exist with leak 0 and leak 1; the only killer is the P3 shadow,
      which fails structurally). Profile NOT excluded; geometric residual
      sharpened to an explicit class; exact marked example frozen and excluded.
    NEW RESULT: (1) Theorem P + Lemma F: joint transitivity of the two node
      local groups is impossible in every C/300 frame (tube/forest) for every
      profile; the CC mu=7 counterpassport lives only in the loose frame.
      (2) For this profile P3 fails for every core: the two-node/local-core
      consumer cannot close it regardless of the leak. (3) Lemma T: tangent-
      line deficit, N_1 >= 6 + g in every direction (sharpens Prop. 5's 5),
      bitangent members exclude N_1 = 6 pencils. (4) Theorem G: fin=2 forces
      2 in the degree semigroup of both components; m_1 = 1 excluded; both
      components abstractly v^2 = u h(u)^2. (5) Exact pair of Chau type (2,3),
      degrees (6,9)+(2,3), realizing the divisor geometry (4+1 nodes, two
      transverse points), excluded by the bitangent two-writings count;
      Corollary E1 excludes all m_1 min(d,e)=6 realizations with N_1 >= 3.
    FIRST OPEN IMPLICATION: exclude the residual class (02-result.md sec. 6/7):
      m_1 >= 2, both components hyperelliptic-nodal (u = c_j|_{C_i} of degree
      2), all projection degrees of C_1 >= 6+g, and either m_1 min(d,e) = 6
      with N_1 <= 2 or m_1 min(d,e) >= 7; smallest candidate (6,12)+(2,4) with
      one node each; the profile forces a simple 6-sheeted cover branched
      along C_1 with transposition monodromy.
    DOWNSTREAM CONSUMER: RED-overlap-credit sec. 7 residual (mu=6 line);
      H_C frontier node; PLAN P1-CJ marked-example coverage; CC hc-cycle-joint
      and CYCLE-LEAKAGE (T) as a same-frame generation control; CW two-
      writings (first exclusion built on it).
    EXACT CONTROLS: drop-one passport analysis; mu=5 profiles die (LEMMA4/
      SIGNED); CC mu=7 rows reproduced only in the loose frame; S_6 line
      table (N=5 killed by any tangency, N=6 by bitangency); random-type
      double-point counts (d-1)(e-1)/2; the explicit example's nodes,
      transversality and bitangencies certified by minimal polynomials.
    RESIDUAL CLASS: 02-result.md section 6 RESIDUAL (exact formula).
    FILES: research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/
      {README.md, 01-target-and-bridge.md, 02-result.md, passport_search.py,
      line_passport.py, geometric_test.py, receipt.txt}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna on (a) Lemma F and section 2 (frame/consumer
      inapplicability), (b) Lemma T with the exact CW (iii) / Theorem E
      hypotheses (atypical fibres, contact-i loops, node cases), (c) Theorem G
      (ii)-(iii) and Corollary E1, (d) the example certificate; verdict on
      whether Lemma T should be recorded as a reviewed sharpening of Prop. 5.
