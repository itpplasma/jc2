# Luna review: exact multi-place plane-curve control

**Frozen author packet:** `36cba00e`. **Verdict: PASS WITH SCOPE.** This is a
countercontrol to genus/period-only exclusions, not a Keller counterexample.

## Replayed statements

For odd `m>=3`, `c!=0`,

```text
F_m=x^(m+2)(x^2-1)^(m-1)y^m,
H_m=xy(m+2-m*x^2)/2,
C_m={F_m=c}
```

the polynomial identity

```text
2 F_m (dH_m-x dy) + x(x^2-1)y dF_m = 0
```

is exact. On `C_m`, `x`, `y`, and `x^2-1` are units, so `C_m` is smooth and
`x dy=dH_m` in its actual affine Kähler module. The maps

```text
u=1/x,  v=x(x^2-1)y,
u^2+v^m/c=1,  u,v != 0
```

give the stated affine isomorphism and irreducibility. The degree-two
hyperelliptic completion has `m+1` branch points for odd `m`, hence genus
`(m-1)/2`; the omitted boundary has `m+3` points and
`dim H^1_dR=2m+1`. The local orders at the three boundary types are
consistent with the original `(x,y)` embedding.

The rational mate

```text
Q_m=-1/(2*x^(m+1)*(x^2-1)^(m-2)*y^(m-1))
```

satisfies `J(F_m,Q_m)=1` only on `F_m!=0`; `F_m` has affine critical points,
so no whole-plane polynomial Keller mate exists. Even `m` and `c=0` are
outside the stated odd/nonzero contract (the differential identity itself
still holds, but the branch count changes for even `m`).

## Boundary

This proves an explicit smooth positive-genus, many-place affine plane curve
with `[x dy]=0`. It falsifies only a universal period/genus exclusion for
arbitrary polynomial fibres. It does not realize a fibre of a polynomial
Keller map, and it supplies no JC2 closure or counterexample.

## Finite follow-up

Replay the certificate, `J(F_m,Q_m)=1`, and the two coordinate maps for
`m=3,5,7`; separately check the odd/even branch count and all listed local
orders. Keep the full-source constant-unit/Keller-fibre hypotheses separate.
