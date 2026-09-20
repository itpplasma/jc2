# Independent Luna review — R30 native mate-pencil/source bridge

## Frozen input and verdict

Review frozen at `main@fa57104e89ad58c21442a4ee508a5bc07aa7eed5`.

Verdict: **PASS WITH SCOPE**, with one local proof-text repair in the
constant-field paragraph. The finite-pencil, cutoff, target-class, and
polynomial-descent claims are valid for a fixed polynomial submersion under
the stated geometrically-integral generic-fibre hypotheses. This is not a
uniform JC2 result.

Frozen SHA256 values:

```text
native-mate-pencil-and-source-bridge-20260919.md
  7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4
native_mate_pencil.py
  68f062d7190c07ba2c562905bdb5eb7dc5f22fb437830b84d53f94e999ec5d8a
check_native_mate_pencil.py
  eb34f4d980c279fac760a05fe8ae2302a82a4a13848279ab3dc7dd15a484b67e
verification_native_mate_pencil.json
  4d519889670717719bb2e297d01e2a31283a83b6ccfe99b0246597cddf8435cf
109-native-pencil-cutoff-review.md
  c59af017039e6fd2c201f266514d3976c09385671ffa031f51b96bb75ae7f607
```

## Replays

Exact source replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_native_mate_pencil.py
```

Current replay used Python 3.14.6 and SymPy 1.14.0. It returned
`PASS_EXACT_CONTROLS_NOT_UNIVERSAL_REVIEW` with five source cases, 525
weighted-operator controls, 9 trace-dual controls, 12 cyclic-family rational
primitives, and 45 cyclic-family ODE systems. The committed receipt records
the same checks under Python 3.13.5.

The companion PID target-class replay was also run:

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_target_class_certificates.py
```

It returned `PASS_EXACT_CONTROLS` with 7 synthetic target cases, 5
determinantal-ratio checks, 3 native-source checks, 9 specializations, and 3
explicit scope/resource rejections. This companion algebra is conditional on
the source cutoff and does not establish target nonvanishing.

## Mathematical audit

The all-positive-weight argument is valid: the highest Jacobian row forces
every top monomial of an actual mate to lie on the ray
`(i,j)=(u*ell,v*ell)`. The `(1,1)` top term fixes the scale, and axis-heavy
positive weights give the actual rectangle. For `r=2`, subtracting the top
multiple of `P^(s/2)` preserves the constant Jacobian and terminates at odd
`s`; the opposite-face square identities then follow without importing an
advertised rectangle.

For a polynomial submersion, the constant-field conclusion is correct. The
one compressed step in §2 needs the following explicit localization repair.
If `q` is the kernel of the restriction `B -> C[t]` and
`q intersect C[P] = 0`, localize at `S=C[P] minus {0}`. Since `B` is a finite
domain over `C[P]`, `S^(-1)B` is a finite domain over `C(P)`, hence a field.
Thus `S^(-1)q=0`; every element of `q` is killed by a nonzero element of the
domain `B`, so `q=0`. Restriction is injective, Luroth applies inside `C(t)`,
and the constant-unit argument gives `B=C[H]`; submersion then forces
`P=f(H)` to have degree one. Consequently `ker J(P,-)=C(P)` and the generic
fibre is geometrically integral.

After the determinant-one shear, the generic curve is monic in `y`. The
absence of affine poles for a primitive follows from the regular differential
`dy/P_x=-dx/P_y`; the normalized boundary valuations, the degree-
`d(d-1)` bound for `P_y`, and the trace-dual basis give the stated cutoff
`B=2*d^2-d`. The resulting `C[z]` matrix is affine in `z`, has full column
rank over `C(z)`, and the constant column is its only invariant ambiguity.

The PID target class is target-specific: for a full-column-rank matrix `A`
and target `e`, the ideal
`{h in C[z] : h*e in A*C[z]^n}` is `(0)`, `(1)`, or the lcm-of-denominators
ideal of the unique rational solution. The determinantal-divisor ratio and
the finite coefficient recurrence are valid. They do not infer nonzero
`[e0]` from the cokernel dimension.

Finally, a polynomial mate reduces to the unique normalized solution modulo
`P-z`; a nonconstant `z` denominator cannot be removed by adding a function of
`P`, while polynomial coefficient vectors reconstruct actual polynomial
mates. Thus the rational-versus-polynomial descent is sound at fixed source.

## Scope boundary

The first unsupported bridge remains:

```text
minimal/RNS original source
  -> source-complete finite pencil with a nonzero target class [e0]
  -> uniform nonvanishing (or legal descent in every compatible case).
```

The packet proves a fixed-source decision procedure and exact controls only.
It does not prove `[e0] != 0` for every noncoordinate source, does not cover
unbounded source families by finite sampling, and does not close JC2. No files
other than this review record were edited; no PLAN, graph, ledger, or frozen
status was promoted.
