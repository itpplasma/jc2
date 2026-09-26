# Independent proof audit (Luna Low)

**VERDICT: PASS** for the precise explicit-family claim in the frozen packet. The construction satisfies the stated low rows and admits a same-array polynomial prefix through R4. For every n>=2, its forced R5 coefficient has poles at both marked roots, regardless of polynomial A2,A3,A4,A5. This does not exclude other residual first jets or establish any full-array/source/JC2 conclusion.

## Reviewed scope

Characteristic zero; n is any integer >=2; a,b are distinct complex numbers; the normalized constants are alpha=beta=gamma=lambda=1 and kappa=-2n. I checked the exact A1 orders and P cap, the forced minimal A2 coefficients and P/Q membership caps, same-array R2/J1/J2 formulas and polynomiality, the R3/R4 prefix, the full degree-five partition valuation comparison, root/pole coverage, and frozen evidence provenance.

## Provenance and replay

- Pinned base: `6e4f0fe925b8df5bccea5e9601a4ccfc3a7354af`.
- Candidate patch SHA-256: `fcf4a1ab67c6579378cd2c8ef6d5843da753608acbd84fc708e6e12741537319`.
- All 16 frozen input hashes and all 3 artifact hashes match the base/current packet.
- In a detached temporary worktree at the pinned base, the patch applied cleanly. The replayed `result.md` and `verify_residual_r5.py` hashes matched the freeze exactly. The verifier passed: `PASS exact n=2 sample: (5, 12, -5)`.
- Existing unrelated worktree edits were preserved; only this adjacent review directory was created.

The result prose says the verifier checks samples n=2,3,4, while the frozen script's `__main__` calls only `check()` at its default n=2. The freeze verification string also describes only n=2. This is a nonblocking description mismatch: no all-n conclusion is inferred from samples, and the all-n claims below follow from the displayed algebra and valuations.

## Audit in dependency order

1. **A1, exact root orders, and caps.** Put `t=s-m` and `d=(b-a)/2`. Then `(s-a)(s-b)=t^2-d^2`, so
   `A1=p(t^2-d^2)^N t^ell`, where `p=4n`, `N=ceil(9n/4)`, and `ell=12n-2-2N`. Distinct roots give `d!=0`, hence the order at each root is exactly N. Also `ell>=0` (indeed `ell>=12n-2-2(9n/4+3/4)=15n/2-7/2>0` for n>=2), so the degree is exactly `2N+ell=12n-2` and the leading coefficient is p. Since `H=t^ell` is nonzero at both roots, the exact cap and exact orders claimed hold. `N>=M=ceil((3n-3)/2)` follows immediately from `9n/4 >= (3n-3)/2`.

2. **A2 and both H caps.** In `K_P=s^4 A2-(p-1)s^2 A1+p(p-1)A0/2`, canceling degrees `12n` and `12n-1` forces respectively `[s^(12n-4)]A2=p(p-1)/2` and `[s^(12n-5)]A2=(p-1)c1+3np(p-1)S`, using the top two coefficients of `R^(2n)` and `A1`. These are the minimal (and uniquely forced) top coefficients needed for `deg K_P<=12n-2=3p-2`.

   For the Q row, the displayed expansions give the degree-`3q` coefficient of `K_Q` as `5n(10n-1)-q(q-1)/2=0`, since `q=10n`. At degree `3q-1`, substitution gives
   `5(10n-1)(c1-6n^2S)/2 - 5(10n-1)(c1-36n^2S)/2 - 75n^2(10n-1)S=0`.
   Thus `deg K_Q<=3q-2`. These are exact cancellations; lower terms cannot exceed the caps. The formulas respect one common A/B array.

3. **Same-array rows and J2 polynomiality.** From `B/B0=(1+A1/A0 z+A2/A0 z^2+...)^(5/2)`, the first two coefficients are exactly `B1=(5/2)R^(3n)A1` and `B2=(5/2)R^(3n)A2+(15/8)R^n A1^2`. The supplied `G1` uses the same A1 and solves J1 by the cited exact ODE for Z. Substitution of the displayed G2 into the indexed J2 row follows from the exact-derivative identity in the hashed J2-transfer premise; the A2 term contributes the polynomial `(w/(4n))R^(n+1)A2`. At each marked root the first G2 summand has order `3n+3+N-2>0`; the second has order `3-3n+2N`, which is nonnegative for `N=ceil(9n/4)` and n>=2. Thus G2 is polynomial. (The derivative identity establishes the row; the order check establishes regularity.)

4. **R3 and R4.** `D=14n-2>5`, so R1 through R5 are the unshifted coefficients of `B/B0=(A/A0)^(5/2)`; the G array has not entered. Choose A3=A4=0 for the claimed prefix. At a root, `ord(A0)=6n`, `ord(B0)=15n`, `ord(x1)=N-6n`, and for polynomial Ai, `ord(xi)>=-6n` when i>=2. The R3 coefficient is `(5/2)x3+(15/4)x1x2+(5/16)x1^3`; after multiplication by B0, the nonzero terms have orders at least `9n+N` and `3N-3n`, both nonnegative. For R4 the terms are `(5/2)x4+(15/4)x1x3+(15/8)x2^2+(15/16)x1^2x2-(5/128)x1^4`. With x3=x4=0, the remaining orders after multiplication by B0 are `3n`, `2N-3n`, and `4N-9n`, all nonnegative. Away from a,b all denominators A0 are units, so the coefficients are polynomials globally. The general potential R4 terms are also regular for any polynomial A3,A4 under N>=ceil(9n/4); existence of the prefix already follows from the explicit zero choice.

5. **All R5 partitions and strict gaps.** The degree-five partitions are `5`, `4+1`, `3+2`, `3+1+1`, `2+2+1`, `2+1+1+1`, and `1+1+1+1+1`. The last contributes `(3/256)x1^5`, with exact order after multiplication by B0 equal to `5N-15n`. Relative to this term, lower bounds for the other six terms are separated by the following positive gaps:

   - `x1^3 x2`: `6n-2N>0`;
   - `x1 x2^2`: `12n-4N>0`;
   - `x1^2 x3`: `12n-3N>0`;
   - `x2 x3`: `18n-5N>0`;
   - `x1 x4`: `18n-4N>0`;
   - `x5`: `24n-5N>0`.

   Each strict inequality follows from `N=ceil(9n/4)<3n` for every n>=2. Hence `x1^5` is the unique term of lowest valuation; its nonzero coefficient cannot cancel. Its order is negative because `N<3n`, so R5 forces a pole for all polynomial choices A2 through A5. At each of a,b, A1 has exact order N and its leading coefficient is nonzero (`p`, the other-root factor, and `(r-m)^ell` are all nonzero); A0 has exact order 6n. Thus the same exact pole occurs at both marked roots. Every coefficient of the formal binomial series has possible finite poles only at zeros of A0, namely a,b. These two poles therefore exhaust the finite-pole locus; no other finite place is being assumed away. For n=2, N=5 and the pole order is 5, consistent with the exact verifier.

## First bad bridge

None in the stated scope. The only all-n obstruction is the unique lowest-valuation `x1^5` term at R5, and its strictness uses `N<3n`, valid for all integers n>=2.

## Conditional suffix that survives

The explicit A1, A2, B1, B2, G1, G2 and the stated membership caps form the claimed low-layer same-array solution. It extends through R4 with polynomial B3,B4. The R5 contradiction is unconditional in polynomial A2,A3,A4,A5 once that A1 is fixed.

## Unnecessary dependencies

The R5 obstruction itself uses only the exact orders of A0,A1 at the two roots and polynomiality of later Ai, plus the unshifted power recurrence. The particular H choice and J2 construction are needed to exhibit a low-layer survivor, but not to derive the R5 pole.

## Non-claims

No universal exclusion of other residual A1, no classification of endpoints/lower membership rows, no full power/Jacobian/membership array, and no source admission, W16, or JC2 conclusion.

## Reopening condition

Reopen if the coefficient-array equations or coefficient-field/polynomiality hypotheses change, or if an argument claims this fixed-family pole extends to all residual first jets. A proof of any such universalization must separately control A1 valuations not equal to this constructed N at both roots.
