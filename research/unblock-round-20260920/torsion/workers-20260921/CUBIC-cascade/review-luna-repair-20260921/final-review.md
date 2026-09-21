# Final exact-byte review of CUBIC-cascade §2.6

Reviewer: Luna, 21 September 2026. This file is a review artifact only; no
author, PLAN, proof-graph, or route-ledger file was edited.

## Freeze

```text
HEAD: 2f9565ce843a27eae555068e7afa0e1cc72ea7b0
candidate: CUBIC-cascade/02-result.md
candidate git blob: 216738e50b2eb4e73ccf71d00709025d96f24fac
worktree patch SHA-256: 0c48e2530909da62d5ca576f2078ba230ecc11d2568a4ece9bc5d872e0c792cf
```

The patch is the coordinator's final `b_N Z^N` correction. The two earlier
review artifacts remain unchanged.

## Verdict: PASS at scoped status

The d=1 branch is now exact: `A=Z`, `J=B_u=rho` forces every `b_k` for
`k>=1` to be constant, including the arbitrary nonzero constant `b_N`, and
the displayed identity uses `b_N Z^N`. The nonconstant polynomial `b_0(u)`
then supplies a monic equation for `u` after scalar normalization.

The `K=dNw` sentence is also correct. With `wt(u)=D` and `wt(Z)=Dw`, the
weighted resultant exponent is `K=dNw`; nonintegral `K` makes a nonzero
one-variable weighted-homogeneous resultant impossible, hence is vacuous.
For integral `K`, the isobaric top term gives the nonzero constant leading
coefficient in `u`; `X,Y` terms have strictly smaller u-degree.

Together with the prior review, §2.6 passes for the full stated monic,
depressed, coprime scope, including `d=1`. The prior d>=2 reconstruction of
(2.6.1), downward induction, integer weights, UFD step, radial argument and
resultant remains valid. The RL consequence remains PASS-WITH-SCOPE through
the reviewed normality obstruction.

The independent narrow oracle was rerun:

```text
command: python3 followup_oracle.py
result: PASS: narrow §2.6 follow-up oracle
source SHA-256: 9d4bb7677614fba2a865531218f6b0a79bdb211999fb21488d65016cdf18fee4
output SHA-256: 2add92f11dd64d8258b1efea5b29776d1fe0cce06fc9450d6cbffaa71ef2fc8a
```

This promotes only the repaired author theorem at its exact scope. Nonconstant
leading factors, nondividing `gcd(d,N)>1`, singular/multiple-prime classes,
chart-production coverage, novelty, and unrestricted JC2 remain open.
