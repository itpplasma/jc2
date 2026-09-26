# Independent Luna recheck of the d=1,2 prefilter repair

**VERDICT: PASS**

## Reviewed scope

Whether the prefilter validly excludes `d=1,2` for the unchanged source pair
in the selected actual q=1 chart, under its stated common-leading-form
hypotheses.

## Frozen inputs

The repair result hashes to
`01e3c1186b6620ceea6e43ab3591120ebf734e3bbdf94fe5da25173f2de2bb43`.
Its freeze resolves the packet base and records the original assembly SHA
`ed4629c24cec5bc93caeb3e3cbfe85c435649d36555fb69193b5bf0c26df41e2`.
The cited source-degree result and independent review match their frozen
hashes.

## Evidence

For `R=deg_s(r)>0`, the profile gives `A=hG`, `C=kG`, with
`G=gcd(d,R)`. For `d=1,2`, `G in {1,2}`, and the normalized degree
equalities and gcd hypotheses of Moskowicz Theorem 2.6 hold. The unchanged
source pair is therefore an automorphism.

For `R=0`, the prime source shear has total-degree gcd `L` for `d=1` and
`2L` for `d=2`. Theorem 1.1 applies, and undoing the invertible source shear
gives automorphy of the original pair. In either case, actual chart
membership would then imply `s in C[P,Q] subset C[u,chi]`, impossible because
`s=1/u` is not a polynomial in `u,chi`. The shear is only a theorem
invocation; chart rows are not transferred through it.

There is no bad bridge in the repair. The prefilter covers `d=1,2` for every
ODE row under the stated actual q=1 chart and same-source common-leading-form
hypotheses. It supplies the missing gate before the ten-row receipts whose
applicable lower bound is `d>=3`.

## Non-claims and reopening condition

No universal chart admission, q>1 transfer, W16 closure, or JC2 conclusion
follows. Reopen if the source pair, common leading form, nonzero Jacobian, or
actual q=1 chart membership differs from the frozen hypotheses.
