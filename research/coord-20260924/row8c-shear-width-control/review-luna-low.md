# Independent Luna review: conditional split-source shear and width

**Disposition:** INDEPENDENT-PASS-WITH-SCOPE for the conditional orbit-control theorem stated in Sections 1–6 of `proof.md`. No first invalid bridge found within its assumptions. This is not a proof that the assumed split Keller source exists, and it supplies no uniform width bound on a reduced-coordinate representative.

## Frozen input and verification

I checked the frozen base `22ab5f66124dcb48d133a94acf256a33e9284522` exists. The SHA-256 of `candidate.patch` is `2b1215ab5b66f6495878c771623ece45e2e9937b9c7a25fe151d870a486b1737`, matching `freeze.json`; the recorded hashes of the proof, checker, results JSON, and six cited source/review files also match. The checker exits zero when rerun under `timeout 120`.

The checker is calibration only: its support example is not a Keller pair, and its completed polynomial automorphism is not claimed to satisfy the split hypotheses. Neither those finite symbolic checks nor the stored JSON establish the general identities; the proof must stand on the algebra below. The review is scoped to the exact frozen files and the conditional claim.

## Decisive algebra

For `sigma_N(x,y)=(x+y^N,y)`, the inverse is `(x-y^N,y)` and its Jacobian is one. Therefore composition preserves polynomiality and the constant Keller Jacobian. It is an isomorphism of source planes over the same target map, so it induces the corresponding function-field isomorphism and transports the integral closure/finite target normalizer and its missing divisorial valuations. The marking is not merely relabeled: the explicit chart calculation below identifies the two selected valuations and their residue parameters.

Writing `t=xy`, `B=x^3y^2`, old coordinates pulled back by the shear obey

` t'=t(1+epsilon),  B'=B(1+epsilon)^3,  epsilon=t^(3N+2)/B^(N+1). `

This follows directly from `x=B/t^2`, `y=t^3/B`. Near the finite nonzero `B` points of `D0`, the map is regular and invertible and is the identity on `D0` (including `B` and the leading normal parameter `t`). Hence the centre `B=1` is fixed. In the `E` chart `B=1+ts`, `t'-t=O(t^(L+1))` and `s'-s=O(t^(L-1))`, where `L=3N+2`. For `M_i: s=i+tw`, `i=0,1`, this gives `w'-w=O(t^(L-2))=O(t^(3N))` and `t'/t` has residue one. Thus both first exceptional divisors are fixed pointwise with the same actual `w`; the two output restrictions and their valuations are preserved. The inverse shear has the same property. This also verifies the sign/direction caveat in Section 5: under the normalizer identification from new to old coordinates, new `xy` is old `xy-y^(N+1)`; old coordinates pulled back to new are instead given by the plus sign above. At either selected prime, `v(t)=1` and `v(y)=3`, so the subtracted term has strictly larger valuation and does not change that prime's signed `xy` valuation. Other primes need not retain their signs.

The finite-jet statements follow from the actual chart differences, not from a leading-face argument. If `H=t^r T` is regular at `D0`, then the transformed difference has order at least `L-r`; at `E` a pole of order `p` gives difference order at least `L-1-p`; on either `M_i` the outputs are regular and the difference has order at least `L-2`. Each fixed finite collection of requested orders is therefore preserved once `N` is large enough. Exact leading coefficients/pole orders and the named restrictions are preserved by the residue identities.

For the entire width formula, write `T=\sum_{i=0}^m x^i p_i(y)`, `p_m\ne0`, `D=deg_y T`, and `d_m=deg p_m`. Every monomial `x^i y^j` becomes terms with diagonal exponent

` k-[N(i-k)+j]=(i-j)-(N+1)(i-k). `

The unchanged `k=i` terms retain the original maximum `n_+(T)` and no `k<i` term can exceed its own originating exponent, hence cannot exceed the old global maximum. The minimum is attained on `x=0`: for `N>D`, the unique largest `y` degree there is `Nm+d_m`, contributed by `x^m p_m`; every `k>0` term has exponent strictly greater than its originating `k=0` term. Thus

` n_+(T\circ sigma_N)=n_+(T),  n_-(T\circ sigma_N)=-Nm-d_m, `

and `W(T\circ sigma_N)=n_+(T)+Nm+d_m`. This handles cancellations: the top axis degree is unique and nonzero, while all lower expansion terms are bounded by their originating diagonal exponent. Since both split outputs have a positive `E` pole, neither is a polynomial in `y` alone, so each has `m>0`; their widths tend to infinity. Also `deg (T\circ sigma_N)(x,0)=deg T(x,0)` and `deg (T\circ sigma_N)(0,y)=Nm+d_m`, so capacity stabilizes exactly at `n_+(T)-deg T(x,0)`, consistent with `W-A`; it is not asserted to increase.

## Scope and limitations

The two actual split primes consume the reviewed capacity contribution four, so the preserved source retains the stated `C(P)>=4` conclusion from the cited CAP result. This review uses that result only under its actual-source and complete active-projection hypotheses; it does not infer CAP from the support-only calibration.

The theorem is a conditional obstruction to deriving a finite width cap in arbitrary marked source coordinates, even with any fixed finite jets in the named charts. It preserves the full polynomial mate and `J` *if* the initial actual Keller source exists. The checker does not produce such a source: the explicit split support pair is correctly identified as support-only, and the separate automorphism only checks the full-J composition mechanism. Accordingly the result does not refute a theorem after a separately justified source-coordinate reduction, does not establish a minimum-width representative satisfies any numerical cap, and does not imply the hypothetical carrier is nonempty.
