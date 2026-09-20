# Independent Luna Max review — packet 06

## Verdict

`PASS WITH SCOPE` (two independent Luna Max audits; no repair required).

This review is frozen against `main@de8c65c5df230dc81cc3945ba87602624d8a0237`.
The audited note and checker are respectively

```text
06-simple-leakage-collision-resonance.md
  273aca17053f9b8e09788f267b5e943d66d18ee7d471df5d8e8ffbf67e679461
check_simple_leakage_collision_resonance.py
  ea196f5201138fb6aaea4798d6cd4819f9679d4d41bcf919fdb8ceeb92f9db45
```

The checker replay returned:

```text
28/28 exact checks PASS
scoped verdict: sharp terminal controls saturate the collision/Bézout budget; small-ratio filters agree
```

## Passed mathematical scope

The packet's local argument is sound at its stated terminal scope.

1. At a simple root of `g=gcd(A',B')`, the first leakage order `m` gives the
   weighted fibre scaling `epsilon=rho^m`, `W=rho^m X`, `t=rho^2 T`. The
   leading fibre equation has the required nonzero quadratic term, so the two
   local normalization sheets are exchanged by the analytic involution of the
   fibre.
2. The primitive calculation gives collision order `mN=2(Delta-1)-m`.
   Anti-invariance under the involution makes `N` odd, hence
   `m | (Delta-1)`, with `q=(Delta-1)/m` and `N=2q-1`.
3. The divided differences `S_A` and `S_B` are coprime because
   `C(A,B)=C(W)`. Their local intersection at the diagonal is
   `N-1=2(q-1)`, and affine Bézout gives
   `2(q-1) <= (r-1)(s-1)`.
4. The even-`Delta` parity filter and the listed small-ratio consequences
   follow. The terminal family
   `P=W^2+t^m` with the displayed primitive `Q` has
   `J=t^(mq-1)` and reaches the bound, so the terminal estimate is sharp.

Both reviewers checked the analytic branch/involution step, the nonzero
leading scaled integral, the field-generation-to-coprimality implication,
and the use of the local intersection in Bézout. No textual or checker repair
was needed. The checker is finite corroboration of the displayed family and
arithmetic filters, not a proof of the universal local theorem by itself.

## Boundary and first unsupported bridge

The result applies only to simple terminal roots. It does not cover multiple
ramification roots, the immersed `g=1` endpoint, odd-`Delta` endpoint
resonance, or the transfer from a terminal chart to an arbitrary literal RNS
source. In particular it does not exclude the surviving native `q=3`/`q=5`
passports. The first unsupported implication is therefore

```text
terminal simple-leakage collision/Bézout restriction
  -> universal native RNS exclusion.
```

No JC2 conclusion is claimed.
