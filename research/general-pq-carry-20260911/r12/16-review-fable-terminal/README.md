# R12-16: independent Fable terminal review

Start with [the review ledger](../../../../docs/r12-16-fable-terminal-review.md), then [the scoped replacement proofs](reviewed-theorems.md).

Base: `4e547206fa4cb54efb3dbe521851959da1bd8575`.
Branch: `worker/r12-16-review-fable-terminal-20260916`.

This packet independently reviews the Fable priority claims. It retains polynomial Euler rigidity and avoiding-line sufficiency, repairs normalized sheet-loss/deep-escape proofs, and records exact counterexamples to overextensions. The repaired necessary condition is `nonautomorphism => mu>=3`; no upper bound `mu<=2` or avoiding-line constructor is provided.

Files:

- `reviewed-theorems.md`: T1-T10, hypotheses, proofs, dependencies, counterexamples.
- `review-graph.yaml`: permitted imports and still-blocked terminal applications.
- `source-manifest.json`: complete-read provenance and immutable source pins.
- `check_review.py`: independent exact regressions with failing process status on mismatch.
- `verification.json`: actual 75-group local test result, not a proof certificate for the geometric theorems.

From the repository root:

```sh
python3 research/general-pq-carry-20260911/r12/16-review-fable-terminal/check_review.py
```

Tested with Python 3.13.5 and SymPy 1.14.0. The pushed checker is byte-identical to the locally tested blob. Its failure handler was also tested under Python -O, and syntax compilation passed.

The ledger includes a stronger Mason-equality counterexample than the elementary warning in T3: even squarefree coprime h=z^2-1 and k=z^3+3z give C=(3z^2+1)^2 and a nonconstant bracket. The standalone degree-defect theorem remains valid.

H9, H10, B16, LINE existence, and rational globalization remain OPEN. The inverse theorem remains BLOCKED. No main or sibling branch is modified. The full repository gate and SHA256 theorem-freeze procedure are NOT RUN/pending; independent regression success must not be relabelled as those gates passing.
