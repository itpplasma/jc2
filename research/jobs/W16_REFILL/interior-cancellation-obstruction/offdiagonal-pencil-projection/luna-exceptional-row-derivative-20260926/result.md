# First differentiated exceptional-row constraints

26 September 2026. Consumer `W16_SCOPE_ASSEMBLY`. This is a further
necessary restriction on the same actual coefficient arrays. It does not
settle the saturated exceptional fibre or produce an empty collision fibre.

Keep `a=alpha*rho^m0`, `b=beta*rho^n0`, `m=d*m0`, `n=d*n0`, and let
`c0` be a root of `rho` of multiplicity `e`. Write
`A=A_(m-1)` and `B=B_(n-1)`. The exact row is

```text
R=(n-1)a'B + n b A' - m a B' -(m-1)b'A = 0.
```

It is a polynomial identity in `c`, so `R'(c0)=0` also holds. In the
asymmetric simple-order case `m0*e=1<n0*e`, necessarily `m0=e=1`;
`a` has a simple zero and `b` has order `n0>1`. The undifferentiated row
gives `B(c0)=0`. Substitution of these facts in the differentiated row
gives the exact further constraint

```text
(n-m-1) a'(c0) B'(c0) - (m-1)b''(c0) A(c0) = 0.       (1)
```

If `n0>2`, then `b''(c0)=0` and `n-m-1=d(n0-1)-1` is nonzero;
therefore `B'(c0)=0`. Thus the actual coefficient `B_(n-1)` vanishes
to order at least two at `c0`. If `n0=2`, (1) reads
`(d-1)(a'B'-b''A)(c0)=0`; it is automatic for `d=1` and a genuine
relation for `d>1`.

Symmetrically, if `n0*e=1<m0*e`, then `n0=e=1`, `A(c0)=0`, and
differentiation yields

```text
(n-m+1) b'(c0) A'(c0) + (n-1)a''(c0) B(c0) = 0.     (2)
```

If `m0>2`, then `a''(c0)=0` and `n-m+1=1-d(m0-1)` is nonzero,
so `A'(c0)=0`: the actual `A_(m-1)` has order at least two. If
`m0=2`, (2) is automatic for `d=1` and otherwise relates `A'` to
`a''B`.

These are constraints on the actual arrays and can be applied before
testing exceptional endpoint branches. They constrain only one coefficient
and its first derivative. They do not control all coefficient rows, do not
rule out simultaneous escape, and do not establish rank zero or an empty
fibre. No implication from generic properness, immersion, or a finite
collision search to injectivity is made. Next falsifier remains the full
saturated closure over each root of `rho`, retaining all source/target
infinity and root-of-unity branches.
