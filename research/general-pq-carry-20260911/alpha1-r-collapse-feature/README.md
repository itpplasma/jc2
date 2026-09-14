# alpha1 r-collapse feature handoff

This feature branch carries the complete additions-only patch produced for the uniform alpha=1 r-collapse author proof.

Base used for the feature branch: `f1b81e9f108b15945a242693c8a9b94db95e2123` (current `main` when the branch was created).

The exact patch is stored in numbered parts under `research/general-pq-carry-20260911/alpha1-r-collapse-feature/patch/`. Reassemble it with:

```sh
cat research/general-pq-carry-20260911/alpha1-r-collapse-feature/patch/part*.patch > /tmp/alpha1-r-collapse-20260914.patch
git apply --check /tmp/alpha1-r-collapse-20260914.patch
git apply /tmp/alpha1-r-collapse-20260914.patch
```

The patch adds the proof note, checker, independent oracle, companion probe, frozen working packet, and review handoff. It deliberately does not modify `PLAN.md`, `docs/proof-graph.yaml`, `main`, or `max`, and does not promote the result beyond AUTHOR PROOF pending independent review.
