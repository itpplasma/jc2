# Fresh Luna review: sharp coordinate-trace cutoff

19 September 2026. **PASS WITH SCOPE.** This is an independent review of
the note and checker in `112-positive-trace-lane/`. No PLAN, graph, ledger,
registry, or candidate-file edit was made.

## Frozen packet

Review base:

```text
a3cedb1fd19604483cafe0a86c1e712e7ca4f5d1
```

The supplied uncommitted inputs were independently hashed as:

```text
8489cdbf9f87d02da705921d338708ab63fb47e1ec4bb16f6c365b2658b62fe3  sharp-coordinate-trace-cutoff.md
8fcfc8fa316a620f455e3b01e5ac54fbf1a597fd3ac0764386be8e1419b16ca5  check_sharp_coordinate_trace_cutoff.py
```

## Checker replay

```text
python3 research/r30-general-polar-rules/112-positive-trace-lane/check_sharp_coordinate_trace_cutoff.py
sharp coordinate-trace cutoff: PASS; N=2,...,8
```

The checker uses the quotient algebra `K[y]/(y^N-d)`, with multiplication
matrices for `y` and `x=(c/d)y^(N-1)`, and separately evaluates the Laurent
residues at `y=0`. It therefore checks the trace and local-pole calculations
through independent exact routes for the displayed range. The all-`N`
extension is supplied by the note's symbolic root-sum/Eisenstein argument,
not by the bounded loop. The R27 convention was also replayed with
`check_trace_residue_bridge.py` and passed.

## Algebraic audit

With `c=xy` and `d=y^N`, the Jacobian is

```text
J(xy,y^N)=N*y^N,
```

so the map is dominant in characteristic zero. In `K=Frac(C[c,d])`,
`L=K(y)` with `y^N=d` and `x=c/y`; `T^N-d` is Eisenstein at `d` in
`C(c)[d][T]`. Hence `[L:K]=N`, the extension is separable, and the generic
fiber has `N` geometric points. This is the correct field-trace convention:
the field trace equals the sum over the `N` generic points.

The root action `y -> zeta*y`, `x -> zeta^(-1)c/y` gives

```text
Tr(y^k) = 0                         if N does not divide k,
Tr(y^k) = N*d^(k/N)                 if N divides k,
Tr(x^k) = 0                         if N does not divide k,
Tr(x^k) = N*c^k*d^(-k/N)            if N divides k.
```

Thus all `x^k,y^k` traces for `1<=k<N` vanish, while
`Tr(x^N)=N*c^N/d` and `Tr(y^N)=N*d`. The former has a genuine divisor pole
along `d=0`, since `d` does not divide `c^N` in `C[c,d]`.

There is one wording defect in the nonfiniteness paragraph of the supplied
note. As written, the fiber over `(c,d)=(c,0)` is said to contain the line
`y=0`; for `c!=0` that fiber is empty. The positive-dimensional fiber is

```text
F_N^(-1)(0,0) = {(x,0): x in C}.
```

With this correction the nonfiniteness claim is immediate, and the escape
description on a generic `P=c` fiber (`x=c/y`, `d=y^N`, `y->0`) is correct.

## Residue and cutoff audit

At the finite escape point `y=0`,

```text
omega_k = c^k*y^(-k) * N*y^(N-1)dy/(y^N-d).
```

For `k<N` its residue is zero. At `k=N` the residue is
`-N*c^N/d`; the R27 identity has `Tr(f)=-sum Res`, so this gives exactly
`Tr(x^N)=N*c^N/d`. The checker uses this sign correctly. No cancellation
between distinct target poles is involved in this family.

Consequently the family genuinely establishes the stated unrestricted
boundary: for every `N>=2`, a dominant generically finite **non-Keller** plane
map is nonfinite while all `2(N-1)` lower coordinate-power traces are regular.
Therefore the exponent `N` cannot be lowered in the general finite-detector
criterion based on these traces. The result does not constrain a
Keller-specific theorem: `J(P,Q)=N*y^N=NQ` is not a nonzero constant, and no
RNS/source or Keller conclusion is supplied.

## Verdict and boundary

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: dominance, generic degree and trace convention; all-N
  root-sum formulas; nonfiniteness/escape; endpoint pole and residue sign;
  independent checker replay; and the unrestricted sharp-cutoff conclusion.
REPAIR: replace the nonfiniteness fiber sentence by the fiber over (0,0),
  or state the fiber formula explicitly. This is a local wording repair and
  does not affect the family or cutoff result.
FIRST BAD BRIDGE: treating F_N as a Keller control or importing its cutoff
  conclusion into an actual RNS/Keller source without a Keller-specific
  argument.
NON-CLAIMS: no Keller counterexample, no finite-detector theorem below the
  endpoint under J=constant, no RNS restriction, and no JC2 progress.
```
