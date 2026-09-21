# RED-cycle-bridge-X: worker packet (Fable/Claude, 21 September 2026)

Lane: reducible overlap/cycle generation (20%). Successor of W3
(`../RED-two-point-cycle/`). Scratch evidence; no authoritative file
edited; nothing outside this directory written. COMMITS: none (handed to
coordinator).

## Provenance

* Live main at start and throughout: `cae7c442a52136cd63c6be3df5589f1c19491f77`
  (read with `git rev-parse HEAD` only; no other git command used).
* Frozen dependencies (sha256 prefix, 16 hex): C/31 `426f1de9af3536a9`,
  C/126 `6bfe38cca99e767a`, C/201 `1894446186b2eb2d`, C/284
  `0b8fd3a76e5f10bb`, C/287 `ec5748361dc1cc66`, C/299 `4425574b50598d59`,
  C/300 `0ac4f9f64f388587`, `immersed-source-extension-20260921.md`
  `d74d8cf2be6751ae`, `docs/agent/worker-preamble.md` `254bcb010ab56cc8`;
  W3: `01` `b2f9dd815cdaa0d6`, `02` `ed9da56902a805b3`, `README`
  `a278bd357b01f9e4`, `check_two_point_cycle.py` `fe73fe829193d20a`,
  `words.json` `51f6ef8fcf99a17a`, `reps.txt` `961a119a2b767cbd`,
  `gap_lowindex.g` `2cabe326cfd6eb79`. C/291--292, C/273--274, C/288 read
  at verdict level only.
* Environment: Linux 7.2.6-arch2-1, Python 3.14.7, GAP 4.16.1.

## Files (sha256 prefix, 12 hex)

| file | role |
| --- | --- |
| `01-target-and-bridge.md` `ea256d74264b` | EXACT TARGET (universal and existential X), FIRST UNSUPPORTED BRIDGE, plan |
| `02-result.md` `68a8c1e1481d` | Lemma A (H7 artifact; immersed X = (CYC)), degree-12 test-bed result, Lemmas B--D, SCOPE/CONSUMER/CONTROLS/RESIDUAL/NON-CLAIMS, smaller bridge |
| `check_ledger_permutation.py` `4e3cce7b9abd`, `.log` `59ab9b4042d2` | independent H1--H7 re-implementation; S5 replay; immersed scan `mu<=6` with/without H7; X' column |
| `gap_lowindex10.g` `5dcb70a02aa2`, `gap_lowindex12.g` `b804dafdf5e1`, logs `4930cb1ef63d`/`5a1283d7efa5` | W3's presentation, low-index to 10 and 12 |
| `reps10.txt` `3bc3545c720b`, `reps12.txt` `3e3aed589c35`, `reps_deg10.txt` `024e557bd455`, `reps_deg11_12.txt` `17354fe89301` | transitive actions (GAP output; degree-filtered copies) |
| `analyse_actions.py` `eaed0d82d036`, logs `583731bac62b` (<=10), `c2044c46dfec` (<=12) | independent re-implementation of W3's action analysis + ledger/chi + all arc pairs |
| `gap_cases.json` `9d87f3b95964`, `make_pi1_test.py` `855c6308c3c1`, `pi1_test.g` `23e24374cea2`, `pi1_test.log` `591912a6d96a` | `pi_1(X) = H/<<retained meridians>>_H` test for all 79 local-ok data |
| `words_w3_copy.json` `51f6ef8fcf99` | verbatim copy of W3's frozen loop dictionary (unchanged hash) |
| `receipt.txt` `6bb2eab7135e` | actual commands and outputs |

## Method notes for the reviewer

1. `check_ledger_permutation.py` re-derives W3's identity from the sets
   (assert on every datum) and reports, per profile `(e_1, e_2, r)`, the
   H1--H7 counts, the number with `eps > r`, and the H1--H6 counts with
   `eps = 0`. Lemma A explains the 100% failure rate at `r = 0`.
2. `analyse_actions.py` recomputes missing sets as unions of tube-group
   orbits meeting the meridian supports (plus every choice of order-one
   orbits), checks separation/(L) at `y_1`, `y_2` (four arc pairs), the
   cusp and the `C_2` node, and the ledger; `chi(X) = 1 - excess`.
   It reproduces W3's #14/#15 (`mu = 9`, `e = (6,2)`, `eps_1 = 1`).
3. `pi1_test.g`: `H` = stabiliser of sheet 1 in the fp group; retained
   meridians `w g_i w^{-1}` with `1^w in R_i`; `Q = Hfp / images`;
   `AbelianInvariants(Q)` (all nonzero rank, so `Size` never attempted).
4. Nothing here re-derives W3's Hurwitz words; W3's review request (ii)
   still applies to the test bed.

## Handoff

    LIVE SHA: cae7c442a52136cd63c6be3df5589f1c19491f77
    TARGET: X = "eps_i <= r for the C_i-tube connector" (W3's open bridge);
      restated in existential form X_i^E (some connector) since C/284 is
      pathwise and the consumer chooses the frame.
    STATUS: OPEN, neither proved nor refuted; falsification phase complete;
      strictly smaller bridge isolated (end-topology linking identity).
    NEW RESULT: Lemma A: immersed, eps_1 = 0 <=> rho(h) R_2 = R_2 (X = (CYC)
      when r = 0), and the displayed elements then preserve E_2, so W3's
      permutation-level failures are an H7 artifact; the ledger cannot decide
      X. Lemma B: X_i^E <=> p_1, p_2 in one component of Gamma_i^o u {p_1,p_2};
      universal X <=> degree-one retained component (a section of F over C_i;
      with C_i smooth, AMS forces coordinate lines and P(x,0)=x,
      Q=y(kappa+yQ_2)). Lemma C: retained-closure Euler data are consistent
      with X^E-failure (explicit monodromy model), refuting mechanism (2).
      Lemma D: X_1^E & X_2^E <=> lk at infinity of the two retained components
      through p_1 equals 2 (= their finite intersection number).
      Test bed: all 721 transitive actions of degree <= 12 of W3's two-cubic
      complement group: 79 satisfy every local hypothesis, 0 also satisfy
      the ledger (chi(X) = -e_2, H_1(X) = Z^{1+e_2} throughout);
      eps_1 = 2 attained at mu = 12.
    FIRST OPEN IMPLICATION: X_1^E, i.e. the source sheet over y_1 and over
      y_2 lie on one connected component of Gamma_1^o u {p_1,p_2}; by
      Lemma D a boundary-tree (T123-type) statement:
      nu(Gamma)^T(-Q^{-1})nu(Gamma') = 2 for the two retained components
      through p_1, with X-failure putting a place of Gamma on the dicritical
      leaf E_Z of a missing prime over the other component.
    DOWNSTREAM CONSUMER: C/287--288 (3) / C/300 (F) with the closing edge
      charged eps_i(tau) for the chosen connector; then P3 -> C/273--274.
    EXACT CONTROLS: S5 datum (ledger-consistent, eps = 1); H7-dropped data
      with eps = 0 for every profile; degree-12 actions with eps_1 = 2 and
      every local hypothesis (ledger excess 1 + e_2); mutations (i)--(v) in
      02-result.md section 4.
    RESIDUAL CLASS: sources with min_tau eps_i(tau) > r for both i; immersed:
      p_1, p_2 in different components of Gamma_i^o u {p_1,p_2} for both i,
      equivalently rho(h) R_j != R_j for every connector, equivalently
      lk(L_Gamma, L_Gamma') = 1.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/RED-cycle-bridge-X/
      (table above)
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Lemmas A, B (short, set-theoretic /
      covering-space), C (Riemann--Hurwitz bookkeeping) and the scope of
      Lemma D (linking formula hypotheses); reconstruction of
      analyse_actions.py against W3's analyse_reps.py on reps.txt (must agree
      on #14/#15) and of pi1_test.g's meridian set. Proposed coordinator
      action: retarget the cycle lane from X to X_i^E stated as the
      end-topology identity of Lemma D, and hand the boundary-tree
      computation to the T123 lane or a fresh worker with C/201's
      completion as input.
