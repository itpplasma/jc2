# q=2 pure-beta: first unforced full-array relation

26 September 2026. Scope: the same source arrays `P=sum p_j(X)Y^j`,
`Q=sum q_j(X)Y^j` and same admitted q=2, e=1 chart as `result.md`.
This records the first exact Jacobian coefficient below the already analyzed
top two rows. It does not assert a Keller pair or a field-model consequence.

Put `p=deg_Y(P)`, `s=deg_Y(Q)`, and write
`a=p_p`, `A=p_(p-1)`, `C=p_(p-2)` and
`b=q_s`, `B=q_(s-1)`, `D=q_(s-2)` (a missing coefficient is zero).
The coefficient of `Y^(p+s-3)` in the unchanged source Jacobian is exactly

```text
(s-2) a' D - p a D'
+ (s-1) A' B - (p-1) A B'
+ s C' b - (p-2) C b' = 0.                         (J_2)
```

This is the first further relation after the terminal equation
`s a'b-pab'=0` and the first-subleading equation `J_1` in
`q2-weight-residual-control-20260925/result.md`. It uses actual source
coefficients; no chart surrogate or leading-form replacement occurs.

Even in the branch `A=B=0`, `J_2` is not a restriction on the leading data
alone. With `a=alpha*rho^h`, `b=gamma*rho^k`, `p=dh`, `s=dk`, and
`E=C/a`, `F=D/b`, it reduces exactly to

```text
s E' - p F' + 2 (k E - h F) rho'/rho = 0.          (J_2^red)
```

The complete membership system imposes `W_nu` on the full coefficient
combinations, including the terms in `C,D`; it does not specify those arrays
from `J_2^red`. In particular, with `A=B=C=D=0`, these rows and `J_2^red`
hold automatically, while the leading arrays are unchanged. The earlier
one-weight controls likewise allow `A=B=0` while satisfying every membership
row and the top two Jacobian rows. Thus these first three exact Jacobian rows
do not force a Fermat coefficient array or stable-curve equation. The control
does not satisfy or claim the remaining `J_m` rows.

The exact first unclosed coefficient relation is therefore `J_2` above:
the later same-array rows must determine or eliminate the second-subleading
coefficients `C,D` (and their coupling to `A,B`). The existing general-q
membership/Jacobian owner can consume this relation as the next recursive layer, retaining all `W_nu`
constraints on the actual coefficients. No affine-a strip, mixed-beta,
`e>1`, source-admission, or source-wide conclusion is added.

Provenance: base commit `cad573c12911ab688aa21afc9cea734e9539237a`.
The exact worktree patch digest is recorded in `next-test.freeze.json`.
