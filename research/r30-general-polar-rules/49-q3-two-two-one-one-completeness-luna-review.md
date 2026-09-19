# R30 note 48 — independent Luna Max review

19 September 2026. **PASS WITH SCOPE: exhaustive conditional coverage of the
literal root-separated `[2,2,1,1]` cell; no promotion and no repair.** This
review checks the assembly, the direct g5/g6/g7 systems versus the timed-out
g5-only probe, and degree-drop handling.

## Frozen review packet

The base is

```text
487014800e3b27c5afc04bff05a3b4a8efaeba83
```

The synthesis candidate has SHA-256

```text
b5a6effc3c0a301c62dfd7549413044412de5473670849a5d11308736da7a9d0  48-q3-two-two-one-one-completeness-synthesis.md
```

The companion candidate note 22 and the sixfold repair were frozen as
`82aa7c68e06fdd54fdc6ffefc8a329296a844b3f716e845fa06e51996ff7ebd3` and
`004da89812cb5640e712a6b9356a344bac9a36a64e1a50c29dd9da5347de3e82`, with
binary repair-diff digest
`383d5209912831f62dc0e888c153da03aa58958b7e242f99ab0ab15a1d130a76`.
The complete frozen-input manifest digest is
`fb1610c970826f9de145c0083c3602b2343acd033758939169978d445240d7e8`.

All load-bearing note/checker hashes printed in note 48 were independently
recomputed and agree with its table (including notes 22/23, 24/25, 27–30,
32–41 and their checkers).

## Conditional coverage audit

At the retained literal packet-13 hypotheses—`ell=0`, `r=2`, pairwise
separated roots, `lambda != 0`, reduced/submersive fibers, finite double-root
critical graphs, and fixed budget `I0+I1=24`—the coverage is exhaustive:

* The position-honest quadratic `B0` split is exhaustive: identically zero,
  nonzero at both double roots, exactly one zero, or zeros at both. Simple
  `A0` roots have no origin-side critical branch. The first contact options
  are `1,2,3,5,>=6`; the one-zero and low-contact two-zero cases are removed
  by the reviewed capacity-10 delta bridge. Every survivor is therefore the
  two-double-zero stratum with both g5 equations necessary.
* `K0=K1` is closed geometrically by the same-fiber delta sum
  `floor(I0/2)+floor(I1/2)>=11>10`, independent of later CAS.
* For `K0!=K1`, the companion branch contributes delta 2, giving `Ii<=17`,
  hence `Ii>=7` and `max(Ii)>=12`. Therefore both g5 and g6 equations, and
  one designated g7 equation, are necessary.

The generic interpolation uses determinant `b*(1-S)/(2*P*R)` and keeps the
absolute position `a`; the only separate pivot chart is `S=1`. The generic
legal divisor is exactly

```text
D=T*P*R*(S^2-4*P)*(S-1)*L.
```

## Direct system versus g5-only timeout

The direct asymmetric checker regenerates the literal packet and exact g5,
g6, and g7 numerators, then solves both choices of the branch carrying g7
with equations plus `z*D-1`. It performs no division by `U`, `H`, `a`, `a+1`,
the simple-root discriminant, or a contact coefficient; its only saturation
is by `D`. Both characteristic-zero systems returned `[-1]` on replay.
Consequently a projection/resultant degree drop with `D != 0` is still inside
the direct necessary system and is covered by that unit result.

The separate g5-only saturation was replayed with its explicit 15-second
`msolve` limit and returned `OPEN: msolve timeout after 15 seconds; no
saturation certificate`. This is not an exclusion. The legal simultaneous-
g5 `(6,6)` control also replayed, so the timeout cannot be treated as a
g5-only emptiness proof. The projection's `H=0`, `U=0`, and absolute-position
slice probes remain OPEN and are correctly not substituted for the direct
later-contact systems.

## Rank-drop and remaining degree-drop strata

The `S=1` augmented minors force only `a=0` or `a=-1` on `b*P != 0`; this
chart is not silently included in the generic system. At both positions the
g5-only saturated systems remain non-unit/OPEN, while adjoining both g6
equations returns `[-1]`. Since both g5 equations are required, one contact
is exactly 6 and the budget forces `{6,18}`; the shared-fiber delta cost is
at least `9+2=11>10`. Thus the rank-drop closure is conditional but complete
at its stated packet scope.

The factors `P`, `R`, and `S^2-4P` are root collisions; `T=0` is the already
excluded `B0=0` stratum; `L=0` is the excluded `lambda=0` locus. Any new
degree-drop notion that changes the packet chart or kills a retained pivot is
explicitly left OPEN. This is the correct boundary, rather than an inference
from the timeout.

## Exact replay record

```text
budget_filter.py                         PASS
g5_interpolation.py                      PASS
g5_projection.py                         PASS; projection probes OPEN
g5_legal_survivor.py                    PASS; legal (6,6) control
different_critical_value_budget.py      PASS
g7_fingerprint.py                        PASS
asymmetric_g567_filter.py                PASS; both systems [-1]
same_critical_value_delta.py             PASS
g56_rankdrop.py                           PASS; g5-only OPEN, g5+g6 [-1] twice
g5_generic_saturation.py                 OPEN; 15-second timeout, no certificate
```

The exact commands were the `python3 research/r30-general-polar-rules/...`
commands listed in note 48; all completed with exit code zero, with OPEN
being the checker’s intentional bounded status for the g5-only probe.

## Final verdict

Note 48 gives exhaustive **conditional** coverage of the literal,
root-separated `[2,2,1,1]` packet: B0 split, same/different critical values,
generic direct g5/g6/g7 systems, S=1 rank drop, and explicit degree-drop
boundaries. It correctly rejects the timed-out g5-only probe as evidence and
does not claim that projection-only degree-drop probes are closed. The first
open implication is the source-to-packet/normalization bridge (plus all
excluded cells and the unrestricted JC2 theorem).
