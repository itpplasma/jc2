# Actual execution record

The packaged checker was run with:

```sh
python /mnt/data/union-core-residue/research/frontier-prompts-20260921/UNION-CORE/session-residue-1152a77b-a1f7/check_residue_models.py \
  --output /mnt/data/union-core-residue/research/frontier-prompts-20260921/UNION-CORE/session-residue-1152a77b-a1f7/check-results.json
```

Exit status: 0. Python: 3.13.5. SymPy: 1.14.0.
Result: PASS_AUTHOR_EXACT_CHECKS; 278 assertions; six detected mutations.
The JSON records the exact proof/checker SHA-256 hashes for the final run.

The final run followed an earlier successful run and a clarification of the
source-coordinate invariance paragraph, normalizer-ring notation, and one
mutation implementation. No failed mathematical test was suppressed. An
exploratory calculation before the packaged checker corrected the hand-written
Jacobian expression for the second finite example; the final paper and
checker use -x^3*y^2+x^2+2*x*y^2-1.

To replay from the session directory:

```sh
python check_residue_models.py --output replay-results.json
```

The script implements exact polynomial/rational arithmetic and exact complex
algebraic sample values. It does not perform numerical approximation or claim
exhaustive parameter testing. The paper supplies the uniform proofs, pending
independent review.

No repository gate, Lean build, independent verifier, or independent Luna
review was run. The packet was committed directly to fresh `main` as `1403081c3cb071174b49b557b6588bf06676b487`, parent `58323c98fdca759207f49c58e9f932f53c8d32d7`, using a non-force ref update. The original patch application was tested in an empty sandbox; the committed files were subsequently read back from GitHub.
