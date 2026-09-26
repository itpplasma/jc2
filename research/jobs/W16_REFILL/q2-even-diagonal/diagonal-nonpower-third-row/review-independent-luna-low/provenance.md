# Review provenance

- Review target: `research/jobs/W16_REFILL/q2-even-diagonal/diagonal-nonpower-third-row/result.md`
- Freeze metadata: adjacent `freeze.json`
- Frozen base commit: `886aeacd8f61ab7ee22c2b37270cc9670a735f25` (exists; also current `HEAD`)
- Candidate result SHA-256: `27da6bee7f3ca2dc60a8a7fdb47b236ef35a28fa6c12d774c6678eec19165825` (matches freeze)
- Candidate patch SHA-256: `3d35e404cd47306ef4321411a5f4d5e6ee109854476003a53313582cfef2ae48` (matches freeze)
- Patch inspection: it contains the frozen result as its sole new file; `git apply --check --reverse` succeeds against the present worktree.

Every frozen input below was rehashed and matched the SHA-256 recorded in `freeze.json`:

| Frozen input | SHA-256 |
| --- | --- |
| `research/jobs/W16/q2-weight-residual-control-20260925/result.md` | `b278f52b2ea1adbe2cdb3135b10c54f7e3400fa559a4892d11abbd8af3666e56` |
| `research/jobs/W16/q2-weight-residual-control-20260925/review-independent-luna-low/review.md` | `5c51071014f95c6928248cf784c7114fde52f43d494744799433ec22c3d4d0f1` |
| `research/jobs/W16_REFILL/q2-even-diagonal/two-boundary-jet-coupling/result.md` | `c855c5607c68f113e6c13ef81324aef9bdd9d7fd66e8d95e55450c4a6b1eaa95` |
| `research/jobs/W16_REFILL/q2-even-diagonal/two-boundary-jet-coupling/review-independent-luna-current/review.md` | `03e36fc02a93755936819552185de36149235f399069c7d39da51fb0c8db58a9` |
| `research/jobs/W16_REFILL/q2-even-diagonal/two-boundary-jet-coupling/review-independent-luna-current/erratum-2026-09-25.md` | `49b357451b9ea665759c762f9bb74f0d5010349c8440ffa89f2314bb90c3554d` |
| `research/jobs/W16/strategy-astra-max-20260925/refresh-117ed607/q2-intersection-b2-bridge/result.md` | `f5bf8843deff263d4340a1e14c6504541821844fb4ed1117db9b177c1526c490` |

The review was saved alongside this provenance only. The candidate, freeze, queue, graph, and authoritative status were not edited.
