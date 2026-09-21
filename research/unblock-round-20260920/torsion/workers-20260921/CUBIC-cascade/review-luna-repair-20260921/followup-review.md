# Exact-byte follow-up: CUBIC-cascade §2.6 repairs

Reviewer: Luna, 21 September 2026. This follow-up preserves the prior review
in `review.md` and audits only the two inserted repairs. No author, PLAN,
proof-graph, or route-ledger file was edited.

## Freeze

```text
HEAD: 2f9565ce843a27eae555068e7afa0e1cc72ea7b0
candidate: CUBIC-cascade/02-result.md
candidate git blob: 7cb620914e36e8ebfb824f8c8f3d286802fb7c21
worktree patch against HEAD: ac584525acbdb50d7030e41e2d94553c6bfacd1a90a47362a318c8b5be58c271
```

The patch contains the d=1 paragraph and the `K=dNw` sentence. Other shared
worktree modifications were left untouched.

## Verdict

**REPAIR (one remaining literal edge in the d=1 paragraph).**

The new d=1 reasoning is correct in substance: `a_0=0` gives `A=Z`, hence
`J=B_u=rho`; all `b_k` for `k>=1` are constants and `b_0` is nonconstant,
so a scaled equation for `u` follows. However, the displayed identity says

```text
b_0(u) = B - (Z^N + sum_(k=1)^(N-1) b_k Z^k).
```

At this point the proof has not yet normalized the leading coefficient of
`B`. The top row appears later, and the literal d=1 hypothesis allows
arbitrary `b_N in C^*`. The correct expression is either

```text
b_0(u) = B - (b_N Z^N + sum_(k=1)^(N-1) b_k Z^k),
```

or the paragraph must first say that `B` is scaled by its nonzero constant
leading coefficient; this preserves `C[A,B]`. This is a one-line repair, not
a counterexample, but the current exact text has not proved the full d=1
quantifier.

The `K=dNw` sentence is correct. With `wt(u)=D` and `wt(Z)=W=Dw`, the
resultant weight `dNW` forces the exponent `K=dNW/D=dNw`. If `K` is
nonintegral, a nonzero one-variable weighted-homogeneous resultant cannot
exist, so the hypothesized pair is vacuous. If `K` is integral, the isobaric
top component gives a nonzero constant leading coefficient in `u`; terms
involving `X` or `Y` have strictly smaller u-degree. No new defect was found.

## Narrow independent check

The clean-room oracle uses the non-unit d=1 example

```text
A=Z,
B=2Z^3+5Z+u^2+7,
J=2u,
b_0(u)=B-2Z^3-5Z=u^2+7.
```

It verifies the monic relation with the explicit leading coefficient and
checks both `K=20` and the fractional example `K=7*10*(1/4)=35/2`.

```text
command: python3 followup_oracle.py
result: PASS: narrow §2.6 follow-up oracle
source SHA-256: 9d4bb7677614fba2a865531218f6b0a79bdb211999fb21488d65016cdf18fee4
output SHA-256: 2add92f11dd64d8258b1efea5b29776d1fe0cce06fc9450d6cbffaa71ef2fc8a
```

## Scope after repair

The prior d>=2 PASS, formula (2.6.1), induction, integer weights, UFD step,
resultant argument, and scoped RL handoff remain unchanged. Before promotion,
replace `Z^N` by `b_N Z^N` in the d=1 identity, or explicitly normalize `B`
before that identity. Nonconstant leading factors, nondividing `gcd(d,N)>1`,
singular/multiple-prime classes, and chart-production coverage remain open.
