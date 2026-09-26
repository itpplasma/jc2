# R7 E=0: the two-step joint-reflection class is empty beyond (6,9) (parabolic-basin count)

- Claim (Theorem P): in the Lemma R setting (w7r2) with k, m >= 3, if the first maximal Abhyankar-Moh reduction of L has e = 1 (automatic when m is prime), then (k,m) = (3,3) and L is the (6,9) member up to (x,y') -> (lambda1 x + mu1, lambda2 y'). So no joint-reflection C_1 exists with m prime >= 5 or with m = 3, k >= 5. In particular the FA/08 "smallest R7 E=0" (10,15) C_1 does not exist. On the two-step class U1* holds: the only member is the known (6,9) member (pi_1 = Z, ECS w7r2/w8r1).
- Status: AUTHOR-PROOF. Uses Abhyankar-Moh (QC at theorem level, as in w7r2) and the Leau-Fatou parabolic basin theorem (textbook, QUOTED from memory: Milnor, Dynamics in One Complex Variable, Section 10; no page receipt). The m=3 uniqueness and the m=5,7 emptiness are EXACT-COMPUTATION-SCOPED cross-checks.
- Base commit: ecc349be (checkout HEAD at start). No git writes.
- Cell (FA/08 s.4): R7, E=0 sub-cell (joint-reflection C_1, U1*).
- Mechanism: on a two-step line, g(x,0) = x - T(x) with T = B o (-A) a one-variable polynomial. Lemma R's N double roots are N parabolic fixed points of T with multiplier 1. Each needs its own critical value (Fatou), and T has at most k+m-2 of them.
- Depends on: w7r2 Lemma R (AP; root pattern g(x,0) = c(x-a)Q^2, N = (km-1)/2); joint quadratic reflection (IPWS, via w7r2); w8r1 Lemma H(b) only for the k = 1 remark.
- Control punctured plane C* x C: no joint-reflection C_1 with budget (B). It fails at Step 0 (Theorem 1' Step 1), and Theorem P is never invoked.
- Control Danielewski etale A^2 -> Y_(l+1) (review-luna): the target is not A^2, so there is no AM divisibility. It fails at Step 1.
- Control fold cusp W = (z^3+wz, w): not a joint-reflection union. There is no L, R' pair of lines, and it fails at Step 0.
- Control Briancon: no mate and no rho. It fails at Step 0.
- Control 3D (docs/control-normalization.md): there is no plane line L and no AM theorem in C^3. It fails at Step 1.
- Control RK maps: no Theorem A, hence no (B). It fails at Step 0.
- Internal controls: (6,9) is the equality case N = k+m-2 = 4, and its 4 critical values converge to the 4 distinct parabolic points (basins69.log). For m = 1 the bound allows solutions, and the GB is nonempty, of dimension 1 (twostep_m1_control.log).
- First gap: m composite (m >= 9 odd) with e a proper divisor >= 3, i.e. AM chains of length >= 3. The smallest is (k,m,e) = (3,9,3), with degrees (18,27). There, g(x,0) is a Henon-type orbit coordinate, not x - T(x).

## 0. Setting (w7r2 Lemma R; reviewed inputs)
C_1 = {g(x,y^2) = 0}, where L = {g=0} is the image of s -> (P(s), sH(s)^2), deg P = m, deg(sH^2) = km.
k, m >= 3 are odd, and g is a variable of C[x,y'] with g(x,0) = c(x-a)Q(x)^2, Q squarefree of degree
N = (km-1)/2 and Q(a) != 0 (Lemma R Step 4: i(L,R';p) = ord_p g(x,0) for any generator g of I(L)).

## 1. Step 1: the first AM reduction (e = 1 gives the two-step form)
Choose A in C[x] so that e := deg_s(sH(s)^2 - A(P(s))) is minimal. Leading terms force deg A = k.
(x, y'-A(x)) is an automorphism, so (P(s), sH^2 - A(P)) parametrizes a line.
- e = 0: then L lies in {y' - A(x) = const}, which is parametrized by x. Injectivity gives m = 1, a contradiction.
- e >= 1: AM (Abhyankar-Moh; QC) gives m | e or e | m. If m | e, subtracting lambda x^(e/m) lowers
  e, which contradicts minimality. So e | m and e < m. If m is prime, then e = 1.
- e = 1: u := y' - A(x) restricts to L as s -> alpha s + beta with alpha != 0. Hence x|L = B(u) with
  B(u) := P((u-beta)/alpha), deg B = m. The polynomial x - B(y' - A(x)) is a variable (the first
  coordinate of (x - B(u), u) o (x, y' - A(x))), and it vanishes on L. Its zero set is irreducible and
  reduced (isomorphic to A^1), so it equals L. Hence g = const * (x - B(y' - A(x))), and
  g(x,0) = const * (x - T(x)), T := B o (-A), deg T = km.

## 2. Step 2: parabolic count (Theorem P)
Let q be a root of Q. Then x - T(x) vanishes at q to order exactly 2 (Q squarefree, Q(a) != 0).
So T(q) = q, T'(q) = 1, and q has fixed-point multiplicity 2. By the Leau-Fatou flower theorem q
has exactly one attracting petal. Let U_q be the Fatou component containing it (the immediate
parabolic basin). U_q is T-invariant, every orbit in U_q converges to q, and (Fatou) U_q contains
a critical point c_q of T. Then T(c_q) is in U_q. For q != q' we have U_q n U_q' = empty, since
orbits have different limits. So T has at least N pairwise distinct finite critical values.
The critical points of T satisfy T'(x) = -B'(-A(x)) A'(x) = 0:
 - A'(x) = 0 gives at most k-1 points e_i. Their images are the values B(-A(e_i)): at most k-1 values.
 - B'(-A(x)) = 0 gives -A(x) = w_j in crit(B), with values B(w_j): at most m-1 values.
Hence N = (km-1)/2 <= k+m-2, i.e. (k-2)(m-2) <= 1. With k, m >= 3 this forces k = m = 3. QED.
Remark: k = 1 (A linear) gives d = 1 in w8r1 Lemma H, where Gamma is abelian (AP), so the whole
two-step class satisfies U1*.

## 3. Step 3: the (3,3) class is exactly the (6,9) member (ECS)
Normalization: affine maps x -> lambda1 x + mu1 and u -> lambda2 u + mu2 are the maps
(x,y') -> (lambda1 x + mu1, lambda2 y') and they preserve R'. They make A = x^3 + a1 x + a0 and
B monic with no u^(m-1) term. The root pattern is then psi(u) = u + A(B(u)) = (u-al) S(u)^2, S monic
of degree N. psi is y'|L in the u-parameter and has the same pattern as g(x,0) (Lemma R Step 4).
twostep_m3.sage (Singular over QQ): the ideal is zero-dimensional and radical with vdim 4. Its two
primes s2^2 = +-18 are one orbit of the residual scaling lambda1^2 in mu_4 (a1 = s2^3/27, b1 = 2 s2/3).
S = u^4 + s2 u^2 + s2^2/6 is squarefree and S(0) != 0. The w7r2 member (A = 4x^3-4x, B = u^3-2u)
satisfies the pattern exactly (rectify69.log), so it lies in this orbit. pi_1(C^2 \ C_1) = Z: ECS,
from two routes in w7r2 and a third ZvK route in w8r1.

## 4. Exact cross-checks of Theorem P (independent oracle: Groebner bases, not dynamics)
- m = 5, k = 3 (the (10,15) cell): the Sage/Singular GB over QQ is {1} (twostep_m5.log). The
  Macaulay2 GB with a different normalization (A = x^3+a2x^2+a1x, simple root moved to u = 0,
  B monic of full support) is also {1} over QQ (oracle_m5.log). So the system is empty over C,
  in agreement with Step 2.
- m = 7, k = 3: the GB mod 32003 is {1} (twostep_m7_modp.log; evidence only, since a mod-p unit
  ideal does not certify emptiness over QQ).
- m = 1 positive control: a nonempty solution set of dimension 1, so the GB test can detect solutions.
- m = 3: vdim 4 as in section 3, the equality case of the count.
- (6,9) basins (basins69.py, floating point, heuristic): T'(q) = 1 at all 4 parabolic points.
  The 4 distinct critical values converge under 2*10^5 iterates to 4 distinct parabolic points.
  This is the sharp case of the count.

## 5. Consequences and non-claims
- Excluded (AP, modulo the two quoted theorems): every joint-reflection C_1 with m prime >= 5 (any
  k >= 3), or with m = 3 and k >= 5. This includes (10,15), the FA/08 smallest remaining R7 E=0 instance.
- Not claimed: U1* for AM chains of length >= 3 (m composite with e >= 3). No member of that class
  is known. No claim about R7 E=1 or multi-active R7.
- The task's orbifold route (z central in Gamma via the variable structure) was not completed.
  Theorem P removes the two-step class before any Hurwitz analysis is needed. For chains of length
  >= 3 the fixed-point picture becomes an intersection of the line R' with a Henon-type image.
- Not reviewed. The Fatou quote needs a QC receipt, and an independent reviewer should
  reconstruct Step 1 (maximality => e | m, e < m) and Step 2 (distinct basins => distinct values).

## 6. Next decisive test
(k,m,e) = (3,9,3): parametrize three-step lines L = {x_1 = D(u_2)} with x_1 = x - B(u), u = y' - A(x),
u_2 = u - C(x_1) (deg A = 3, deg B = 3, deg C = ?, per the AM degree chain). Test by a mod-p GB
whether the root pattern is solvable, then look for a two-dimensional analogue of the count:
parabolic points of the associated Henon-type map need separate critical data.
Files: proof.md, twostep_sys.sage, twostep_m3.sage (+.log), twostep_m5.log, twostep_m7_modp.log,
twostep_m1_control.log, oracle_m5.m2 (+.log), basins69.py (+.log).
