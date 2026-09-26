# Endpoint-stratum constraints for the exact bracket rows

26 September 2026. Scoped exact narrowing for `POISSON/native-bracket-structure/parameter-strata`.

Use the exact system (3)–(4) in `research/lane-depth/POISSON/native-candidate-admission/three-way-mixing/result.md`, with `H=lambda*T*w^2`, `lambda != 0`, and `L=c*(w-3/4)^2+d`. Suppose a polynomial mate has finite Laurent support and let `m=min{j:g_j != 0}` and `n=max{j:g_j != 0}`. These endpoint arguments do not divide by `a,b,c,d` or truncate the row system.

At row `ell=m-1`, the only potentially nonzero summand in (4) is the negative-layer term. Thus

```text
-2 H g'_m - m H' g_m = 0.
```

Since `H` is a nonzero polynomial, every nonzero solution in `C(w)` is `g_m=C H^(-m/2)` (differentiate `g_m H^(m/2)`). For `m>0` this is not a polynomial: `H` has zeros, so a negative power has poles. For `m<0`, polynomiality requires `-m/2` to be an integer: the zero of `T=w(w-1)` at `w=0` has order one, so a half-integral power cannot be rational. Therefore any negative minimum is exactly `m=-2k`, `k>=1`, and then `g_m=C H^k`; this automatically satisfies the native divisibility `T^k | g_m`. The remaining endpoint possibility is `m=0`, where the equation says `g_0` is constant. This is a necessary condition on every finite-support solution of the full system.

At row `ell=n+3`, only the positive `L`-layer endpoint remains, giving

```text
2 L g'_n - n L' g_n = 0.
```

If `L` is nonzero, its rational solutions are `g_n=C L^(n/2)`. This yields the following exhaustive coefficient strata, retaining degenerate profile cases:

* `c=0,d!=0`: `L` is a nonzero constant; the row forces `g_n` constant, and native divisibility then forces `n>=0`.
* `c!=0,d=0`: `L=c*(w-3/4)^2`; polynomiality forces `n>=0`, and then `g_n=C*(w-3/4)^n` (up to a nonzero scalar).
* `c!=0,d!=0`: `L` has two distinct simple roots over `C`; polynomiality forces `n` to be a nonnegative even integer, and `g_n=C*L^(n/2)`.
* `c=d=0`: the `L` endpoint vanishes. The next endpoint row is `ell=n+2`, and if `K!=0` it gives `K*g'_n - n*K' g_n=0`, hence `g_n=C*K^n`. Thus if `a!=0,b=0`, polynomiality forces `n>=0` with no parity restriction; if `a!=0,b!=0`, the two simple roots force `n` to be a nonnegative even integer; if `a=0,b!=0`, it forces `g_n` constant, and native divisibility then forces `n>=0`. If `a=b=0`, both positive endpoints vanish and this endpoint method yields no upper restriction. This lower-layer boundary is outside the displayed ansatz's nonzero-L locus, but cannot be silently discarded in a coefficient-space closure.

For the displayed ansatz, `L != 0`; hence `n>=0`. Combining this with the `H` endpoint, a mate is either supported from minimum `0` with constant `g_0`, or has a negative minimum `-2k` with bottom coefficient proportional to `H^k`, and in both cases its top degree is restricted by the exact `L` stratum above. This is a necessary endpoint classification only; it does not solve the intervening rows or establish existence/nonexistence of a nonzero constant bracket.

**First unresolved bridge:** use the interior rows to connect the forced bottom and top coefficients and force or contradict `kappa!=0`, while retaining the sub-strata `c=0`, `d=0`, and `cd!=0`. An argument that assumes `c,d` invertible is insufficient on these strata. No claim is made for an infinite Laurent mate (the native ring itself supplies finite support), for alternate ansätze, or for unrestricted Jacobian pairs.

Review provenance: source base commit `8d79d4c75b1371c08145689836c485408e20c8ab`; accompanying `freeze.json` records SHA-256 hashes of this result and its cited input.
