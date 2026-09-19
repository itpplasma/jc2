# TD-3 bounded trace-ideal controls

19 September 2026. Exact bounded checker for packet
`frontier-cross-domain-20260919/07-trace-ideal-codifferent-and-valuative-test.md`.
The checker was run against `main@0da885758373ed8543542ad9749020c5a39a70f7`;
the packet input hash is
`4875db32054d70bfe4e4aec8e133269652923449f4002c3d024497bf8a0172f0`.

## MODE / RESULT

**Bounded exact control computation / PASS WITH NEGATIVE CONTROL.** The
serialized result is
`trace-ideal-controls.json`; the executable is
`check_trace_ideal_controls.py`.

Run:

```text
python3 research/r30-general-polar-rules/129-trace-ideal-controls/check_trace_ideal_controls.py \
  --json-out research/r30-general-polar-rules/129-trace-ideal-controls/trace-ideal-controls.json
```

Observed output:

```text
PASS_WITH_NEGATIVE_CONTROL: cyclic=True, symmetric=True, torus-negative=True
```

The run covers `e in {2,3,4}`, `k in {1,2,3}` for each cyclic orientation,
and `(e,f) in {(2,2),(2,3),(3,2),(3,3)}`, `k in {1,2,3}` for the two-axis
control. All arithmetic is exact over `Q`; no generic numerical or CAS
approximation is used.

## CLAIM AND SCOPE

For the first local factor, use

```text
A = Q[U,V],  S = Q[s,t],  U=s^e, V=t,
S^vee = (1/(e*s^(e-1))) S,
I_k = (U^k,V^k)S = (s^(e k),t^k).
```

The retained equation is `c=t`, so the packet's module inclusion is
`t^k S contained in I_k S^vee`. The symmetric control exchanges the two
target/source factors:

```text
U=s, V=t^e,  S^vee=(1/(e*t^(e-1)))S,
c=s,  I_k=(U^k,V^k)S=(s^k,t^(e k)).
```

For each model the checker computes the trace matrix in the finite free basis
`1,r,...,r^(e-1)`, checks the trace-dual basis and codifferent generator, and
tests the module inclusion in two independent ways:

1. every trace pairing with the finite free basis lies in `(U^k,V^k)`;
2. multiplication by the explicit codifferent generator lands in the pulled-
   back monomial ideal.

It also probes `c^(k-1)` (or `1` when `k=1`), which is outside `J_k`, and
confirms that both membership tests reject it.

## EVIDENCE

### Cyclic and symmetric retained-factor controls

All 18 cyclic rows pass. The trace matrices have the expected anti-diagonal
shape: for `U=s^e`, the nonzero entries are `Tr(1)=e` and
`Tr(s^i s^(e-i))=eU`; after exchanging factors, `U` is replaced by `V`.
The computed dual basis is `1/(e r^j)` and the codifferent generator is
`1/(e r^(e-1))`.

With the centered test valuation `v(s)=v(t)=1`, the retained equation has
`v(c)=1`, while the two branch factors have values `e` and `1`. Hence

```text
v(c) = 1 = min(e,1),  deficit = 0,
```

for both orientations and every tested `e,k`. This is the expected compatible
control, not a source-realization theorem.

### Both-axes-missing torus control

For `U=s^e,V=t^f`, the polynomial compactification has

```text
S^vee = (1/(e f s^(e-1)t^(f-1)))S,
I_k S=(s^(e k),t^(f k)).
```

With `c=1`, both exact membership tests reject `1` for every tested pair and
`k`. The trace matrix is the tensor product pairing: a basis monomial traces
nontrivially exactly when both exponents are divisible by `e,f`.

The compactified exceptional valuation `v(s)=v(t)=1` gives

```text
v(c)=0,  min(v(U),v(V))=min(e,f),
deficit=min(e,f)>0.
```

The codifferent-clearing factor `a=s^(e-1)t^(f-1)` has value `e+f-2`; the
checker records the finite witness

```text
k > (e+f-2)/min(e,f)
```

and verifies the prelimit inequality fails at its first integer witness.
After localizing to the actual torus, `U^k` and `V^k` are units, so the ideal
is the unit ideal and both membership checks pass. The origin has no center in
that torus. This is exactly the packet's negative control: the compactified
valuation deficit diagnoses the missing-axis/source-exactness failure, not a
polynomial `A^2` Keller counterexample.

## FIRST GAP / NONCLAIMS

No first gap is exposed inside the finite control computation. The surviving
conditional statement is the packet's codifferent/module criterion for a
supplied finite-flat local model. The checker does not construct a global
normalizer, prove the local retained-divisor identity for an arbitrary map,
provide an analytic-to-algebraic valuation adapter, or establish a
source-uniform deficit. Passing a cyclic control is necessary-control evidence
only; it is not sufficiency for a Keller map.

