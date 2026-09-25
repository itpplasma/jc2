# Independent review: corrected J2 obstruction for the full R2 K-family

25 September 2026. **Verdict: PASS WITH SCOPE.** The frozen all-polynomial-
`K` obstruction is correct for the stated first-layer slice. Every polynomial
R2 completion in this family fails the corrected necessary J2 gate at both
marked roots, so no polynomial `G2` can satisfy J2 for any such completion.
This does not exclude other first-layer data or a whole quintic-simple profile.

## REVIEWED SCOPE

I reviewed only the fixed data

```text
rho=(s-2)^5(s-5), d=4, h=3, k=2, p=12, q=8, w=6,
A0=rho^6, B0=rho^4, G0=rho^3,
A1=12(s-2)^15(s-5)^3 s^16,
B1=(2/3)rho^(-2)A1,
G1=(w/p)rho^((w-p)/2)A1 + G0*Z,
Z=(2(s-2)+3)/(27(s-2)^4), kappa=-2.
```

The corrected J2 convention is the one in the reviewed correction packet:
its right side is `h(h-1)kappa B0^(h-2)B1`. I checked that correction and
its independent review, and the prior fixed-slice packet and review. No claim
here varies `A1`, `G1`, or any lower-layer datum.

## EVIDENCE

**Complete polynomial R2 family.** The row is
`3B0^2 B2 + 3B0 B1^2 - 2A0 A2 - A1^2=0`. Direct simplification gives
`A1^2/(6A0)=24s^32`, so `(A2,B2)=(24s^32,0)` is a particular solution.
Subtracting it leaves

```text
3 rho^8 delta(B2) - 2 rho^6 delta(A2)=0,
equivalently 3 rho^2 delta(B2)=2 delta(A2).
```

Thus with the unique arbitrary polynomial `K=(3/2)delta(B2)`, every
polynomial solution is
`A2=24s^32+rho^2 K`, `B2=(2/3)K`; substitution proves the converse.
This is the entire polynomial R2 family, before any optional top-cap
restriction.

**Exact change in the corrected residual.** In `F2_correct`, only the two
`A2` terms vary. With `w=6`, `p-2=10`, and `G0=rho^3`, their difference is

```text
6(rho^2 K)'rho^3 - 10rho^2 K(rho^3)'
= 6rho^4(rho K' - 3rho'K).
```

At a root of multiplicity `m`, for nonzero polynomial `K` of local order
`r>=0`, `ord(rho K')>=m+r-1` and `ord(rho'K)=m+r-1`. Hence
`ord(delta_K F2)>=5m+r-1`; if `K=0`, the variation is identically zero.
This includes constants (`r=0`): the lower bounds are at least 24 for
`m=5` at `s=2`, and at least 4 for `m=1` at `s=5`. Possible cancellation
inside the parenthesis only raises these orders.

For `K=0`, direct exact rational-polynomial expansion of the corrected
residual gives

```text
ord_(s=2) F2 = 14, leading coefficient -208735410585600;
ord_(s=5) F2 = 2,  leading coefficient 120271149091422557830810546875000.
```

I independently recomputed these two local coefficients. Since the `K`
variation starts after each leading term, both orders and leading coefficients
are unchanged for every polynomial `K`, including zero. The corrected gate
requires `ord_(s=2) F2 >= 5p/2-1=29` and
`ord_(s=5) F2 >= p/2-1=5`.

**No polynomial `G2` can satisfy J2 in this family.** Here `W=rho^2` and the
`G2` portion of J2 is
`-p A0 W (G2/W)'`. Thus J2 implies
`(G2/W)'=F2_correct/(p A0 W)`. At a root of multiplicity `m`, polynomial
`G2` makes `G2/W` have pole order at most `2m`, so its derivative has pole
order at most `2m+1`; meanwhile `A0W` vanishes to order `8m`. Necessarily
`ord(F2_correct)>=6m-1`, giving `(29,5)` at the two roots. The invariant
actual orders `(14,2)` violate both necessary bounds. Therefore no polynomial
value of `G2` works for any polynomial R2 `K` completion in this frozen
family. A later power-row choice of `G2` cannot alter this J2 failure.

The exact verifier completed successfully (exit 0, about 5 seconds), including
the inherited fixed-slice verifier. I separately checked the frozen base
commit, both candidate-artifact hashes, all 21 frozen input hashes, and the
`candidate.patch` digest: all 24 hashes match; `HEAD` equals the frozen base
commit `a2439b1f3295be1737734ebc637f3e85ab535f2e`.

## REVIEW OUTPUT

**FIRST BAD BRIDGE:** none within the stated fixed-slice all-`K` claim.

**REPLACEMENT ARGUMENT:** none needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** any array extending this same frozen
first layer and satisfying R2 would have polynomial `A2,B2` in the family
above; it cannot extend through corrected J2, regardless of its later forced
`G2` value.

**UNNECESSARY DEPENDENCIES:** no top-cap restriction is needed for the
all-`K` exclusion; such restrictions only shrink the R2 family. The root
obstruction itself uses the corrected J2 row and the frozen lower data.

**NON-CLAIMS:** no alternative `A1/G1`, other first-layer slice, endpoints,
remaining membership rows, whole-profile or source-level exclusion, chart
admission, W16, or JC2 conclusion.

**REOPENING CONDITION:** change the frozen first-layer data or the corrected
J2 hypotheses; do not reopen this R2 family without such a change.
