# Independent review: same-source ODE content-root exclusion

**VERDICT: REPAIR.** Both one-output-zero fibre arguments are correct with the full power identity and the exact Jacobian. The corrected `Q(a,t)=0` row is `-P_t Q_s=kappa`, with no `lambda`. The conclusion holds for the frozen scope, but the displayed justification of `w>h,k` needs one additional inequality argument; `w>=5` alone does not imply it. The replacement proof below uses only the already stated hypotheses.

## Freeze and scope

The frozen base `1fa6ef28b36d8865b7d04ead0531b732a6ef8cbc` equals `HEAD` and exists. The result and `candidate.patch` hashes match the freeze. Each of the five frozen input hashes matches both its worktree file and the blob at the frozen base. The scoped patch hash also matches the binary staged diff from that base restricted to `result.md` and `candidate.patch`. Exact values are recorded in provenance.

I reviewed the selected strict delta-one same-array system with the retained filter `gcd(d,M)>=3`. The content-root meaning is the reviewed vertical-content criterion in the frozen base: a content root lies among roots of `r`, and exactly one of `P(a,t),Q(a,t)` vanishes identically under nonzero constant Jacobian. The conclusion is only that a marked ODE root cannot be such a content root. `Pi=1` has no content root and remains outside this exclusion. No source admission or W16 promotion is implied.

## Root arithmetic and exponent bound

The frozen strict-root-order identity is `d*nu_i=2*m_i`, with `M=sum m_i<=3d`. The ODE-shape intersection is consistent: if `d` is odd, each `m_i` is divisible by `d`, so every `nu_i` is even and `gcd(d,M)=d`; only shapes `[4]` and `[6]` survive and the filter gives `d>=3`. If `d` is even, `M=(d/2)N`, so `gcd(d,M)=d` for even `N` and `d/2` for odd `N`; the filter requires `d>=4` and `d>=6`, respectively. In all cases the filter itself implies `d>=3`.

For `L=hk-h-k`, coprime `h,k>=2` give `K=max(h,k)>=3`. To prove the needed bound, set `m=min(h,k)` and `K=max(h,k)`. If `m=2`, then `L=K-2`. If `m>=3`,

```text
L-K = (m-2)*K-m.
```

When `m=3`, coprimality forces `K>=4`, so `L-K=K-3>=1`. When `m>=4`, `K>=m` gives `L-K >= m*(m-3)>0`. In all cases `L>=K-2`. Since the source filter gives `d>=3`,

```text
w-K = d*L+2-K >= d*(K-2)+2-K = (d-1)*(K-2)>0.
```

Thus `w>K=max(h,k)` and both required inequalities hold, without any `d=1` evidence. This establishes more than the candidate's preceding `w>=5` bound alone.

## Both fibre cases

Use the canonical convention `J(P,Q)=P_s Q_t-P_t Q_s` and the complete identity

```text
Q^h-lambda*P^k = t^w G,       lambda != 0.
```

If `P(a,t)=0`, then `P_t(a,t)=0`, so specialization of the Jacobian gives `P_s(a,t)Q_t(a,t)=kappa`. The factors are polynomials in `C[t]`; their product is a nonzero constant, hence both are nonzero constants. In particular `Q(a,t)=ct+e` with `c!=0`. The full power identity specializes to `Q(a,t)^h=t^wG(a,t)`. Since `w>h`, divisibility by `t^w` would give `ord_t Q(a,t)>=ceil(w/h)>=2`, impossible for this nonconstant linear polynomial with nonzero derivative.

If `Q(a,t)=0`, then `Q_t(a,t)=0`, so the exact specialized Jacobian row is

```text
-P_t(a,t) Q_s(a,t) = kappa.
```

There is no `lambda` in this row. Again, a product of polynomials in `C[t]` equal to a nonzero constant forces both factors to be nonzero constants; in particular `P_t(a,t)` is a nonzero constant. Specializing the full power identity gives `-lambda*P(a,t)^k=t^wG(a,t)`. Since `lambda` is a nonzero scalar and `w>k`, this forces `ord_t P(a,t)>=ceil(w/k)>=2`, contradicting the nonzero constant derivative. Thus both fibre cases are excluded.

These are specializations of full identities for the same pair, not finite-prefix or pointwise-array arguments. Imposing the remaining power/Jacobian and membership rows cannot restore either excluded fibre.

**FIRST UNSUPPORTED BRIDGE:** the text obtains `w>=5` and then says “in particular” `w>h,k` without showing the dependence of `L` on `h,k`. The claimed inequalities are true; the exact replacement is given above.

**CONDITIONAL SUFFIX THAT SURVIVES:** once that elementary bound is stated, both full-identity fibre contradictions and the marked-content-root exclusion follow. The no-content boundary `Pi=1` remains unaffected.

**NON-CLAIMS:** no exclusion when `Pi=1`, no source admission, no universal coverage, no reciprocal-integrality conclusion, and no W16/JC2 promotion.

**REOPENING CONDITION:** a same-pair marked content-root example would have to satisfy the full power and Jacobian identities; the displayed fibre specializations rule this out under the frozen source filter.
