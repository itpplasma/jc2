# Independent proof audit: G14 trace-ledger control

**VERDICT: PASS**, for the advertised finite identity-only non-entailment. The two assignments satisfy the displayed slice, weighted trace-discriminant, missing-prime Euler, and signed G08 equations. They are not a common-model or Keller-source realization.

## REVIEWED SCOPE

Audited the exact trace-ledger candidate at base `89ff1de7aa86db6d54fa4953728f41499f7f41cd`, including its two quartics, rank-four trace algebras, full-normalizer divisor equation, and fixed signed target-polar ledger. Checked that the actual-missing-prime label is kept distinct from the retained normalizer row, and that the conclusion is limited to the displayed identities.

## FIRST BAD BRIDGE

None inside the stated finite equation system. The next bridge—from these formal rows and scalar ledgers to one common resolved model or an actual Keller source—is not established and is expressly disclaimed by the candidate.

## EVIDENCE

**Freeze.** The candidate and patch hashes match `freeze.json`; the base commit resolves. The patch reconstructs the candidate byte-for-byte. All 13 current-packet input hashes match. The nested starting packet's candidate, freeze, review, and patch hashes match; its 25 listed inputs also match either the worktree or its declared base revision. The starting candidate is intentionally uncommitted at its declared base: the retained patch reconstructs it. Concurrent worktree edits were left untouched.

**Quartics.** For `p_1=t^4-2t^2`,

```text
p_1'=4t(t-1)(t+1),    p_1(0)=0,    p_1(1)=p_1(-1)=-1.
```

For `p_2=t^4-(16/3)t^3+6t^2`,

```text
p_2'=4t(t-1)(t-3),    p_2(0)=0,    p_2(1)=5/3,    p_2(3)=-9.
```

All three critical points in each control are simple. For a monic quartic, the discriminant is, up to the fixed nonzero factor, the product of `p(c)-P` over the three roots of `p'`. With the standard resultant convention here the exact factor is `-256` in both cases:

```text
Disc_t(p_1(t)-P) = -256 P(P+1)^2,
Disc_t(p_2(t)-P) = -256 P(P-5/3)(P+9).
```

Thus the branch divisors are `[0]+2[-1]` and `[0]+[5/3]+[-9]`. The `A4` and fold symbols are only labels on these critical parameters; neither control asserts a plane-curve singularity.

**Ranks and normalizer identity.** Since each `p_j` is monic of degree four, `C[t]` is free over `C[P]` with basis `1,t,t^2,t^3`. Its trace discriminant is the displayed quartic discriminant. In each formal control there are exactly two rows over `h`, each with `(epsilon,f)=(1,1)`, degree-one residue map, and `I=0`. Hence `sum epsilon*f=2=mu`; degree-one maps between the normalizations contribute `B_rho=0`. Each row has `C[P]` rank `4f=4`, while `mu=2` is the target-field degree variable. The weighted divisor equation is therefore

```text
sum_E epsilon_E div(Delta_E) = B_p+B_p = 2B_p = mu B_p.
```

There is no rank/mu conflation: the missing-carrier rank is separately `4r=4` with `r=e_1 f_1=1`; the two normalizer-row ranks are each four.

**Missing-prime and G08 ledger.** The assignments `e_1=f_1=m_1=n_1=1`, `d_r=1` give

```text
mu = 1+e_1+(d_r-e_1)=2,    r=e_1 f_1=1,    A_src=1.
```

The formal missing row `E_miss=Z_1` is counted once; `E_ret` contributes to the full-normalizer sum but is not counted as a missing prime. Thus no retained row is silently added to the carrier or Euler sum.

For each of `H_P,H_Q`, the two rows have `(m,k,u)=(2,-2,1)` and `(0,-2,-1)`, with polar order and map degree both one. They satisfy `k=-q-1` / `k=-p-1`, `u=k+m+1`, and the complete polar totals are `1+1=mu=2`. The signed G08 remainders are `mu+1-1=2` on each side. The actual-prime terms are `m_1 f_1 n_P=4` and `m_1 f_1 n_Q=5`, so the source-coordinate degree entries are `a=6,b=7`. Equivalently, with `A=1` and `B_P=B_Q=2`, the adapter equations `a=4A+B_P`, `b=5A+B_Q` hold. The distinct source-degree gate `a=4K,b=5K` is not among this packet's assumptions; these values would not satisfy it.

Consequently the same scalar ledger works for both quartics; only `B_p` and the row discriminants change together. This proves that these displayed identities alone do not force the two marked fold values to coincide.

## REPLACEMENT ARGUMENT

None needed for the stated finite-system claim. The calculations above verify each displayed equality directly.

## CONDITIONAL SUFFIX THAT SURVIVES

A source-certified, coefficientwise comparison tying the same marked `B_p` to all `B_rho_E`, `I_E`, actual-prime data, and signed common-model terms could still force equal fold support. Nothing here constructs either quartic as an actual nonproper component of a Keller map or supplies a shared `Q` coordinate and resolved completion realizing the G08 rows.

## UNNECESSARY DEPENDENCIES

The quartic trace discriminants and the carrier slice length are independent checks. The G08 ledger is needed only to test the combined scalar system; it does not enter the quartic or relative-different calculation. No based-action, source-admission, or literature premise is used.

## NON-CLAIMS

No actual source with distinct fold values is exhibited. The formal `E_miss`/`E_ret` roles are equation-level assignments, not proof that such primes coexist in a Keller normalization. The fixed `H_P/H_Q` values are not realized by a chosen polynomial mate or common resolved model. Degree pair `(4,5)` still does not imply the G14 profile.

## REOPENING CONDITION

Reopen the source claim when an actual-source theorem or exact certificate couples the full Jacobian to the complete normalizer discriminants with residue branching, order-index/conductor terms, every actual prime, all signed completion terms, and the same marked fold labels. A claim of geometric rather than equation-level non-entailment also needs one common model realizing the assigned ledger.

## Run provenance

Candidate SHA-256: `9fc29ae87d74647598997b2d2bb244fbe7409ee0e3f1cf8b3ca1883d06626649`. Patch SHA-256: `5a55cae78e65741b84fb6bb7e1b545e8f3a1270e40338a2fda5b827791fddc84`. Base: `89ff1de7aa86db6d54fa4953728f41499f7f41cd`. Review conducted by a GPT-6 Codex subagent. An attempted `gpt-6-luna` sub-review could not start because the agent-thread limit was reached; this file is not attributed to a Luna Max run. No source, plan, graph, queue, or candidate was edited.
