# Review of Theorem P (bb1-r7-u1star-uniform): fresh independent reviewer (Opus)

## Card
- Verdict: INDEPENDENT-PASS-WITH-SCOPE for Theorem P as a nonexistence statement.
- Scope: joint-reflection C_1 in the Lemma R setting, k, m >= 3, first maximal AM reduction e = 1
  (automatic for m prime). Then (k,m) = (3,3), and that class is the affine orbit of the (6,9) member.
- Excluded: m prime >= 5 (any odd k >= 3), m = 3 with k >= 5, and every composite m with e = 1.
  This covers (10,15), the FA/08 smallest R7 E=0 instance.
- Inputs: joint quadratic reflection (IPWS); Lemma R Steps 1-4 (AP, reconstructed below); AMS (QC);
  Fatou's theorem on parabolic basins (QUOTED, no page receipt).
- Not in scope: pi_1 = Z of the (6,9) member (ECS, unreviewed, not re-checked here); the k = 1
  remark (w8r1 Lemma H, AP); AM chains with e >= 3 (smallest (k,m,e) = (3,9,3)). U1* stays OPEN there.
- First gap: m composite odd with a proper divisor e >= 3. No bad bridge was found inside the scope.

## 1. Reconstruction
Setting. The IPWS input gives C_1 = image of t -> (P(t^2), tH(t^2)), deg P = m, deg H = N = (km-1)/2,
nodal with delta N. I re-derived Lemma R Steps 2-4, the only parts used. (i) H(0) != 0: otherwise
x_t(0) = y_t(0) = 0. (ii) H is squarefree with P'(s_j) != 0: the two branches at t = +-sqrt(s_j) have
tangents (+-a, b) with a = 2t P'(s_j) and b = 2s_j H'(s_j), and these are transverse iff ab != 0.
(iii) The delta count makes these the only double points, so s -> L is injective, and hence
P(s_j) != P(s_i) and P(0) != P(s_j). (iv) C_1 is immersed, so L is immersed. So L ~ A^1, and AMS
makes g a variable. (v) i(L,R') equals ord_s(sH^2) (1 or 2) and equals ord_x g(x,0).
So g(x,0) = c(x-a)Q^2, with Q squarefree of degree N and Q(a) != 0. Valid.

Step 1 (e = 1 gives the two-step form). Any A with deg A != k leaves degree >= km. So a minimizer
has deg A = k, and e < km. e <= 0 would put L inside a level set {y' - A = const}, a graph over x,
which forces m = 1. By AM, m | e or e | m. If m | e, then e/m < k, so adding lambda x^(e/m) to A lowers
e, contradicting minimality. Hence e | m and e < m, so m prime gives e = 1. If e = 1, then u|L is
affine in s, x|L = B(u) with deg B = m, and x - B(y' - A(x)) is a variable vanishing on L. Its zero
set is irreducible, so it generates I(L). Therefore g(x,0) = const(x - T), T = B o (-A), deg T = km. Valid.

Step 2 (count). At each root q of Q, x - T vanishes to order exactly 2. So T(q) = q, T'(q) = 1,
T''(q) != 0, and q has one attracting petal. Fatou's theorem (T is a polynomial of degree km >= 9):
the immediate basin U_q is an invariant Fatou component containing a critical point c_q. That point
is finite, because infinity is superattracting with a disjoint basin. Also T(c_q) lies in U_q.
The U_q are pairwise disjoint (different limits), so T has >= N distinct finite critical values.
By the chain rule, crit(T) = {A' = 0} u {-A in crit B}, with values B(-A(e_i)) (<= k-1 of them) and
B(w_j) (<= m-1). So N <= k+m-2, i.e. (k-2)(m-2) <= 1, and k = m = 3 for odd k, m >= 3.
This is correct. The key idea is to count distinct critical values, not critical points; the
disjointness of basins justifies that count.

Step 3 ((3,3) orbit). The residual symmetry that keeps A and B monic is lambda2^8 = 1, acting on s2 by
lambda2^(-2), which lies in mu_4. So the 4 author points {s2^2 = +-18} form one orbit. My independent
check agrees (section 2).

## 2. Independent computation (review-opus/, different formulation and engines)
I used the conjugate x-side system x - B(-A(x)) = x Q(x)^2 (A monic with A(0) = 0, B monic of full
support), not the author's psi(u) = u + A(B(u)). I solved it with msolve (F4) and Singular std.
Log: oracle.log.
- (3,5): empty over QQ, both saturated by Q(0) and unsaturated (msolve). Singular std over QQ,
  unsaturated: GB = {1}. This agrees exactly with twostep_m5.log and oracle_m5.log.
- (5,3): empty over QQ (msolve). (3,7), (7,3), (5,5) mod 1073741827: empty (evidence only).
  (3,9) with e = 1 timed out at 120 s (no result).
- (3,3): 4 points, elimination polynomial a1^4 - 64. The (6,9) member normalized by x -> lambda x
  (lambda^8 = 1/64) gives a1 = -lambda^(-2), so a1^4 = 64. One orbit, which confirms Step 3.
- (6,9) exact (member69.log): x - T = x(8x^4-12x^2+3)^2, Q squarefree, Q(0) = 3, Q | T'-1,
  gcd(Q,T'') = 1. There are exactly 4 distinct critical values (squarefree resultant), which is
  the equality case N = k+m-2.
- Positive controls: m = 1 with k = 3, 5 gives a positive-dimensional set, and ctrl_empty.ms
  confirms that the msolve empty flag works.

## 3. Controls and dimension-two content
- m = 1 (graph lines y' = f(x)). Every pattern x(x-a)Q^2 occurs (T = x - f). The bound reads
  N = (k-1)/2 <= k-1 and is not violated, as my computation confirms. So the argument fails exactly
  where deg x|L = 1. The load-bearing input is the AM factorization T = B o (-A) with deg B = m >= 3,
  which caps the critical values at k+m-2 instead of km-1.
- Without the variable structure (a generic degree-km T), there are km-1 critical values and no
  contradiction. So AMS/AM, which is plane-specific, is the decisive input. The 3D control
  (docs/control-normalization.md) has no plane line and no AM, so it fails at Step 1.
- Briancon, RK, Henon and punctured-plane controls never produce the setting: no mate or rho means
  no joint reflection. This agrees with the author's list.

## 4. Remarks for the coordinator
- The Fatou quote should get a QC receipt. It is standard: Milnor, Dynamics in One Complex
  Variable, section 10 (each cycle of immediate parabolic basins contains a critical point);
  I checked the statement from knowledge, not from the page.
- Lemma R Steps 2-4 were reconstructed here from the IPWS reflection data. This review may be
  recorded as scoped review of Steps 1-4 of Lemma R as used by Theorem P. Step 5 and the pi_1
  parts were not reviewed.
- Residual R7 E=0 reflection cell: composite odd m >= 9 with a proper divisor e >= 3 of m.
