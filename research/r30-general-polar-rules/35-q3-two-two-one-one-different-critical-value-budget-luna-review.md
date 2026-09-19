# R30 note 35 — Luna review of the different-critical-value budget bridge

19 September 2026. Independent bounded review of note 34.

## Frozen inputs

- base commit: `f3e9acf733715d39c0f667cd4e4c9d53dce127c2`
- note 34 after the scoped prose clarification:
  `b0db3890b4d17231cd955969c3b9d9b9167dc4afd0ffae301ad8e519e846b2f1`
- checker: `2f1db9749b3656c45b5f5f16e6a00b8511e269456d5bda4dc3a1bf130d6bf0df`
- cited note 22:
  `7b37b31b1ac89ccacfb26b6efe54fd154e60f4128be0de8bc4cadb0cce523066`

## Verdict

**PASS after a scoped prose repair.** The repair makes explicit that the
budget/contact hypotheses invoke note 22's exhaustive quadratic `B0`
zero-distribution split, hence the no-horizontal pivots and component bound
are being used in the literal both-double-zero stratum, not asserted for an
unfiltered `B0`.

The checker replay was:

```text
PASS R30 q3 [2,2,1,1] K0!=K1 budget bridge
compactified fiber: genus 15, corner delta 6, away capacity 10
distinct-value companion branch: Y^2+unit*s^4, delta 2
budget implication: I0,I1 >= 7 and at least one contact >= 12
scope: fixed packet-13 bridge only; generic S!=1 closure remains OPEN
```

## Audit

Note 22's complete `B0` split, together with `I0+I1=24` and
`I0,I1>=6`, leaves `B0=beta*(u-a)*(u-a-h)`, `beta != 0`. Its literal
position-honest pivots therefore give a reduced compactified fiber of
bidegree `(4,6)`, arithmetic genus `15`, corner delta `6`, no horizontal
component, and at most two global components. The normalization delta
sequence gives away-corner capacity

```text
15 + 2 - 1 - 6 = 10.
```

For the fiber `f_i=Psi-K_i*s^4`, the marked `i` branch has local form
`Y^2+unit*s^I_i`, hence delta `floor(I_i/2)`. At the other marked branch
`j`, smoothness of the same Hensel graph and `K_j != K_i` give

```text
f_i(s,u_j(s)) = (K_j-K_i)*s^4 + O(s^5),
```

so the local form is `Y^2+unit*s^4`, with delta exactly `2`. These are two
distinct finite points, away from the common infinity corner. Thus

```text
floor(I_i/2) + 2 <= 10,
```

which gives `I_i<=17` for each `i`. The exact budget then gives
`I0,I1>=7`; note 22 already supplies the preceding `g5` necessity, and the
new lower bound makes both `g6` equations necessary. Since the integer sum is
24, one contact is at least 12, so the corresponding `g7` equation is also
necessary.

There is no hidden `K=0` exception: note 22 gives corner form `Y^2+X^12`
for nonzero `K` and `Y^2+X^13` for `K=0`, with delta `6` in both cases;
`K_j-K_i` remains nonzero at the companion branch. No component or contact
order exception is introduced by the argument. The stronger `9..15` range,
generic `S != 1` closure, midpoint/rank-drop strata, and unrestricted JC2 are
not claimed.

## Exact scope

This is an independent geometric necessity filter for the literal q=3
packet-13 `[2,2,1,1]` two-double-zero, fixed-budget, submersion chart with
`K0 != K1`. It does not promote the downstream generic system or replace the
native coefficient-compatibility argument.
