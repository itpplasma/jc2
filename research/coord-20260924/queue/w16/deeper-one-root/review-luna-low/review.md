# Independent review: W16 first power-cancellation reduction

**Verdict: PASS, conditional algebraic reduction.** The frozen result is correct in its stated coefficient scope. It establishes a useful normal form for the equality prefix and identifies the first possible loss coefficient. It proves neither existence nor impossibility of a full coefficient system.

## Freeze and scope

The working HEAD is the frozen base `9cb0cf676775211a0059017a3c33ab6022ecb489`. I checked every SHA-256 listed under `inputs` in `freeze.json`; each matches. The result digest is `2a453a9565b9e207150efb49e0a3f4559c47134f90091d7956d3bfe91fedf035`, and the candidate patch digest is `8572a5e7457b1ae72e52f6aa2bebcf5eed5084b051ce2e47e8583db231349bc3`; both match the freeze. The patch declares only the additive `result.md` output.

The required context query reports `W16_EQUALITY_LOWER_MEMBERSHIP_FRAGMENT` as `INDEPENDENT-PASS-WITH-SCOPE`, with terminal-keyform and positive one-root dependencies also marked `INDEPENDENT-PASS-WITH-SCOPE`. Those labels do not remove the packet's explicit author-level/conditional status. This review audits the new coefficient reduction, not chart admission, the one-root lemma, or a full Keller-source claim.

## Algebra checks

Set `z=t^{-1}`. Since `p=dh`, `q=dk`, `L=hk-h-k`, and `w=dL+1`,

`qh=pk=dhk = d(h+k)-1 + w = p+q-1+w`.

Therefore `Q^h-lambda P^k=t^w G` is exactly `B^h-lambda A^k=z^N G`, `N=p+q-1`. The exponent and sign in (1) are correct.

The constant coefficient cancels because `b_0^h=beta^h r^(hk)=lambda alpha^k r^(hk)=lambda a_0^k`. At order one the coefficient is

`h b_0^(h-1)b_1 - lambda k a_0^(k-1)a_1 = 0`.

Dividing in `C(s)` by the nonzero constants gives `b_1/b_0=(k/h)(a_1/a_0)`, hence the displayed formula (2). Its divisibility/order consequence is valid when the indicated coefficients are nonzero; it yields no contradiction by itself.

For the prefix, `A/a_0` has constant term 1 and hence a unique `h`th root `R` with constant 1 in the characteristic-zero truncated ring `C(s)[[z]]/(z^N)`. From the defining identity below order `N` and `b_0^h=lambda a_0^k`, `(B/b_0)^h=(A/a_0)^k=R^(hk)`. Both `B/b_0` and `R^k` have constant 1; uniqueness of the unit `h`th root gives `B/b_0=R^k`. Thus (3) exists and is unique as claimed, including the vacuous prefix if `N=1` (in the stated `h,k>=2`, `N>1`).

At order `N`, the right side `z^N G` contributes exactly `g_0=gamma`, so (4) is correct. Expanding the two powers gives the stated finite convolution, with out-of-range coefficients zero. In fact `N>p,q` under the stated `d>=1`, `h,k>=2`, so the order-`N` coefficient is built from available tails but does not introduce an `a_N` or `b_N` term. The result appropriately leaves solvability open.

For membership, substitute `s=1/u` and `t=u^3c-u^2` into `F=sum_i f_i(s)t^i`. The coefficient of `c^j` is precisely `sum_{i=j}^D (-1)^(i-j) binom(i,j) u^(2i+j) f_i(1/u)`. It must be in `C[u]` for every `j`, which proves the ascending formula. Reindexing `i=D-m`, `j=D-r` gives the descending formula and exponent `3D-r-2m`; the all-row formula is exact. The asserted separate bounds for `a_1,b_1` in this particular positive-one-root case are compatible with the row: `deg(a_0)=hM<p` and `deg(b_0)=kM<q`, so the earlier row's `a_0,b_0` terms have no negative powers and cannot cancel negative powers from `a_1,b_1`.

The brief evaluated-next-Jacobian statement is also consistent with the supplied all-order identities: at `s=s_0`, the left side of each order-one identity vanishes since `hM,kM,ML+1>=2`; the right side forces `b_1(s_0)=0` only for `h=2`, and `a_1(s_0)=0` only for `k=2`. These are consequences conditional on those identities, not additional full-system compatibility.

## Limits

No bad equation was found, so there is no invalid bridge requiring a suffix repair. The coefficient statements are correct conditional on the frozen equality-v2 and lower-membership fragment premises. No compatibility of (3), (4), all Jacobian rows, and all membership rows is established; the result explicitly leaves that system unresolved. Applicability to an actual source pair, admission of the selected chart, transfer beyond this chart, and unrestricted JC2 remain unproved. The reduction's novelty is a coefficient-level common-power normal form plus the explicit first-loss equation; it is not a new full-source obstruction or theorem.
