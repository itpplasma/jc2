# Independent re-audit: v3 same-source content-root result

**VERDICT: FAIL WITH SCOPE.** The repaired exponent inequality is correct, and both specialized Jacobian rows are correct. The claimed fibre contradictions fail at the next step: the full power identity uses a polynomial in the reversed variable `z=1/t`, so its `t^w` factor does not imply divisibility by `t^w` in `C[t]` after specialization. The exact specialized power identity instead gives a valid polynomial `G(a,z)` in each fibre case. This defeats the proposed separator but does not construct a full source pair or decide the remaining system.

## Freeze and scope

The frozen base `1fa6ef28b36d8865b7d04ead0531b732a6ef8cbc` exists. `HEAD` is now `445aa12b375b86c617eff43bc31569f183a6a0ec`, so it is not equal to the frozen base; review was anchored to the exact base in `freeze.json`. At the time of the v3 audit, the result hash was `1082225344974c187636b46f9e89e477c850a5f42abba22ff8c1f1e44b31c4a5`, matching the freeze. The candidate patch hash, five frozen input hashes, and scoped patch digest also matched; the scoped digest reproduced from the binary diff against the frozen base restricted to `result.md` and `candidate.patch`. During finalization, the shared worktree result advanced to `923eee7fcc44338c3560621cfdaae5240f9a3e2d92646adc5d2f453c938bd25c` while the freeze still recorded the v3 hash. I did not review that later content. See provenance for exact hashes and verification details.

Scope is the selected strict delta-one same-array setup with `gcd(d,M)>=3`. This result can only address marked one-output-zero content fibres. The `Pi=1` boundary has no content root to mark and remains separate. No source admission, universal coverage, or W16/JC2 claim is in scope.

## First bad bridge

The canonical exact-system convention, used by the frozen vertical-content input, is

```text
P=t^p*A(s,z), Q=t^q*B(s,z),
W=Q^h-lambda*P^k=t^w*G(s,z), z=t^(-1), G in C[s,z],
B^h-lambda*A^k=z^D*G.
```

Thus `t^w*G(s,1/t)` is the reversed expansion of a polynomial of degree at most `w`; it is not generally divisible by `t^w` in `C[t]`. Specialization at `s=a` may also lower the degree in `t`. The v3 proof's assertions that the specialized right side is divisible by `t^w`, and therefore forces positive `t`-order at least two, do not follow from this identity.

The repaired bound itself checks: with `K=max(h,k)>=3`, `L=hk-h-k>=K-2`, and `d>=3`, so `w-K=dL+2-K >= (d-1)(K-2)>0`. Hence `w>h,k`; this bound does not fix the reversed-variable issue.

## Exact fibre rows

With `J(P,Q)=P_sQ_t-P_tQ_s`, if `P(a,t)=0`, the specialized Jacobian row is correctly `P_s(a,t)Q_t(a,t)=kappa`. Since the product is a nonzero constant in `C[t]`, both factors are nonzero constants and `Q(a,t)=ct+e`, `c!=0`. But in reversed variables

```text
B(a,z)=z^q*Q(a,1/z)=z^(q-1)*(c+e*z),
G(a,z)=z^(-D)*B(a,z)^h=z^(w-h)*(c+e*z)^h.
```

This is a polynomial because `w>h`; the full power identity is compatible with this fibre and gives no contradiction from `t`-adic divisibility.

If `Q(a,t)=0`, the correct specialized Jacobian row is exactly

```text
-P_t(a,t)*Q_s(a,t)=kappa,
```

with no `lambda`. Again both factors are nonzero constants, so `P(a,t)=ct+e`, `c!=0`. Now

```text
A(a,z)=z^p*P(a,1/z)=z^(p-1)*(c+e*z),
G(a,z)=-lambda*z^(-D)*A(a,z)^k
     =-lambda*z^(w-k)*(c+e*z)^k.
```

This too is a polynomial because `w>k`. The corrected Jacobian row and nonzero-unit argument are valid, but the full power identity does not exclude this fibre either. These are fibre specializations, not full polynomial-pair constructions.

**FIRST BAD BRIDGE:** treating `t^w*G(s,1/t)` as divisible by `t^w` in ordinary `t` after specialization. Under the frozen definitions `G` is polynomial in `z=1/t`, and the exact fibre values above satisfy the identity.

**CONDITIONAL SUFFIX THAT SURVIVES:** the source-filter bound `d>=3`, the repaired `w>h,k` inequality, the one-output-zero classification at a content root, and both specialized Jacobian unit equations remain valid. The full-array existence or exclusion question is unresolved.

**NON-CLAIMS:** the displayed fibre formulas are not a compatible full pair; they establish no full-array solution, no source admission, no universal coverage, and no W16/JC2 consequence. `Pi=1` remains unaffected.

**REOPENING CONDITION:** a new exclusion must use the exact reversed-variable identity (or another full same-array row) without replacing `z`-order by divisibility in `t`.
