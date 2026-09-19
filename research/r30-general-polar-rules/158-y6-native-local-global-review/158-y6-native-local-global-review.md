# Independent review: Y6 native/local dual adapter screen

20 September 2026. Independent Luna review of the Y6 negative adapter
control. The scope is the displayed (P_c) slice, the transported chart,
the complete native column (q=y), and the previously reviewed local dual.
It does not promote the local obstruction to the complete native pencil.

## Verdict

**PASS WITH SCOPE.** Both exact checkers pass. The chart determinant and
chain-rule transport are correct, the complete native column is outside the
regular local domain, the naive regular-part projection pairs to
(-71/8\), and the displayed source slice has affine critical points for
every (c\). The first global adapter remains open.

## Frozen inputs and replay

```text
156-y6-native-local-global-adapter.md
  98b03185d69fe934b6b483f19c5c705ac658d6c36b3e2f2b6ce2083f7c5cf5a0
check_y6_native_local_global_adapter.py
  e0f8048e7bda3d404c583eb5161a6bc9eb4fa2fe6be66b0b2cfdb7f8d9879a58
140-native-rns-dual-discovery/140-native-rns-dual-discovery.md
  551333e41a31a0a30c3a7e5ffc091373d6ea58cb27df44c480f70678dde73ee4
140-native-rns-dual-discovery/check_mixed_resonant_dual.py
  ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c
142-native-rns-dual-review/142-native-rns-dual-review.md
  17d0e821b546164f6f2ca57067f3919c6487ad82f8d598d8caa9c042aecf2599
native-mate-pencil-and-source-bridge-20260919.md
  7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4
native_mate_pencil.py
  68f062d7190c07ba2c562905bdb5eb7dc5f22fb437830b84d53f94e999ec5d8a
```

Commands:

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/140-native-rns-dual-discovery/check_mixed_resonant_dual.py
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/156-y6-native-local-global-adapter/check_y6_native_local_global_adapter.py
```

Observed statuses:

```text
PASS_LOCAL_CYCLIC_DUAL_NOT_NATIVE_C_P
PASS_EXACT_NATIVE_ADAPTER_GAP_CONTROL
```

The local replay reports 33 columns, 35 rows, rank 30, and left pairing 1.
The Y6 replay reports degree 12, shear 1, cutoff 276, negative response
coefficients 4 at (t^{-3}v) and 8 at (t^{-1}v^2), and regular-part
pairing (-71/8).

## Independent mathematical audit

For

\[
H=Y(X^2Y^3-1),\qquad
P_c=H^2+X+c(X^4Y^4-X^2Y),
\]

the total degree is 12. The determinant-one shear (X=x+y,Y=y) has a
nonzero (y^{12}) coefficient, and the native cutoff is

\[
B=2d^2-d=276.
\]

The chart

\[
X=t^3,\qquad Y=t^{-2}+v/3
\]

has determinant (t^2). Its transported coordinates are

\[
x=t^3-(t^{-2}+v/3),\qquad y=t^{-2}+v/3.
\]

For the complete native column (q=y), the pullback has the term (t^{-2}),
so it is not in the regular local source ring (mathbb C[t,v]). Direct
differentiation gives the chain-rule identity

\[
J_{t,v}(P_c(X(t,v),Y(t,v)),Y(t,v))
=t^2(P_c)_X(X(t,v),Y(t,v)).
\]

The checker verifies the identity symbolically and finds the negative terms

\[
4t^{-3}v+8t^{-1}v^2.
\]

Discarding negative (t)-powers and pairing the remaining rows with the
reviewed nine-term local functional gives exactly

\[
\ell_c(\pi_+J_{t,v}(B_c,q))=-71/8.
\]

Therefore the obvious “pull back every native column, throw away poles, and
reuse the local dual” map fails. This does not rule out a different boundary
correction, because no such correction has been specified or checked.

Finally, the source-domain control is exact. With

\[
X=4s^3,\quad Y=(4s^2)^{-1},\quad
c=s^{-1}-3(256s^8)^{-1},
\]

both (P_{c,X}) and (P_{c,Y}) vanish. For a fixed (c), the parameter
(s) is a root of

\[
cs^8-s^7+3/256=0,
\]

which has a nonzero complex root because it is nonconstant and has nonzero
constant term. Thus this (P_c) slice is not a polynomial submersion for
any (c), so the complete native-pencil source hypotheses cannot be invoked
on it.

## Scoped prose repair

The displayed derivative in the author note had missing plus signs between
the (t^5,t^7,t^9,t^{11}) groups and wrote `q=y)` in two places. Those are
now corrected to the exact expression checked by SymPy. No mathematical
claim or checker input was broadened by this repair.

## First unsupported bridge

The first unsupported implication is

```text
regular weighted chart dual
  => left dual of the complete native pencil C_P(z).
```

The local checker proves only a finite weighted-jet dual on the regular chart;
the Y6 checker proves that a complete native column need not pull back into
that domain and that naive pole deletion does not preserve the pairing. The
separate non-submersion parameterization also prevents using the complete
native-pencil theorem on this displayed P-only slice.

## Conditional suffix and nonclaims

If an actual source-faithful adapter supplied regular pullbacks for the
complete native columns and a proved pairing-preserving boundary correction,
the reviewed local dual would become a usable native obstruction on that
slice. None of the following is proved here:

- local/complete cokernel identification;
- source-uniform target nonvanishing;
- an adapter for every globally minimal/RNS source;
- JC2 or a polynomial Keller counterexample.

No PLAN, proof-graph, route-ledger, or frozen-registry file was edited.
