# Chau p. 204 coefficient-direction dependency audit

24 September 2026. Dependency tracing only. I reuse the separate Luna Max
`PASS WITH SCOPE` review of `strategy-round2/chau-frame-gate.md`; I did not
reprove Chau's theorem or its application. Source files and the checkout base
are SHA-256/SHA-1 pinned in `source-manifest.json`.

## Finding

No reviewed/live proof consumes the three *printed coefficient directions* as
mathematical inputs. The direct stale assertion is the coefficient in
`R19_NONPROPER_PRIMARY` (OPEN), copied from `CHAU04-C1`. The live B0 contact
drop is sensitive to the exact scalar needed for cancellation, but it derives
the **correct** scalar from Chau Theorem 1's parametrization (equation (2)) and
the RNS top forms; it does not use the p. 204 `CHAU04-LEAD` formula. All other
checked consumers use degree ratio, one point at infinity / branch exponent,
nonzero leading coefficients, or existence of a proportionality scalar.

The equation-(2)-consistent formulas, in Chau's `(d,e,A,B)` notation, are

```text
C1: (B^d u^e - A^e v^d)^M
C2: u = c v^(d/e),       c^e = A^e/B^d
LEAD: P_+^e = (A^e/B^d) Q_+^d.
```

For the local R19 notation `(r,s)=(d,e)`, the C1 factor is
`(B^r u^s - A^s v^r)^M`. The quoted p. 204 strings can remain as accurate
transcriptions, but must be visibly distinguished from these corrected
consequences of equation (2).

## Consumer trace

| Location and status | What the consumer actually needs | Direction sensitivity / safe disposition |
|---|---|---|
| `docs/literature-statements.yaml`: `CHAU04-C1/C2/LEAD` (`QUOTED-CHECKED`) | The `statement` fields transcribe p. 204; `our_notation` repeats the same three coefficient directions. | These are the source of the mismatch, not verified mathematical consequences. Keep quote status for fidelity; add a correction/caveat and replace the mathematical `our_notation` with the equation-(2) versions above. |
| `docs/proof-graph.yaml#R19_NONPROPER_PRIMARY` (`OPEN`), sourced to `research/literature/01-nonproper-value-set.md` §1 | R19 currently asserts C1's explicit weighted leading polynomial as `(A^s u^s-B^r v^r)^M`; its other listed inputs are nonproper-set equivalence, Jelonek degree, T1 component degrees, and C2's one point at infinity. | This is the only live graph/source pair found that states the wrong C1 binomial as a claim. Correct it to `(B^r u^s-A^s v^r)^M`, or mark the quoted form as a print error. The node remains OPEN; no downstream promotion follows. |
| `docs/proof-graph.yaml#R19_DEGREE_RATIO_OBSTRUCTION` (`AUTHOR-PROOF`) and `research/literature/01-nonproper-value-set.md` §2 | T1's component degree pair `(mr,ms)` excludes graph normalizations of degree `(1,deg h)`; the argument also invokes the one-place geometry for parameter-degree invariance. | No exact C2 coefficient is consumed. This uses degree ratio / one-place information, not `c^d=B^d/A^e`. Keep it separate from the C2 scalar correction. |
| `docs/proof-graph.yaml#R17_RNS_SHARED_SIGNED_FACE` (`INDEPENDENT-PASS`), source `research/r17/repeated-face-global-closer/03-signed-face-adapter-and-prior-art.md` | It derives `f^s=g^r` from its own simultaneous native Jacobian equation and weighted Euler identities, then factors `f=H_E^r,g=H_E^s`. | It does not import CHAU04-LEAD. The literature registry's `uses: [R17_RNS_SHARED_SIGNED_FACE]` reads as a dependency but is only an analogy/prior-art link; label it that way or remove that `uses` edge. No theorem/review change. |
| `B0_20260920_CUSP_FORCED_CONTACT_DROP` (`INDEPENDENT-PASS-WITH-SCOPE`), B0/38, B0/40, B0/43; route-ledger §B0 | Normalization of Chau's T1 parametrization yields `b_alpha^r/a_alpha^s = B^r/A^s = beta^r`, so the leading coefficient of `q_alpha^r-beta^r p_alpha^s` cancels. The scalar is essential to this one-degree drop. | This is coefficient-sensitive, but uses the **correct** orientation derived from T1's leading terms and the literal RNS top forms (`A=h^r,B=beta h^s`). It does not rely on the printed LEAD relation. Preserve the reviewed result; future summaries should cite T1/equation (2), not CHAU04-LEAD. Its graph dependents use the resulting degree drop, not the p. 204 direction. |
| `CI_20260921_POLE_DICRITICAL_SECTION_THEOREM` (`INDEPENDENT-PASS-WITH-SCOPE`), CI-04/02-result §§A.2,A.4 and fresh review | C2 supplies one point at infinity and branch form `U=cV^(d/e)+...` with `c!=0`; the fibre argument uses boundedness, exponent/slope, and the nonzero coefficient. A.2 uses proportionality of top powers as a resonance condition. | No exact value/orientation for `c` or the common top-form scalar is consumed. Keep the scoped review. |
| `CI_20260921_TWO_WRITINGS_LINE_MONODROMY` (`INDEPENDENT-PASS-WITH-SCOPE`), CW/02-result §4 | CHAU04-LEAD/LANG91-SIM supplies proportionality of top homogeneous powers; divisibility then gives some nonzero shear coefficient. | Existence of a proportionality constant suffices. The value `B^d/A^e` is not used. |
| CUBIC-cascade review, novelty discussion; underlying `01-target-and-bridge.md` | Registry LEAD is listed as classical comparison for the common-power fact. The actual lemma derives its weighted initial-form/Jacobian assertions in its own `C[u]` setting. | Prior-art comparison only; no p. 204 coefficient direction or fixed scalar is consumed. Do not revise its reviewed mathematical scope on this audit. |
| `PLAN.md` §G0, `docs/frontier-index.md`, current coordinator strategy, `docs/results-registry.md` G0 rows | Current root interface names the complete nonproper divisor and cites `CHAU04-T1` for component parametrizations. No C1/C2/LEAD coefficient formula appears there. | No edit needed for coefficient direction. Keep the T1-only source interface and existing status. |

## Historical and open-route checks

These are not current reviewed consumers; their coefficient citations were
checked to determine whether the direction changes their stated result. Leave
their dated packets historical unless they are reopened.

* `research/r20-dicritical/01-degrees-and-comparison.md` uses C1 for
  closedness; its graph argument consumes T1 degree data. Neither use needs
  the coefficient orientation.
* `research/r21-reverse-af/01-first-layer.md` and `02-verdict.md` leave the
  leading constants `A,B,C` free. The exact resultant `q^2-beta^2 p^3` and
  its degree/weight screen concern the family of mixed leading forms, so the
  coefficient direction does not change this bounded computation's outcome;
  it does not identify the free constants with a particular source pair.
* Degree-realizability §6 and the S07/S10 packets / V-S07 replication use
  weighted degree, `deg R_0`, the exponent `M`, endpoints, or nonvanishing.
  They repeat the old formula in prose, but their recorded bounds do not use
  its coefficient direction. S10 explicitly says C2 is not used.
* CI-04, R3 no-A1 notes, and the dicritical dossiers use C2 for one-place,
  degree, branch-exponent, or nonvanishing consequences, not its exact `c`.
  P-S09 likewise uses the exponent and one point at infinity.

## Minimal safe edits for the controller

1. In the three literature entries, preserve the quoted source statements and
   `QUOTED-CHECKED` provenance, but add a prominent equation-(2) correction;
   correct `our_notation` and state that the p. 204 coefficient direction is
   not an endorsed imported identity.
2. Correct the C1 factor in `R19_NONPROPER_PRIMARY` and its attached live
   synopsis, or explicitly label it as the printed p. 204 formula with the
   corrected consequence alongside. Leave the node OPEN.
3. Re-label the LEAD-to-R17 registry edge as analogy/prior art, not a proof
   dependency. Keep B0/38 and its pass-with-scope reviews intact; its proof
   already reconstructs the right scalar from T1/equation (2).
4. Make no current PLAN, frontier, root-interface registry, or historical
   packet rewrite for this issue. No source status or review is changed here.

## Search boundary

I searched tracked-visible `docs/` and `research/` text for the three
`CHAU04-*` identifiers, the exact displayed and corrected coefficient forms,
and the R19/R17/B0/CI graph ids. I manually checked the linked passages listed
above and their cited scoped reviews. This is not a proof review of every old
literature dossier or a global certification against alternate notation,
unindexed copies, or external consumers; those remain residual search risk.
