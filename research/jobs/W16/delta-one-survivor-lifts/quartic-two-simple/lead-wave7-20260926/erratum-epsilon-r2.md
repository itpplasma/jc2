# Erratum: epsilon-dependent term in the quartic R2 row

This additive correction preserves the historical packets and supersedes only
their displayed solved `R2` formula when the repaired first layer has
`epsilon != 0`. The local simple-root transfer is audited separately below.

## Exact z-squared coefficient

Let `H=A1/A0`, `B1/B0=(k/h)H`, and `lambda*A0^k=B0^h`. The exact
`z^2` coefficient in `B^h-lambda*A^k=z^D G`, with `D>=2`, is

```text
binom(h,2)*B0^(h-2)*B1^2+h*B0^(h-1)*B2
 -lambda*binom(k,2)*A0^(k-2)*A1^2-lambda*k*A0^(k-1)*A2=0.
```

Solving and cancelling `lambda` using the leading relation gives

```text
B2=(k/h)*(B0/A0)*A2
   +B0/h*(binom(k,2)-(k^2/h^2)*binom(h,2))*H^2
  =(k/h)*(B0/A0)*A2+k*(k-h)/(2*h^2)*B0*H^2.
```

There is no `lambda` in the correction coefficient. For
`A2=binom(p,2)*A0/x^4+C2` and
`H=p/x^2+epsilon/(x^4 F)`, this is

```text
B2=binom(q,2)*B0/x^4+(k/h)*(B0/A0)*C2
   +k*(k-h)/(2*h^2)*B0*(H^2-p^2/x^4),
```

where `p=dh,q=dk`. The last term vanishes when `epsilon=0`. It does not
vanish for the repaired nonzero-epsilon family.

## Retained sample and exact residual

At `d=4,h=2,k=5,p=8,q=20,epsilon=1,F=x^2-1`,

```text
H^2-p^2/x^4 = 16/(x^6 F)+1/(x^8 F^2),
DeltaB2 = 30*B0/(x^6 F)+(15/8)*B0/(x^8 F^2).
```

Here `B0=x^40 F^10`, so `DeltaB2` is a nonzero polynomial of degree 52,
below the cited `H^Q_(q-2)` bound 54. Using the prior epsilon-free solved
formula leaves `R2` residual `-h*B0^(h-1)*DeltaB2=-2*B0*DeltaB2 != 0`,
independently of `C2`. Thus the sample packet's asserted `R2` pass is false;
its reported `J2` and `H^W_12` checks do not test this missing coefficient.
This is a correction to one finite first-layer packet, not an exclusion of
the repaired family.

## Adapter review and scope

The independent worker audit also checked the conditional local-unit
transfer in `delta-one-and-chart-adapters.md` section 1. At either simple
root of the `[4,1,1]` profile, `d=4` gives `m=2`,
`beta_0^h/alpha_0^k=beta^h/alpha^k=lambda`, and
`ord(G_0)=mL+1=2L+1`. The local units cancel in `lambda`; no coordinate or
source-pair normalization is used. Under the audited full same-pair `R/E`
identities and actual polynomial endpoints, that simple-root theorem
conditionally excludes the entire selected `[4,1,1]` profile. It does not
admit the selected source chart universally or close W16.

The local-unit transfer, corrected coefficient identity, sample residual,
and degree bounds are recorded in the independent worker packet at
`research/jobs/W16/delta-one-survivor-lifts/quartic-two-simple/worker-wave7-luna-20260926/`.
No complete lift with the corrected `B2`, support-fixed `G2`, all membership
rows, and actual `A8,B20` endpoints was constructed or excluded by a
fixed-sample elimination here. No queue or graph status changes follow.
