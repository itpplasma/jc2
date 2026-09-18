# R29 note 21 — `[3,3]` nonzero-`B` allocation ledger

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED.** JC2 remains
**OPEN**. Companion checker: `check_triple_root_3_3_nonzero_B_accounting.py`.

This is the position-honest quadratic-band accounting for the fixed packet-13
cell `q=3, ell=0, r=2` and opposite-face partition `[3,3]`. It treats only
`B` nonzero. The shared-band exceptional stratum `B=0` is handled separately
by note 20; no full `[3,3]` closure is claimed here.

## Literal root geometry and local input

Let the actual triple roots be `u=a` and `u=c=a+h`, with `h!=0`:

```text
A0(u)=(u-a)^3(u-c)^3.
```

At `a`, the position-honest local coordinate `v=u-a` gives
`A0=v^3(v-h)^3`, whose nonzero residual constant is `f=-h^3`. At `c`, with
`t=u-c`, it gives `A0=t^3(t+h)^3`, whose residual constant is `f=h^3`. No
source translation is used. Global legality supplies `lambda!=0`.

The reviewed triple-root local bundle applies at each actual root:

```text
ord_root(B)=0  => I_root=2,
ord_root(B)=1  => I_root=3,
ord_root(B)=2  => I_root<=14.                         (1)
```

The last line includes the complete finite-tangent and projective
`z=infinity` charts, the perfect-cube branch, and the generic `A2!=0` `k7`
filter. It is a reviewed local bound, not a generic-dimension assertion.

## Exhaustive nonzero quadratic allocations

For a nonzero polynomial `B` of degree at most two, distinct roots imply

```text
ord_a(B)+ord_c(B) <= 2.                              (2)
```

Therefore the exhaustive allocation list is

```text
(ord_a B,ord_c B) =
(0,0), (1,0), (0,1), (1,1), (2,0), (0,2).            (3)
```

The corresponding position-honest total bounds, using (1), are

```text
(0,0): 2+2   = 4,
(1,0): 3+2   = 5,
(0,1): 2+3   = 5,
(1,1): 3+3   = 6,
(2,0): 14+2  = 16,
(0,2): 2+14  = 16.                                  (4)
```

Every nonzero-`B` allocation is therefore below the required opposite-
infinity budget `24`. The only nonzero-`B` high-contact allocations that need
the full local bundle are the double-zero branches `(2,0)` and `(0,2)`; their
other triple root has `B!=0` and contributes exactly `2`. They do not require
a new shared-band elimination at this budget.

The remaining allocation is `B=0`, which is not in (3). Its two roots can
couple through the same native jets, so it must not be inferred from the
separate local table. Note 20 supplies the distinct coupled certificate: at
least one root has `I<=8`, the other has `I<=14`, hence total at most `22` on
that stratum. This note does not duplicate or promote that result.

## Evidence boundary

**AUTHOR-PROOF:** the degree/multiplicity exhaustion (2)--(3), the
position-honest local cofactor constants `f=+-h^3`, and the arithmetic in (4)
from the reviewed local bundle.

**EXACT-COMPUTATION-SCOPED:** the companion checker reconstructs the local
packet-13 triple-root setup through the reviewed note-05 checker, verifies the
two actual-root cofactor expansions, and checks all six nonzero quadratic
allocation representatives and their totals.

Not established here: the separate `B=0` coupling (handled in note 20), any
other `[3,3]` source cell, `[3,2,1]`, other multiplicity partitions, `r>2`,
`ell=1`, the immersed endpoint, unrestricted JC2, or a counterexample.

Run:

```text
python3 research/r29-local-repeated-root-polar/check_triple_root_3_3_nonzero_B_accounting.py
```
