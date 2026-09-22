# CHART-gcd2: constant-leading `(4,6)` / `(6,4)` charts

Worker: Fable/Claude (Opus 5), 22 September 2026. Frontier-theorem worker packet, written
only inside this directory. No git operations (handed to the coordinator). JC2 remains OPEN.

## Provenance

Live main at start: `712cac157cef9397eb4439c141eb3b1bd7db293c`.
Inputs consumed (git blob ids at that HEAD):

| file | blob |
|---|---|
| `research/unblock-round-20260920/torsion/workers-20260921/CUBIC-cascade/02-result.md` | `216738e50b2eb4e73ccf71d00709025d96f24fac` |
| `…/CUBIC-cascade/review-fable-cubic-cascade-20260921.md` | `e856fe7f30fa2da34af8b414540bb80fdb1ac1ea` |
| `research/route-A-20260921/CI-37e70a97-astra/01-chart-integrality-and-retained-line.md` (Theorem RL) | `8440220cc91ab131ff88349acad814d18cb38f63` |
| `research/route-A-20260921/CI-37e70a97-astra/03-legal-target-descent-and-unresolved-coverage.md` | `c0854fe291e3710bd4e21c18f75c244a92740d30` |
| `research/external-intake/grok-20260921/01-theorem34-constant-leading-34-chart.md` | `1b78124c35ad3f9df567e3b6a451770f36c10e2a` |
| `…/R1-embedding-E-in-Y/02-result.md` (Part A) | `573706a21bfc5f6e89ec652bebf0b94db2ff3a23` |
| `…/R1-embedding-E-in-Y/review-fable-chart-normal-form-20260921.md` (S1/S2) | `fb0ee7cd5d8c1670edfdd0b1f1a8243933527d65` |

Main advanced to `32213c06def9c9ca56645e5060a5152a1f6387e7` during the run (merge of
`77a39a21`: a nonconstant-leading-coefficient reduction theorem for coprime bidegrees by
another worker, which does not touch `gcd >= 2`); all seven input blobs above are unchanged
at that HEAD (checked with `git ls-tree`).
Registry entries read: `AM73-DEF`, `MOH80-DEF`, `MOH80-ORD`, `MOH75-POWER`,
`AM73-APPROXROOT-DEF`, `AM73-GADIC`, `AM73-VALBOUND`, `AM73-CHARPAIRS`
(`docs/literature-statements.yaml`); the local PDFs were not consulted.

## Files

- `01-target-and-bridge.md` — EXACT TARGET, FIRST UNSUPPORTED BRIDGE, falsification plan.
- `02-result.md` — Theorem 46 (author proof), Lemmas R, B, D (general), Lemma E (general `d`),
  Lemma N (`(4,6)`), the producing family, controls, SCOPE/CONSUMER/MUTATION/RESIDUAL/NON-CLAIMS.
- `receipt.txt` — exact commands and outputs of every executed run, script hashes.
- Scripts (Sage 10.9): `search46.sage` (full-box search without Lemma E), `expansion46.sage`,
  `expansion_radical.sage` (Lemma E boxes), `k_formulas.sage` (the `K_j` formulas, Hankel
  check), `newton46.sage` (Lemma N enumeration certificate), `t4_reduced.sage` (`w = 2`
  families), `candidate46.sage` (explicit member: `J`, resultant, discriminant),
  `family46.sage` (family identities, monomial-`J` test).
- Scratch logs: `/mnt/storage/claude-scratch/jc2/chart-gcd2/`.

## Handoff

    LIVE SHA: 712cac157cef9397eb4439c141eb3b1bd7db293c (start); 32213c06def9c9ca56645e5060a5152a1f6387e7 at handoff, inputs unchanged
    TARGET: constant-leading charts with gcd(d,N) >= 2, neither degree dividing; first case (4,6):
      A, B in C[u][Z] monic of Z-degrees (4,6), J(A,B) in C[u]\{0}  ==>  u integral over C[A,B].
    STATUS: (4,6) and (6,4) PROVED at author level (Theorem 46, 02-result.md §4); the class is
      shown NONEMPTY by an explicit family (so no non-existence shortcut); larger bidegrees open.
    NEW RESULT: (i) Lemma E (general d): J in C[u] iff B = sum c_k [A^(k/d)]_+ with constants and
      [Z^-j] Theta constant for j <= d-2; rho = d*ct_{-(d-1)}' (for d=4: rho = -4K_3' - K_1 a_2').
      (ii) Lemma D: integrality <=> deg rho + 1 > deg A_Z(Z_i) on every root branch of every A - X_0
      AND X_0-independent discriminant degree (replaces the top-face resultant, which vanishes).
      (iii) Lemma N ((4,6) leading orders): m = max odd index with c_m != 0 exists, deg a_1 = mw/2,
      deg r = (m+2)w/2, beta^2 = alpha^2, deg rho = (m+3)w - 1, w in 2Z; hence deg_u Res = 3(m+2)w,
      deg_u Disc(A-X_0) = (m+6)w for all X_0, and u is integral.
      (iv) Explicit pair: A = Z^4 + (2u^4-4u)Z^2 - u^3 Z + u^8 - 3u^5 + 2u^2, B = [A^(3/2)]_+ + 2[A^(3/4)]_+,
      J = -(3/4)u^2(u^3-2)(40u^6-61u^3+16), deg_u Res = 30 with leading coefficient 1/2 (finite).
      (v) Applicability reading: the chart theorems apply per missing prime with smooth X ∪ M_j
      (R1 Part A, Corollary 2 forward direction at the review's scope; e_j = 1 allowed).
    FIRST OPEN IMPLICATION: the analogue of Lemma N for the next bidegrees (4,10), (6,8), (6,9),
      (6,10), (8,12): leading orders of K_1..K_{d-2} giving deg rho and the cluster-splitting
      exponents; Lemmas E, R, B, D already reduce each bidegree to that finite computation.
      A uniform all-(d,N) Lemma N is the bridge to the whole constant-leading branch.
    DOWNSTREAM CONSUMER: Theorem RL (reviewed scope) via the per-prime chart of R1 Part A;
      packet 03 §5 residual (constant-leading (4,6),(6,4) removed); PLAN P1-AT.
    EXACT CONTROLS: family of §5 (existence; kills "no (4,6) pair"); parity (full-box w=1/2, w=1
      searches empty as Lemma N predicts); (3,4) reproduction of Theorem 34 through Lemma E;
      rho-formula control (-4K_3' alone is wrong on the family); J=0 pair (H^2,H^3) excluded by
      hypothesis; nonconstant leading coefficient outside scope (Lemma E basis fails).
    RESIDUAL CLASS: constant-leading gcd>=2 nondividing bidegrees other than (4,6),(6,4);
      nonconstant h in a = alpha h^(d/g); singular X ∪ M_j; W16 chart-production coverage.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CHART-gcd2/{01-target-and-bridge.md,
      02-result.md, README.md, receipt.txt, search46.sage, expansion46.sage, expansion_radical.sage,
      k_formulas.sage, newton46.sage, t4_reduced.sage, candidate46.sage, family46.sage}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna on 02-result.md: (1) Lemma R's prime-ideal argument; (2) Lemma D's
      assembly (X_0-independence is load-bearing); (3) Lemma E's Laurent-ring manipulations and the
      d=4 formula rho = -4K_3' - K_1 a_2'; (4) Lemma N's hand case analysis against newton46.sage;
      (5) the root-cluster identities (N.1)-(N.2), in particular squarefreeness of A - X_0 and
      deg(G(Z_1)+G(Z_2)) = a - w; (6) the per-prime applicability reading against R1's review S1/S2;
      (7) novelty versus Abhyankar-Moh expansion technique (unresolved).
