# Quartic [4,1,1]: R28 is adjustable after the R2/J2/membership prefix

25 September 2026. **Exact conditional narrowing** for the normalized
`d=4,h=2,k=5,lambda=1,kappa=-2` sample, separately at `a=0` and `a=2`.
The reviewed fixed-prefix R21--R28 obstruction remains correct for its frozen
`A2,B2,G2`. It does not extend to every second-layer choice: there is an
explicit family preserving R2, J2, H^P_6, and H^Q_18, and its free homogeneous
J2 direction can match R28 at `x=s-a=2` for any fixed A/B fiber values.
This leaves R21--R27 as the first unresolved fiber test; it does not show those
rows have a simultaneous solution.

## The admissible second-layer family

Write `x=s-a`, `F=x^2-1`, and let `C(s)` be any polynomial of degree at most
18. Starting from the reviewed prefix, set

```text
A2 = A2* + C(s),
B2 = B2* + (5/2) x^24 F^6 C(s),
G2 = G2* + (7/4) x^12 F^3 C(s) + theta x^24 F^6,
```

where `theta` is arbitrary. Here `A2*=28 x^12 F^4`,
`B2*=190 x^36 F^10`, and `G2*` is the polynomial in
`continuation-coupled-prefix-20260925/result.md`. These are polynomial
coefficient choices for both marked positions.

The corrected R2 solution at `lambda=1` gives
`delta B2=(k/h)(B0/A0) delta A2=(5/2)x^24 F^6 C`, so R2 is unchanged. The
J2 change from `C` is zero because

```text
12 A0' Y - 8 A0 Y' + 14 C' G0 - 6 C G0' = 0,
Y=(7/4)(G0/A0)C=(7/4)x^12 F^3 C.
```

Indeed `A0'/A0=16/x+8x/F`, `G0'/G0=28/x+14x/F`; substituting these
identities cancels the coefficient of `C`, while the coefficient of `C'`
also cancels. The extra direction `T=x^24 F^6` is homogeneous for J2:
`12 A0'T-8A0T'=0`. Thus J2 is unchanged for every `theta`.

The two membership rows change by

```text
delta H^P_6 = u^18 C(1/u),
delta H^Q_18 = (5/2)u^54 ((1/u-a)^2-1)^6 (1/u-a)^24 C(1/u).
```

Both are polynomials: their possible pole orders are bounded by `deg C<=18`
and `deg delta B2<=36+18=54`, respectively. Hence the already verified
membership rows remain polynomial at both `a=0` and `a=2`.

## Coupling to R28 at both marked positions

At `x=2`, for `a=0` evaluate at `s=2`, and for `a=2` evaluate at `s=4`.
The normalized leading values are the same in both cases:

```text
c=G0/B0^2=1/(2^52*3^13),
T/B0^2=1/(2^56*3^14)=c/48,
delta=A2/A0-A2*/A0=C(a+2)/A0(a+2).
```

Therefore

```text
G2/B0^2 = c*(3679/192 + (7/4)delta + theta/48).
```

Let `r28=[z^28](g^2-f^5)` for the chosen fiber values
`f=A/A0`, `g=B/B0`. The R28 equation is `r28=G2/B0^2`; it has the unique
solution

```text
theta = 48*(r28/c - 3679/192 - (7/4)delta).
```

The coefficient of `theta` is nonzero at both fibers. This adjustment changes
neither A nor B, so it cannot change R21--R27; it also preserves J2. R26 and
R27 still impose the fixed G0 and G1 targets. The conclusion is conditional:
if a fiber choice satisfies R21--R27, it can always be extended one more row
through R28 within this family.

## Evidence, limits, and next test

`verify_adjustable_family.py` checks the R2 and J2 identities symbolically over
the rationals with general coefficients of `C`, verifies polynomiality of both
membership changes for `a=0,2`, and checks the nonzero R28 adjustment slope.

This does not construct values satisfying R21--R27, prove a full coefficient
array, solve the endpoints, or exclude the quartic profile. It does not weaken
the fixed-prefix R21--R28 unit-ideal result; it shows only that its R28 target
cannot be reused after freeing `A2` and the homogeneous J2 parameter. Next,
test R21--R27 with the now-variable `f2` and all seven fiber variables, retaining
the fixed R26/R27 targets. Any source-admission or W16 conclusion remains open.
