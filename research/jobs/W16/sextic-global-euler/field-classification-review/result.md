# Independent Luna review: sextic Euler field classification

**VERDICT: PASS WITH SCOPE.** The source-chart compression and exhaustive
sextic necessary-field classification in `euler-jumpstart.md` are correct.

## Freeze and reviewed scope

The candidate, checker, frozen inputs, and recorded hashes were verified at
review base `aa6cc7cd65e00568413750542a7ab5ff5b660eee`. The worktree was
unchanged. Scope is the necessary Euler compression and exhaustive sextic
field classification for the same source pair in the selected chart. The
separate quartic exclusion, broader chart admission, and JC2 are outside this
review.

**FIRST BAD BRIDGE:** Beyond this result, (9) is only a necessary Euler
field. It does not construct a polynomial eigenpair in `I` or prove full
source membership, universal source admission, or a Keller pair.

## Reconstruction

The membership tests are necessary consequences of that same pair's chart
membership: `u^3 U in C[u,z]` forces the stated forms of `b`, and `Z in I`
forces the stated `c`. Substituting `z=s^3 t+s` into
`V(z) in u^(-1) C[u,z]` gives the additional constant relation. In the
`x=s-a` notation it is `C=-B3`; it does not authorize setting `a=0`.

At an off-fibre equilibrium, `t=-b/A`, the determinant is `-F'(r)/r`, so
the positive weights impose `F'(r)+sigma*r=0`. When `B0 != 0`, `F(0)=d != 0`;
divisibility by `F'+sigma*x` bounds its degree by two and gives exactly N0,
N1, and N2, including the degree-two case. When `B0=0`, the fibre analysis
gives the `beta in {h,k}` equilibrium stratum, the `beta=tau, C != 0`
no-equilibrium stratum, and the excluded equilibrium-line case. For the
off-fibre roots, `F=x^2 G` forces `xG'+sigma=nG`; evaluating at zero
contradicts `sigma>0` and `G(0)<0`. Thus all five listed strata are covered.

For the sextic specialization, N0 gives incompatible values of `B2*e`. In
N1, the divisions use `e != 0`; the spectral equation excludes the
exceptional `D` values before the remaining eliminations. The resultant
`3969 sigma^2+9891 sigma tau^2+256 tau^4` is strictly positive for positive
integer weights. N2 yields `sigma=6 tau^2/25`, hence
`(3h-2k)(2h-3k)=0`; coprimality gives `{h,k}={2,3}`, and substitution gives
precisely (9). Its two off-fibre equilibria and spectra are consistent with
the field classification.

The change `x=eX, t=T/e^2` is a polynomial coordinate change for `e != 0`.
It normalizes the field while retaining the original chart as
`u=1/(a+eX)`, `z=(a+eX)^3 T/e^2+(a+eX)`.

## Boundary

**REPLACEMENT ARGUMENT:** None needed.

**CONDITIONAL SUFFIX THAT SURVIVES:** Under the frozen selected-chart
hypotheses, the same-source compression and all five equilibrium strata
reduce the sextic case to exactly the necessary field family (9).

**UNNECESSARY DEPENDENCIES:** The separate quartic exclusion is not needed
for this sextic classification and was not reviewed here.

**NON-CLAIMS:** No eigenfunction termination, full source pair, universal
chart admission, quartic exclusion, or JC2 result follows.

**REOPENING CONDITION:** Reopen if a source-chart hypothesis, equilibrium
stratum, justified division, or normalization step fails under the stated
selected-chart assumptions. Any broader conclusion requires a separate
source-admission and chart-coverage argument.
