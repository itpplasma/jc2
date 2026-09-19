# R30 note 40 — independent Luna Max review

19 September 2026. **PASS — exact same-critical-value scope only; no
promotion beyond the stated packet.**

## Frozen inputs

The review used base commit
`23de0942fbaa1a14e7b025b5379a2fc8df5b10f2` and the following candidate
digests:

```text
2b4810f4742668ec99c5b11a39e2f0ed790e9071be39b4a21d8ec6e2edd806e2  40-q3-two-two-one-one-same-critical-value-delta-closure.md
9a08263b74a07fa0eb7cf325c581a72e55def4de9f0447b8dd8dba0c1b99df5b  check_q3_two-two-one-one_same_critical_value_delta.py
```

The reviewed scope is the literal packet-13 `q=3`, `ell=0`, `r=2`,
`[2,2,1,1]` two-double-zero stratum, with pairwise root separation,
`lambda != 0`, affine submersion/reduced fibers, finite critical contacts, and
the reviewed fixed budget

```text
I0 + I1 = 24,       I0 >= 6,       I1 >= 6.
```

Both the candidate checker and the reviewed note-22 budget checker pass.

## Audit

The fiber `f_K=Psi-K*s^4` has bidegree `(4,6)`, arithmetic genus `15`, and
no boundary-line component because its leading `u^6` and `s^4` coefficients
are monic. At the corner, the literal `lambda != 0` calculation gives
`Y^2+X^12` when `K != 0` and `Y^2+X^13` when `K=0`; both have corner delta
`6`. The `K=0` case has one local branch, so it only strengthens the
component bound. The reviewed horizontal pivots from note 22 remain valid in
the two-double-zero stratum, so every global component reaches the unique
corner and the component count is at most two. The normalization sequence
therefore gives away-corner delta capacity

```text
15 + 2 - 1 - 6 = 10.
```

For each smooth double-root critical graph, the Euler identity is
`G=4*phi-s*phi'`. If `K0=K1=K`, both marked points lie on the same fiber and
the parameter Morse splitting gives local deltas

```text
delta_i = floor(I_i/2).
```

The roots are distinct, hence these are distinct finite singular points. For
integer contacts summing to `24` with both at least `6`, the minimum of
`floor(I0/2)+floor(I1/2)` is `11`, strictly exceeding the capacity `10`.
Thus the same-critical-value stratum is impossible.

## Verdict and nonclaims

**PASS**, with no scoped repair required. This closes only the same-critical-
value stratum at the fixed packet/submersion/budget scope. Other packets,
passports, source cells, remaining q=3 profiles, and unrestricted JC2 remain
open. The checker is an arithmetic oracle; the compactification and
component facts are inherited from the independently reviewed note-22
geometry.
