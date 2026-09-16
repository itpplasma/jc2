# R9-03 finite adversarial checker results

Checker: `check_r9_03_h9_boundaries.py`

The checker predictions were committed first at commit `adebe1ab9864b593d742f5ff5728f3d4a22904dd` and only then executed.

Result: **PASS**.

Exact finite counts:

```
positive_defect_states=2392
subunit_positive_faces=14316
unit_positive_faces=8703
identity_checks=2310308
slide_successors=387240
root_successors=1712466
```

The finite box checked:

- `1 <= W,E <= 15`, `0 <= p <= 11`, `1 <= a,b <= 9` for the slope gate;
- `5 <= L=m+n <= 11`, `1 <= a,b <= 7`, `1 <= R <= 6`, `0 <= k <= 7`, `1 <= l <= 7`, `0 <= p <= 9` for strict-face identities and successor decreases;
- `0 <= p <= 19` and `1 <= a,b <= 7`, `0 <= r <= 7`, `-8 <= j <= 8` for opposite-end bookkeeping.

Verified regressions:

1. every enumerated `Z>0,D>0` face has `T>0`, including every enumerated `b<=a` face;
2. every enumerated legal unit-slope face has `p>=1`;
3. the identities

```
D(p+1)-Tl=-a Z0,
TW-D(p+1)=a Z,
Delta=b(Ll-p-1)-a(Lk-1),
B0_root=LD-T=Delta
```

hold exactly;
4. every enumerated lower-vertex successor with `Z0>0` satisfies `kl<EW`;
5. every enumerated nonzero-root successor with `r<=R` and `Tr-D>0` satisfies `rD<EW`;
6. exact inversion `s=t^-1` gives source exponent `-p-2` and transforms the old weight to `-ar-bk`, not to a reciprocal positive-slope weight.

This finite computation proves only these enumerated finite cases. The universal assertions are proved algebraically in `r9-03-slope-boundary-gate-20260915.md`, `r9-03-all-normal-next-choice-20260915.md`, `r9-03-boundary-termination-theorem-20260915.md`, and `r9-03-opposite-end-audit-20260915.md`.

## Persistence decision

**FOLLOW THROUGH.** No counterexample was found in the declared finite box. Next perform the proof-level adversarial audit, especially the `B0>0` source-order bound, the first-event/contact argument, the root-lift source coefficient, and preservation of original marked support.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
