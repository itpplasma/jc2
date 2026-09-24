# Higher projection degree: a Chebyshev full-complement frame

24 September 2026. `AUTHOR-PROOF`; fresh independent review required.
This packet is restricted to projection degree `r>=5`; the reviewed ordinary,
trigonal, and quartic sectors are not re-proved here.

## Frontier packet

**Terminal claim.** Fix `r>=5`, positive integers `a_1,...,a_{r-1}`, put
`A=sum a_i` and `N=2A+2r-2`, and let `s>=N+3` with `gcd(r,s)=1`. For a
finite birational polynomial curve `(p,q)` of degrees `(r,s)`, suppose `p'`
has `r-1` simple roots whose images are isolated unibranch
`A_(2a_i)` points, and every other finite singularity is a contact of two
smooth branches. The exact-cusp nodal carrier has a full-complement marked
frame with `r` positive meridians and cusp groups the edge groups of a path
on them. Under the same original-plane branch-separation and saturated-source
contracts used by the current FF node, the source-qualified carrier is
excluded as a sole irreducible active support (inactive decorations retained).

**Established inputs.** The quartic arbitrary-cusp packet supplies the
formal Morse-coordinate jet language, incidence-boundary checks, simultaneous
resolution with the infinity line, and the same-source contact quotient in
the degree-four instance. The current source contract supplies disjoint
supports for two smooth branch factors and the positive saturated Euler
budget. These are interfaces, not an assertion that a quartic tube group is
the higher-degree full complement.

**First gap tested.** Repeated Chebyshev critical values `+/-1` might have
prevented one based path frame, or might have forced coincident cusp images.
The exact Hermite anchor below removes both possibilities.

**Falsifier.** A repeated endpoint pair that is not an adjacent edge, a
forced equality `q(c_i)=q(c_j)` whenever `T_r(c_i)=T_r(c_j)`, a bad incidence
that fills the fixed-jet coefficient space, or an infinity collision despite
`gcd(r,s)=1` would stop the argument.

## 1. Exact cusp-jet bundle and Hermite anchor

Label the simple critical parameters `c_1,...,c_{r-1}`. Write

```
B = {(a,b,c_1,...,c_{r-1}): a!=0, c_i!=c_j},
p'(t)=a product_i(t-c_i), p(0)=b.
```

This is a smooth irreducible labelled coefficient space. Put
`k_i=p''(c_i)/2 != 0`, `u=t-c_i`, and define the formal Morse coordinate

```
z_i=u*sqrt((p(c_i+u)-p(c_i))/(k_i*u^2)) = u+O(u^2),
p-p(c_i)=k_i z_i^2.
```

The square root has constant term one. Its finite coefficients, and those of
the inverse `u_i(z)`, are regular on `B` after inverting only `k_i`.
For `q in C[t]_(<=s)` let

```
L_ij(q) = [z^(2j+1)] q(c_i+u_i(z)).
```

After subtracting the even analytic part (a function of `p-p(c_i)`), the
germ is `A_(2a_i)` exactly when

```
L_i0=...=L_i,a_i-1=0,  L_i,a_i != 0.                 (1)
```

The vanishing map has rank exactly `A` at every point of `B`. Indeed,
ordinary Hermite interpolation independently prescribes all `q`-jets modulo
the pairwise-coprime ideals `(t-c_i)^(2a_i+2)`, whose total length is `N`.
Changing from `u` to `z_i` is an invertible triangular map on each jet ring,
so the displayed odd coefficients can be prescribed independently. Hence
the kernels form a rank `s+1-A` vector bundle `E` over `B`.

For an exact real anchor take `p=T_r` and `c_i=cos(i*pi/r)`. The formal
coordinates have real coefficients. Choose pairwise distinct real numbers
`beta_i`, and let `q_0` be the unique Hermite interpolant of degree `<N`
with

```
q_0(c_i+u) = beta_i + z_i(u)^(2a_i+1) mod u^(2a_i+2).
```

Set

```
R(t)=product_i(t-c_i)^(2a_i+2),  q_h=q_0+R h,
deg(h)<=s-N.                                             (2)
```

Then `q_h` has the same cusp jets and cusp values. Since `s-N>=3`, the
top coefficient can be made nonzero and the first nonzero odd cusp
coefficients stay nonzero. Everything is real for real `h`. The critical
values of `T_r` are `(-1)^i`, but the distinct `beta_i` separate all cusp
points lying over the same endpoint value. This is the required exact real
anchor mechanism, not a generic claim that a Chebyshev fibre is already
marked.

For the bounded reproducible check, `r=5`, `a_i=1`, `s=19`, the script
`check_anchor.sage` solves the sixteen exact `AA` Hermite equations, adds
`R*t^3`, verifies `deg(q)=19`, `p'|q'`, all four A2 jets, and separation of
the repeated `T_5` critical values. It also checks the endpoint edge map for
`r=5,...,10`; its log is `check_anchor.log`.

## 2. Nodal locus, collisions, and infinity

Inside the exact-cusp part of `E`, require distinct cusp images, no extra
normalization preimage at a cusp, and only transverse double images away from
the prescribed cusps. Call the locus `U`.

For regular off-diagonal pairs put

```
X = {(t,z): p(t)=p(z), t!=z, p'(t)p'(z)!=0}.
```

A nontransverse image imposes

```
q(t)=q(z),
q'(t)/p'(t)=q'(z)/p'(z).                             (3)
```

For fixed `(t,z)` these are independent conditions on the fixed-`p` family
(2): `R(t),R(z)` are nonzero, and cubic Hermite interpolation in `h` sets
the two values and two first derivatives independently. Since `X` has
dimension one and `deg(h)>=3`, the bad incidence has codimension at least
one after projection to the coefficient space. For three distinct regular
points in one `p`-fibre, equality of the three `q` values imposes two
independent conditions by degree-two interpolation. Fourfold images contain
triples.

The remaining finite boundary cases are explicit. A regular point over a
critical value can coincide with a prescribed cusp only on a proper affine
hyperplane because `R(t)!=0`. Distinct critical points over a repeated
critical value are separated by the chosen `beta_i`; their local odd
coefficient excludes a new collision approaching a critical diagonal. A
regular diagonal is excluded by local injectivity of `p`. These observations
also handle partial diagonals in triple incidences.

There is no boundary at infinity. If `t,z` is an off-diagonal equal-`p`
pair with `t` tending to infinity, then `z/t` tends to a nontrivial
`r`-th root of unity `xi`. The leading difference of the q-values is

```
q(t)-q(z) = b_s(1-xi^s)t^s + lower terms.
```

It is nonzero because `b_s!=0` and `gcd(r,s)=1`. Thus no collision escapes
through infinity, uniformly on compact coefficient neighbourhoods with the
two leading coefficients nonzero. Compactifying the pair and triple
incidences therefore makes their bad projections closed and proper. The
real points are Zariski dense in this real-defined coefficient space, so a
real `h` lies in `U`; in particular `U` is nonempty.

The projective image has degree `s` and one place at infinity. In local
coordinates there its orders are `(s-r,s)`, so

```
delta_infinity=(s-r-1)(s-1)/2,
sum finite delta=(r-1)(s-1)/2.
```

Thus a nodal anchor has exactly `(r-1)(s-1)/2-A` residual nodes. This is
nonnegative in the stated range and is an independent genus/infinity audit.

## 3. Connected marked transport and the Chebyshev frame

The exact-cusp bundle `E` is smooth and irreducible. The conditions defining
`U` are a nonempty Zariski open, hence `U` is path connected over `C`.
Along a path in `U`, the finite cusp germs and nodes have fixed embedded
types, while the infinity branch has the fixed coprime pair `(s-r,s)` and
fixed contact `s` with the line at infinity. The labelled point-blowup
resolution of the curve together with that line varies by smooth sections;
trivializing the resolved normal-crossing pair and descending the exceptional
fibres transports one marked plane pair. This transports the actual local
group inclusions and the generic meridian frame, rather than only an
abstract group isomorphism.

For the real anchor `p=T_r`, choose `x_0 in (-1,1)` avoiding node values.
The `r` roots of `T_r(t)=x_0` are real and ordered, with positive meridians
`g_1,...,g_r`. As `x` approaches `+1` or `-1`, the two roots at each
critical `c_i` form an adjacent pair. The critical points over `+1` and
`-1` alternate in the ordered fibre; the endpoint pair edges are exactly

```
(g_1,g_2), (g_2,g_3), ..., (g_(r-1),g_r),
```

in reverse order as `i` increases. Several such pairs arrive at one endpoint
simultaneously, but their plane cusp points have distinct `q(c_i)=beta_i`.
Their Milnor disks are disjoint, so all local groups are acquired in the
same based frame. Every ordinary node met by the real corridor is handled
in its two-puncture disk; the node commutator makes its half-twist conjugation
trivial in the full complement, and simultaneous disjoint node disks
commute. Zariski--van Kampen for the finite projection says this generic
fibre generates the full affine complement, not merely a tube subgroup.

Consequently, with the cusp labels ordered along this path,

```
G=pi_1(C^2\C)=<g_1,...,g_r>,
K_i=<g_i,g_(i+1)>  (1<=i<r).                         (4)
```

The `r=5,...,10` endpoint calculation in `check_anchor.log` is a finite
sanity check of the repeated-value combinatorics; (4) is the general
Chebyshev argument.

## 4. Full-complement action inequality

Let a transitive action of `G` on `Omega` have degree `mu>1`, and let `w`
be the support size of a positive meridian. All `g_i` have support `w`.
Put `A_i=supp(K_i)` and `delta_i=|A_i|-w`. Since (4) generates the full
group, the union of the supports of the `g_i` is all of `Omega`; otherwise
the omitted letters would form a fixed singleton orbit. Growing the path
edge by edge gives

```
mu <= |A_1| + sum_(i=2)^(r-1)(|A_i|-w)
   = w + sum_(i=1)^(r-1) delta_i.                       (5)
```

This is the higher-degree full-complement FF inequality. It uses one common
frame and shared meridians; it is not an inference from isolated tube groups
or from an abstract normalization graph.

## 5. Same original-source contact quotient

Suppose the original source curve has the stated smooth two-branch contacts.
Use (2) with a sufficiently small generic `h` so every such contact of order
`n` splits into `n` ordinary nodes while the exact cusp germs and values stay
fixed. Both contact branches are regular for `p`, so a small pair disk is
disjoint from the other `p`-sheets. The embedded `B_2` calculation inside
`B_r`, with the same external connector, gives the marked quotient

```
G_nodal = G_original / << [rho_j,sigma_j] >>,           (6)
```

where `rho_j,sigma_j` are the two original based branch meridians. Disjoint
disks handle simultaneous contacts and contacts in a critical x-fibre.
The original finite-normalizer branch-separation contract makes these two
meridians act on disjoint sheet supports, so every added commutator acts
trivially. The original transitive action therefore factors through (6),
retaining `mu`, `w`, and the marked cusp subgroup images. The deformation is
never treated as a Keller map.

The same saturated source ledger then gives, with `u` the index-one omissions,

```
mu - w - sum_i delta_i = 1+u > 0.                      (7)
```

Smooth contacts contribute zero local defect; each isolated cusp contributes
the corresponding `delta_i`. Equations (5) and (7) contradict. This last
sentence is conditional on the existing source contract at projection degree
`r`; the unconditional new result is the full-complement nodal frame and
inequality (4)--(5).

## Scope and first missing review

The repeated-value falsifier is defeated: Hermite values separate the cusp
points, endpoint pairs are the path edges, and the infinity roots cannot
collide under `gcd(r,s)=1`. The exact scope is `r>=5`, all `r-1` critical
parameters simple and cuspidal, `s>=2A+2r+1`, and coprime `(r,s)`; all
ordinary, trigonal, and quartic sectors are merely subtracted from the
allocation and not reproved.

The first item requiring a fresh independent review is the higher-r marked
contact quotient/source-contract adapter in (6)--(7), especially simultaneous
pair disks when several critical values coincide. No failure was found in the
Chebyshev frame, Hermite rank, collision incidence, or infinity audit.

