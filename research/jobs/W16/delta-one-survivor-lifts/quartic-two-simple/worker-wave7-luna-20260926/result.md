# Quartic two-simple: adapter review and corrected R2 audit

26 September 2026. Independent worker result for `W16/delta-one-survivor-lifts/quartic-two-simple`, at base `8f80d6be36f361b5f86190bea776a5c936a6eca6`.

## Verdict

The section 1 simple-root transfer applies to the full `[4,1,1]` source-array profile, conditional on its stated common-leading-form and same-pair hypotheses. At either simple ODE root, `d=4` gives `m=d/2=2`; locally `r=xi^m r_unit` and `S=xi S_unit`. Consequently `ord A0=mh`, `ord B0=mk`, and `ord G0=mL+1`. The local leading constants obey

```text
alpha0=alpha*r_unit(0)^h, beta0=beta*r_unit(0)^k,
 beta0^h/alpha0^k = beta^h/alpha^k = lambda.
```

The arbitrary nonzero local units therefore satisfy the adapter exactly. The theorem uses the complete finite `R,E` identities of the unchanged pair and its polynomial endpoints; it does not depend on the proposed first correction, `epsilon`, `G2`, or a finite prefix. Its independent review passes at the exact stated scope. Thus the entire admitted quartic two-simple profile is conditionally excluded by this adapter; no source-chart admission or W16 conclusion follows.

## First bad bridge in the epsilon sample

The sample packet’s assertion that its displayed `B2` is the corrected `R2` solution is false for `epsilon!=0`. From the exact `[z^2]` coefficient of `B^h-lambda A^k= z^D G`, with `A1/A0=H`, `B1/B0=(k/h)H`, and `lambda A0^k=B0^h`, the actual equation solves to

```text
B2=(k/h)*(B0/A0)*A2
   + B0/h * (binom(k,2) - (k^2/h^2)*binom(h,2))*H^2
 = (k/h)*(B0/A0)*A2 + k*(k-h)/(2*h^2)*B0*H^2.
```

This formula has no `lambda` in its bracket. For `A2=binom(p,2)A0/x^4+C2` and `H=p/x^2+epsilon/(x^4 F)`, it becomes

```text
B2=binom(q,2)*B0/x^4 + (k/h)*(B0/A0)*C2
   + k*(k-h)/(2*h^2)*B0*(H^2-p^2/x^4).
```

In the retained sample `d=4,h=2,k=5,p=8,q=20,F=x^2-1,epsilon=1`, the omitted correction is

```text
DeltaB2 = 30*B0/(x^6 F) + (15/8)*B0/(x^8 F^2),
```

which is nonzero. Since `B0=x^40 F^10`, it is polynomial, of degree at most 52. The sample’s formula without `DeltaB2` leaves the exact `R2` residual `-2*B0*DeltaB2`, nonzero for every `C2`; the existing `verify_sample.py` checks `J2` and `H^W_12`, but contains no `R2` assertion. The zero-epsilon hostile control recovers the usual `binom(q,2)` formula. With epsilon restored, the extra polynomial has degree below the `3q-6=54` bound, so this finding alone does not rule out the corrected `H^Q_(q-2)` row.

For the next support row in the `d=4,h=2,k=5` arrays, the exact equation is

```text
G2 = sum_(j=8)^20 B_j*B_(28-j)
     - sum_(i1+...+i5=28, 0<=i_r<=8) A_i1*...*A_i5.
```

It includes the actual `B8,B20` and `A8` endpoint coefficients. I did not solve this equation jointly with corrected `R2`, `J2`, the complete H rows, and those endpoint polynomials. The fixed-prefix `R21-R27` tests and the old epsilon-free R2 continuation cannot fill this gap. The first coefficient-level repair is to restore `DeltaB2` and then rerun the same-array support/endpoints test. The simple-root adapter already supplies a stronger conditional full-array contradiction if its local theorem and source-leading-array hypotheses are accepted.

## Scope and hostile controls

The conclusion is only for an unchanged source pair in this selected `q_chart=1,n=3,beta=s`, even-`d` `[4,1,1]` profile, conditional on the full source identities. The separate fixed-prefix R28 obstruction applies only to its frozen coefficients; its reviewed adjustable family shows R28 can be tuned after freeing the second-layer coefficients, so that pointwise certificate is not reused here. The q>1, other ODE profiles, actual chart admission, and W16 remain outside this result.

The decisive hostile falsifier to the conditional transfer is an unchanged nonzero-J polynomial pair satisfying the full R/E system with the stated simple-root local orders. The decisive hostile check to the R2 correction is epsilon=0, where the added term vanishes. Neither control supplies the missing nonzero-epsilon full array.
