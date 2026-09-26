# Independent audit: G14 trace-ledger identity-only no-go

**VERDICT: PASS**, for the stated finite identity-system claim.

## Frozen packet

- Base commit: `89ff1de7aa86db6d54fa4953728f41499f7f41cd` (resolves exactly).
- Candidate `result.md` SHA-256: `9fc29ae87d74647598997b2d2bb244fbe7409ee0e3f1cf8b3ca1883d06626649` (matches).
- `candidate.patch` SHA-256: `5a55cae78e65741b84fb6bb7e1b545e8f3a1270e40338a2fda5b827791fddc84` (matches).

The relevant frozen G08 and G14 formulas used below match their listed hashes. This review covers the formal identities and ledgers only.

## Recomputed finite data

For `p_1=t^4-2t^2`, `p_1'=4t(t-1)(t+1)` and the critical values at `0,1,-1` are `0,-1,-1`. Its finite branch divisor is therefore `[0]+2[-1]`; equivalently its polynomial discriminant is a nonzero constant times `P(P+1)^2`.

For `p_2=t^4-(16/3)t^3+6t^2`, `p_2'=4t(t-1)(t-3)` and the values at `0,1,3` are `0,5/3,-9`. Its branch divisor is `[0]+[5/3]+[-9]`, and its discriminant is a nonzero constant times `P(P-5/3)(P+9)`. Each derivative root is simple, so each critical parameter contributes one branch-divisor unit; coincident critical values add their coefficients. The marked fold values are equal in the first control and distinct in the second.

With `P=p(t)`,

```text
C[t] = C[P,T]/(T^4 + lower terms - P)
```

is free over `C[P]` with basis `1,t,t^2,t^3`, hence rank four. Its trace discriminant is the polynomial discriminant just computed, up to a nonzero scalar. For the carrier row, `r=e_1f_1=1`, so `M=C[t]` has rank `4r=4` and every slice `dim_C M/(P-a)M=4`. This is distinct from the full field degree `mu=2`; the two numbers count different modules.

## Normalizer and Euler rows

There are two formal normalizer rows, `E_miss,E_ret`, each with `epsilon=f=1`, degree-one `rho_E`, and `O_E=C[t]`. Thus `B_{rho_E}=0`, `I_E=0`, and each `div(Delta_E)=B_p`. The full-normalizer identity gives

```text
sum_E epsilon_E div(Delta_E) = B_p+B_p = 2 B_p = mu B_p,
```

for each quartic, including its different branch support.

The one formal missing-prime row has `e_1=f_1=m_1=n_1=1` and one point excess label with `d_r=1`. It satisfies

```text
mu = 1 + e_1 + (d_r-e_1) = 2,
r = e_1 f_1 = 1,
A_src = m_1 f_1 n_1 = 1.
```

No Euler term is omitted.

## Complete signed G08 ledger

On each side the two displayed polar rows have `(m,u,polar order,degree)=(2,1,1,1)` and `(0,-1,1,1)`. They satisfy `k=-2`, `u=k+m+1`, and the target-polar Jacobian relation `u=m-q` on `H_P` or `u=m-p` on `H_Q`. Thus each full target-fiber polar sum is `1+1=mu=2`. The signed source-pole identities retain the `m=0` row:

```text
H_P: mu + sum_(m>0) u d_P - sum_(m<=0) q d_P = 2+1-1 = 2,
H_Q: mu + sum_(m>0) u d_Q - sum_(m<=0) p d_Q = 2+1-1 = 2.
```

With `A_src=1` and normalization degree pair `(4,5)`, the G08/source-adapter equations give `a=4A_src+2=6` and `b=5A_src+2=7` in both controls. These are the stated pole-degree entries; no separate degree-aligned source gate is part of this finite system.

## Result and boundary

The assignments hold fixed `mu`, `r`, `A_src`, the missing-prime Euler row, both normalizer multiplicity rows and corrections, all four signed polar rows (including both `m=0` corrections), and `a,b`. They change only the quartic's marked branch support: the fold contribution is `2[-1]` in one assignment and `[5/3]+[-9]` in the other. The displayed equations therefore do not entail equal marked fold values.

**FIRST BAD BRIDGE:** none within the reviewed finite identity system.

**CONDITIONAL SUFFIX THAT SURVIVES:** the slice, full-normalizer, Euler, and signed G08 equations admit both assignments as formal trace/valuation data.

**NON-CLAIMS:** These rows do not construct a shared plane model, a `Q` coordinate, a Keller source, an `A4` point, smooth plane folds, or based meridians. They do not show that either assignment occurs for an actual source, and they do not refute a source-specific theorem.

**REOPENING CONDITION:** a source-certified, coefficientwise comparison of the full Jacobian divisor with the relative differents of every `C[P]`-order, retaining all residue-branch and conductor terms, actual-prime point excesses, signed target-polar terms, and marked values; an actual-source realization with distinct marked fold values would also falsify the source-level equality claim.
