# Luna Max review: multiple-root leakage jet filter

20 September 2026. **PASS WITH SCOPE / SCOPED REPAIR.** Frozen against
`main@3cdd4a90920f55a0bfca48377791bf5b02824a11`.

## Frozen inputs

The reviewed mathematical note was unchanged during the audit:

```text
note     75fe3dc64dab46198d0e1e1da2fc26379339963d1ffb1f986ba20ab98a5887aa
checker  193aa6099608abf6d04c2aa9c5395cb0274fdd3df244b0486e24c7066882ec52
```

The checker repair was then applied and replayed. The repaired checker is:

```text
checker-after-repair
  8ceb58f9f011fa9522459fdab2d165036ed6e82c789a4d75abad1a6c915f0965
```

Replay command:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r24-common-prefix/check_multiple_root_leakage_jet_filter.py
```

Replay output:

```text
36/36 exact checks PASS
scoped verdict: ell=0/1 weighted chains and the sharp (3,4) double-root q=3 control agree
```

## Mathematical scope that passes

The weighted terminal calculation correctly gives the following necessary
conditions for a first leakage class at a multiple root of
`g=gcd(A',B')`:

* for `ell=0`, `m | (Delta-1)`, `q=(Delta-1)/m`, and
  `e(e+1)(q-1) <= (r-1)(s-1)`;
* for `ell=1`, the same divisibility, the internal resonance obstruction
  `(e+1) | (q-1)`, and
  `e(e(q-1)-1) <= (r-1)(s-1)`.

The `(2,3)` terminal sector has no multiple-root branch because `deg A'=1`.
In the `(3,4)` sector the only double-root passport left by these local
filters is `(e,ell,q)=(2,1,3)`. The explicit family

```text
P=W^3+W*t^m
Q=-t^(2m)/(2m)-(3/m)t^m W^2-(9/(4m))W^4
```

has `J=t^(3m-1)` and saturates the divided-difference Bezout budget. Thus
terminal collision geometry alone cannot remove that passport.

These are local/terminal facts. They do not establish a literal native RNS
support contradiction, a q=3 closure, or an unrestricted JC2 result.

## Scoped checker repair

The original final `(2,3)` assertion was the constant Boolean statement
`1 < 2`; it did not inspect the derivative degree. It was replaced by the
exact computation

```text
A_23 = W**2
deg_A23_prime = degree((A_23)', W)
deg_A23_prime == 1 and 2 > deg_A23_prime
```

which directly verifies that a double root cannot occur when `deg A'=1`.
The repair is non-vacuous, preserves the 36-check count, and does not change
the mathematical note or its stated scope.

## First unsupported bridge and nonclaims

The first unsupported implication remains

```text
local ell=0/1 terminal passport
  => contradiction for the literal native RNS source
```

The review does not prove the native missing-incoming-mode/g-adic chain, the
immersed endpoint, q=5, or the global source bridge. The separate deep-jet
packet may be consumed independently; this review itself does not promote or
re-audit it. No polynomial Keller counterexample or JC2 conclusion follows.
