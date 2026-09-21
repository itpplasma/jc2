# Route-A collar/coframe exact search

Status: **EXACT DISCOVERY CONTROL; not reviewed; not a source exclusion.**

Source pin: `293d91bc84f6cf8a10592d9e493cdcf877dadc5e`.
Named consumer: `A_20260921_SINGLE_MISSING_TRACE_REGULARITY`.

## Contract

The tested conjecture was the weakest linearized version of the live
coframe idea:

> For a simple-pole collar
> `x=t^-1`, `y=g(t)+t^(a+1)Z`, a linear residue functional on polynomial
> source functions integral at the missing prime annihilates all Poisson
> brackets of such functions but does not annihilate `1`.

Such a functional would be a candidate finite-degree shadow of the desired
global-etale coframe syzygy.  For fixed `a`, collar `g`, and polynomial degree
`D`, `search_collar_bracket.py` constructs the exact `QQ`-vector space

    V_(a,g,D)={f in QQ[x,y] : deg(f)<=D and v_M(f)>=0}

by substituting the collar and taking the kernel of every negative
`t`-coefficient.  It then tests whether `1` lies in the linear span of
`{f,h}` for `f,h in V_(a,g,D)`.

Predeclared stop rule: stop this mechanism at the first exact
collar-compatible countercontrol, or after a stable symbolic recurrence is
extracted.  Do not interpret bounded nonmembership as a theorem.

## Result: the linear mechanism is universally false

Write

    g(t)=c_m t^m+c_(m+1)t^(m+1)+...+c_a t^a,
    2<=m<=a, c_m!=0.

The search found the sharp bounded transition `D=m+1` to `D=m+2` in every
tested pure-first-order profile.  The following exact identity explains it
for all `a,m` and all higher collar coefficients.  Put

    H=x^(m+1)y-c_m x,       K=x^m y.

Then `y,H,xy,K` are all integral at the collar and

    (1/c_m) * (
      {y,H} - (m+1)/(m-1) * {xy,K}
    ) = 1.                                                   (1)

Indeed, after collar substitution the `t^-1` terms in `H` cancel and its
remaining terms have nonnegative order.  Direct differentiation gives

    {y,H}=c_m-(m+1)x^m y,
    {xy,K}=-(m-1)x^m y,

which proves (1).  Therefore no linear functional on the polynomial source
can both annihilate every bracket of collar-integral functions and detect
the constant Jacobian.  This is an exact all-parameter countercontrol, not
just a finite table.

The smallest retained distinction is nonlinear decomposability.  Identity
(1) expresses `1` as a **sum of two** brackets; it does not produce one pair
`P,Q` with `{P,Q}=1`.  A genuine Keller countercontrol would require that
single decomposable bracket together with the actual finite normalization
and missing divisor, and none is constructed here.  Thus the useful next
numeric target, if resumed, is the affine fibre of
`Lambda^2 V -> QQ[x,y]` over `1` intersected with the Pluecker cone, not a
larger linear-rank table.

## Exact range and outputs

`results/exact-search.json` contains 120 exact cases:

- `2<=a<=6`, `2<=D<=7`;
- every pure first nonzero collar order `2<=m<=a` visible in that range;
- one dense signed collar per `a`;
- rational nullspaces and ranks only (SymPy `QQ`, no floating point).

For every pure profile with `m+2<=7`, the first degree at which `1` enters
the bracket span is exactly `m+2`.  For the final `(a,m)=(6,6)` row the run
ends at `D=7=m+1`, so it records nonmembership only and makes no extrapolation.

`verify_universal_identity.py` is a separate direct oracle.  It verifies
(1) and all four collar orders for every `2<=a<=16`, `2<=m<=a`.  Its two
mutations change the bracket coefficient or remove the cancellation in `H`;
both are detected.  The rank search has separate mutations that drop collar
integrality (making `{x,y}=1` available immediately) or erase bracket
constants.

## Non-claims and next implication

- No bounded empty search proves trace regularity.
- The four functions in (1) are not a Keller coordinate pair.
- No missing-prime normalization, trace regularity, source exclusion, or
  case of JC2 follows.
- This does not refute a nonlinear syzygy using decomposability, global
  etaleness, the trace-kernel connecting class, or the actual one-prime
  finite normalization.

The surviving conjectural mechanism is: global etaleness plus the actual
one-prime normalization prevents the fibre over `1` of the bracket map from
meeting the Pluecker cone inside the collar-integral source subspace.  That
statement remains open and is close enough to the Jacobian conjecture that a
new source-specific invariant is required before scaling the computation.
