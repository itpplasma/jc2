# Source Euler simple-root selector test

Base: `cad573c12911ab688aa21afc9cea734e9539237a`.
Scope: the `W16_BRIDGES` route only; same-source common-leading-form hypotheses
of `higher-delay-simple-root-chart.md`. This tests its missing source selector.

## Result

The displayed leading source equations do **not** establish that the leading
Euler coefficient has a simple root. Write `A(s)` for that coefficient (to
distinguish it from the local array named `A` in the chart paper), and `r(s)`
for the common leading-form root. The paper derives

    r^ell = C A^d,       C != 0,
    A = C' g0/r^L,        C' != 0,

where `g0=lc_t(W)`, `L=hk-h-k`, and `A,r,g0` are polynomials with `A,r`
nonzero. These are exact necessary source identities. They constrain root
multiplicities but do not select a simple root of `A`.

Indeed, put `g=gcd(ell,d)`, `ell=g*ell0`, `d=g*d0`. At each root `a` of
`A`, the first identity implies

    ell0 * ord_a(r) = d0 * ord_a(A),

so `ell0` divides `ord_a(A)`. If `ell0>1`, the leading relation is compatible
with all roots of `A` having multiplicity at least `ell0`; if `ell0=1`, it
places no restriction excluding multiplicity two or higher. A constant `A`
also has no root. The second identity only sets `g0` proportional to `A*r^L`
and adds no simple-root condition at this leading-coefficient level.

This is an obstruction to deriving the selector from the recorded leading
Euler/common-leading-form consequences, **not** a counterexample source. No
polynomials `P,Q` satisfying the full Keller and power identities have been
constructed here, and none of these formal choices is asserted to be an
admitted source or to preserve its actual prime records. The lower coefficient
equations for the same `P,Q`, including the full Jacobian/power rows, may
still rule out the no-simple-root strata; that implication is the precise
missing step.

## Scope disposition

Conditional on a simple root, the chart paper's entrance theorem remains as
reviewed. This test neither extends it to repeated-root/root-free cases nor
changes any actual prime, endpoint, or chart record. No construction of an
unrelated polynomial as a source, Newton/chart re-derivation, delay descent,
or promotion is claimed.
