# Independent review: continuation-family J2 transfer

**Disposition: PASS WITH SCOPE.** Reviewed the frozen package at
`research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/continuation-family-j2-transfer-20260925/`.
No candidate files were edited and no status was promoted.

## Freeze and reproduction

- Frozen base: `76dc40bec18079f64ef8fae7e85e7dfdc633ced5` (present in the object database).
- Frozen `result.md`: `840a15d38a73c10db5743746fbfa923568bd231172461536ef0a06d1e9c49cec`.
- Frozen `verify_family_j2.py`: `30b925923b0afb641ed6b8f66dbcafaee865f21785392c34a7b0a2ae95ea10d4`.
- Frozen `candidate.patch` and `worktree_patch_sha256`: `14b9c4ace646f9984d06841e7f65a75417985f3701b8ab72f5e6b396eb149e4b`.
- All four applicable frozen input hashes (`AGENTS.md`, `PLAN.md`, `docs/agent/rules.md`, `docs/agent/mathematical-contract.md`) match the freeze. The live checkout is at `895b9e06d8076183aa47f2d24d9d8a6ada30df07`, newer than the frozen base, and contains unrelated dirty/untracked work; review was limited to the frozen package.
- Replayed `python3 research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/continuation-family-j2-transfer-20260925/verify_family_j2.py`: PASS for `(n,a,b)=(2,2,5)` and `(3,-1,2)`. It prints the stated limit: higher power row, lower membership rows, and later rows are unchecked.

## Decisive derivation

Let `nu=ord_r(A1)` at either marked root `r in {a,b}`. Locally, `R` has order three, `Z` has pole order two, `G0` has order `9n+3`, and `G0/A0` has order `3n+3`. If `nu<M=ceil((3n-3)/2)`, then the `A1 G0/A0` summand dominates `G0 Z` in `G1`, so `ord_r(G1)=3n+3+nu`. The leading coefficient in
`(w-1)A1'G1-(p-1)A1G1'`, after factoring the nonzero local leading coefficients, is

```text
(w-1)nu-(p-1)(3n+3+nu) = (n+1)(2nu-12n+3),
```

which is nonzero for `nu<M`. This term has order `2nu+3n+2 < 6n-1`. The `A2` terms have order at least `9n+2`, and `2*kappa*B1` has order `9n+nu`; neither can cancel it. Since division by `R^(5n)` subtracts `15n` from the order, this produces a pole in `V'` too large to come from a polynomial `G2=R^(3n)V`. Thus `nu>=M` is necessary at each marked root.

For sufficiency, the two exact derivative identities in the result express the first-jet part and the `A2` part as derivatives. The resulting primitive has local pole orders at most `6n-1-nu` and `12n-3-2nu`; for `nu>=M`, these are at most `6n-1-M` and `12n-3-2M<=9n`. Multiplication by `R^(3n)` clears these poles. The arbitrary polynomial `A2` term contributes a constant multiple of `R^(n+1)A2` to `G2`, hence remains polynomial. Therefore, for every polynomial `A2`, polynomial solvability of this J2 row is exactly

```text
ord_a(A1) >= ceil((3n-3)/2)  and  ord_b(A1) >= ceil((3n-3)/2).
```

The cap-compatible choice uses a monic `H` of degree `12n-2-2M` with `H(a)H(b)!=0`, which exists for every distinct `a,b` (including degree zero). Setting `A1=p*alpha*(s-a)^M*(s-b)^M*H` gives the required degree, leading coefficient, and exact marked orders. The top P cap forces `deg(A1)=12n-2` and `lc(A1)=p*alpha`; the identities for `U_Q,U_W` then give the claimed caps `30n-1` and `18n+5`. The displayed `A2=0`, `B2`, and `G2` formulas solve the same-array `R1,R2,J1,J2` rows as replayed by the exact representatives.

## Non-claims

This establishes only the stated first-layer caps and `R1,R2,J1,J2` construction on the selected carrier, with `n>=2`, distinct marked roots, and nonzero parameters as frozen. It does not tie this `G2` to `R_(D+2)`, check `H^P_(p-2)`, `H^Q_(q-2)`, or later rows, establish the full power/Jacobian/membership array, or imply chart admission, source transfer, W16, or JC2.
