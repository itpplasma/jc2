# R16-C0 executable evidence checkpoint 3

2026-09-16. Previous review checkpoint: f99b1c0fe4f094a8a519c41852b5e7ef30933240. This checkpoint publishes the exact files already executed for review-02.md. It does not change any terminal verdict or convert finite regressions into unbounded proofs.

Review label for the regression result: EXACT-COMPUTATION.

Run from this directory:

    python -m pip install -r requirements.txt
    python inputs/verify_separator_short.py
    python verify_referee.py

The source certificate is reused as the actual existing repository blob 1d147e13abd66ad2ec09b6941bc95fc3f11a61ca from commit 7574fda5ad0636b89e988bd2ee53bc2959aa42d2. The referee script checks that blob identity before replaying it. It then uses independent three-generator polynomial-Poisson and six-term exterior-coordinate formulas, rather than merely trusting the source's pass message.

The completed local run passed 2,761 referee assertions, with counts and exact digests in referee-results.json, under Python 3.13.5 and SymPy 1.14.0. The original certificate replay also passed. Results are exact characteristic-zero symbolic arithmetic; no floating-point tolerance, probabilistic certificate or modular-only verdict is used.

The first local run reached output serialization after its assertions but failed because the name holding source bytes had later been reused for an integer. It was changed to source_bytes and the whole command rerun to exit zero. The published script is the rerun script, not the failed harness. No mathematical assertion failed in the first run, and its empty JSON file is not published as evidence.

## Referee DAG clarification

There are two distinct sufficient positive strategies, not three jointly required extra hypotheses:

1. If universal STATIC coverage places every hypothetical plane counterexample into the fixed B2 producer, JD plus its passed fixed-grading termination excludes it. That strategy does NOT additionally need a changing-source complexity invariant.
2. If coverage instead consists of iterative changes of sources or weights, the resulting induction needs its own common well-founded invariant. Fixed-B2 top-sum decrease alone is not that invariant.

Likewise, an HC3 theorem covering all residual extremal types could establish the missing divisibility/exclusion premise of U4's induction. Requiring an already-proved universal JD as an additional input to that producer would be redundant. A theorem only for coprime actual weights also needs a legal reduction or an independent exclusion of all other surviving types; numerical gcd division is not such a reduction. The final DAG refresh records these alternatives explicitly.

## Provenance refresh

R15 U2, P1, P2, X1 and HC2 heads and the two requested one-shot heads were queried again and remain at the pins in branch-sha-table.md. The X2 decoder was re-fetched at the exact commit a4a52d98d2058675f488e89827dcbbd79e2d388f and returned the same blob 58f40b14422fe13c8b84d0eb1aa8a2d76e76903c. The extra newly observed worker/oneshot-marked-ramification-20260916 at ad39f3142714c0d5c7d9b2068f0c3eabc0343640 is not one of the two assigned one-shot inputs and has not been audited here.

No full repository checkout, repository-wide gate or Lean build was run. No main or sibling branch was written. The review packet and exact computation are not a terminal proof or counterexample.

OPEN
