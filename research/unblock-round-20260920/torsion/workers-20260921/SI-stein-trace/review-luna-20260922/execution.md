# Review execution receipt

All commands were run from `/Users/ert/proj/jc2` on 22 September 2026.  No
authoritative file was modified and no repository gate or Lean check was
claimed.

## Freeze checks

```text
$ git rev-parse HEAD
92613dd3348570447f754c31dd2de2d402e4a108

$ git diff --quiet 7cbe7697a2f846be8e9d934e33bba0eaa5c969d3 HEAD -- \
    research/unblock-round-20260920/torsion/workers-20260921/SI-stein-trace
exit 0
```

The packet SHA-256 table is in `review.md`.  The worktree was already dirty
outside this directory; those edits were preserved.

## Clean-room arithmetic oracle

```text
$ python3 .../review-luna-20260922/independent_oracle.py
q Nc beta                         w n c1 sl lhs
1 2 {1: 1}                        0 -2  0  -1  -2
2 3 {1: 1, 4: 1}                  1 -2  0  -1  -2
2 3 {10: 1}                       7  4  0   5   4
3 4 {3: 1}                       -2 -6  0  -5  -6
3 5 {1: 1}                       -8 -13  1 -11 -12
mutations: omitted diagonal and omitted writhe both fail
ALL INTEGER CHECKS PASS
```

The rows use only the exact congruence criterion for which a beta exponent
survives in a strand difference.  The `w+w^4` and `w^10` rows deliberately
exercise high-degree terms.  The script is an arithmetic identity check, not
a topology or contact-geometry oracle.

## Candidate exact-script replay

```text
$ python3 .../SI-stein-trace/chart_trace_identity.py
exit 0
```

The replay reproduced the packet's exact characteristic/cabling controls,
`D_n` determinant comparisons for `n=1,...,6`, coprime end arithmetic,
mutation, parity, and slack rows.  The candidate's receipt records the
Gauss-integral framing run; this review treats those numerical controls as
supporting evidence only and does not promote them to a proof of the
polydisc/round-sphere isotopy or the source cap.
