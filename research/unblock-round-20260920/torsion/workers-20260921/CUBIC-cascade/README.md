# CUBIC-cascade worker packet (Fable/Claude, 21 September 2026)

Author-level frontier worker output on the constant-leading depressed cubic
chart theorem. **No git operations were performed; nothing is committed
(handed to the coordinator).** JC2 remains OPEN. Novelty unresolved.

## Files

| file | content |
|---|---|
| `01-target-and-bridge.md` | EXACT TARGET and FIRST UNSUPPORTED BRIDGE |
| `02-result.md` | Theorem 1/1' (all `N`), Lemma A, Theorem 2 (coprime `(d,N)`), cascade closed form, `R_N` table, classification of polynomial points, exotic families, SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS |
| `cascade.py` | top-down cascade with closedness check; prints `b_k`, `R_N`, top face, `J` |
| `formal_power.py` | verifies `B = [sum c_k A^(k/3)]_+`, `R_N = -3[Z^-1](...)`, `J = -3 d/du [Z^-2](...)` (`N <= 14`) |
| `exotic_line.py` | `N = 8`: the exotic `deg f = deg g` line component of `R_8 = delta`; member; resultant |
| `families.py` | `3a = 2b` polynomial-point families of `R_N = delta` (`N = 5, 7, 8`) |
| `newton_box.py` | Newton-polygon certificate of the direction classification over `[0,8]^2` |
| `verify_member.py`, `run_verify.py` | replay of every step of the proof of Theorem 1 on explicit members, mutation controls M1, M2 |
| `controls.py` | mutation controls M3, M4, M5 |
| `check_d4.py` | Theorem 2 control, bidegree `(4,5)` |
| `check_n11.sage` | `N = 11` members over `Q(sqrt 1755)` (Sage) |
| `run_all.sh`, `receipt.txt` | exact commands, outputs, timings, digests |

Scratch (not part of the packet): `/mnt/storage/claude-scratch/jc2/cubic-cascade/`
(solver logs; `families.py 10` timed out at 480 s, `families.py 11` failed on
nested radicals; both are recorded as non-results in `02-result.md` §5.3).

## Provenance

Main at session start (`git rev-parse HEAD` before any work):
`dca22cf13728cb7b454c6df171c989a2a4c62204`. Frozen inputs (git blob ids,
computed from file contents; sha256 in `receipt.txt`):

| file | blob |
|---|---|
| `research/external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md` | `2e36c209a76bd2e8dd46d74a3c3cb8de039e2a02` |
| `research/external-intake/grok-20260921/grok.md` | `887118db7dbf9aef678bbe75d2678d1c1a92cdca` |
| `research/external-intake/grok-20260921/check_theorem34.py` | `aac6b42391e407e7d230420d6aa86e25f0e1f7d2` |
| `research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` | `8440220cc91ab131ff88349acad814d18cb38f63` (= the blob frozen by `review-ci-20260921/review.md`) |
| `research/route-A-20260921/CI-37e70a97-astra/03-legal-target-descent-and-unresolved-coverage.md` | `c0854fe291e3710bd4e21c18f75c244a92740d30` |
| `research/route-A-20260921/CI-37e70a97-astra/review-ci-20260921/review.md` | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |
| `docs/agent/worker-preamble.md` | `7884479f8ad0d9e159b61f1ed820af4219a912ee` |

Tools: Python 3.14.7, sympy 1.14.0, SageMath 10.9 (see `receipt.txt`).

## Handoff

    LIVE SHA: dca22cf13728cb7b454c6df171c989a2a4c62204 (main at start; no commits made)
    TARGET: for A = Z^3 + fZ + g, B of Z-degree N >= 1 with constant leading coefficients and
            J(A,B) in C[u]\{0}, u is integral over C[A,B]; with reviewed Theorem RL: no Keller
            pair has a chart pullback of Z-degree 3 with constant leading coefficient (any N).
    STATUS: PROVED at author level for every N (Theorem 1, 3 ∤ N; Theorem 1' all N via the
            in-class divisibility descent), frozen for independent review. Extension Theorem 2
            (any coprime (d,N), one monic component) proved by the same argument, author level.
    NEW RESULT: Lemma A: for adapted weights wt(u)=6, wt(Z)=W=max(3 deg f, 2 deg g), the top faces
            (A_0,B_0) satisfy J(A_0,B_0) != 0 (else B_0^3 = c A_0^N forces A_0 = cube = Z^3); with
            J(A,B) in C[u] this gives V(A_0,B_0) = {0} and a u-monic resultant Res_Z(A-X,B-Y) of
            degree NW/2. No curve R_N = delta and no classification of its polynomial points is
            needed. Cascade closed form: B = [sum c_k A^(k/3)]_+, R_N = -3[Z^-1] sum c_k A^(k/3);
            exact R_N tabulated for N = 4,5,7,8,10,11. Falsification: the note's bridge "every
            polynomial point is a reparametrization of the weighted face" is FALSE (nodal
            deformations for all N; for N ≡ 2 mod 6 a two-parameter exotic line family with
            deg f = deg g, exact member N=8, c7=1, e=3, delta=2), but every exotic point obeys
            Theorem 1 (verified).
    FIRST OPEN IMPLICATION: constant-leading charts with gcd(deg_Z A, deg_Z B) >= 2 and neither
            degree dividing the other (smallest (4,6)): top faces are powers of one H of Z-degree
            gcd, J(A_0,B_0) = 0, the finiteness argument needs the next approximation. Outside the
            normalization: nonconstant leading coefficients h (rational chart change Z' = hZ),
            several missing primes, singular normalizers.
    DOWNSTREAM CONSUMER: Theorem RL (reviewed scope) -> packet 03 residual loses its
            constant-leading branch for all (3,N), (N,3) and (Theorem 2) all coprime (d,N);
            PLAN Q3 integrality lane; grok.md §8 dependency list (first residual case (4,5) -> (4,6)).
    EXACT CONTROLS: M1 wrong integration constant breaks J in C[u]; M2 3|N: (A, A^2+Z) descends;
            M3 (H^2,H^3), H=Z^2+u^2: J=0, coprimality load-bearing; M4 ((Z+u)^3,(Z+u)^5): J=0,
            depression load-bearing; M5 exotic member with c1+1: R_8 nonconstant, deg_Z J = 1;
            M6 N=4 reproduces Theorem 34 (2/729), (AD) f-constant reproduces CI; Newton-polygon
            certificate over [0,8]^2 for N=5,7,8,10,11; 13 explicit members N=4..10 + N=11 (Sage)
            + 6 members (4,5): all proof steps replayed, resultant leading coefficient constant.
    RESIDUAL CLASS: gcd(d,N) >= 2, d ∤ N, N ∤ d, constant-leading: (4,6),(6,4),(4,10),(6,8),(6,9),
            (6,10),(8,12),...; plus all nonconstant-leading charts a = alpha h^(d/g), b = beta h^(N/g).
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CUBIC-cascade/{README.md,
            01-target-and-bridge.md, 02-result.md, cascade.py, formal_power.py, exotic_line.py,
            families.py, newton_box.py, verify_member.py, run_verify.py, controls.py, check_d4.py,
            check_n11.sage, run_all.sh, receipt.txt}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna reconstruction of Theorem 1 from 02-result.md §1-2 only (Fact 0,
            degree bound 2.1, Lemma A's d-log/UFD step, the top-component identification 2.4, the
            isobaric resultant argument 2.5), the in-class descent §3, and Theorem 2's gcd step;
            hostile variants: 3 | N without descent, non-depressed A, gcd >= 2, nonconstant leading
            coefficient; novelty check against Abhyankar-Moh / approximate-root literature.
