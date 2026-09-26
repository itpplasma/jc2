# W16 queue coverage by the source degree theorem

25 September 2026. Advisory audit for the controller, against the exact queue
at `c1feaf2b07555dfc8c2b5c1da993b1c67edcf508`. No canonical edits or
promotion. The primary source is Moskowicz, *A variation on Magnus' theorem
and its generalizations*, arXiv:1810.08202v2, Theorems 1.1, 2.6, 2.7,
pages 1 and 5–6. The local PDF and exact adapter are recorded in
`children/quadratic-source-scope/`.

For the literal source pair write

```
p=deg_y(P)=d*h, q=deg_y(Q)=d*k, gcd(h,k)=1,
lc_y(P)=alpha*rho^h, lc_y(Q)=gamma*rho^k,
M=deg_x(rho), G=gcd(d,M), with gcd(d,0)=d.
```

The arithmetic invariant `G` is unrelated to a chart's quotient stabilizer.
Moskowicz's two invariants are `A=h*G`, `C=k*G`. If `M>0`, both leading
degrees are positive and their normalized slopes are equal:
`(u/A,n/A)=(M/G,d/G)=(v/C,r/C)`. Theorem 2.6 therefore makes the pair
an automorphism whenever `G=1` or `2`. If `M=0`, apply the polynomial source
shear `y -> y+x^L`, with `L` prime and larger than every coefficient degree.
The resulting total degrees are `L*p,L*q`, with gcd `L*d`. Theorem 1.1
gives the same conclusion for `d=1,2`. The shear is explicitly invertible;
no stabilization of the original literal target subring is assumed.

An automorphism cannot have both outputs in one admitted W16 intersection:
then `C[P,Q]=C[x,y]` would put `x` in that intersection, although its chart
image `w^q` is not polynomial in `u=1/w`. This contradiction uses the
original source inclusion, works at every admitted `q,e,beta`, and needs
only one actual missing prime. It gives no monic reciprocal equation.

Consequently a remaining W16 terminal source must have `G>=3`, hence
`d>=3`. The converse is not asserted: many profiles with `d>=3` still have
`G=1` or `2` and are already covered. Theorem 2.7 also closes any profile
with `h*G` or `k*G` in `{1,4}` or the primes; after terminal reduction
`h,k>=2`, this adds nothing to the `G>=3` remainder.

The following dispositions concern JC2 source value. They do not manufacture
an explicit ideal-membership certificate or answer an infinitesimal lifting
query from an automorphism theorem.

| Capsule | Actual fixed scope | Proposed disposition after adapter review |
|---|---|---|
| `strict-delta-one/exact-profile-delta1` | `d=2,h=2,k=3,rho=x^3(x-1)`, so `M=4,G=2`; literal partial degrees `(4,6)` | Source exclusion already covered; retire as a source producer. Preserve the full-array and zero-J controls. |
| `strict-delta-one/strict-one-certificate` | Its common-X control has `d=2,rho=x^3`, arbitrary `h` and `k=m*h+1`, hence `M=3,G=1` | Its nonzero-J source target is covered for the whole unbounded family. A second-order formal question may remain algebraically open, but it has no remaining exclusion consumer here. |
| `strict-delayed/nonpower-rigidity` | The current task fixes `d=2,rho=x^3(x-1)` while varying `h,k,delta` | Entire stated source family covered by Theorem 2.6, not just the fixed `(4,6)` example. |
| `strict-delayed/exact-saturation-certificate` | Fixed `d=2,h=2,k=3,delta=3,D=6,M=4,G=2` | Gate explicit certificate production as optional algebraic verification; source exclusion is already covered. |
| `strict-delayed/nilpotence-power-transfer` | Same fixed source profile, represented by the 49-variable/177-row kappa query | Same gate. The recorded CAS outcome remains no explicit certificate/no point; do not call a timeout a new theorem. |
| `strict-source-obstructions/source-row-elimination-block` | Same fixed quotient; its selected nilpotence block does not force F into N | Keep the exact scoped countercontrol; retire this covered profile as a new source target. |
| `strict-source-obstructions/sparse-product-power` | Same fixed d=2 quotient, using polynomial multipliers | Same gate as the certificate owner; no duplicate source target. |
| `uniform-chart-exact-j/low-beta-obstruction` | Literal degrees `(2,3)`, initially constant rho, then the active nonconstant-r follow-up | Both are fully covered by Theorem 2.7. Correct and preserve existing evidence, but do not dispatch another degree-2 cell. |

These source classes are broader than the numerical partial-degree-2 case.
For example, `strict-one-certificate` has arbitrary partial degrees `2h,2k`;
its coverage follows from `G=1`, not by confusing its profile parameter
`d=2` with `deg_y(P)=2`.

The following live capsules do not fix `d=1` or `2` in their target scope.
Their completed or current d=2 examples are covered, while a residual
unbounded family remains.

| Capsule or family | Exact residual after the filter |
|---|---|
| `strict-delta-one/strict-membership`, ODE shape `[3,1]` | The reviewed split gives `rho=c*S_ode^(d/2)`, `deg(S_ode)=4`, and even `d`. Thus `M=2d,G=d`; retain only even `d>=4`. |
| `delta-one-survivor-lifts/{simple-root,cubic-root,quintic-root}` | Nonsquare ODE degrees `1,3,5`, even d. Then `M=d*deg(S_ode)/2`, `G=d/2`; retain only even `d>=6`. |
| `delta-one-survivor-lifts/{quintic-simple,two-cubic-roots,quartic-two-simple}` | Nonsquare ODE degree 6, even d. Then `M=3d,G=d`; retain only even `d>=4`, including the exact symmetry condition in `[4,1,1]`. |
| `delta-one-survivor-lifts/square-resonance` | `rho=eta^d`, with eta constant, a double root, or a triple root. Thus `M/d=0,2,3`, `G=d`; retain `d>=3`. |
| `strict-delayed/first-forcing` | General passing profiles remain only when `G>=3`. The named continuation at `d=2,rho=x^3(x-1)` is covered and must not be reused as the next source checkpoint. |
| `strict-delayed/strict-tail-control` | The result dossier and current explicit control fix `(4,6),d=2`; that instance is covered. Its queue request for a theorem uniform in degree remains live only after a precise `G>=3` input is supplied. |
| `strict-delayed/delay-bound` | Explicitly arbitrary d; retain the `G>=3` exact-J question. Its zero-J family with constant rho remains a valid hostile control, including when d>=3. |
| `strict-source-obstructions/{vertical-taylor-chain,multiple-vertical-fibres,primitive-xi-bezout-cofactors,next-kummer-forcing,cross-chart-pole-budget}` | No fixed d in their target quantifiers. Impose `G>=3`; the reviewed cofactor denominator no-go should be consumed rather than rerun. |
| `all-row-algebra/filtered-obstruction` and its gated coefficient/key-form/valuation consumers | No fixed d. Restrict any proposed producer to `G>=3` and retain the full lower-row and degree-dependent-support requirements. |
| Chart coverage, inverse assembly, actual-normalization defect, and remaining uniform-chart producers | No fixed source degree in their quantifiers. The new arithmetic filter is an input; it supplies no general integrality or missing-boundary obstruction. |

The delta-one cutoffs above come from the exact reviewed power-case split,
not from counting ODE profiles. Its symbol `S_ode` is a polynomial in the
marked source coordinate and is not the source ring `S=C[x,y]`.

The earliest residual delta-one family in d is therefore the pth-power
branch at `d=3`; a source-relevant nonsquare `[3,1]` branch begins at
`d=4`, and odd-degree nonsquare ODE shapes begin at `d=6`.
This is an applicability partition, not a recommendation to enumerate those
first cells. The existing unbounded-family capsules should own any next
coefficient theorem.

The current CAS sidecar has a 110-second exact contraction timeout, a
constant-coefficient row-span no-go, and bounded search failures. It has no
explicit kappa-power or unit certificate. Once the source adapter and the
faithful full-row encoding are independently checked, source impossibility
can imply a radical-membership existence statement by Nullstellensatz;
that still supplies neither an exponent nor polynomial multipliers. Keep
these statements distinct in the graph and queue.

Recommended scheduling change: remove the covered source targets before
dispatch, then reassess the two consumer priors against the residual jobs.
Do not fill a seven-worker bundle by renaming covered d=2 computations.
The fixed 7x7 capacity and all other consumers remain the controller's remit.
