# Independent Luna review: corrected quartic full-array claim

26 September 2026. Reviewer: gpt-6-luna. Independent audit of the frozen
wave10 candidate under `W16/delta-one-survivor-lifts/quartic-two-simple`.

## Verdict

**PASS WITH SCOPE.** The candidate correctly states a conditional exclusion
for a complete finite array of one unchanged source pair in the fixed
`d=4,h=2,k=5`, `[4,1,1]` profile. The reviewed simple-root theorem applies at
an actual simple root of the source ODE polynomial. The result does not claim
a numerical solution or failure of this corrected prefix's `J2` equation,
and does not establish chart admission.

## Checks

The corrected `R2` coefficient agrees with the cited erratum. From the
`z^2` row of `B^h-lambda*A^k=z^D*G`, using
`B1/B0=(k/h)H`, one obtains

```text
B2=(k/h)*(B0/A0)*A2 + k*(k-h)/(2*h^2)*B0*H^2.
```
With `A2=binom(p,2)*A0/x^4+C2`, the baseline term is
`binom(q,2)*B0/x^4`; the remaining term is
`k*(k-h)/(2*h^2)*B0*(H^2-p^2/x^4)`. For `p=8,q=20,h=2,k=5`,
`H=8/x^2+epsilon/(x^4 F)`, and `epsilon=1`, this gives exactly
`30*B0/(x^6 F)+(15/8)*B0/(x^8 F^2)`. For `B0=x^40 F^10` it is polynomial
and has degree at most 52, so the stated `H^Q_(q-2)` allowance is respected.
The candidate does not mislabel the earlier epsilon-free formula as a valid
solution.

The displayed `J2` row is the coefficient `m=2` of the exact Jacobian
identity in `research/jobs/W16/strict-delta-one/strict-membership/result.md`:
its right side is `h*kappa*(h-1)*B0^(h-2)*B1`, and its left side has the
three convolution pairs `(A0,G2)`, `(A1,G1)`, `(A2,G0)` with their correct
weights. In this profile `D=dhk-w=26`, so the `z^28` power row determines
`G2` from the displayed `B_j B_(28-j)` and five-fold `A` convolution.
The ranges include `B20` and `A8`; these are actual endpoints of the full
polynomials, not free coefficients beyond the array. The candidate correctly
keeps them inside the hypothesized full system.

The two displayed marked-coordinate rows also match the literal membership
formula in the strict-system source. Since the `t`-coefficient at degree
`ell` is `A_(8-ell)` or `B_(20-ell)`, rows `j=6` and `j=18` give precisely
`u^18 A2(1/u)-7u^20 A1(1/u)+28u^22 A0(1/u)` and
`u^54 B2(1/u)-19u^56 B1(1/u)+190u^58 B0(1/u)`. Their variable remains the
original `s` under `u=1/s`; no translated membership condition is substituted.
The candidate says these occur with all lower rows and terminal endpoints.

At either simple root of `F=x^2-1`, put local coordinate `xi=x-r`,
`r=+1` or `-1`. In the selected `[4,1,1]` profile the source factor has
order `d/2=2`; the theorem's local parameter called `m` is therefore 2.
Writing the source factor as `xi^2` times a unit and the ODE factor as `xi`
times a unit gives `ord(A0)=4`, `ord(B0)=10`, and `ord(G0)=7` because
`L=hk-h-k=3`. The induced leading constants satisfy
`beta0^h/alpha0^k=lambda`, since the common source unit cancels. These are
exactly `nu=mh`, `mu=mk`, `rho=mL+1` and `p=2nu`, `q=2mu`, `w=2rho` in
the theorem. Its reviewed local statement permits arbitrary higher unit
terms and assumes full same-array `R,E`, which are the complete power and
Jacobian identities for these arrays.

The theorem uses source membership only to retain the unchanged `P,Q` as
polynomials in `C[s,t]`; it neither translates the source pair nor purports
to derive chart admission from the `H` rows. Its extension and residue
argument then contradicts nonzero constant Jacobian. Thus it excludes any
complete full array satisfying the stated hypotheses, including one extending
this corrected prefix. It does not prove that the prefix alone fails, solve
for `C2`, or numerically eliminate `J2`, `A8`, or `B20`.

## Scope and limitation

No defect found in the theorem's application to the same fixed profile or in
the candidate's distinction between conditional full-array exclusion and
finite-prefix computation. The scope requires actual source membership,
the fixed `[4,1,1]` leading-array profile, nonzero constant Jacobian, and all
full same-pair identities/endpoints. No universal W16 statement or
source-to-cover/chart-admission conclusion follows.

## Frozen evidence

Exact base: `ed9230009c89fd517192009ba057ac9b87f4ecdd`. Exact candidate,
provenance, cited corrected R2 erratum, original quartic adapter, exact
system, theorem candidate, and independent theorem review hashes are recorded
in adjacent `provenance.json`. `frozen-inputs.patch` captures the two
uncommitted wave10 candidate files against this base. No candidate or shared
state was edited; no commit or push was made.
