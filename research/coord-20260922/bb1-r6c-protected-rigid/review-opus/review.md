# Review: R6(c) smallest rigid (4,10) member with two cusps, pi_1(A^2\C)=Z

    VERDICT   INDEPENDENT-PASS-WITH-SCOPE (instance exclusion; the R6(c) cell stays RED)
    CLAIM     C = image of t -> (t^4+4t, t^10+10t^7-(10/3)t^6+30t^4-20t^3+20t^2+20t), and its
              t->zeta t rotation orbit, is not the complete nonproper set of any Keller map with mu>1
    DECISIVE  pi_1(A^2\C)=Z (two projections, own tracker on a separate code path) + IPWS abelian consumer
    INPUTS    proof.md sha256 75ca66033936e6c2..., base 15837cbd (uncommitted packet), reviewer fresh
    DEPENDS   UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS); C/267 s.1 not needed
    NOT       membership in R6(c) (nonshear(V)=0 unrun), the (4,2s) s>=7 case, p with t^2 term, m'>=3,
              "smallest instance" beyond the deepest normal form of torsion/42 and C/277 (taken as given)
    FIRST GAP all-member R6(c): the next rigid members (s=7 two-cusp family, p=t^4+at^2+bt)
    FILES     review-opus/exact_sympy.py, bm_own.py, receipt-review.txt (all runs under timeout 120)

## 1. Curve data (oracle 1: sympy, no Sage; `exact_sympy.py`)

Pol(w^j) from the exact binomial series of w = t^2(1+4t^-3)^(1/2): P5 = t^10+10t^7+30t^4+20t,
P3 = t^6+6t^3, P1 = t^2 (as the author has). Even powers of w are powers of p, so shears.
s=3: q' mod (t^3+1) = 12t^2+2bt, at most one bad point. s=5: q' = 0 mod (t^2-t+1) has the
unique solution a3=-10/3, a1=20; q'(-1) = -120 (fold); gcd(p',q') = t^2-t+1; nu_1 = 40.
Rotation (by hand): p(zeta t) = zeta p and Pol(w^j)(zeta t) = zeta^(2j) Pol(w^j), so a zeta^-1
target rescaling gives parameters (zeta^-1 a3, zeta a1) with the bad pair rotated: one orbit,
diffeomorphic complements. Res_T(p(T)-x, q(T)-y) is irreducible over Q with multiplicity 1,
degree 10 in x, 4 in y and monic in y, so the map is birational. The divided-difference
resultant is (t^2-t+1)^2 * (irreducible of degree 12): two cusps and six double points.

## 2. Complement group (oracle 2: own braid monodromy; `bm_own.py`)

No Sage, sirocco or author braids: sympy nroots for the discriminant points, star-shaped loops
from a random base point, numpy root tracking (adaptive steps, matching guarded by root
separation), braid words from real-part crossings, own right Artin action for the relators
x_j = beta(x_j), then simplification by a separate GAP process (SimplifiedFpGroup).
* x-projection (4 strands, 9 points): exponent sums 1, 3,3, 2 x6 (total 19 = deg disc);
  `< f1 | >`, and again from two more base points.
* y-projection (10 strands, 15 points, closest pair 0.011 apart): 1 x7, 3 x2, 2 x6 (total 25);
  `< f1 | >`.
* Controls, same pipeline: (t^2,t^4+t^3) in both projections and the cusp (t^2,t^3) give
  f1 f2 f1 = f2 f1 f2 (B_3, nonabelian); the parabola (t,t^2) gives Z.
Conventions cannot change the answer. A global mirror gives the conjugate curve, which is C
because C is defined over Q. Inverting or reversing a braid keeps the normal closure. A missing
loop only enlarges G, and G^ab = Z. Both projections are monic, so affine Zariski-van Kampen
applies. This agrees with the author's oracles A, B and C.

## 3. Exclusion bridge (reconstructed without C/267)

If C = S_F for a Keller map with mu>1, then F^{-1}(A^2\C) -> A^2\C is a connected etale
mu-cover.
(1) Since G=Z, a smooth-point meridian generates G and acts transitively.
(2) For C={g=0}, g o F is nonconstant and O(A^2)* = C*, so F^{-1}(C) is a curve; F is
quasi-finite, so its image is dense in C.
(3) At a source point over y, etaleness gives a local isomorphism, hence an orbit of size 1.
So mu=1. This is the IPWS abelian consumer, whose hypothesis ("pi_1 of the complete
nonproper set's complement is abelian") the computation supplies. R6 divisors are irreducible
(reducible ones are R7), so "complete = C" matches the cell.

## 4. Controls

The plane is used in step (2) (units of A^2; fails for C* x C sources, where g o F can be a unit
and the fibre over C empty), in affine ZvK (fails for Danielewski targets and the 3D control),
and in step (3) (etaleness; fails for the fold cusp). The Briancon control has no mate, so no
cover. The B_3 control shows the pipeline detects nonabelian groups. I found no control that
would be wrongly excluded.

## 5. Scope (non-blocking)

(i) The exclusion holds whether or not the curve lies in R6(c). "Smallest R6(c) instance"
still needs the membership check, which the author lists as not run.
(ii) Minimality over s holds inside the deepest normal form (torsion/42, C/277); I checked the
algebra, not that form, and took the s-odd parity as given.
No R6(c) cell closure follows. JC2 remains OPEN.
