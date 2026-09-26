# Independent Luna Low review: higher-r mixed folds and cusps

## Frozen input

- Base commit stated by packet: `c06ec320ddceb6a1fda3d56d0889cf1467cd7fab`.
- Patch SHA-256: `1194e79b32d9d5fc5181683f5e92fcca18b1a936d5b3f2ccf9fcf73ff41eb505` (recomputed).
- Proof SHA-256: `e075d5f233cd74d3d8e5f5ed7bd6fb1025f9a68fc71920e357a8411c12f9bb22`.
- Checker SHA-256: `e93985065feae9bce18e80d7e4bf42f12b930920dcef0c413e539f078879184c`.
- Log SHA-256: `37922f95d698b67a577d7731fdef8833dd41160469b6c3bbe487ea21baa8c380`.
- Both dependency proof and review hashes agree with `freeze.json`.

## Verdict

**PASS WITH SCOPE.** The mixed zero/nonzero jet carrier, the Chebyshev path frame including simple folds, and the support inequality are valid under the stated hypotheses. The source contradiction remains conditional on the parent original-normalizer branch-separation and saturated sole-active contracts and on admission of the source to this carrier. No general source admission, multiple-active exclusion, or unrestricted JC2 conclusion follows.

## Audit

At a marked critical parameter the formal Morse coordinate is an invertible
change of truncated parameter, so the positive-exponent odd-jet conditions
remain independent linear conditions on the prescribed jets. For exponent
zero there is no vanishing condition; the required nonzero linear term is
exactly `q'(c_i) != 0`. It makes the map an immersion at a simple critical
point of `p`, hence a smooth point of the plane curve. Thus the mixed
vanishing map still has rank `A`, and Hermite interpolation modulo the
pairwise coprime ideals of lengths `2a_i+2` gives the claimed constant-rank
kernel bundle. The zero case introduces no extra equation or rank drop.

For the fixed Chebyshev anchor, the free polynomial `h` has degree at least
three. Multiplication by `R` is invertible on jets at regular parameters,
so cubic Hermite interpolation independently sets the two values and two
first derivatives for a candidate nontransverse pair. The pair incidence
has dimension one and imposes two conditions. Degree-two interpolation
imposes two independent value conditions for a triple on its one-dimensional
equal-`p` locus. Critical-to-regular coincidences are proper hyperplanes;
the prescribed distinct `beta_i` separate marked images above repeated
critical values. On a critical diagonal, equality of the two points is
excluded by the first nonzero odd Morse coefficient, including the fold
case where it is linear. The nontrivial root-of-unity leading-term check at
infinity is unchanged because `gcd(r,s)=1`. These are the parent's
incidence arguments with the zero-jet case correctly accounted for.

The exact node count is consistent with the fixed infinity branch:
`delta_infinity=(s-r-1)(s-1)/2`, so the finite delta is
`(r-1)(s-1)/2`; subtracting `A` prescribed cusps leaves the stated number
of nodes. The nodal locus is a nonempty Zariski open in the smooth
irreducible exact-jet bundle and therefore connected. Folds add marked
smooth points and no exceptional component to the simultaneous resolution.
Accordingly the parent's marked transport applies to the mixed locus.

The common-frame step is sound with the full projection discriminant. This
point matters: node values must be avoided even though both branches are
regular for `p`. The cited full-discriminant repair supplies precisely that
avoidance and the compact transverse tube. A node crossed by a corridor
would otherwise change the based frame; in the full complement its local
`sigma^2` acts trivially after the node commutator. At `T_r` the roots over
`(-1,1)` are ordered real roots, and the coalescing pairs at `+/-1` are
exactly consecutive pairs. Simultaneous events have distinct `q(c_i)` and
thus disjoint local disks. A fold has the local single half-twist; with
`sigma(u)=uvu^{-1}, sigma(v)=u`, the two van Kampen equalities are
equivalent to `u=v`. The connector is the same one in the transported
frame. Cusp odd half-twists give the asserted adjacent cusp subgroup.
Finite-projection van Kampen then gives generators of the full affine
complement.

For a transitive action, the path edge groups' supports cover the letters
because they generate the full group. Each edge adds at most its support
size minus the shared meridian support `w`; a fold edge adds zero since its
two meridians agree. This proves `mu <= w + sum delta_i`, also when all
critical points are folds. The parent contact quotient is applicable to the
remaining smooth two-branch contacts because the isolated-critical-image
assumption makes their branches `p`-regular and the packet excludes folds
from contacts. Its use of branch-separated supports and the saturated
ledger is correctly retained as an explicit source-contract condition.

## Exact control

Replayed `check_anchor.py`; it passes. The equal-image calculation also
checks directly: with `v=t+z`, `u=tz`, the divided `q` equation gives
`u=v^2-3a`, and the divided `p` equation factors as
`-16(v^2-4a)(v^2+a)`. The first factor is the critical diagonal. The second
gives `u=-4a` and `(t-z)^2=15a`, hence two unordered off-diagonal pairs;
the roots are simple and transverse. Reduction gives the two projection
values `+/-sqrt(-6374-2850sqrt(5))`, outside the real corridor. The full
resultant discriminant includes both node values as
`(x^2+6374+2850sqrt(5))^2`; omitting them from the discriminant would be an
invalid corridor check. This exact low-degree example tests the fold/frame
failure mode but is not evidence for the universal high-degree theorem.

## Scope retained

The review certifies the new mixed-frame implication for the stated
`r>=5`, simple-critical, isolated `A_(2a_i)`/smooth-fold carrier, degree
bound, coprimality, and two-smooth-branch remaining-contact hypotheses. The
complete-sole-active-support exclusion is conditional on the cited
original-source contracts and carrier admission. Arbitrary higher-degree
Keller-source admission, multiple active components, nonsimple critical
parameters, and folds on another branch remain open.
