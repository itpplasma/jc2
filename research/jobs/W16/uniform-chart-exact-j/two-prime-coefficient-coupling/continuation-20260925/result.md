# W16 two-prime coefficient stack: source-coverage gap

25 September 2026. Scoped continuation from base `a49fa8585de6c2513b23cbd4e6d954533e34fe73`.
The requested all-row cross-prime discriminator has no eligible source stratum
in the reviewed inputs. This is a coverage gap, not a proof that two-prime
sources are impossible.

## Scope checked

The target system is one unchanged pair `P,Q in C[x,y]` with
`J_(x,y)(P,Q)=kappa in C*`, expressed in the common linear source frame. For
each actual missing prime `M_i`, the chart data must come from that same source
and satisfy `x=w_i^(q_i)`, `u_i=w_i^(-1)`,
`c_i=w_i^(n_i)y+beta_i(w_i)`, `n_i=q_i+e_i`, with the exact membership rows
for the same coefficient arrays of `P,Q`. If a common Kummer compositum is
used, write `m=lcm_i(q_i)` and `E=K_source(z)`, `z^m=x`. For `m>1`, `E` is
an auxiliary extension of the source field `L=K_source=Frac(C[x,y])`; for
`q_i>1`, the individual chart field is likewise an extension, not an
identification with `K_source`.

For `F=P,Q`, write the unchanged source polynomial as
`F(X,Y)=sum_(j=0)^D f_j(X)Y^j`. Every actual prime imposes, on these same
`f_j`, the exact rows

```text
H_(i,ell,F)(w) = sum_(j=ell)^D binom(j,ell)
                  f_j(w^(q_i))*(-beta_i(w))^(j-ell)*w^(n_i*(D-j)),
deg_w H_(i,ell,F) <= n_i*D,       0 <= ell <= D,
```

alongside the one source equation `J_(x,y)(P,Q)=kappa in C*`.

## Admission finding

The reviewed source-to-chart coverage proves a chart separately for every
actual boundary prime of a hypothetical source. Write `r` for the number of
those primes. Each chart has `q_i,e_i>=1`,
`n_i=q_i+e_i`, and `beta_i in w_i C[w_i]` with some nonzero coefficient in
degrees `1,...,n_i-1` and no universal degree cap;
`q_i,e_i,beta_i` are witnesses attached to that actual prime and frame, not
freely selectable source invariants. For `q_i>1`, the chart is in an auxiliary
degree-`q_i` Kummer extension; only `u_i^(q_i)=1/x` is assured in the source
field.

The reviewed common-frame theorem takes the finite set of actual missing
primes as input. It chooses one linear coordinate with a pole at each member
and embeds their admitted charts into one common Kummer normalization. It does
not establish that the set has at least two members, nor that arbitrary
tuples `(q_i,e_i,beta_i)` can occur together. The reviewed actual-overlap
result likewise proves `V_i intersect V_j = X` only after distinct actual
primes are given. None of these source theorems supplies the missing
`r>=2` premise for a hypothetical W16 source.

## Coefficient-system disposition

The reviewed `W16_MULTIPRIME_COMMON_LEADING_FORM_BOUNDS` result correctly
stacks every membership row on the same source arrays and derives one common
leading factor `rho`, with each actual prime contributing top-row and
off-residue beta bounds. Its scope explicitly assumes at least two distinct
actual primes. It leaves the lower membership rows and remaining exact-J
coefficient equations uneliminated; constant `rho` can satisfy the displayed
bounds. I derived no further all-row obstruction and no complete control
satisfying the nonzero exact-J system.

The closest reviewed controls do not fill the gate: the general-`n` exact-row
interface is restricted to `q=1` and leaves the full system open; the low-beta
exclusion handles only its `q=1,e=2,beta=s+lambda*s^2` with `lambda!=0`,
partial-degree `(2,3)` profile;
the q>1 intersection result gives the source-image membership criterion but
does not create a multi-prime source; the Moskowicz filter applies only to
literal q=1 terminal profiles; and the full-tail integrality control proves
nonintegrality for a hypothetical selected-carrier pair without excluding
the full coefficient system. Zero-J controls do not meet `kappa!=0`.

## Result and first remaining implication

No source-admissible two-prime profile is established by the reviewed source
theorems available to this continuation. Choosing chart tuples by hand would
invent their joint realization; replacing the shared source arrays by
prime-specific arrays would also change the problem. The continuation
therefore returns the precise admission gap and makes no claim about
existence or nonexistence of a multi-prime Keller source.

The first remaining implication for this route is a source theorem proving
`r>=2` conditional on a hypothetical W16 source. A useful obstruction would
then also need restrictions on the actual two-prime tuples that leave a
profile not already eliminated by the applicable source-degree theorems;
the common-frame theorem only realizes the tuples supplied by the source.
Another route would need a source-valid all-row theorem that does not require
`r>=2`.

No queue, graph, `PLAN.md`, or promotion state was changed.
