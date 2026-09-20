# Finite intersections of translated coprime nodal polynomial curves

20 September 2026. **PROVED-HERE (author proof; independent review pending).**
Frozen source pin: `jc2@a0d1429d37be06d1a2841bc8a28efc0485c280ab`.
This is the finite-intersection input for simultaneous vertical translates;
it deliberately does not resolve their common infinity branch.

Let

    gamma(t)=(p(t),q(t)),       deg(p)=r, deg(q)=s,
    2 <= r < s,                 gcd(r,s)=1,

and assume that `gamma` is the proper birational normalization of an
irreducible affine plane curve `C` whose finite singularities are ordinary
nodes.  Put

    C_a = gamma(A1)+(0,a),
    d=b-a != 0.

The conclusion is an exact all-degree identity:

    sum_{z in C_a intersect C_b, finite} I_z(C_a,C_b) = (r-1)s,
    I_infty(C_a,C_b) = s^2-(r-1)s = s(s-r+1).             (1)

The first sum includes every normalization branch pair at a node.  The
second term is the total projective intersection at infinity.  Since a
polynomial parametrization has only the source point `t=infty` over the
line at infinity, the latter is concentrated at the common image point of
the two projective closures, although no infinity resolution is asserted
here.

## 1. Pair equations and the Bezout count

Define the divided difference and shifted second equation

    P(t,u) = (p(t)-p(u))/(t-u),
    Q_d(t,u) = q(t)-q(u)-d.                              (2)

Both are polynomials.  `P` has total degree `r-1`, and `Q_d` has total
degree `s`.  A common zero cannot be diagonal, because
`Q_d(t,t)=-d != 0`.  Conversely, every finite intersection point of `C_a`
and `C_b`, together with a choice of normalization preimage on each
component, gives a common zero of (2):

    p(t)=p(u),       q(t)-q(u)=d.                        (3)

At a node there are two normalization preimages, and (2) records each
choice separately.  The standard normalization formula for local
intersection numbers therefore gives

    I_z(C_a,C_b)
      = sum_{gamma(t)+(0,a)=z, gamma(u)+(0,b)=z}
          I_(t,u)(P,Q_d).                                (4)

Indeed, nodality makes every branch map a local analytic isomorphism onto a
smooth branch, and at an off-diagonal zero `t-u` is a unit, so replacing
`p(t)-p(u)` by `P(t,u)` does not change the local ideal.  Formula (4) is why
one must not count only distinct image points or only smooth points of `C`.

To check the points at infinity of the parameter-pair Bezout problem, let

    p_r and q_s

be the nonzero leading coefficients and homogenize (2) in the parameter
pair plane `[T:U:Z]`:

    P^h = (p_r T^r + lower Z-terms
              - p_r U^r - lower Z-terms)/(T-U),
    Q_d^h = (q_s T^s + lower Z-terms)
             -(q_s U^s + lower Z-terms)-d Z^s.

At `Z=0`, a common point would satisfy

    p_r (T^r-U^r)/(T-U)=0,
    q_s (T^s-U^s)=0.                                    (5)

If `U=0`, the second equation forces `T=0`, which is not a projective
point.  Otherwise let `lambda=T/U`.  The second equation says
`lambda^s=1`; the first says `lambda^r=1` with `lambda != 1`, while at
`lambda=1` its divided value is `p_r r != 0`.  Coprimality of `r,s`
rules out all cases.  Thus (2) has no common zero at infinity.  In
particular its two homogenizations have no common projective component.

Bezout and (4) now give exactly `(r-1)s` finite intersection multiplicity.
The projective image has degree `s`: the homogeneous parametrization is

    [T:S] |-> [S^(s-r) P_r(T,S) : Q_s(T,S) : S^s],

and the map is birational because its generic degree divides both `r` and
`s`.  Hence two translated projective closures have total intersection
`s^2`, and subtraction gives the second identity in (1).

## 2. A finite bad shift set for pairwise transverse finite intersections

The preceding count is valid with multiplicities for every `d != 0`.  To
obtain a nodal *union*, define finite node-preimage data and a tangent
determinant.  Let `Sigma` be the finite set of finite `t` mapping to a
self-node of `C`, and let `n_C` be the number of corresponding finite
self-nodes.  Put

    J(t,u) = p'(t)q'(u)-q'(t)p'(u).                      (6)

The finite pair-shift bad set is

    B_C = {0}
          union {q(t)-q(u): P(t,u)=0, J(t,u)=0, t != u}
          union {q(t)-q(u): P(t,u)=0,
                    t in Sigma or u in Sigma}.            (7)

This set is finite.  The node term is immediate because `Sigma` is finite
and `P(t,u)` has finitely many roots after fixing either coordinate.  For
the tangent term, if an irreducible curve component of `P=0` off the
diagonal were contained in `J=0`, then on its smooth locus the two
equalities would make `q(t)-q(u)` constant.  That would give infinitely many
common points of `C` and a vertical translate of `C`.  A nonzero vertical
period is impossible for a plane curve: an irreducible defining polynomial
would be proportional to each of its nonzero translates, hence independent
of `v`.  A zero period would contradict birationality on the off-diagonal
component.  Thus `P=J=0` is zero-dimensional off the diagonal, proving
finiteness of its `q`-difference image.

If `d notin B_C`, every finite intersection branch pair is smooth and has
distinct tangent directions.  Indeed, nodality gives a nonzero tangent
vector `(p'(t),q'(t))` on every normalization branch, and the determinant of
the two translated branch tangents is `J(t,u)`.  The node term in (7) also
ensures that no pair intersection lies at a self-node of either component.
Consequently each of the `(r-1)s` finite multiplicity units is an ordinary
transverse pair node of the union.

The set (7) is a finite set of **differences**.  It does not by itself
exclude triple intersections among three or more translated components.

## 3. The separate triple-incidence locus

For distinct components with shifts `a,b,c`, a finite triple point would
give pairwise distinct normalization parameters `t,u,w` (equality of two
parameters would force equality of the corresponding shifts) satisfying

    p(t)=p(u)=p(w),
    (b-a, c-a)=(q(t)-q(u), q(t)-q(w)).                   (8)

Define the triple-difference locus

    Theta_C = closure { (q(t)-q(u), q(t)-q(w)) :
                       t,u,w pairwise distinct,
                       p(t)=p(u)=p(w) } subset A2.        (9)

The source variety in (9) has dimension at most one: after choosing `t`,
the fiber of the nonconstant polynomial `p` has at most `r` points for each
of `u,w`.  Hence `Theta_C` is a proper algebraic subset of `A2` (it is
empty when `r=2`; for `r>=3` it can be a genuine curve).  This is the
reason pairwise shift exclusions alone are insufficient in general.

For any fixed finite `k`, choose the shift tuple in the complement of the
finite union of proper algebraic conditions

    a_i=a_j,
    a_j-a_i in B_C,
    (a_j-a_i, a_l-a_i) in Theta_C

over all distinct index pairs and triples.  Such tuples form a nonempty
Zariski-open subset of `A^k`.  For them, all finite pair intersections are
transverse, avoid the self-nodes, and no finite point lies on three distinct
translates.  The finite singularities of the reduced affine union are then
exactly the original `n_C` self-nodes on each component and the transverse
pair nodes counted by (1); in particular, their total number is

    k n_C + binomial(k,2)(r-1)s,

where `n_C` is the number of finite self-nodes of the base curve.

Each fixed component is smooth at its pair nodes, so Nori's `r(C_i)` is
still `n_C`, not the larger incidence count
`n_C+(k-1)(r-1)s` obtained by counting all union nodes lying on `C_i`.

This generic statement is universal for each finite `k`, but the excluded
triple locus is generally not a finite set of one-dimensional shifts.  A
separate infinity analysis is mandatory: all vertical translates share the
projective image of `t=infty`, regardless of the shifts.

## 4. Scope and replay

The proof uses only characteristic zero, proper birational polynomial
parametrization, coprime coordinate degrees, and finite nodality.  It does
not assume that all finite intersections are distinct without multiplicity,
does not silently discard node branches, and does not claim that a generic
finite translate tuple resolves the common infinity branch.  It also does
not apply to non-coprime degrees, non-birational parametrizations, or
non-nodal finite singularities without replacing `Sigma` and the branch
argument by a full normalization analysis.

The optional checker `check_translated_coprime_intersections.py` replays the
homogenized no-infinity certificate and the `(r-1)s` resultant degree on an
exact coprime nodal cubic/quartic calibration.  The all-degree assertions
above are the symbolic Bezout argument, not a degree enumeration.
