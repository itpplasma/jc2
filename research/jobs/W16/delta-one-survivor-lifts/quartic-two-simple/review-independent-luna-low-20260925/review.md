# Independent review: `[4,1,1]` R2/J2 continuation

**Disposition: PASS WITH SCOPE.** The frozen coefficient reductions and stated first unresolved bridge are correct. This review establishes no array existence or exclusion, and does not infer a full array or W16 conclusion.

## Frozen inputs and provenance

The checkout `HEAD` is the stipulated base `6e35546e9a7f8ddf790db44a454f2db52398d515`. SHA-256 recomputation agrees with the frozen result (`a31d9be0…ba47016b`), verifier (`974633cb…357dac74e`), first-layer parent (`a3996dda…779073b`), and strict-membership source conventions (`7c80b827…c27ccc39`). The continuation freeze file hashes to `5b521724…2e2974b`.

The independent inputs were the parent first-layer result and `strict-delta-one/strict-membership/result.md`, especially its complete full-J expansion. The repository has unrelated dirty and untracked files; none were used as inputs or changed by this review. The candidate and verifier are untracked relative to the frozen base, but their content hashes are recorded in the freeze and were reproduced. No patch was needed to identify the reviewed bytes; the reproducibility anchor is exact base commit plus these SHA-256 hashes.

## Reconstruction

1. For even `d>=4`, coprime `h,k>=2`, set `p=dh`, `q=dk`, `L=hk-h-k`, `w=dL+2`. Coprimality and `h,k>=2` imply `L>=1` and odd (since `hk-h-k` is odd when one of `h,k` is even and the other odd; coprime excludes both even). Thus `p,q,w` are even and `w>=6`. The displayed `A0,B0,G0` are polynomials. With `A1=pA0/x²`, `B1=qB0/x²`, the R1 row cancels using `lambda A0^k=B0^h`. Since `A0'/A0=2p/x+p*x/(x²-delta²)`, and similarly for `G0`, the logarithmic combination in J1 reduces to `Z=G1/G0-(w/p)A1/A0`; the specified `G1` gives `Z=eta/(2 sigma delta² x³)`, which satisfies `2SZ'+S'Z=eta`. Poles of the corrections are absorbed by the central-root orders; the simple roots are not poles. The top marked rows retain `s` and have the claimed degree caps from their behavior at infinity. No coordinate replacement in membership is made.

2. Since `D=d(h+k)-2>=18`, the `z²` coefficient of `z^D G` is zero. Direct binomial expansion yields the stated R2 equation. Substituting `B1/B0=q/x²`, `A1/A0=p/x²`, and `lambda A0^k=B0^h`, solving for `B2` gives
   `B2=(k/h)(B0/A0)A2 + B0/(h x^4)(lambda*C(k,2)*p²-C(h,2)*q²)`.
   Its polynomiality is a constraint on the same polynomial `A2` and need not hold automatically.

3. From the source convention, `J_m` is the sum over `i+j=m` with coefficients `(w-j)A_i'G_j-(p-i)A_iG_j'`. At `m=2`, this gives endpoint weights `(w-2)` for `A0'G2` and `(p-2)` for `A2G0'`, the middle weights `(w-1)` and `(p-1)`, and the right side `h*kappa*(h-1)B0^(h-2)B1`. These match the continuation exactly. In particular the output-degree index, not the input coefficient index alone, determines the differentiated opposite factor’s weight.

4. In the full relation `B^h-lambda*A^k=z^D G`, `G2` is the coefficient of `z^(D+2)` in the left side. Here `D+2=d(h+k)>p,q`; computing it uses higher finite-array entries of `A,B`. It is therefore not a free correction that can be selected independently to solve J2.

5. Scope is stated accurately: the result gives coefficient formulas, a first-layer continuation, and the next unresolved coupled system. It does not solve R2/J2 with the lower membership rows, endpoints, or remaining full-array equations; it does not establish an exact pair, exclusion, source admission, promotion, or W16/JC2 conclusion.

## Verifier assessment

`python3 research/jobs/W16/delta-one-survivor-lifts/quartic-two-simple/continuation-r2-j2-20260925/verify_r2_j2.py` passes within the time limit. The script exactly extracts generic R2/J2 rows with SymPy and compares their formal expansions to the displayed formulas. It repeats the same identity at four substituted exponent labels; the exponents do not enter the polynomial identities, and it does not substitute the quartic-profile formulas for `A1,B1`, test polynomiality, or evaluate membership. It is useful as a coefficient-extraction check, but is not an independent behavioral oracle for existence/elimination. My review independently derives those formulas from the frozen full-J convention and binomial expansion.

The reviewed mathematics has no first defect within its stated scope. The remaining proof bridge is the same-array elimination coupling R2/J2, `H^P_(p-2)`, `H^Q_(q-2)`, the full-power row determining G2, and subsequent rows/endpoints, with `a=0` and `a!=0` retained separately.
