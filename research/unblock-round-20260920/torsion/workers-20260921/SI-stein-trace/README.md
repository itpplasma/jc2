# SI-stein-trace: conditional chart trace identity and special-infinity residual

Fable/Claude frontier worker (Opus 5), 21 September 2026. Mode: DISCOVER,
falsification-first. Repaired by the coordinator on 22 September after fresh
Luna review. **AUTHOR/EVIDENCE level; repaired bytes await focused follow-up
review; no theorem promotion.**

Files: `01-target-and-bridge.md` (EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
falsification phase), `02-result.md` (Theorem T, refutation of the target,
controls, SCOPE/CONSUMER/RESIDUAL/NON-CLAIMS, imports),
`linking_framing_check.py` (numeric Gauss-integral oracle, Hopf-calibrated),
`chart_trace_identity.py` (exact sympy checks), `receipt.txt`.

## Provenance

Live `refs/heads/main` at writing: `57276463ef21dea44e103c42bd88403958bd81ca`
(inputs first read at `e7d79aad`; `git diff --stat e7d79aad..HEAD` touches
none of the input files below except `docs/literature-statements.yaml`,
whose change adds FORSTN03-STEIN-ADJUNCTION and a GGV note; both were read).
Input blob ids (`git hash-object`, first 12 hex):

| blob | file |
|---|---|
| `3263f78261b0` | R1-TUBE/rank-zero-source-ee44446a-astra/proof.md (Theorem S) |
| `a93228260adf` | .../review-stein-trace-20260921/review.md (PASS at H1--H2 scope) |
| `55f0547817ec` | R1-TUBE/rank-one-normalizer-2d525063-astra/proof.md (ss.1,4,5) |
| `b84bedebfb6c` | .../review-rank-zero-20260921/followup.md |
| `4f3d8b9abbc0` | R1-TUBE/slack-one-445e31a3-astra/03-marked-collar-repair.md |
| `a3a198d11c60` | T123/actual-gluing/02-minimal-source-caps-and-meridians.md |
| `ccb73dd05f50` | T123/actual-gluing/05-coprime-infinity-corner-producer.md |
| `15ad30cadbd9` | T123/actual-gluing/07-global-transfer-and-six-cap-patterns.md |
| `a0dbceaccac9` | torsion/42-deepest-special-infinity-normal-form.md |
| `e3398ec571a4` | torsion/30-nonprimitive-infinity-m-prime-greater-than-one.md |
| `0f2aa3149d96` | torsion/35-special-infinity-levels-theorem.md |
| `573706a21bfc` | torsion/workers-20260921/R1-embedding-E-in-Y/02-result.md (Part A) |
| `fb0ee7cd5d8c` | .../review-fable-chart-normal-form-20260921.md (A.1--A.5 PASS-WITH-SCOPE) |
| `be44ed7b1118` | C/immersed-source-extension-20260921.md (s.4, K_Y=(e-1)M) |
| `acc3674bdce7` | research/literature/bgv-2026-endomorphisms-dossier.md |
| `c7e69ef506ff` | torsion/workers-20260921/SI-crossed-corridor/02-result.md (lam=3) |
| `dbd4723bc9a3` | docs/literature-statements.yaml (MPV17, OS03, FORSTN03) |

Also read: the new `R1-TUBE/multi-prime-stein-e7d79aad-astra/README.md`
(same mechanism, two primes; its affine control matches Theorem T's
diagonal prediction), `docs/agent/worker-preamble.md`, `docs/target.md`,
PLAN sections 1--4, the proof-graph record of
`C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER`.

## Handoff template

    LIVE SHA: 57276463ef21dea44e103c42bd88403958bd81ca
    TARGET: Test the Stein-trace exclusion at special infinity (H1'-H2', type (m'r,m's),
      m'>=2): K', n', c_1 with n'+|c_1.Sigma| <= 2 tau(K') violated.
    STATUS: REPAIRED AUTHOR CANDIDATE; follow-up review pending. At the reviewed
      smooth residue-one one-prime source/cap scope, chart-side MPV failure is
      retired as a producer; Bridge B and special infinity remain open.
    NEW RESULT: Theorem T (author). For every source in that exact scope
      (BGV chart x=u^-q, y=u^{N_c}(c-beta(1/u)), N_c=q+e, K_Y=(e-1)M):
      W_Y = X_n(K_cap) with K_cap = closure of the q-strand transverse-disk
      braid beta_M, n = w(beta_M) - q - e, |c_1.Sigma| = e-1, hence
      n + |c_1.Sigma| = sl(beta_M) - 1 <= 2 tau(K_cap) - 2 (Plamenevskaya).
      MPV can never fail. Theorem S's contradiction = the reviewed end
      arithmetic (0.1) forcing sl(beta_M) = 2g(T(A,B))-1 for a braid closing
      to T(A,-B). Special infinity: K_inf = C_{m',a_2}(T(r,s)),
      a_2 = m's(r-1)+beta_2 (deepest: beta_2 = -k_1), two Puiseux pairs iff
      gcd(m',beta_2)=1; lam=3 member: C_{2,9}(T(2,5)), g=8.
    FIRST OPEN IMPLICATION: Bridge B (02-result s.5): compute n+e = sl(beta_M)
      from the actual mu-fold branched cover S^3_n(K_cap) -> S^3 over
      C_{m',a_2}(T(r,s)) (one index-e component, d unbranched sheets; two JSJ
      pieces, no central fibre, no Seifert transfer) and compare with
      sl <= 2 tau(K_cap) - 1; or A.4's polynomial system with Pi(c,0) of type
      (m'r,m's).
    DOWNSTREAM CONSUMER: C_20260921_SPECIAL_INFINITY_NONPRIMITIVE_FRONTIER
      (PLAN Q5; conditionally retire only chart-side MPV failure at this scope); consistency dependency for
      C_20260921_R1_SMOOTH_ONE_PRIME_STEIN_TRACE_EXCLUSION; per-prime
      constraint for multi-prime-stein-e7d79aad-astra.
    EXACT CONTROLS: seven charts (Y_3, D_2, D_3, T(2,-3), T(3,-2), T(3,-4),
      reviewer witness with y|_M=infty): numeric lk = predicted n, mirror
      flips sign, Hopf calibration +1, rotation +3; D_n plumbing |det|=2n=|n|
      (n=1..6, exact); parity n = c_1 mod 2; coprime 2<=A<B<12: (0.1) gives
      sl=2g-1 violating tau bound (same as Theorem S (4.2)); localized
      Keller control fails at X=A^2; C/277 nonbirational control stuck at
      gcd 2; generic (4,6) gives C_{2,11}(T(2,3)).
    RESIDUAL CLASS: the full H_B special-infinity residual: smooth one-prime
      chart data (q,e,beta) with Pi polynomial (A.4) such that
      S^3_{w(beta_M)-q-e}(K_cap) is a mu-fold branched cover of S^3 over
      C_{m',a_2}(T(r,s)) with one index-e component and d=mu-e unbranched
      sheets; MPV imposes no condition on it.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace/
      {README.md, 01-target-and-bridge.md, 02-result.md,
      linking_framing_check.py, chart_trace_identity.py, receipt.txt}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of Theorem T at the chart scope:
      (i) K_cap = braid closure and the polydisc/round-sphere isotopy,
      (ii) framing identity (T1) and its orientation (Hopf calibration),
      (iii) the transverse-Bennequin import (T3), (iv) the reading of
      Theorem S as an end-arithmetic mismatch (3.2), (v) whether the
      proof-graph should record "Stein-trace route retired for smooth
      one-prime Y" and Bridge B as the special-infinity end residual.
