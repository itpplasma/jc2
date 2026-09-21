# Independent hostile review: deepest ordered corridor

Date: 2026-09-21.

## Frozen inputs

Candidate:
`/home/ert/proj/jc2-scratch.WuqWEE/astra-deepest-ordered-corridor.md`

Candidate SHA-256:
`3eb992a3c0e5ce0ae5b98afa2e7d93273ac36ce46ac0559a7c7e68d2b2d4bd9d`

Checker:
`/home/ert/proj/jc2-scratch.WuqWEE/check_astra_deepest_ordered_corridor.py`

Checker SHA-256:
`3fc738d57a2a51f5f86f925ccbd6a7d83c5049c7de0e9a2f44d8f174ec193d7b`

## VERDICT

**PASS, scoped to the stated ordered-tree hypotheses and the explicit
polynomial family.**  The algebraic checker passes.  The written corridor
argument supplies genuine based smooth-tangency paths and the cusp path for
the displayed curve, so the cusp local group surjects onto the affine
complement under the stated monic Zariski--van Kampen input.  C267 then gives
the actual-source contradiction for a complete irreducible divisor.

This does not prove that every deepest special-infinity member has such a
corridor tree.  The no-one-step assertion is a control for the displayed
family, not a universal special-infinity theorem.

## 1. Ordered-tree lemma (§2)

The lemma is correct with its literal hypotheses.  If (D_{j-1}) contains
the old puncture and (E_j) contains that old puncture plus one new
puncture, with the intersection disk containing only the old puncture, then
van Kampen adds one new meridian.  A genuine smooth tangency has local
complement group (mathbf Z); with the stipulated transported positive
stems, the old and new positive meridians are the same based meridian in the
global complement.  Thus the new meridian lies in the previously acquired
image.  Conjugation caused by moving an overlap basepoint is harmless only
because the path lies in the already acquired punctured disk, whose image is
already in (K).

At the final disk all generic-fibre punctures are enclosed.  For a monic
reduced equation in the projected coordinate, the direct affine
Zariski--van Kampen argument used by C267 makes the generic fibre meridians
surject onto the full affine complement group.  The proof does not use a
combinatorial transposition tree, normal generation, or an unbased equality.

The conclusion is therefore a genuine based statement.  If the shared
meridian or the connector paths are not actually supplied, the lemma cannot
be applied; the packet correctly leaves that as a hypothesis.

## 2. Exact algebraic family (§3)

For

\[
p=t^4+4t,\qquad q=t^6+6t^3+6t^2,
\]

the collision calculation is consistent.  Writing (s=t+u) and (v=tu),
the equations for (t\ne u) give

\[
v=\frac{s^3+4}{2s},\qquad
s^4-4s-24=0.
\]

The factor (s+2) gives the coincident parameter (t=u=-1), not a node;
the cubic factor has discriminant (-2736\ne0), and its three roots give
three distinct parameter pairs.  The checked resultant

\[
8(t+1)^2R(t),\quad
R=3t^6-6t^5+8t^4+20t^3-12t^2-4t+92,
\]

has squarefree (R), (R(-1)\ne0), and (gcd(R,p')=1).  Hence the
non-cuspidal double points are unramified for the projection.  A triple
image would give at least two local collision contributions to the same
resultant root, contradicting squarefreeness; thus there are no triple
images.

The sole common zero of (p') and (q') is (t=-1).  The displayed
second/third derivative determinant is (-864\ne0), so its image is an
ordinary cusp at ((-3,1)).  The squarefree collision/resultant data also
exclude tangential double points; equivalently, the tangent determinant has
no common root with the cubic collision factor.  Thus the stated finite
singularity list (one ordinary cusp and three ordinary nodes) is valid.

## 3. No-one-step affine projection (§4)

The checked flex Wronskian is

\[
p'q''-q'p''=48(t+1)^2H(t),
\quad H=t^5-2t^4+3t^3-3t^2+t+1.
\]

The checker verifies that (H) is squarefree, (H(-1)\ne0), and
(gcd(H,R)=1).  Therefore smooth branches have line contact at most three;
at an ordinary node a line is tangent to at most one of the two distinct
tangent branches, so its total contact is at most three.  The ordinary cusp
has contact at most three because its second and third derivative vectors are
independent.  These bounds are on actual normalization branches and are
the correct local-degree counts.

For an affine projection \(\alpha p+\beta q\) with \(\beta\ne0\), the
degree is six and a local cluster has at most three punctures counted with
local degree, hence cannot contain five of the six generic punctures.  For
\(\beta=0\), the degree is four; (p') has three simple roots, the cusp
has local (p)-degree two, nodes are (p)-unramified, and smooth critical
points have local degree two.  Hence a local cluster has at most two of the
four generic punctures, not three.  Constant shifts of the affine
coordinate do not affect this argument.  Thus no affine direction supplies
the one-remaining-puncture premise.

## 4. Two genuine corridors (§5)

At (x=0), the fibre parameters are (0) and (-\rho\zeta), with
\(\rho=4^{1/3}\), and the punctures are exactly

\[
0,\qquad 6\rho^2\zeta^2-8.
\]

The three segments from (0) to these endpoints have disjoint interiors.
Along the real path (x=u\), \(-3<u<0\), the two negative real roots form
the cusp pair.  The node polynomial (B) is strictly increasing and
\(B(-3)=729>0\), so no node occurs on this path; the conjugate pair cannot
have real (q)-value without producing such a node.  The real chord is
therefore disjoint from the other punctures and transports the cusp disk.

For a nonreal cube root \(\zeta\), the path (x=\zeta u\) and substitution
\(t=\zeta z\) give the stated (Q_\zeta(z)).  The two real (z)-roots
coalesce at (z=-1), where the point is smooth because the only common
zero of (p',q') is (t=-1).  The checked signed imaginary-part identity
has numerator (L\pm bK).  On (4\le a^3\le8), the supplied positive
polynomial inequality proves (b|K|>|L|); consequently the two other
punctures lie strictly on opposite sides of the chord's supporting line.
The endpoint difference is nonzero because the coefficient (A) has
nonzero imaginary part.  Hence the chord is an embedded vanishing arc,
disjoint from the other two punctures, throughout the open path and at its
endpoint limit.

The three thin disks in the (x=0) fibre can therefore be chosen with the
claimed central overlap around the puncture (0).  Their successive unions
are disks, and the transported cusp disk plus the two smooth-tangency disks
meet the ordered-tree lemma with the same based meridian in each overlap.

## 5. Source consequence and parameter family (§6)

The ordered tree makes the cusp local image surject onto the full affine
complement image.  For a complete irreducible nonproper divisor, C267 gives
an actual source point over the unibranch cusp value, hence a fixed sheet in
the cusp local action.  This contradicts transitivity of the connected
degree-\(\mu>1\) complement cover.  No abstract permutation control or
deformed Keller source is used.

The parameter family transport is algebraically correct.  With
(t_{\rm old}=c,t_{\rm new}), scaling the target coordinates by
(c^{-4}) and (c^{-6}) gives the displayed normal form when

\[
c^3=a/4,\qquad c^4=\lambda/6.
\]

These equations are compatible exactly when
\(\lambda^3=27a^4/32\), and a compatible choice of (c) exists.  Affine
coordinate scaling preserves the complete-source question and the local
monodromy obstruction.

## 6. Checker and mutation evidence

Exact checker command:

```text
python3 /home/ert/proj/jc2-scratch.WuqWEE/check_astra_deepest_ordered_corridor.py
```

Exit status: `0`.

Output:
`PASS: exact collision, cusp, flex, infinity and chord identities; mutation rejected.`

A deliberate mutation changing the main (q)-coefficient from
`6*t**2` to `7*t**2` was run against a temporary checker copy.  It exited
with status `1` at the collision-resultant assertion, as required.  The
checker’s built-in `q_wrong=q+t*t` mutation also rejects the cusp/Wronskian
identities.  These are algebraic controls only; they do not replace the
written based-topology argument.

## Exact scope boundary

**FIRST BAD BRIDGE:** none in the reviewed scope.

The packet proves a concrete deepest ((2,2,3)) family is excluded and
refutes a universal one-step affine-projection producer.  It does not prove
that all deepest special-infinity members admit ordered corridor trees, does
not close arbitrary (m'>1), and does not prove JC2.

Reopen if a consumer omits the actual connector/based-meridian transport,
uses only an abstract transposition tree, drops the complete irreducible
source hypothesis in the C267 consumer, or treats the checker as certifying
the topology.
