# CHART-nonconstant-leading (Fable parallel depth wave, 22 September 2026)

Worker: Fable/Claude (Opus). Author-level packet; no promotion; no git
operations by this worker (COMMITS: none, handed to coordinator). JC2 OPEN.

## Files

- `01-target-and-bridge.md` -- EXACT TARGET and FIRST UNSUPPORTED BRIDGE.
- `02-result.md` -- Proposition 1 (chart leading coefficient
  `h = u^(na) P_a(u^(-q))`), Theorem 2 (reduction `A, B in C[hZ,u]`, `h | rho`
  for coprime `(d,N)`), Theorem 3 (integrality of `u`), Corollaries 4.1-4.3
  (RL exclusion for every leading coefficient; descent; actual charts),
  Lemma R (resultant criterion), section 6 (why the direct top-face route
  breaks), section 7 (evidence), SCOPE / CONSUMER / MUTATION CONTROLS /
  RESIDUAL / NON-CLAIMS.
- `cascade_nonconstant.py` -- falsification instrument: general cascade
  solution over `C(u)` with symbolic lower coefficients, polynomiality
  branching, Jacobian stage, Lemma-R integrality on specialisations.
- `check_reduction.py` -- independent exact oracle (20 checks C1-C12).
- `receipt.txt` -- exact commands, exit codes, and outputs.

## Provenance (frozen inputs)

Live main at start: `712cac157cef9397eb4439c141eb3b1bd7db293c`; at packet
freeze the shared checkout had advanced to
`d61389352c380d24675088dfed67eca81696e42f` (PLAN records this worker; no
commit in between touches the chart theorems consumed here). Blob ids at
`d6138935`:

| input | blob |
|---|---|
| `research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` (CI, RL) | `8440220cc91ab131ff88349acad814d18cb38f63` |
| `.../03-legal-target-descent-and-unresolved-coverage.md` (residual, descent) | `c0854fe291e3710bd4e21c18f75c244a92740d30` |
| `.../review-ci-20260921/review.md` (RL/CI review scope) | `a8d7c4a4fc06d6f6eb8332f089d30dcffb613e4d` |
| `torsion/workers-20260921/CUBIC-cascade/02-result.md` (Theorems 1, 1', 2) | `216738e50b2eb4e73ccf71d00709025d96f24fac` |
| `torsion/workers-20260921/CUBIC-cascade/review-luna-repair-20260921/review.md` | `05b2e31ecb74b9c8475063c7ef83efe701a92bb5` |
| `research/external-intake/grok-20260921/grok.md` ("Not removed") | `887118db7dbf9aef678bbe75d2678d1c1a92cdca` |
| `torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md` (Part A chart, Part C) | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` |
| `torsion/workers-20260921/ONE-PRIME-monomial-jacobian/02-result.md` (Lemma 2.1) | `12fc5597268885cc9070730fbdb919d8e7b84d46` |
| `docs/agent/worker-preamble.md`, `docs/target.md`, `PLAN.md` | `7884479f…`, `de4fa08a…`, `a07f56d2…` |

Dependencies consumed with their recorded status: CUBIC-cascade Theorem 2
and Theorem 1' (reviewed at the constant-leading scope per PLAN P0-RV /
"Current bounded review state"), Theorem RL (reviewed at scope), packet 03
divisibility descent (reviewed lemma). This packet adds no new dependency on
unreviewed material. The sibling worker `CHART-gcd2/` (constant-leading
`gcd >= 2`) is untouched; the RESIDUAL section records the exact `gcd >= 2`
face structure for that owner.

Tools: Python 3.14, sympy 1.14.0; scratch in
`/mnt/storage/claude-scratch/jc2/chart-nonconstant-leading/`.

## Handoff

    LIVE SHA: 712cac157cef9397eb4439c141eb3b1bd7db293c (start); d61389352c380d24675088dfed67eca81696e42f (freeze)
    TARGET: nonconstant leading coefficient h, coprime chart bidegree (d,N), J in C[u]\{0}: u integral over C[A,B] (RL entrance), or the exact obstruction
    STATUS: PROVED at author level (Theorems 2, 3; Corollaries 4.1, 4.2); frozen for independent review
    NEW RESULT: for gcd(d,N)=1 and J in C[u]\{0}, every lower coefficient is divisible by the matching power of h (A,B in C[hZ,u], h | rho), so the pair is a constant-leading coprime pair in the same ring C[A,B]; CUBIC-cascade Thm 2 then gives u integral; with RL, no Keller pair has a W16 chart pullback with coprime c-degrees (deg_y P, deg_y Q), for any leading coefficient; by descent also all (3,N),(N,3). Proof: lowest-weight-face argument at each root of h (Euler + gcd=1 + vanishing constant terms vs. u-only Jacobian). Chart form h = u^(na) P_a(u^(-q)) pinned (Prop. 1).
    FIRST OPEN IMPLICATION: gcd(d,N) = g >= 2 nondividing (smallest (4,6)), any leading coefficient: at a pole the faces are alpha H^(d/g), beta' H^(N/g) with H of V-degree g, H(0)=0, H != V^g; no argument beyond that
    DOWNSTREAM CONSUMER: Theorem RL (reviewed) via CUBIC-cascade Theorem 2/1' (reviewed at constant-leading scope); PLAN P1-AT; packet 03 section 3/5 residual; grok "Not removed"
    EXACT CONTROLS: check_reduction.py C1-C12 (20 PASS): chart lc formula; Lemma R factorisation h^(dN) m on reduced pairs; [V^0] face identity; polynomial A with h=u^2 (u^4 !| a_2), h=u^3 (u^6 !| a_2, tuned to pass the leading-order test) and the (4,5) h=u+1 polynomiality-stage branch (h^3 !| a_3) have NO mate (bounded linear algebra, oracle sanity C10); mutations: J notin C[u] (C6), Laurent a_0 (C5), gcd=2 faces H^2,H^3 (C7); CI (AD) h=u^2 control (C8). Full-pipeline cascade runs (3,4) with h in {u,u+1,u(u-1),u^2,u^3}, (3,5), (4,5): every branch with J != 0 satisfies h^i | a_i, h | rho, u integral
    RESIDUAL CLASS: chart pairs with gcd(d,N) >= 2, d !| N, N !| d (constant h: CHART-gcd2 owner; nonconstant h: same face shape H^(d/g)); several primes; singular normalizers; source-to-chart coverage
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CHART-nonconstant-leading/{01-target-and-bridge.md, 02-result.md, cascade_nonconstant.py, check_reduction.py, receipt.txt, README.md}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna on 02-result.md Theorem 2 (Steps 2-4: face definition with rational weights and Laurent-Puiseux coefficients; Euler/UFD step; the [V^0] argument), Theorem 3's composition (ring equality C[A,B]=C[At,Bt], depression automorphism), Corollary 4.2's descent bookkeeping, and Lemma R; hostile variants: gcd>=2, Laurent coefficients, J notin C[u], N or d = 1
