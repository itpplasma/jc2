# Luna review: affine B4 residual control

20 September 2026. Scoped independent review of C/24 and its checker. This
review concerns only the displayed affine actions for p = 3 and p = 5. It is
not a theorem about all primes, all B4 actions, Keller sources, or peripheral
subgroups.

## Frozen packet and verdict

The review checkout was frozen at

    HEAD = 682c65de2c98d3e58d434706772a4ddcd6efb485

The final uncommitted candidate and checker were byte-hashed as

    C/24-affine-braid-residual-control.md
    SHA256 537385863b64a7858f72b2534fe6e8b4776ee31dd68c53867f807c0303891f81

    C/check_affine_braid_residual.py
    SHA256 c28abfd57c3992e10589a540f515d30e6162c499747a4b94ea905d1da1dd4351

C/24 records its earlier task-start pin e145c622 and the coordinator's later
advance to 682c65de. The review is bound to the exact hashes and the latter
current checkout above. Its cited C/22 dependency was byte-stable at
205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9.

Verdict: PASS, with the following scope. The corrected action formulas,
relations, fixed-state accounting, coset transport, and both independent
integral H1 computations check for p = 3 and p = 5. The initial draft's
statement that a c⁻¹ is already pure was false; before this final freeze it
was corrected to distinguish the fold kernel from the ordinary pure braid
kernel. The code had used (a c⁻¹)² for the pure calculation already.

## Independent action and transitivity checks

I independently used the three affine maps

    a(x,y) = (x,y+x),       b(x,y) = (x-y,y),
    c(x,y) = (x,y+x-1)

on F_p². Their homogeneous integer matrices satisfy, exactly,

    A B A = B A B,       B C B = C B C,       A C = C A.

Direct evaluation on every state for p = 3 and p = 5 gives the same three
relators. The fixed sets are

    Fix(a) = {(0,y)},       Fix(b) = {(x,0)},       Fix(c) = {(1,y)}.

Thus the fixed-lift counts are 3p: 9 for p = 3 and 15 for p = 5.

The ordinary strand map sends a, b, c to (12), (23), (34), respectively.
Put u = a c⁻¹. Then u has strand permutation (12)(34), so it is not pure.
It is in the fold kernel obtained by imposing a = c. Its action and the
action of its b-conjugate are

    u(x,y) = (x,y+1),
    (b u b⁻¹)(x,y) = (x-1,y+1),
    (b u b⁻¹)u⁻¹(x,y) = (x-1,y).

Consequently the fold-kernel image contains unit translations in both
coordinates and is transitive for every p. The words u² and b² are pure;
u² translates y by 2 and b² translates x by −2y. For odd p, these give all
points from (0,0), since 2 and 4 are units. An independent orbit computation
confirmed both pure and fold-kernel transitivity for p = 3, 5, and 7.

This checks the two necessary transitivity conditions used by C/22. It does
not identify covering-sheet permutations with ordinary strand permutations,
and it does not make the affine action an action arising from a polynomial
Keller source.

## Right-coset convention and all fixed conjugates

Let G be the displayed B4 presentation and H_p = Stab_G((0,0)). The state
q = t⁻¹(0,0) labels the right coset H_p t in H_p backslash G. Appending g
sends q to g⁻¹q, which is the transition used in the independent replay.
The relator and matrix checks agree with this convention.

For each state q and g in {a,b,c} fixing q, the loop

    t_q g t_q⁻¹

lies in H_p. These are exactly 3p fixed loops. No fixed conjugate is omitted:
if an arbitrary t has the same q as t_q, then

    h = t t_q⁻¹ belongs to H_p,
    t g t⁻¹ = h (t_q g t_q⁻¹) h⁻¹.

I checked this transport identity on 1,940 fixed words of length at most
four for p = 3; the identity itself is exact for every word. Negative
meridian orientations are inverses of the corresponding positive fixed
loops. Thus attaching the fixed edge loops at all fixed states gives the
normal closure called N_allfixed. This is the needed based-transport check,
not an enumeration of a subgroup presentation.

## Independent Reidemeister–Schreier calculation

I independently built a breadth-first transversal, using the inverse action
transition on H_p backslash G. For every positive generator edge not in the
chosen tree I formed a Schreier generator, and rewrote every conjugated base
relator and every fixed loop as an integer exponent row. Smith reduction gave

| p | states | fixed rows | Schreier columns | rows | row rank | torsion | H1 |
|---:|---:|---:|---:|---:|---:|---:|:---|
| 3 | 9 | 9 | 19 | 36 | 18 | none | Z |
| 5 | 25 | 15 | 51 | 90 | 50 | none | Z |

The column count is 3p² − (p² − 1) = 2p² + 1. Reversing the signed
letter order in the independent BFS gave the same (free rank, torsion)
invariant (1, none) for both primes. This independently reproduces the
candidate's 19/51 columns, 36/90 rows, and H1 isomorphic to Z.

## Independent cellular-boundary calculation

Separately, I built the lifted cellular complex with

    C0 = Z^(p²),       C1 = Z^(3p²)

and the directed incidence map from each positive generator edge. I chose
spanning trees in two edge orders. For p = 3 and p = 5, the reduced
incidence determinants on the tree edges were respectively ±1 (−1 or +1
depending on order). Hence the tree is unimodular.

For each non-tree edge, the path-to-tail plus chord minus path-to-head gives
a cycle. The submatrix on chord coordinates is the identity in both runs,
so these are primitive integral cycle bases, not merely rational bases. Every
lifted relator boundary and fixed-edge loop was checked to lie in the
incidence kernel and was converted to chord coordinates. Independent Smith
reduction of those rows again gave

    p = 3: free rank 1, no torsion;
    p = 5: free rank 1, no torsion.

The candidate checker and this independent cellular calculation therefore
agree for structural reasons, not just because a rank was asserted.

## Mutation controls

Two deliberate mutations detect the main sign and relation failure modes.

* Replacing the coefficient of x in c by 2 leaves the first and third
  relators true but makes bcb = cbc fail on both p = 3 and p = 5.
* Flipping the sign used for inverse edges in a boundary walk makes the
  lifted bcb boundary non-cyclic already at p = 3: its incidence boundary
  has coefficient −2 at (0,0) and +2 at (1,1). The correct sign gives zero.

These mutations fail independently of the candidate's printed PASS line.

## Scoped mathematical consequence

For these two finite presentation/action instances, the quotient by the
normal closure of every fixed lift has H1 isomorphic to Z. Any retained
normal closure contained in that all-fixed normal closure therefore cannot
be all of H_p. This is a valid negative C4 control for p = 3 and p = 5.

It does not provide an all-prime H1 formula, a classification of residual
actions, a peripheral subgroup, a source-to-action adapter, a plane Euler
identity, or a universal C4/C5 obstruction. The exact review result is only
the corrected p = 3,5 affine residual-sector PASS stated above.
