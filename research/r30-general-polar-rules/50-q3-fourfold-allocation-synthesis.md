# R30 note 50 — bounded q=3 degree-four allocation synthesis

19 September 2026. **CANDIDATE SYNTHESIS — NO STATUS PROMOTION.** JC2 remains
**OPEN**. This note reconciles only the named R29/R30 controls for the literal
normalized packet-13 cell

```text
q=3, ell=0, r=2, opposite face degree 6,
required opposite-infinity strict-transform polar budget = 24.
```

It does not assert the source-to-chart bridge, any other passport, `r>2`,
`ell=1`, the immersed endpoint, or unrestricted JC2.

## Freeze and replay identity

The requested evidence freeze is the main commit
`265d143dbb1de3a1583563eebcdb9d88797cc644`. Main advanced concurrently to
`ae06d54f0a093b8e3c9247256785312eaf83f39b`; a name-status comparison shows no
change in any named input below. The named-input patch digest relative to the
requested base is the empty-patch SHA-256

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

The SHA-256 manifest of the complete replay inputs (notes, Luna reviews,
wrappers, and transitive imported checkers) is

```text
8cceb99f0b3214b881c652590432ef5d1129240a6a6ae6261af225763258311c
```

The unrelated untracked file
`research/r29-local-repeated-root-polar/38-q3-triple-partition-synthesis.md`
is outside this freeze and was preserved.

The requested name `R30_UNIFORM_FOURFOLD_AUDIT` has no graph node at this
freeze; the actual named audit is `R29_Q3_UNIFORM_FOURFOLD_AUDIT`, with its
R29 note-04/05/06 inputs.

The exact replays were:

```text
python3 research/r29-local-repeated-root-polar/check_four_two_exclusion.py
  PASS R29 [4,2] exclusion
  high-contact ideal forces B=0; legal [4,2] branch has B!=0

python3 research/r29-local-repeated-root-polar/check_uniform_fourfold_audit.py
  PASS omitted C0=0 fourfold chart: exact local intersections 7 and 9

python3 research/r29-local-repeated-root-polar/check_uniform_fourfold_exclusion.py
  PASS uniform multiplicity-four exclusion
  d=0 has nonzero fifth contact; d!=0 cannot have F5=F6=F7=F8=0 with b*e!=0

python3 research/r29-local-repeated-root-polar/check_four_one_one_c0_hensel.py
  PASS R29 [4,1,1] C0=0 position-honest Hensel chart
  contact fingerprints: {2: (8,9), 3: (12,18), 4: (16,45),
  5: (20,84), 6: (24,153), 7: (28,254)}
  Q characteristic-zero legal system: [-1]

python3 research/r30-general-polar-rules/check_four_two_c0_hensel_p7.py
  PASS R30 [4,2] (2,0), C0=0 next Hensel coefficient
  P7 fingerprint: total degree 21, 200 terms, degrees (7,6,7,21)
  F27 fingerprint: total degree 40, 793 terms, degrees (21,12,40)
  Q characteristic-zero legal system: [-1]

python3 research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
  PASS R30 [4,2] (0,1) next Hensel coefficient
  R10 fingerprint: total degree 21, 1366 terms, degrees (12,9,12,9)
  F_32003 saturation: reduce(1,S[1])=0, exponent 3
  Q characteristic-zero legal system: [-1]

python3 research/r30-general-polar-rules/check_four_two_split_simple_closure.py
  PASS R30 [4,2] split-simple closure
  R9 fingerprint: total degree 14, 155 terms
  exact Q[T] gcd(U,V,W) = T^32; legal T!=0 locus is empty
```

The P7 checker replays the note-03 branch-complete checker
`check_four_two_open_allocation_compression.py` transitively. The split-simple
checker replays `check_four_two_allocation_ledger.py` transitively. The R10
checker replays its predecessor smooth-branch checker transitively. No timeout
was interpreted as a result.

## What the controls actually cover

Write the global quadratic first band as `B_0`. At a fourfold root `a` and a
distinct double root `c`, the degree-`<=2` allocation ledger is

```text
B_0=0,
(ord_a B_0,ord_c B_0) in {(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)}.
```

The low allocations `(0,0)` and `(1,0)` are below the 24-unit budget by the
first-band rule (`I_a=3,4`, respectively) and `I_c=1`. The identically-zero
band has the position-honest fourfold bound `I_a<=9` and the ledger's smooth
double-root bound `I_c<=3`, hence total at most `12`. These are analytic
low-contact controls; the named exact checkers replay the local family and the
double-root bound, but do not turn them into an unrestricted theorem.

### `[4,2]`

The fourfold/double root separation is nonzero; normalizing it to one retains
the absolute fourfold position `a`. The following coverage is valid for the
finite quadratic-band charts.

| allocation | covered finite strata | exact consequence | status in this packet |
|---|---|---|---|
| `(2,0)` | At the fourfold root, `C_0!=0` away from `C_0=b^2/(4e)` is the two-chart low branch; `C_0=b^2/(4e)` is the reviewed `d=0`/`d!=0` Hensel branch; `C_0=0` splits into the generic discriminant branch, `rho=0`, and `rho!=0`. | The first branch has `I_a=6`; the reviewed exceptional branch has `I_a<=14`; the `C_0=0` branches have `I_a=7`, `9`, and `I_a<=14`, respectively. Since `B(c)!=0`, `I_c=1`; every displayed subcase is `<24`. | **Closed at the displayed finite quadratic degree.** The C0=0 conclusion uses R30 P7, not the retracted R29 generic-C0 implication. |
| `(1,1)` | `B_0=b(u-a)(u-c)`, with `T=b^2/h^7!=0`, `H!=0`, and leakage factor `L!=0`; the inherited `H=0` component is separately excluded. | The exact next-contact system through `R_9` projects to `gcd_{\mathbb Q[T]}(U,V,W)=T^{32}`, contradicting legal `T!=0`. | **Closed for this literal split-simple chart.** |
| `(0,1)` | `B_0=b\,t(t-j)`, `b!=0`, finite `j`, `j!=0,-1`; `u=1/j`, with `q u(u+1)H L!=0`. | `H=0` is excluded by the predecessor certificate; on `H!=0`, the characteristic-zero `R_6,...,R_{10}` system is empty on the legal locus. | **Closed only for the finite quadratic chart.** |
| `(0,2)` | `B_0` has a double zero at the separate double root. | Not replayed by any of the six requested nodes/checkers. R30 note 01 records an inherited R29 note-10 bound, but that node/checker is outside this named freeze. | **Exact missing stratum under the requested set.** |

The `(2,0)` row is branch-complete as follows. The invalid R29 shortcut
`C_0!=b^2/(4e) => I=6` is not used at `C_0=0`: the R29 audit has exact
legal local witnesses with intersections `7` and `9`, coming from the omitted
`v=s w` chart. R30 note 03 restores that chart; `rho=0` is handled separately,
and R30 P7 excludes the legal `rho!=0` Hensel system by the expanded
characteristic-zero inverse equation
`z*b*rho*(rho^2-a)-1=0`. The leakage divisor
`b*rho*(rho^2-a)!=0` is retained; its zero stratum is not silently divided
away.

The finite `(0,1)` R10 chart does not cover the degree-drop boundary

```text
b_2=0,   B_0(t)=p\,t,
```

which is the projective second zero at `j=infinity` (equivalently `u=0`) and
still has a simple zero at the double root and a nonzero value at the fourfold
root. The R10 Luna review calls `u=0` outside its affine chart but supplies no
linear-`B` reduction. This is a second exact missing `[4,2]` stratum. The
boundary `j=-1` is the already treated `(1,1)` allocation, `j=0` is `(0,2)`,
and the leakage-zero factor `L=0` is illegal; none of those identifications
closes the `j=infinity` chart.

Therefore the six requested controls do **not** exhaust `[4,2]`: the exact
remaining strata are

```text
1. (0,2): quadratic B0 double at the separate double root;
2. (0,1) degree drop: B0 linear, with its second projective zero at infinity.
```

If the unrequested reviewed R29 `FOUR_TWO_OTHER_ROOT_REPAIR` is admitted, it
removes item 1 at its own scope (`I_a+I_c<=12`); it does not remove item 2.

### `[4,1,1]`

Here `e!=0` and `d^2-4e!=0` retain the two distinct simple roots. Those simple
roots contribute no opposite-infinity strict-transform units, so the fourfold
root would have to supply all `24`. The position-honest family retains `a` and
all root positions; no source translation is used. The complete local split is

```text
B_0=0:                         I<=9;
B_0(a)!=0:                     I=3;
B_0(a)=0, B_0'(a)!=0:         I=4;
B_0=bv^2, b!=0, C0!=0,
  C0!=b^2/(4e):                I=6;
B_0=bv^2, C0=b^2/(4e):        I<=14;
B_0=bv^2, C0=0, generic:      I=7;
B_0=bv^2, C0=0, rho=0:        I=9;
B_0=bv^2, C0=0, rho!=0:       I<=14.
```

The generic nonzero-`C0` chart includes the companion `v=s w` branch. The
`C0=0` chart uses `C_1=2b rho`, `D_0=b rho^2` without dividing by `rho`; the
`rho=0` and legal `rho!=0` cases are separate. On the latter, the exact
necessary system `P_2=...=P_7=0` is saturated by
`b*rho*e*(d^2-4e)*(rho^2-a)`, and characteristic-zero `msolve` returns
`[-1]`. The exceptional nonzero-`C0` branch is independently replayed by the
uniform checker, including `d=0` and `d!=0`.

Thus the named R29 controls **do exhaust the literal normalized `[4,1,1]`
cell** at this fixed scope: every local stratum is below `24`. This is a
conditional literal-cell synthesis, not an unrestricted q=3 theorem, because
the upstream 27/30/24 budget and source normalization remain conditional.

## Evidence boundaries and next action

The R29 audit's `7` and `9` examples are falsifiers of a retracted chart claim,
not counterexamples to the `I<=14` exceptional-branch bound. The finite-field
unit ideal in the R10 checker is not used as a characteristic-zero certificate;
the Q `msolve [-1]` replay is the relevant fixed-system exclusion. No
timeout, projection-only claim, or stale graph result is used to fill either
missing `[4,2]` stratum.

**MODE / RESULT:** REVIEW / conditional coverage reconciliation.

**CLAIM AND SCOPE:** `[4,1,1]` is exhausted in the fixed literal normalized
cell; `[4,2]` is closed only after restricting to the finite quadratic chart
and remains OPEN at `(0,2)` under the requested node set and at the linear-
`B` degree-drop boundary of `(0,1)`.

**FIRST GAP:** a branch-complete `(0,2)` replay if the inherited R29 note-10
control is not admitted, and a separate `b_2=0` smooth-double-root calculation
for `(0,1)`.

**NON-CLAIMS:** no PLAN/proof-graph update, no evidence-status promotion, no
source-to-chart theorem, no other multiplicity partition, and no JC2 result.

**NEXT DISTINCT ACTION:** build and independently review the linear-`B`
`(0,1)` chart, while either importing the separately reviewed `(0,2)` packet or
replaying it explicitly in the same frozen-cell audit.
