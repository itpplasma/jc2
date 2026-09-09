# Source invariance of the nondividing degree ratio

Author argument recovered from the stopped inversion worker, 9 September
2026; independent review pending. This is a restriction on polynomial
reductions, not an unrestricted inversion proof.

## Positive weighted degrees

Let `(P,Q)` be a plane Keller pair with both components nonlinear. For
every positive weight vector `w=(a,b)`, let `deg_w` denote weighted degree.
Then

    deg_w(Q)/deg_w(P)=deg(Q)/deg(P).

To prove this, first note that

    deg_w(P)+deg_w(Q)>a+b.

Indeed, at least one component depends on the variable of larger weight,
because the Jacobian is nonzero. That component has weighted degree at
least `max(a,b)`. The other component is nonlinear and therefore has
weighted degree at least `2 min(a,b)`.

Away from the finitely many walls where leading monomials tie, write the
leading exponent vectors as `(i,j)` and `(k,l)`. Their top Jacobian term
must vanish, because its weight is positive whereas the actual Jacobian is
constant. Thus `il-jk=0`. Both vectors are nonzero and have nonnegative
entries, so they are positive rational multiples of one another. The ratio
of weighted degrees is consequently constant in each chamber.

The weighted degrees are continuous positive functions of the weights.
There are finitely many chambers, and the positive weight cone is connected.
The continuous ratio with finitely many values must be constant throughout
that cone, including its walls. Evaluating at `(1,1)` proves the claim.

## Polynomial source changes

Suppose

    deg P=K d,    deg Q=K e,    gcd(d,e)=1,    d,e>1.

Let the second weight tend to zero in the preceding identity. It follows
that

    deg_x P=d k_x,    deg_x Q=e k_x

for a positive integer `k_x`. Positivity follows because at least one
component depends on `x`, and the proportionality forces both to do so.
Similarly `deg_y P=d k_y`, `deg_y Q=e k_y`, with `k_y>0`.

A triangular source automorphism

    (x,y) -> (a x+h(y), b y+c),    a b != 0,

preserves both degrees in `x`. The transformed components therefore remain
nonlinear. Applying the weighted-degree identity to the transformed Keller
pair and taking the same limit shows that their ordinary degree ratio is
still `d:e`. Interchanging the source variables also preserves it. Jung's
generation theorem for actual plane automorphisms now gives, for every
polynomial source automorphism `beta`,

    deg(P composed with beta)=K_beta d,
    deg(Q composed with beta)=K_beta e

for some positive integer `K_beta`. In particular no such source change
can make either component linear or turn this ratio into a dividing one.
The common scale `K_beta` is not claimed to remain constant.

## Mixed source and target operations

Left composition by a target automorphism commutes with right composition
by a source automorphism. Every finite mixed sequence is therefore of the
form `alpha composed with F composed with beta`.

For fixed `beta`, the exact target-coordinate minimum already proved in
`target-coordinate-minimum.md` applies with the unchanged coprime weights
`d,e` and the new scale `K_beta`. Consequently

    min_(alpha,beta) min(deg(alpha F beta)_1,deg(alpha F beta)_2)
      = min(d,e) min_beta K_beta.

The last minimum exists because the possible scales are positive integers.
Existence is not a reduction algorithm, and it supplies no contradiction.
The missing step is to exclude a nondividing Keller pair at a minimum
source scale, or to construct an inverse by a method that does not require
decreasing this degree. Source changes can remove prior degree inflation;
there is no claim that the original scale is already minimal.

## Provenance and status

The Astra-max worker derived the weighted-ratio and source-invariance
argument before the user stopped the run. The controller supplied the
commuting left/right action reduction and assembled the proof above.
The only external group-generation input is Jung's theorem for known
automorphisms, with the checked primary source already recorded in
`target-coordinate-minimum.md`: Nguyen Van Chau,
[*A Simple Proof of Jung's Theorem on Polynomial Automorphisms of C2*](https://arxiv.org/pdf/math/0408077v1),
p.1. It is never applied to the unknown Keller map itself.
No historical novelty or independent certification is claimed. The minimum
scale obstruction remained open when research was stopped.

For historical comparison, the worker read the publisher abstract of
J. Lang, *Newton polygons of Jacobian pairs*, J. Pure Appl. Algebra 72
(1991), 39–51, [DOI](https://doi.org/10.1016/0022-4049(91)90128-O).
It identifies the Newton-polygon similarity mechanism as earlier work of
Abhyankar. Its full proof was not checked or imported here.

The worker also located Theorem 1, p.2, of Shpilrain and Yu,
[*Equivalence of polynomials under automorphisms of K[x,y]*](https://shpilrain.ccny.cuny.edu/autoconj.pdf).
Its peak-reduction statement concerns maximum partial degree. It was not
used above, and no adapter that excludes a nonlinear minimum was completed.
