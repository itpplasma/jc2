# Independent Luna review: quartic adjustable R28 family

25 September 2026. **Disposition: PASS WITH SCOPE.** The displayed family
preserves the corrected R2 equation, the indexed J2 equation, and polynomiality
of the two stated membership rows for both marked positions. At each selected
fiber `x=s-a=2`, its homogeneous `theta` direction has nonzero slope in R28,
so it can match the R28 target for any fixed A/B fiber values. This does not
solve R21--R27 or produce a full coefficient array.

## Independent algebra check

Write `F=x^2-1`. In this sample `B0/A0=x^24 F^6` and `G0/A0=x^12 F^3`.
The corrected R2 formula at `lambda=1` is

```text
B2=(5/2)(B0/A0)A2 + (B0/(2x^4))*(binom(5,2)*8^2-binom(2,2)*20^2).
```

The scalar correction is `120 B0/x^4`; with `A2*=28 A0/x^4` this gives
`B2*=190 B0/x^4`. Thus the proposed `delta B2=(5/2)(B0/A0)C` is exactly
the homogeneous variation allowed by corrected R2. No erroneous general-`lambda`
formula is used; the correction is valid here at `lambda=1`.

For J2, let `Y=(7/4)(G0/A0)C`. Its full variation is

```text
12 A0'Y - 8 A0Y' + 14 C'G0 - 6 CG0'.
```

The `C'` coefficient is `-8*(7/4)+14=0`. Using
`A0'/A0=16/x+8x/F` and `G0'/G0=28/x+14x/F`, the `C` coefficient also
vanishes. The extra direction `T=x^24F^6` satisfies
`T'/T=(3/2)A0'/A0`, hence `12 A0'T-8A0T'=0`; arbitrary `theta` therefore
preserves J2. The base `G2*` satisfies J2 by the previously reviewed prefix.

The membership changes are exactly
`delta H^P_6=u^18 C(1/u)` and
`delta H^Q_18=(5/2)u^54((1/u-a)^2-1)^6(1/u-a)^24 C(1/u)`.
The first has no negative powers when `deg C<=18`; the second has none because
the other factors have total degree `36`, so the product degree is at most
`54`. The exact verifier confirms both complete rows are polynomials for
`a=0,2`.

At either requested fiber, `s=a+2`, the normalized values depend only on
`x=2`. Direct rational evaluation gives
`c=G0/B0^2=1/(2^52*3^13)`,
`G2*/B0^2=c*(3679/192)`, and `T/B0^2=c/48`. With
`delta=C(a+2)/A0(a+2)`, the perturbed coefficient is therefore

```text
G2/B0^2 = c*(3679/192 + (7/4)delta + theta/48).
```

The common-power convention is `g^2-f^5=z^26 G/B0^2`, so R28 requires
`[z^28](g^2-f^5)=G2/B0^2` with this sign. For fixed A/B fiber values, its
left side and `delta` are fixed, and the unique choice

```text
theta=48*([z^28](g^2-f^5)/c - 3679/192 - (7/4)delta)
```

matches R28. The slope `c/48` is nonzero at both `(a,s)=(0,2)` and `(2,4)`.
Changing `theta` leaves A and B unchanged, so this argument does not imply
anything about whether R21--R27 are jointly solvable.

## Verification, frozen inputs, and scope

Ran `python3 .../verify_adjustable_family.py`; it exited 0 (about 15 seconds)
and reported R2=J2=0, polynomial membership rows, and slope `c/48` at both
marked positions. Its 19 independent coefficients for C are exact symbolic
indeterminates over Q, and its mutated `11/4` J2 coefficient is rejected.
Every input and artifact SHA-256 listed in `freeze.json` matches. The frozen
base commit exists and is the current HEAD. Reconstructing the two sorted
new-file diffs with the stated `git diff --no-index --binary` convention gives
the frozen patch digest
`17cc48f14b058d351a514da3bef27bcb27e909fa9f8b11d033c5dbe294d2b5dc`
(7,618 bytes).

The earlier R21--R28 unit-ideal result remains correct for its frozen
`A2,B2,G2` assignment. The present family changes the second-layer choice and
shows why that fixed-assignment result cannot be extended to every R28 target.
The first unresolved question is R21--R27 with the variable second-layer
choice and fixed R26/R27 targets. Endpoints, remaining rows, source admission,
W16, and JC2 remain open.
