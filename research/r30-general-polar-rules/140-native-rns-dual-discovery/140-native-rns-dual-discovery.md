# 140 — mixed resonant source chart: an explicit local cyclic dual

19 September 2026. **DISCOVER / SCOPED EXACT OBSTRUCTION.** This packet
attacks the distinguished target class by a direct cyclic dual on one legal
mixed coefficient slice. It is not a source-uniform theorem, not a complete
native-pencil computation, and not a JC2 conclusion. It does not edit
`PLAN.md`, the proof graph, or the route ledger.

## Frozen input and scope

The worktree was read at

```text
HEAD = 0ca03b08843e412bdc70a41ecd61c859d347e06f
```

The relevant author inputs were frozen by these SHA-256 digests:

| input | SHA-256 |
|---|---|
| `resonant-terminal-compiler-20260919.md` | `57f5c6b560a4ecddd0d54d2a03c8c75dc4b9ba5f0ec1047a52d9953008e2ca4d` |
| `primitive-primary-mechanism-author-proof-20260919.md` | `52018048180c2276aad4da2feeca56e9e1e8f801ac94edbab7eda51c8d62c4c0` |
| `terminal-mate-resonance-20260919.md` | `a22c0e12c57a7117e83f5184a99a17efe0ae89f202aa24ad76303083da084070` |
| `check_mixed_resonant_dual.py` | `ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c` |

The selected canonical source data are

```text
(a,b,k,r) = (2,3,1,2),       H = y*(x^2*y^3 - 1),
P_c = H^2 + x + c*(x^4*y^4 - x^2*y),       c in C.
```

The perturbation is genuinely mixed (`x^4 y^4-x^2y=x^2y(x^2y^3-1)`), and
is not one of the smooth coordinate or one-variable superelliptic controls.
It is a legal member of the complete canonical coefficient-kernel condition
at the chart level: it is supported in `[0,4] x [0,8]`, and with

```text
x=t^3,       y=t^(-2)+v/3
```

its pullback is

```text
Delta = t^6*v + (2/3)t^8*v^2 + (4/27)t^10*v^3 + (1/81)t^12*v^4,
```

which lies in `t^4 C[t,v]`. The first native moment is exactly on its legal
vanishing locus:

```text
mu = [x^2*y]Delta + [x^4*y^4]Delta = -1+1 = 0.
```

This is therefore a residual slice after the already-known first-moment
obstruction, rather than a re-use of the `mu != 0` control.

No assertion is made here that the displayed P-only polynomial is itself an
actual submersion/Keller source. The chart is retained as a legal
coefficient-kernel candidate; the source-completion and submersion premises
are kept explicit below.

## Exact chart equation and target transport

The chart determinant is

```text
det d(x,y)/d(t,v) = t^2.
```

The exact pulled-back source is

```text
B_c(t,v) = v^2 + t^3 + (4/3)t^2 v^3 + (20/27)t^4 v^4
           + (2/9)t^6 v^5 + (28/729)t^8 v^6
           + (8/2187)t^10 v^7 + (1/6561)t^12 v^8
           + c*(t^6 v + (2/3)t^8 v^2
                + (4/27)t^10 v^3 + (1/81)t^12 v^4).
```

Thus any original polynomial mate satisfying `J(P_c,Q)=1` would have a
regular pullback `q(t,v)` and would obey

```text
J_(t,v)(B_c,q) = t^2.                                   (1)
```

The regularity statement here is the previously reviewed finite-chart
no-negative-power lemma: if the pullback had lowest term `t^(-d)q_0(v)`,
the coefficient of `t^(-d-1)` in the bracket would be a nonzero multiple of
`(B_c)_v(0,v)q_0(v)`. The present calculation only uses (1), and does not
silently turn a rational local solution into a polynomial global mate.

Give `t` weight `2` and `v` weight `3`. The principal part
`B_0=v^2+t^3` has weight `6`; every displayed tail has strictly larger
weight. Consequently a term of `q` of weight greater than `17` cannot affect
the coefficient equations through target weight `18` (the principal Jacobi
weight shift is `6-2-3=1`). This makes the following obstruction finite and
exact, rather than a dimension heuristic.

## A normalized cyclic dual

Let `C_loc(c)` be the coefficient matrix of

```text
q = sum_(2i+3j <= 17) q_(i,j) t^i v^j
  -> J_(t,v)(B_c,q),
```

after retaining all output monomials of weight at most `18`. There are `33`
columns and `35` retained rows. Let `e_loc` be the coefficient vector of the
right side `t^2`. Define a row functional on output coefficients by

```text
ell_c(g) = [t^2]g
           -(27c/40)[v^3]g -(21c/20)[t^3v]g
           -(27/16)[tv^3]g -(9/10)[t^4v]g
           +(243/64)[v^6]g +(81/160)[t^3v^4]g
           +(9/20)[t^6v^2]g +(21/10)[t^9]g.             (2)
```

Direct coefficient expansion gives, as polynomial identities in the
parameter `c`,

```text
ell_c(C_loc(c)) = 0,             ell_c(e_loc) = ell_c(t^2) = 1.   (3)
```

The companion checker verifies (3) without inverting `c` or any other
parameter:

```text
python3 research/r30-general-polar-rules/140-native-rns-dual-discovery/check_mixed_resonant_dual.py
```

Observed receipt:

```text
status = PASS_LOCAL_CYCLIC_DUAL_NOT_NATIVE_C_P
columns = 33, rows = 35, rank = 30
left_pairing = 1, ell_nonzero_entries = 9
checker_sha256 = ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c
```

Equations (1) and (3) are incompatible. Hence, on this exact chart
hypothesis, no regular formal `q` solves the pulled-back Keller equation;
in particular no original polynomial mate exists. Equivalently, the
distinguished source target is nonzero in this finite local obstruction
quotient for every `c` on the entire `mu=0` slice. The nonvanishing is supplied
by the explicit dual pairing, not by the number of rows minus columns.

As an independent normal-form check, applying the exact `Pi` reduction for
`M_0=C[z]e_(0,0) direct-sum C[z]e_(1,0)` to the recursive weighted equations
returns the first residual at target weight `18`:

```text
Pi(residual_18) = (64/561)*z^3*e_(0,0).
```

This agrees with (3) as an obstruction, but the finite dual (2) is the
certificate used here. The normal-form computation was replayed with the
existing `check_resonant_obstruction_compiler.py` implementation and returned
`failure = {weight: 18, class: 64*z**3/561}`.

## What this does and does not close

The real simplification is the signed-weight restriction

```text
Delta = c*x^2*y*(x^2*y^3-1),
```

which kills the legal weight-`b+1` constant moment while leaving a mixed
coefficient. On this whole one-parameter residual slice the next cyclic dual
is polynomial in `c` and pairs to `1`; there is no hidden `c=0` exception in
the certificate.

This does **not** classify the full canonical-kernel vanishing locus. Other
kernel groups can alter later rows, and no assertion is made that their
simultaneous vanishing is impossible. It also does not identify the finite
local matrix `C_loc(c)` with the complete native matrix `C_P` from the
finite-mate pencil. In particular, no ambient cokernel dimension, generic
rank, or unreviewed source completion is being used.

The first unsupported implication is therefore

```text
arbitrary globally minimal/RNS source
  => this exact canonical chart and the one-parameter residual slice
     Delta=c*x^2*y*(x^2*y^3-1),
```

and, even after that chart is supplied, the separate adapter

```text
ell_c*C_loc(c)=0, ell_c(e_loc)=1
  => a left dual ell*C_P=0, ell(e_0)!=0
```

has not been proved. The note supplies a source-linked local exclusion, not
the missing source-uniform theorem `I_P != (1)` for every admissible RNS
source.

## Scope verdict

**VERDICT: PASS WITH SCOPE / exact local obstruction.** The mixed residual
chart, its `mu=0` identity, the finite weight cutoff, and the polynomial
cyclic dual (2)--(3) are exact. The first global bridge remains the
minimal/RNS-to-this-chart adapter, followed by the local-to-complete-native
dual adapter. No unrestricted coverage or JC2 conclusion follows.

`__pycache__` is not part of this packet; the checker was run with Python's
exact symbolic arithmetic and `py_compile` passed.
