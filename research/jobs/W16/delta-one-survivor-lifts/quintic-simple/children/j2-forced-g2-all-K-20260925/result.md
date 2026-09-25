# Corrected J2 obstruction is invariant over the full R2 K-family

25 September 2026. **All-K strengthening of one fixed first-layer slice.**
This continuation preserves the fixed-slice packet and the independently
reviewed corrected-J2 gate byte-for-byte. It varies only the R2 free polynomial
while holding that slice's `A1`, `G1`, `A0`, `B0`, `G0`, `B1`, and `kappa`
fixed. The result excludes every polynomial `K` in that R2 family at J2; it
does not exclude other first-layer data or a whole quintic-simple profile.

## Frozen slice and complete polynomial R2 family

Keep

```text
rho=(s-2)^5(s-5),  d=4, h=3, k=2, p=12, q=8, w=6,
A0=rho^6, B0=rho^4, G0=rho^3,
A1=12(s-2)^15(s-5)^3 s^16,
B1=(2/3)rho^(-2)A1,
G1=(w/p)rho^((w-p)/2)A1 + G0*Z,
Z=(2(s-2)+3)/(27(s-2)^4), kappa=-2.
```

These are exactly the first-layer data of the reviewed fixed-slice packet;
both marked roots `a=2,b=5` remain present. The R2 row is

```text
3 B0^2 B2 + 3 B0 B1^2 - 2 A0 A2 - A1^2 = 0.
```

Since `A1^2/(6A0)=24s^32`, one particular solution is
`A2_particular=24s^32`, `B2_particular=0`. Subtracting it, every polynomial
solution of the homogeneous R2 row satisfies
`3 rho^2 delta(B2)=2 delta(A2)`. Hence, for a unique arbitrary polynomial
`K=(3/2)delta(B2)`, the entire family is

```text
A2 = 24s^32 + rho^2 K,
B2 = (2/3)K.
```

Conversely these expressions satisfy R2 identically for every polynomial K.
This parameterizes all polynomial R2 solutions with the frozen lower data;
any top-cap restrictions only select a subset of these K.

## K cannot change either corrected J2 root order

With the corrected right side
`h(h-1)kappa B0^(h-2)B1`, the residual is

```text
F2 = (w-1)A1'G1-(p-1)A1G1' + w A2'G0-(p-2)A2G0'
     - h(h-1)kappa B0^(h-2)B1.
```

Only the `A2` terms vary with K. Their exact difference from `K=0` is

```text
delta_K F2 = 6(rho^2 K)'rho^3 - 10 rho^2 K (rho^3)'
            = 6 rho^4 (rho K' - 3 rho' K).
```

At a root of `rho` of multiplicity `m`, let `r=ord(K)>=0` (with K=0
handled as zero variation). The polynomial valuation bounds give
`ord(rho K')>=m+r-1` and `ord(rho'K)=m+r-1`; therefore
`ord(delta_K F2)>=5m+r-1`. In particular,

```text
ord_(s=2)(delta_K F2) >= 24,   ord_(s=5)(delta_K F2) >= 4.
```

For `K=0`, direct exact rational-polynomial arithmetic gives

```text
ord_(s=2)(F2)=14, leading coefficient -208735410585600,
ord_(s=5)(F2)=2,  leading coefficient 120271149091422557830810546875000.
```

The K-variation starts strictly later at both roots, so these exact orders and
leading coefficients are unchanged for every polynomial K. Corrected J2
requires orders at least `5p/2-1=29` at `s=2` and `p/2-1=5` at `s=5`.
Thus every polynomial R2 completion in this frozen first-layer family fails
the necessary J2 gate at both marked roots. In particular, restricting K by
the already checked top caps cannot restore J2. The conclusion is a local
first-layer all-K obstruction; it does not assert a full power array, solve
the ordinary-t endpoints, cover alternative `A1/G1` data, or imply profile-
wide/source-level exclusion.

## Exact verifier and preserved inputs

`verify_all_k.py` reruns the reviewed fixed-slice verifier, verifies the R2
family with generic polynomial coefficients, checks the exact K-variation
identity, tests its two local lower-order bounds on generic Taylor jets, and
independently computes the K=0 valuations and leading coefficients. It uses
SymPy rational polynomial arithmetic. The prior fixed-slice and corrected-J2
files are inputs only and are not modified by this continuation. Fresh
independent review is needed before treating this strengthening as reviewed.
