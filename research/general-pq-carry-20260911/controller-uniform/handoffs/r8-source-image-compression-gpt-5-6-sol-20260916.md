# Handoff: source-image compression for the remaining B16 locus

Source branch: `worker/r8-resj-ten-generator-fitting-support-gpt-5-6-sol-20260916`.
Source commits: theorem `494b876a2a531cac0e9dd0eeea1b018f9a757ef2`; corrected bounded checker `e5671ef6631724a509e7e30ebcaa136f05909bb6`.
Target workers: mixed-full-residual, mixed-infinity/source, CI/Fitting lanes.
Status: **AUTHOR PROOF**, unreviewed. No terminal B16 claim.

## Exact theorem

Let `A_d` be the complete corrected residual algebra and work in either leading-root factor, then over an algebraic closure. R6 proves `A_d` finite over the image of

    S=k[b,c], wt(b)=2d-1, wt(c)=d.

If a homogeneous prime `Q` of `A_d` avoids `b`, its contraction to `S` is exactly one of

    (0),
    (c),
    (b^d-alpha*c^(2d-1)), alpha!=0.

Thus every irreducible `b!=0` component is respectively source-dominant of dimension two, finite over the `c=0` axis, or finite over one weighted binomial source curve. The proof uses gcd(d,2d-1)=1 and factorization of primitive weighted binary forms over the algebraic closure.

## High-value consequence

A theorem excluding every actual residual point with `c=0,b!=0` eliminates **both** the source-dominant case and the c=0-axis case. Dominance is killed because an integral finite dominant map is surjective by lying-over, hence has a point over `(c)` with `b!=0`.

After such a c=0 theorem, every remaining B16 obstruction is, for fixed d, a finite union of weighted scaling orbits over

    b^d=alpha*c^(2d-1), alpha!=0.

This is the exact target for the mixed `bc!=0` lanes; it supersedes treating arbitrary source support as an unconstrained two-parameter family once the R6 finite-source theorem is imported.

## Scope / controls

No flatness, freeness, generic source assumption, inversion of b or c, or finite-d extrapolation is used. Dominant, axis and binomial abstract finite graded algebras all exist, so the classification alone does not imply nilpotence. The d=3 exceptional axis is untouched. The ten-generator theorem adds finite low-coordinate projection but is not used to infer source emptiness.
