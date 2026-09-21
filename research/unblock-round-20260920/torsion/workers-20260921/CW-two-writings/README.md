# CW-two-writings: two-writings lemma (large circle = line word = pole partition)

Fable/Claude frontier worker (Opus 5), 21 September 2026. AUTHOR/EVIDENCE
level only; nothing here is promoted; JC2 remains OPEN. Origin: external
intake `research/external-intake/grok-ideas-20260921/README.md` (Coupled 1/12,
Universal 1). No git commands were run by this worker.

## Files

* `01-target-and-bridge.md`: EXACT TARGET, FIRST UNSUPPORTED BRIDGE,
  falsification phase.
* `02-result.md`: the lemma (i)--(iii) with proofs (sections 0--2), the exact
  necessary condition on a line passport (3), the exact scope of `b_p >= 2`
  from Chau 1999 Theorem A / Lemma 3.9 (4), the evaluation on the frozen
  `mu = 7` counterpassport (5), a novelty note for Theorem E (6), SCOPE,
  CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS.
* `passport_two_writings.py`: decidable tests T1--T8 on the passport (reads
  `hc-cycle-joint/receipt.json`; 27 PASS, 0 FAIL).
* `controls_exact.sage`: exact Sage function-field place data (pole
  partitions, escape lengths, ramification, genus) for the controls A, F2, L, I
  (33 PASS, 0 FAIL).
* `monodromy_numeric.py`: independent numerical monodromy oracle (root
  continuation along a geometric basis and the large circle) for controls A
  and F2 (11 PASS, 0 FAIL).
* `receipt.txt`: exact commands, versions, script sha256, input blob ids,
  full outputs.

## Provenance

HEAD at start: `6a051b8d2c09bbb93a7e67c777a1fd2703fd68fc`; at the end of the work
main had advanced to `cee4646011496039a4ef3c8ff1db39aa883164f6` (Stein-trace
commits); none of the frozen inputs below changed between the two (checked
with `git diff --stat`; only `docs/literature-statements.yaml` gained 23
unrelated new lines, the `CHAU99-THMA` entry is unchanged). Frozen inputs (git blob):

    a2e73f92  research/numerics-20260921/hc-cycle-joint/receipt.json
    75bce2f5  research/numerics-20260921/hc-cycle-joint/search.py
    4c176410  CI-04-infinity-structure/02-result.md (Theorem E)
    8619dd73  CI-04-infinity-structure/review-fable-theorem-E-20260921.md
    2a56bbfc  CI-03-pencil-keller-field/02-result.md (Theorem 1 dictionary)
    63a86c53  research/frontier-global-20260920/C/31-local-retention-and-source-euler.md
    ee7313cd  research/frontier-global-20260920/C/126-luna-review-t123-branch-separation.md
    9e73a6b2  docs/literature-statements.yaml (CHAU99-THMA, CHAU04-T1/C2, CHAU04-LEAD)
    956920d5  research/external-intake/grok-ideas-20260921/README.md
    d1b97399  research/external-intake/grok-ideas-20260921/grok-ideas.md
    sha256 febddbec...  literature/chau-1999.pdf (pp. 288, 294, 297--298, 305--307 read)

Graph nodes consulted: `C_20260920_LOCAL_RETENTION_EULER` (C/31,
INDEPENDENT-PASS-WITH-SCOPE), `C_20260921_MISSING_BRANCH_SEPARATION` (C/126,
INDEPENDENT-PASS-WITH-SCOPE), `N_20260921_HC_CYCLE_FINITE_CONJUNCTION_CONTROL`
(INDEPENDENT-PASS-WITH-SCOPE), `R19_FIBRE_AT_INFINITY` (OPEN).

## Handoff

    LIVE SHA: 6a051b8d (start) -> cee46460 (end); frozen inputs unchanged
    TARGET: Two-writings lemma: for every Keller pair and every a, the
      cyclically ordered product of the line-meridian escape permutations at
      the points of D cap {U = a} has cycle type the Q-pole partition
      (n_1..n_{b_p}) of Theorem E (sum mu), constant in a; symmetric for
      V = c with (m_1..m_{b_q}); local factors = fixed retained sheets plus
      escape cycles of the nonproper places (C/31 (1), C/126 (L)).
    STATUS: PROVED at author level (i)-(iii); necessary condition only,
      excludes nothing; NOT decidable on the mu=7 passport (no line word);
      all decidable shadows pass; no kill.
    NEW RESULT: (1) the lemma with the exact line-passport condition
      (P1)-(P4); (2) exact scope of "b_p >= 2": CHAU99-THMA is a
      conjecture-level equivalence, its per-pair content is Lemma 3.9
      (b_p = b_q = 1 => degree divisibility), so only max(b_p,b_q) >= 2 holds
      for a minimal / tame-normalized counterexample (Prop. 4.1); (3) passport
      completion ledger 3 d_2 = 5 + 2g + b_p: d_2 = 2 forces b_p = 1, g = 0;
      <b1,b2> = S_7 so Universal 1 is vacuous there; b1 b2 is a 7-cycle;
      (4) novelty note: Theorem E's section statement = Chau 1999 Lemma
      3.2(d)/Thm 3.6(iii), count = Cor. 3.7.
    FIRST OPEN IMPLICATION: a source-derived geometric-basis line word for
      one line (all points of D cap L_a in one basing) with its pole
      partition; without it the identity constrains no finite node passport.
    DOWNSTREAM CONSUMER: CC lane (hc-cycle-joint) coupled-word task; H_C
      frontier; R19_FIBRE_AT_INFINITY (scope correction); CI-04 (E.3) scope
      and novelty.
    EXACT CONTROLS: F_A = (xy(y-1), y^3/3 - y^2/2) non-Keller fibrewise
      etale: identity holds ((2,1)(2,1) = (3)); F_2 = (g^2+y, g^3): D-only
      product (2,2,1^5) != large circle (9), full product over the 7 branch
      points = (9); localized Keller: no D-point on U = c != 0, (1^a);
      automorphism (1); passport d_2 = 1 impossible.
    RESIDUAL CLASS: all Keller pairs with mu >= 2; for the passport, the
      completion family d_2 >= 2, b_p = 3 d_2 - 5 - 2g, line words of d_2
      conjugate 4-cycles, plus the horizontal analogue, with d_2 >= 3 or
      d_2' >= 3 for a minimal counterexample.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/CW-two-writings/
      {01-target-and-bridge.md, 02-result.md, passport_two_writings.py,
      controls_exact.sage, monodromy_numeric.py, receipt.txt, README.md}
    COMMITS: none (handed to coordinator)
    REVIEW REQUEST: fresh Luna review of 02-result.md sections 2 (iii)
      (curve/surface identification via pi^{-1}(L_a), flatness) and 4
      (Prop. 4.1 and the proposed scope correction of CHAU99-THMA /
      R19_FIBRE_AT_INFINITY / CI-04 (E.3)); CI-04 owner to check section 6.
