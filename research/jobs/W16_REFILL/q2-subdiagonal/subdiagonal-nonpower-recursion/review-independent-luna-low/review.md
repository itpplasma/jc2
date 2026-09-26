# Independent Luna Low audit

**Verdict: FIRST GAP — parity coefficient ceiling is reversed.** The frozen exact Jacobian row, normalization, pole bounds, affine correction formulation, and whole-weight intersection predicates check out. The result's extra individual coefficient ceiling in lines 91–93 does not follow from those predicates and is reversed in both parities. This does not invalidate the displayed exact intersection, but the claimed ceilings and their application must be corrected.

## Freeze and scope

Audited `result.md` at SHA-256 `a15b5aed90eb3d4a7ccb99481aed1974996549e78bcae804132c7b76b620eb15`, with frozen base `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`. `proof_context.py job` returns the named runnable capsule and consumer `W16_SCOPE_ASSEMBLY`. The result and all five recorded input hashes in `freeze.json` match. The working HEAD is `a71c1c3b97618b502ab90ccf5fa34847ddbfddf3`; unrelated working-tree changes were left untouched.

## Algebra checked

For
`P=aY^p+AY^(p-1)+CY^(p-2)+...` and
`Q=bY^s+BY^(s-1)+DY^(s-2)+...`, the coefficient at `Y^(p+s-3)` in `P_XQ_Y-P_YQ_X` is

`(s-2)a'D - p aD' + (s-1)A'B -(p-1)AB' + s bC' -(p-2)b'C`.

These are exactly the three index pairs at total exponent reduction two in each product, with the second product subtracted. Since this is positive Y-degree, its RHS is zero for a constant Jacobian.

Set `A=aU`, `B=bV`, `C=aW`, `D=bT`, with `a'/a=h lambda`, `b'/b=k lambda`, `p=dh`, `s=dk`. Dividing by `ab` and using `V=(k/h)U`, the W terms are `k(dW'+2lambda W)`, the T terms are `-h(dT'+2lambda T)`, and the U terms are `d(k-h)k/h (UU'+lambda U^2)`. Division by `k` gives exactly

`dW'+2lambda W -(h/k)(dT'+2lambda T) +(k-h)/h (dUU'+lambda U^2)=0`.

For a root of rho of multiplicity m, polynomiality of A and B requires `ord(U)>=-hm` and `ord(V)>=-km`; since `V=(k/h)U`, together these are `ord(U)>=-min(h,k)m`. Polynomiality of C,D gives `ord(W)>=-hm`, `ord(T)>=-km`. Requiring these at all roots and excluding other poles is precisely the polynomial-lift lattice. The displayed local equation at each root, with global regularity/lift constraints, is equivalent to the global affine kernel description. This is conditional and does not prove nonzero-U nonemptiness or incompatibility.

The stated complete q=2 membership predicates are the same as the tracked all-row criterion: for each positive weight nu, `(z+1)^ceil(nu/2)` divides `C_(nu,E)(z)`, and `C_(nu,E)(-z)=(-1)^nu C_(nu,E)(z)`. Intersecting those predicates on the same coefficients with the lift lattice is exact; no finite row truncation is involved.

## First gap: reversed coefficient ceiling

Fix Y-degree j and maximal X-degree a. Its weight is `nu=2a-j`, and its term contributes a nonzero `z^j` coefficient to `C_(nu,E)`. The weight polynomial has degree at most j and parity `(-1)^nu=(-1)^j`.

If j is even, `a=j` (so `nu=j`) is allowed: take `C_(j,E)(z)=(z^2-1)^(j/2)`. It has degree j, parity even, is divisible by `(z+1)^(j/2)`, and has nonzero `z^j` coefficient. Thus the sharp general ceiling is `a<=j`, not `j-1`.

If j is odd, `a=j` would give `nu=j`; divisibility by `(z+1)^((j+1)/2)` and odd parity forces the same multiplicity at `z=1`, so the polynomial must have degree at least `j+1`, impossible when its degree is at most j. But `a=j-1` is attainable: for `nu=j-2`, the polynomial `z(z^2-1)^((j-3)/2)` has degree j-2, odd parity, satisfies the required divisor, and has nonzero top coefficient (for odd j>=3; j=1 has no positive-weight obstruction at `nu=-1`). Hence the general bound is `a<=j-1`, not `j`.

So the result's lines 91–93 reverse both parity cases. The exact weight-intersection formulation remains valid, as do the explicit scope limits: no chart admission, source/cover field identification, nonzero-U verdict, Keller pair, W16 or JC2 conclusion. The correction only affects the asserted individual ceilings, including their use at `j=p-2` and `j=s-2`.
