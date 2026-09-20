# Nori failure does not force cusp extremality or a graph dual

20 September 2026. **AUTHOR-PROOF / exact geometric falsifiers; independent
review pending.** Author: Astra discovery worker. Read base:
`f6628facc38a5dc4f98817000eb36a937b0d0e82` (advanced from the assignment's
`682c65de`). Scope: primitive polynomial parametrizations over C, coprime
degrees `2 <= r < s`, and only ordinary affine nodes and cusps. Consumers:
the target-geometry pruning stage of C/01 and any proposed universal adapter
from Nori failure to the graph-dual/braid family. No Keller source is claimed.

Dependencies read: C/01 (coprime infinity resolution and cusp cost), C/06
(general ledger), C/16 (distinction between simultaneous and individual
resolution), and current C/14 (the precise degree-(3,4) graph-dual adapter).
The mathematical inputs used below are C/01's formulas, conditionally at
their established review scope. The counterexamples and derivative theorem
are proved here. No assertion about their complement groups is needed.

## 1. All-degree derivative restrictions and the exact graph-dual adapter

Let `(p,q)` have degrees `(r,s)` as above and image with exactly `c` ordinary
cusps and `n` ordinary nodes. Put `g=gcd(p',q')`, chosen monic. Then

    deg g=c,    g is squarefree,    c<=r-1.

Indeed a proper normalization map is immersive at the preimages of smooth
points and ordinary nodes. At an ordinary cusp its coordinate derivative
vector has common vanishing order exactly one: in any invertible linear
coordinates the minimum coordinate order of the branch is two. These are
all the points, so they account for exactly the roots and multiplicities of
`g`. Coprime coordinate degrees ensure properness: the function-field degree
of the parametrization divides both degrees.

Write `p'=g A`, `q'=g B` and `e=r-1-c`. The polynomials `A,B` are coprime,
and

    deg A=e,    deg B=s-r+e.

Consequently the tangent-direction map on the normalization,

    gamma: P1 -> P1,       gamma(t)=[A(t):B(t)],

has degree `s-r+e`. Here this is the affine tangent-direction map, not the
map to the full projective dual plane. There is no cancellation, and at
infinity the homogenized B-coordinate is nonzero. An invertible affine
target change composes gamma with a projective linear transformation; a
reparametrization composes with an automorphism of the normalization.
Thus this degree is an affine invariant of the curve.

C/01 gives for the minimal admissible resolution

    M=r+s-1-4c = s-3r+3+4e,
    2n+2c=(r-1)(s-1).

It follows in every degree that

    M<=0  ==>  0<=e<=floor((3r-s-3)/4),    s<=3r-3.

In particular `s>=3r-2` is an infinite degree sector in which this
nodes-and-ordinary-cusps class always has positive Nori margin, independently
of coefficients. This conclusion is not a restriction on higher cusps,
multiple components, or noncoprime degrees.

The graph-dual adapter has an exact additional condition:

    deg gamma=1  <=>  s=r+1 and c=r-1.

In that case `A` is a nonzero constant and `B/A=alpha*t+beta` with
`alpha!=0`. Replacing q by `(q-beta*p)/alpha` makes `q'=t*p'`.
Set `f=t*p-q`; then `f'=p`, and

    (p,q)=(f', t*f'-f).

This is literally the polynomial dual of the graph of f. Conversely such
a parametrization has derivative vector `f''*(1,t)` and gamma of degree
one. Thus maximal cusp count alone does not imply a graph dual; the adjacent
degree condition is indispensable. This proof gives the actual affine map,
not an identification inferred from singularity counts.

## 2. Strict negative margin outside the graph-dual family

Consider

    p=t^3-3t,       q=t^5-(5/3)*t^3.

Degrees `(3,5)` are coprime. Hence this is the proper polynomial
normalization of an irreducible curve, finite onto its image, with one place
at infinity. (Finiteness also follows because t is integral over C[p].)
Its only nonimmersive parameters are `t=+1,-1`, since

    p'=3(t^2-1),       q'=5t^2(t^2-1).

At these parameters the determinant `p''q'''-q''p'''=240t^3` is nonzero,
so the branches are ordinary cusps.

Here is a complete collision calculation. For distinct parameters t,u,
the equality of p-values says

    t^2+tu+u^2=3.

Put `v=tu`. Reducing the divided difference `(q(t)-q(u))/(t-u)` with
this equation gives `-(v-1)(v+4)`. The alternative `v=1` implies
`(t-u)^2=3-3v=0`, contradicting distinctness. Thus every collision has

    tu=-4,       (t+u)^2=-1,       (t-u)^2=15.

Each of the two values `t+u=+i,-i` determines one unordered pair of
distinct roots of `X^2-(t+u)X-4`; these are exactly two collisions.
Their parameters are neither zero nor +/-1. A triple collision is
impossible: for three distinct parameters each pair product would have
to equal -4. A cusp cannot meet another branch, since its parameter would
have to occur in one of the two displayed pairs, which it does not.

At a collision the two tangent slopes are `(5/3)t^2` and `(5/3)u^2`.
They differ because `t!=u` and `t+u!=0`. Both collisions are therefore
ordinary nodes. These arguments exhaust every possible singularity of a
proper normalization. Thus `c=2`, `n=2`, agreeing with `2c+2n=8`.

The minimal admissible margin is

    M=3+5-1-4*2=-1.

Nevertheless `deg gamma=2`, so this curve is not affinely equivalent to
any polynomial graph dual. In particular it has no adapter to the
degree-(r,r+1) graph-dual family merely from Nori failure. This example is
cusp-extremal (`c=r-1`), so the next control separately attacks that part
of the proposed classification.

## 3. Zero margin without maximal cusp count

Consider

    p=t^4/4-t^2/2,       q=t^5/5+t^3/3-2t.

Again coprimality gives properness, finiteness and one place at infinity.
Here

    p'=t(t^2-1),    q'=(t^2-1)(t^2+2),    gcd(p',q')=t^2-1.

The two nonimmersive parameters are +/-1. The cusp determinant is
`2*(6t^4-9t^2-1)`, equal to -8 at each; both cusps are ordinary.
The p-coordinate collision equation factors as

    (t-u)(t+u)(t^2+u^2-2)=0.

For distinct t,u there are two cases.

* If `u=-t`, q-equality is `q(t)=0`. Excluding t=0, let z=t^2;
  then `3z^2+5z-30=0`. Its two roots are nonzero and distinct, producing
  two unordered pairs. Neither z=1 nor z=-2 is a root. The tangent slopes
  `t+2/t` and `-t-2/t` are distinct, so both are transverse collisions.
* If `t^2+u^2=2`, put v=tu. The q divided difference becomes
  `-(v-1)(3v-8)/15`. The value v=1 gives t=u and is discarded.
  Thus `v=8/3`, `(t+u)^2=22/3`, `(t-u)^2=-10/3`, producing exactly
  two further unordered pairs. Their parameters are nonzero and not +/-1.
  Their slope difference is `(t-u)*(1-2/v)`, which is nonzero.

These two cases cannot overlap: an opposite pair in the second case would
have `v=-1`, not `8/3`. There is no triple collision. Indeed for a fixed
p-value the possible parameters are `+t,-t,+u,-u` with `t^2+u^2=2`.
Three distinct choices include an opposite pair. Their common q-value
would then be zero, forcing two roots z and `2-z` of `3z^2+5z-30`.
The roots instead sum to `-5/3`; the repeated possibility z=1 is also
not a root. Neither cusp meets another branch: a parameter +/-1 has only
the alternative -/+1 over its p-value, and their nonzero q-values are
opposite. Hence the list is complete: exactly two ordinary cusps and four
ordinary nodes, again agreeing with the genus formula.

Now

    (r,s,c,n)=(4,5,2,4),    M=4+5-1-8=0,    c<r-1.

This disproves `M<=0 => c=r-1`. Its tangent-direction degree is also two,
so it is outside the affine graph-dual family.

## 4. Resolution convention, evidence and remaining boundary

Both margins use precisely the C/01 infinity resolution and the three
necessary blowups `2,1,1` at each ordinary cusp, retaining the ordinary
nodes. For a cusp the first blowup leaves a smooth branch tangent to the
exceptional curve; the second leaves it at a boundary crossing; the third
separates that crossing. All three are necessary under the stipulated
admissibility condition. At infinity the coprime Euclidean sequence stops
at the first transverse intersection with a smooth boundary point. Thus
no optional extra smooth blowups manufacture these failures. The margins
are respectively -1 and 0 on the minimal admissible resolution.

An author SymPy 1.14.0 exact-rational replay verified both gcds, both
displayed cusp determinants, and both reduced q collision equations;
exit status zero. An initial attempt omitted `domain=QQ` in the reduction
and failed with a rational-to-integer coercion error; correcting the domain
gave the displayed identities. This computation is supporting algebra,
not an independent review or a substitute for the exhaustive proofs above.

**Retained conclusion:** Nori failure does not force either maximal cusp
count or the graph-dual geometry. The all-degree derivative inequality and
degree-one tangent-direction adapter are valid proposed pruning tools.
**Non-claims:** no complement group is computed here; being outside the
graph-dual family does not prove a group is not abstractly B_n. No example
is asserted to be an actual Keller nonproper set, and no Keller
counterexample or unrestricted source exclusion follows. Any proposal
restricted to *actual Keller sources* still needs a source-forcing theorem
that excludes these target-only controls for an independently proved reason.
