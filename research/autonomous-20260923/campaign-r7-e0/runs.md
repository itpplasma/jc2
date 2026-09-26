# Run record

All computations were launched from `/Users/ert/proj/jc2` against the owned
source files in this directory.

| Command | Exit | Output / interpretation |
|---|---:|---|
| `timeout 120 Singular -q research/autonomous-20260923/campaign-r7-e0/square_system.sing` (at run time, final call was `std(I)`) | 124 | Constructed 13 generators; rational standard basis did not finish. No ideal status. |
| Same command after changing the final basis call to `slimgb(I)` | 124 | Constructed 13 generators; rational basis did not finish. No ideal status. |
| `timeout 20 Singular -q research/autonomous-20260923/campaign-r7-e0/recurrence_control.sing` | 0 | Exact square remainder `0`, mutated remainder `1`; independent gcd degrees `13`, `0`; `PASS`. |

The exact `std(I)` file is preserved as `square_system_std.sing`; the current
`square_system.sing` preserves the `slimgb(I)` variant. The two timeout runs
are recorded as failures to reach a result, not as negative evidence.
`recurrence_control.sing` validates the coefficient recurrence only; it does
not validate source admission or the six-variable ideal's Groebner outcome.
