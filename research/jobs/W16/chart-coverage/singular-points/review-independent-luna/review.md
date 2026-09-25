# Independent review: W16 singular-points chart coverage

25 September 2026. Independent scoped audit of `result.md`; no author file,
shared status, graph, queue, PLAN, or push performed.

## Freeze and verdict

The packet's result and candidate patch hashes match `freeze.json`. All five
listed input hashes also match their current bytes. The frozen base commit
`638e6689db33b17fec5a14e9947e5e32feec6b5d` is the checked-out `HEAD`. The
working tree contains extensive unrelated staged and untracked work; this
review leaves it intact.

**VERDICT: PASS WITH SCOPE, with one exact formula repair.** The accounting of
singular points and the retained source is sound under the cited BGV
statements and the frozen singular-chart adapter. The result correctly keeps
the partial opens prime-by-prime, distinguishes deleted infinity components
from the retained plane, and does not identify the Kummer cover with the
original source for `q>1`. One displayed Jacobian equality needs a missing
nonzero constant factor (below); it does not change any vanishing-order or
ramification conclusion.

## Point accounting

For each actual boundary prime `M_i`, Corollary 11.4 gives its own affine
normal open `V_i=X union M_i`, with `M_i ~= A1` and at most one singular point
on `V_i`. Any singular point of `Y` is outside the smooth open `X` and lies
on at least one actual boundary component. If it is omitted from `V_i` because
it lies on another boundary component, the corresponding `V_j` includes it.
This is a coverage argument across actual primes; it does not claim the
different `V_i` charts glue or that one chart covers all boundary components.
If the singular point lies on the retained `M_i`, the singular-chart adapter
places it at the quotient point represented upstairs by `(u,c)=(0,0)`.

For fixed `i`, the normalized base change `Z_i` is finite over `V_i` and is
exactly the Kummer base change over `X`:
`Spec C[w_i,y_i] -> Spec C[x_i,y_i]`, with `x_i=w_i^q_i`. Its reduced fiber
over infinity has components over `M_i`; retaining one and deleting the
others cannot delete points over `X`. The `A2_(c_i,u_i)` chart is only the
base patch `u_i=1/w_i` of the retained-component open. It misses the fiber
`x_i=0`; the companion `w_i` base patch restores it. Thus for `q_i=1` the
two-patch gluing is the original retained plane, while the single displayed
affine chart alone is not all of it.

When the stabilizer order is `g>=2`, the action
`(u,c) -> (epsilon*u, epsilon^(-e_i)*c)` has only the origin as a fixed
point because `gcd(g,e_i)=1`. The quotient point is therefore present in the
chart image and is isolated. The generic point of `u=0` remains generically
unramified in the normal direction even though the boundary map has
tangential degree `g`; the review does not promote this to étaleness at the
origin. Resolution exceptional curves are not among the `L_j` components,
and the result correctly says no resolution or lift has been constructed.

For `q_i>1`, the map over the retained plane is `(w_i,y_i)->(w_i^q_i,y_i)`,
of degree `q_i`, branched on `w_i=0` (`x_i=0`). Therefore
`K_cover=K_source(w_i)` with degree `q_i`; only `u_i^q_i=1/x_i` is guaranteed
to belong to the source field. The result states this correctly and does
not claim a source-isomorphic admission. Its literal-ring consumer uses the
power `u_i^q_i`, as required.

## Exact repair

In “Exact field/source distinction,” the result gives
`det d(x_i,y_i)/d(u_i,c_i)=-q_i*u_i^(e_i-1)`. This is correct for the
coordinate map. But the frozen chart theorem's equation for the pulled-back
Keller functions is

```text
Jac_(u_i,c_i)(P o lambda_i, Q o lambda_i)
  = -q_i*kappa*u_i^(e_i-1),
kappa = Jac_(x_i,y_i)(P,Q) in C*.
```

The result's earlier reference to “the normal direction” is about this same
different calculation and is sound; the bare coordinate-map determinant
must not be substituted for the `P,Q` Jacobian unless `kappa=1`. Suggested
repair: label the displayed determinant explicitly as the source-coordinate
map determinant, and add the pulled-back `P,Q` Jacobian equality with
`kappa_i` (or state a coordinate normalization that sets it to one).

The heading “What happens at the exceptional/isolated points” also groups
two different notions. Its text distinguishes quotient points from
resolution exceptional curves correctly, but “isolated/quotient singular
points” would be a clearer heading.

## Evidence

I checked the local BGV PDF, SHA-256
`814c3f2572f660a47778663384077d6357e9947f1585c1e16372f6cdbe138425`:
Theorem 11.2 (printed pp. 52–54), especially its connected affine normal
hypotheses, Kummer base change (3.c), and proof of (3.a); and Corollary 11.4
(printed p. 54) for the separate one-boundary opens and singular-point bound.
The chart adapter's frozen Luna review also repairs its pole-coordinate
bridge and records the quotient action and generic-normal-etale calculation.
This review is scoped to those claims; it establishes no universal prime or
chart selector, no cross-prime gluing, and no W16 closure.
