# Borisov k=3: the marked multiplicity-four germ

24 September 2026. **NARROWED, conditional on the complete-diagram source
entrance and pending fresh review.** This packet excludes the local case
`N=7` and gives the complete Puiseux/semigroup list permitted by the
normalized coordinate-degree and multiplicity data. It does not construct or
exclude the local finite germ for `N=8,9,10,11`, and gives no global Keller
realization.

## Conditional source and frozen entrance

Assume an actual plane Keller pair realizes the complete Borisov `k=3`
boundary diagram with the reviewed Figure 30 adjunction correction. The exact
screened entrance is the result at
`research/coord-20260924/queue-refresh-astra/borisov-k3/result.md`, SHA-256
`11dcacabf50a6da372fb5afb4e272af30a3ad2a7deb24032579d4ec719f9ba81`; its
review is `.../borisov-k3/review-luna-max/review.md` and returns
INDEPENDENT-PASS-WITH-SCOPE. The exact candidate-patch digest is
`561d0601ecd46f6afdf961608f56b1e3394e7e81a51163f59cd1ade008b5b065`.
The screen's entire conclusion remains conditional: Borisov leaves actual
framework/tubular-neighborhood realization open.

At the marked local germ, retain all screen conventions:

- quotient `1/4(1,1)`, scalar smooth cover `rho:(u,c) -> (epsilon*u,epsilon*c)`;
- sole ramification axis `D={u=0}`, normal index `e=7`;
- global and marked local residue degree one on the index-seven prime;
- orbit/local degree `N=7+Delta_loc`, with `0<=Delta_loc<=4`;
- normalized coordinate degrees `(9,6)`, branch multiplicity `m=4`, at least two
  Puiseux pairs;
- the reviewed cyclic-chart identity gives
  `b=25-N` and `mu(H)=4b-3=97-4N`.

`Delta_loc=N-7` is one summand of the separate global total Euler-defect
bound `<=4`; it is not `b`. The four index-one missing primes, all other
retained sheets, and all other local summands remain in the global ledger.

## Complete Puiseux and semigroup classification at degrees (9,6)

The list below is the complete set of topological branch types compatible
with a *primitive polynomial normalization parametrization* whose coordinate
degrees are exactly `(9,6)`, multiplicity is four, and there are at least two
Puiseux pairs. This is a list of necessary local branch profiles, not a list
of analytic isomorphism classes or finite-map controls. For every `N=7,...,11`
the degree/multiplicity list is the same; the independent local-cover test
below then removes `N=7`.

| Characteristic exponents `(4,beta1,beta2)` | Value semigroup | Branch `mu` / conductor | Generic polar intersection `mu+m-1` |
|---|---|---:|---:|
| `(4,6,7)` | `<4,6,13>` | 16 | 19 |
| `(4,6,9)` | `<4,6,15>` | 18 | 21 |
| `(4,6,11)` | `<4,6,17>` | 20 | 23 |
| `(4,6,13)` | `<4,6,19>` | 22 | 25 |
| `(4,6,15)` | `<4,6,21>` | 24 | 27 |
| `(4,10,11)` | `<4,10,21>` | 28 | 31 |
| `(4,10,13)` | `<4,10,23>` | 30 | 33 |

The branch Milnor number/conductor in this table is not `mu(H)`: `H` is the
pullback of a generic target line to the smooth order-four cover, a different
germ. In particular there is no claimed equality between the table's branch
polar intersection and `97-4N`.

### Completeness proof

Translate the marked normalization parameter to `t=0`. Coordinate functions
are polynomials of exact degrees 9 and 6. Multiplicity four means exactly one
coordinate has order four; call it `x`. If the degree-six coordinate has order
four, take `x=q=t^4(1+a t+b t^2)` after scaling. Subtract a scalar multiple
of `x` from the degree-nine coordinate and call the result `y`; then
`deg(y)=9`, `ord(y)>4`. In the fourth-root parameter `tau`, `x=tau^4`, the
Puiseux exponents are precisely the exponents of `y(t(tau))` not divisible by
four, after removing the divisible terms by a series in `x`.

A two-pair branch has first characteristic exponent `beta1` even with
`gcd(4,beta1)=2`. If `ord(y)` is not four-divisible, this first drop occurs
by degree 9. Otherwise the only possible starting order is 8, so
`y=c8*t^8+c9*t^9`, `c8!=0`. An exponent drop later than 10 would require the
non-four-divisible coefficients at tau^9, tau^10, and tau^11 to vanish.
Equivalently, for some scalar A, `y-A*x^2` would have order at least 12.
Comparing t^8,t^9 sets `A=c8`, `c9=2*a*c8`; comparing t^10,t^11 then gives
`a^2+2*b=0` and `2*a*b=0`. These force `a=b=0`, contrary to `deg(x)=6`.
Thus the only composite first drops are `beta1=6` and `beta1=10`.

For `beta1=6`, write `y=sum_(k=6)^9 c_k t^k`, `c6!=0`. If `a=0`, then
`t(tau)` is odd, so the first odd term is `c7*t^7` or, if that vanishes,
`c9*t^9`; if both vanish, `x,y` are even in `t` and the parametrization is
not primitive. This gives `beta2=7,9`.

If `a!=0`, scale `a=c6=1`. Lagrange inversion gives the exact coefficient
formula

`[tau^n]y(t(tau)) = sum_(k=6)^9 (k*c_k/n) [z^(n-k)](1+z+b*z^2)^(-n/4)`.

For `beta2>11`, coefficients at odd exponents 7, 9, 11 must vanish. Their
linear system has determinant proportional to `6b+5`; at `b=-5/6` the
augmented rank is larger than the coefficient rank, so there is no solution.
Away from that value the unique solution is

`c7=3/2`,
`c8=3*(144*b^2+232*b+37)/(64*(6*b+5))`,
`c9=(180*b-19)/(32*(6*b+5))`.

The coefficient at exponent 13 is
`51*(4b-1)^2*(18b+5)/(1024*(6b+5))`. If nonzero, `beta2=13`. At
`b=-5/18` it vanishes and the coefficient at exponent 15 is exactly
`157757/1105920`, so `beta2=15`. The remaining root `b=1/4` gives
`x=h^2,y=h^3` with `h=t^2*(1+t/2)`; this is not a degree-one normalization
parameter (indeed `deg h=3`) and violates the screened residue-degree-one
entrance. At the `beta2=15` example, the simpler polynomial `y^2-x^3` can
have order 14; this is already a value of `<4,6>` and does not detect the
new semigroup generator 21. This yields exactly
`beta2=7,9,11,13,15` for `beta1=6`.
The rational coefficient calculation is reproduced in `series-certificate.py`;
the argument above supplies the unbounded-exponent completeness step.

For `beta1=10`, the order-eight coordinate must be
`y=t^8+2a*t^9` after scaling; `a!=0` because `deg(y)=9`. Scale `a=1`.
Subtracting `x^2` leaves
`z=-(1+2b)t^10-2b*t^11-b^2*t^12`; `beta1=10` requires `1+2b!=0`.
Applying the same Lagrange formula to `z`, the coefficient at exponent 11 is
`(6b+5)/2`. It is nonzero generically; at `b=-5/6` it vanishes but the
coefficient at exponent 13 is `85/24`. Hence `beta2=11` or `13` only.

If instead the degree-six coordinate has order greater than four, order five
would give a one-pair branch and is excluded. Order six forces that coordinate
to be a scalar multiple of `t^6`. The degree-nine coordinate is
`x=t^4 U(t)`, with `deg U=5`. In `tau^4=x`, the other coordinate becomes
`tau^6 U(t(tau))^(-3/2)`. Its first characteristic exponent is 6; the first
odd coefficient of `U` has degree 1, 3, or 5 and produces the second
characteristic exponent 7, 9, or 11. If all odd coefficients vanish, both
coordinates factor through `t^2`, contradicting primitivity. This adds no new
types.

For characteristic data `(4,beta1,beta2)`, the semigroup generators are
`<4,beta1,beta1+beta2>` and the irreducible-branch conductor is
`2*beta1+beta2-3`; the generic-polar intersection is conductor plus `m-1=3`.
These formulas produce the table. Exact degree-nine/six polynomial examples
for all seven rows are

| Characteristic exponents | `x(t)` of degree 6 | `y(t)` of degree 9 |
|---|---|---|
| `(4,6,7)` | `t^4+t^6` | `t^6+t^7+t^9` |
| `(4,6,9)` | `t^4+t^6` | `t^6+t^9` |
| `(4,6,11)` | `t^4+t^5+t^6` | `t^6+(3/2)t^7-(49/16)t^9` |
| `(4,6,13)` | `t^4+t^5+t^6` | `t^6+(3/2)t^7+(1239/704)t^8+(161/352)t^9` |
| `(4,6,15)` | `t^4+t^5-(5/18)t^6` | `t^6+(3/2)t^7-(147/640)t^8-(207/320)t^9` |
| `(4,10,11)` | `t^4+t^5+t^6` | `t^8+2t^9` |
| `(4,10,13)` | `t^4+t^5-(5/6)t^6` | `t^8+2t^9` |

These parametrizations have global degree one onto their image, as required by
`f_7=1`. Indeed, any degree greater than one of `t -> image` divides both
coordinate degrees, hence would be three. The normalization of the image is
`A^1` (there is one place at infinity), so this would factor the pair through
a polynomial `h` of degree three, with outer coordinate degrees two and
three. If `h` is unramified at the marked parameter, both local coordinate
orders are at most three, contrary to multiplicity four. If `h` is ramified,
the parametrization is locally imprimitive. Both alternatives contradict the
branch data. The exact Lagrange coefficients for these examples are checked in
`series-certificate.py`. These are branch parametrizations only; no finite-map
germ with the marked quotient or polar data is asserted.

## Independent cover-complement obstruction: N=7 is impossible

Work only in the marked local summand, not in the entire global fiber. The
reviewed cyclic-chart adapter says the smooth order-four cover induces a
finite germ of degree `4*N`, and its Jacobian divisor is exactly
`6D`. The restriction of `D` to the target branch has local degree `4*f_z=4`
(the order-four quotient factor times the marked residue degree one), while
the transverse index is 7. Thus `D` accounts for `7*4=28` sheets over the
branch in this germ. For `N=7`, the full local degree is also `4*N=28`.
The reviewed same-source orbit decomposition says the ramified orbit support
is at least 7 and the local excess is exactly `Delta_loc=N-7`; when this
excess is zero, there are no additional local sheets over `beta`. Equivalently,
the positive divisor `F^*(beta)` has only the component `D`: any other
component would map onto `beta` under the finite germ and add positive degree
over a generic nearby point. This proves the full reduced inverse-image
identity `F^{-1}(beta)_red=D` as a germ, not merely generic saturation.
The branch locus of the smooth-cover germ is exactly the irreducible target
branch `beta`, since its Jacobian is a unit away from `D`.

Removing these loci therefore gives a connected unbranched degree-28 cover
of germs

`(C^2 minus D) -> (C^2 minus beta)`.

The source complement has fundamental group `Z`, so the target branch-knot
group would have a finite-index cyclic subgroup. This is impossible for a
singular irreducible plane branch: its link complement fibers over the circle,
and its commutator subgroup is free of rank the positive Milnor number
(Milnor, *Singular Points of Complex Hypersurfaces*, §10, Corollary 10.2).
The source is [Milnor's *Singular Points of Complex Hypersurfaces*](https://doi.org/10.1515/9781400881819).
Every branch in the table is singular (`mu>=16`), so that free group has rank
at least two and is not virtually cyclic. A subgroup of a virtually cyclic
group is virtually cyclic, giving the contradiction. Hence `N=7` is excluded.
Other global retained sheets and the four index-one missing primes are not
removed by this argument: they belong to other local summands or other target
branches and remain in the separate whole-source ledger.

The covering removes only the discriminant of the selected finite germ. Any
other target-support branch through the same target point is etale in this
summand, because the reviewed Jacobian divisor has no component besides `D`;
its sheets stay in the source and target complements. Distinct global source
points over the target point are separate finite germs and are not discarded
from the original total-degree or Euler-defect accounting.

The argument uses only the local degree, residue and Jacobian data plus the
plane-branch link topology; it does not identify `Delta_loc` with `b`, and it
does not assume any of the one-pair LC-k exclusions.

## Residual N table, sharpness, and next terminal test

| `N` | `Delta_loc=N-7` (global Euler summand) | reviewed `mu(H)=97-4N` | status |
|---:|---:|---:|---|
| 7 | 0 | 69 | excluded by cover-complement argument |
| 8 | 1 | 65 | unresolved |
| 9 | 2 | 61 | unresolved |
| 10 | 3 | 57 | unresolved |
| 11 | 4 | 53 | unresolved |

- **sharpness_before:** `L3/L4`, marked quotient/order and branch data fixed,
  but arbitrary Puiseux profile and five N-values remain.
- **sharpness_after:** `L4`, seven explicit semigroup/characteristic profiles,
  and only `N=8,9,10,11` survive this local obstruction.
- **information_removed:** all other multiplicity-four, multi-pair branch
  profiles at degrees `(9,6)`, plus the `N=7` marked local summand.
- **equivalence_wall:** no. This exact local finite-germ sector remains
  narrower than global Keller realization; the simultaneous retained-sheet
  and complete-diagram conditions are still unproved.
- **next_terminal_test:** for the seven iterated-torus branch types and each
  `N=8,...,11`, decide existence of the marked order-four finite germ with
  one index-seven axis, local orbit `N`, `mu(H)=97-4N`, and the full retained
  unramified sheet contribution `Delta_loc=N-7`. A useful first falsifier is
  whether the branch-link group has a compatible connected local monodromy
  action with meridian cycle type `(7,1^Delta_loc)` whose smooth-cover filling
  is the complement of the required source curve arrangement. Keep the total
  Euler-defect budget `<=4` separate and keep every other source sheet.

This packet is conditional on the exact screen above. It is neither an
actual Keller pair nor a global Jacobian-conjecture conclusion.
