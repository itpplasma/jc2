# RED-cycle-linking (W5): worker packet (Fable/Claude, 21 September 2026)

Lane: reducible cycle generation, end-topology form (20%). Successor of W3
(`../RED-two-point-cycle/`) and W4 (`../RED-cycle-bridge-X/`). Scratch
evidence; no authoritative file edited; nothing outside this directory
written; the pre-existing stub `check_countercontrol.py` (cut-off earlier
instance) was completed and reused. COMMITS: none (handed to coordinator).

## Provenance

* Live main at start and throughout: `a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784`
  (read with `git rev-parse HEAD` only; no other git command used).
* Frozen dependencies (sha256 prefix, 16 hex): C/201 `1894446186b2eb2d`,
  C/202 `ae6dd997fc7d5bbb`, C/03 `0ad3c6510bf154b5`, C/04 `c362f19bd1a9a6bd`,
  C/126 `6bfe38cca99e767a`, C/287 `ec5748361dc1cc66`, C/291
  `db20c4bf6adde035`, C/299 `4425574b50598d59`, C/300 `0ac4f9f64f388587`,
  T123 `higher-singularities/01` `2a871f323347a638`, final-assembly `05`
  `87587e810cfb30f3`, `docs/agent/worker-preamble.md` `254bcb010ab56cc8`;
  W4: `01` `ea256d74264b51f9`, `02` `68a8c1e1481d906a`, `README`
  `12692c81199af2ef`; W3: `02` `ed9da56902a805b3`, `README`
  `a278bd357b01f9e4`. C/292, C/288, C/273--274 and T123
  `actual-gluing/02` read at verdict/heading level only.
* Environment: Linux 7.2.6-arch2-1, Python 3.14.7, sympy/mpmath as
  recorded in `receipt.txt`. GAP and Sage were not needed.

## Files (sha256 prefix, 12 hex)

| file | role |
| --- | --- |
| `01-target-and-bridge.md` `2fd5a20c5a6f` | EXACT TARGET (lk = 2 / X_1^E & X_2^E), consumer (one frame suffices), FIRST UNSUPPORTED BRIDGE (**), plan |
| `02-result.md` `5e07341cbe00` | Lemma 1, Theorem S (signed-subset-sum criterion), Corollary P, Controls I/II, circularity of the tree mechanism, scan, SCOPE/CONSUMER/CONTROLS/RESIDUAL/NON-CLAIMS, smaller bridge |
| `check_countercontrol.py` `2f1f1b17c36d` (+ `.part1.json`) | Control I part 1: divisor, fibres, components A, B, Gamma' = {x=0}, intersections (26 exact checks) |
| `check_countercontrol2.py` `e5100f261b77` | Control I part 2: fibre degrees, ledger, meridian monodromy (numerical), F|_A, F|_B unramified, Theorem S bookkeeping (16 checks) |
| `check_countercontrol3.py` `a8671878bc09` | Control II (mu = 6, a^{(1)} = (2,2)): divisor with two intrinsic nodes, fibres, lk = 1 (12 checks) |
| `scan_boundary_trees.py` `ced9966dade5` | all boundary trees of <= N blowups, numerical Keller constraints, two dicritical leaves; validated on (x, y + x^2); no admissible datum for N <= 9 |
| `receipt.txt` `51a1c91e24c1` | actual commands and outputs (logs are gitignored; the receipt holds the PASS/FAIL lines) |

## Method notes for the reviewer

1. Theorem S is a two-line consequence of Lemma 1 (fibre degrees of the
   component through `p_1` over the two mutual nodes). Its inputs are the
   reviewed local facts only: `A_{y_j} = {p_j}` (W3 Lemma 1 + ledger,
   immersed), C/291 (K) at the nodes with C/126 (L), residue degree one and
   `Z ~ A1` (C/299, T123/01). No end topology is used.
2. Controls I/II are genuine polynomial maps (compositions of
   `(x, xy^2 - y)`, `(u, uv^3 - v)` and a triangular automorphism). All
   algebraic claims are exact sympy computations; only the two meridian
   monodromies are numerical continuation (`mpmath`, 4000--6000 steps,
   `eps = 1e-3`), and Theorem S's reading of the controls is the only
   consumer of those values.
3. The tree scan encodes: blowup recursion for weights, `K_S` coefficients
   and `L^tot` multiplicities; `d_i = (-1 - k_i)/2` on horizontal
   components (from `r_i = d_i - 1`), `(Qd)_i = 0` on contracted ones,
   `a_Z = 1 + k_Z` on dicritical leaves, `mu = d^T Q d`, ledger
   `a_1 + a_2 = mu - 1`. Underdetermined contracted systems are skipped
   (the contracted form is negative definite for an actual contraction).

## Handoff

    LIVE SHA: a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784
    TARGET: lk_infinity(Gamma, Gamma') = 2 for the retained components through
      p_1 over C_1 and C_2 (= X_1^E & X_2^E), immersed two-node complete
      divisor; consumer C/287 s.4 / C/300 (F) with the closing edge charged
      eps_i(tau) -- for which ONE frame (X_1^E or X_2^E) already suffices.
    STATUS: target not proved; boundary-tree mechanism REFUTED as a
      self-contained route by exact polynomial countercontrols; an exact
      numerical criterion (Theorem S) closes an infinite subclass.
    NEW RESULT: Theorem S (AUTHOR-PROOF): d_Gamma = 1 + S_1 = [p_2 in Gamma] + S_2
      (S_j = sum of Kummer indices of the C_2-missing primes met by Gamma over
      y_j), so X_1^E holds unless 1 is a signed subset sum of a^{(2)}; likewise
      X_2^E vs a^{(1)}. Corollary P: with one missing prime per component,
      X_1^E or X_2^E holds (purity excludes all indices one); every profile
      with mu <= 4 is closed. Controls I (mu = 4) and II (mu = 6, a^{(1)} =
      (2,2)): non-Keller polynomial maps with a complete nonproper divisor of
      the exact target type, one etale source point over each mutual node,
      Kummer node structure, ledger e_1 + e_2 = mu - 1, and lk(Gamma, Gamma')
      = 1; both satisfy Theorem S. Circularity: lk = (m^{g_Gamma})^T Q
      m^{g_Gamma'} depends only on the splitting of the valuation vector of
      c_1 o F, which no reviewed end datum determines; the numerical tree
      scan finds no admissible two-dicritical source end with <= 9 blowups.
    FIRST OPEN IMPLICATION: for immersed two-node sources with 1 in
      Sigma(a^{(1)}) and 1 in Sigma(a^{(2)}): S_2 - S_1 = 0 for the component
      of F^{-1}(C_1) through p_1, or the analogue over C_2. Any proof must use
      the vanishing of the finite ramification globally (the controls violate
      only that), e.g. through the monodromy of Gamma_1^Y -> C_1 at infinity.
    DOWNSTREAM CONSUMER: C/287 s.4 with T = {y_1,y_2}: a connector with
      eps_i = 0 (one tube) gives the shared sheet p_1; then P3 joint generation
      in that frame -> C/273--274 (C/300 (F)).
    EXACT CONTROLS: Control I/II (lk = 1, all node hypotheses intact, non-
      constant Jacobian; Control I has all indices one, Control II has (2,2));
      mutations (i)--(v) in 02-result.md s.4 (drop Kummer multiplicity, drop
      n_y = 1, indices (2,3), H vs G2, finite ramification).
    RESIDUAL CLASS: 1 in Sigma(a^{(1)}) and 1 in Sigma(a^{(2)}), not all
      indices one; smallest: mu = 5, (a^{(1)},a^{(2)}) = ((1),(2,1)) or
      ((2,1),(1)); failure means a signed partition of the other component's
      missing indices differing by exactly one along the component through p_1.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/RED-cycle-linking/
      (table above)
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Lemma 1 / Theorem S / Corollary P
      (fibre-degree bookkeeping at the nodes; purity step); independent
      replay of check_countercontrol{,2,3}.py (exact) and of the two
      numerical monodromies by an exact Puiseux argument; scope check that
      the consumer indeed needs only one of X_1^E, X_2^E. Proposed
      coordinator action: record Theorem S as the exact residual formula of
      the cycle lane, retire the "compute lk from the boundary tree"
      mechanism unless the finite-ramification input is made explicit, and
      retarget the lane at the residual profile ((1),(2,1)) at mu = 5.
