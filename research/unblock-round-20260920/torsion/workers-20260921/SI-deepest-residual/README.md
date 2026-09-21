# Worker SI-deepest-residual (special-infinity residual lane)

Fable/Claude frontier worker, 21 September 2026. Scratch evidence for the
coordinator; no authoritative status edits, no Git operations by the worker.

## Provenance

* Live `main` at start: `98a8b9aee4ba111ef9db91611924581aa077020b`
  (working tree had unrelated uncommitted changes from other lanes; none of
  the files consumed here were among them).
* Consumed files and their SHA-256 at read time are listed at the top of
  `receipt.txt` (torsion/42, torsion/48, the lane tool
  `sage/deepest_separation_directions.py`, `sage/cusp_matrix.py`, C/267,
  C/284, C/285, C/286, C/293, C/294, Astra's
  `infinity-separation-conductor-20260921.md`, Codex's two deepest packets).
* Environment: Python 3.14.7, sympy 1.14.0 (exact `QQ` arithmetic and real
  root isolation), numpy/mpmath for the exploratory numeric scans only.

## Files

| File | Role |
| --- | --- |
| `01-target-and-bridge.md` | EXACT TARGET, consumer, FIRST UNSUPPORTED BRIDGE, contract |
| `02-result.md` | falsification of alternative (i); Theorem 3.1 (straight-chord certificate), Lemma 3.2, Theorem 3.3 (crossing-tolerant tree); the `lam = 3` obstruction instance; mutation controls; SCOPE / CONSUMER / RESIDUAL / NON-CLAIMS |
| `si_residual_folds.py` | exact construction of rigid residual members with an `A_(s-3)` point at `t=-1` and two smooth folds; finite profile (divided-difference resultant, node `x`-polynomial) |
| `si_corridor_certificate.py` | exact certificates C1--C5 (Sturm / real-root counting over `QQ`, exact `Q(rho, sqrt3)` spine test) |
| `si_crossing_detail.py` | exact identification of the crossing puncture and of the side pattern at a C4 failure |
| `si_batch_controls.py` | batch of exact certificates and tool data for `lam = -1, 1, 3, 10`, the `nu_1 = 0` and the non-deepest mutations |
| `si_numeric_scan.py`, `si_path_tracker.py` | exploratory floating-point scans (family window, base-point/order scan); NOT certificates |
| `run_receipt.sh`, `receipt.txt` | replay of every computation with outputs; background logs `cert_s7.log`, `cert_s9.log`, `batch_controls.log`, `solvability_s11_13.log` |

Replay: `sh run_receipt.sh` (about 15 minutes; the `s = 9` certificate is
the longest single run, about 30 minutes, and is read from its log).

## Handoff template

    LIVE SHA: 98a8b9aee4ba111ef9db91611924581aa077020b
    TARGET: rigid deepest residual (nu_1 != 0, delta_bad >= s-2-floor((s-1)/r)) members are
            no-fold OR every smooth fold has a same-tube corridor edge (C/293 s.2 tree, C/267 consumer)
    STATUS: alternative (i) REFUTED by exact members; alternative (ii) PROVED for an exact
            decidable class (Theorem 3.1) and certified members; a strictly smaller first
            unsupported bridge isolated with an exact instance (lam = 3)
    NEW RESULT: see 02-result.md sections 2-4
    FIRST OPEN IMPLICATION: corridor production when the first-added fold chord is crossed
            by the other fold's unacquired endpoint puncture on every straight path
    DOWNSTREAM CONSUMER: C/293 s.2 + C/267 (single root cluster); C/284-285 for multi-core
    EXACT CONTROLS: C/293 member (positive), lam = 3 (negative), non-deepest q+(t+1)^2,
            nu_1 = 0 (lam = 10/3), family window lam in (about 2, about 6)
    RESIDUAL CLASS: 02-result.md section 6 (R1)-(R5)
    FILES: this directory
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: Theorem 3.3 (crossing-tolerant tree) and the reading of C1-C5 as
            actual transports; the exact scripts' specification-to-code map
