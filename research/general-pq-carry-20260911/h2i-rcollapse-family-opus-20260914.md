# H2(i) on the family (2j+1, 3j+1): r-collapse reduced to one squarefree-face lemma by a uniform Newton-polygon cut

Reviewed 14 September (GPT Luna, max effort, own oracle; log `controller-uniform/reviews/h2i-family-opus.md`): CONDITIONAL-PASS under the normalized shifted d=4 chart, the audited root-projection and high-row inputs, the one-line repair to Theorem 3.1 in the r_A = infinity stratum (applied at integration), and Lemma P as the hypothesis: sections 1-3 (shear/Jacobian transport, Lemmas 2.1-2.2, the cone cut lemma Theorem 2.3, Theorem 3.1 for finite r_A, Corollary 3.2) proved in full; Lemmas 4.1-4.4 at their formal-series/weight scope; Corollary 4.5's first range proved, its mixed range only joint cancellation; the (5,7), (7,10) checks are corroboration. Status after review: PROVED HERE at scope for the cone reduction (r-collapse iff b = e = f = 0, Lemma P the single open lemma); A3 stays OPEN on Lemma P (the transported lower bound L > jD/2 and the second-layer tail argument).

14 September 2026 (Opus, packet h2i-rcollapse-family, second launch). **CONDITIONAL.**
The terminal claim (deg_r F = m for every j >= 2) is reduced, uniformly in j and in fact
uniformly in every coprime (m,n), to a single lemma (Lemma P of section 4) at three explicit
weights (3,2), (2,1), (3,1), where the face of A is a squarefree cubic. Everything else is
AUTHOR PROOF here: the cut table of the audited m=3 note is replaced by one Newton-polygon
statement (Theorem 3.1) that needs no table and no order of cuts. Lemma P is proved here
in its first layer (the leading proper term of the tail, the operator identity, the resonant
weights) and is OPEN in its second layer; the first gap is named exactly in section 6 and
bites already at j = 2. Checker `check_h2i_rcollapse_family_opus.py` (27 checks, 22 s,
independent oracle from the definitions at (5,7) and (7,10)). JC2 remains OPEN.

## Working packet

```
TERMINAL CLAIM: for every j >= 2, (m,n) = (2j+1, 3j+1), in the shifted d=4 chart every pair
  (F,G) with the audited data has deg_r F = m.
ESTABLISHED (cited with section): the shifted chart, s-coordinate-reduction.md sec. 1;
  the polynomial root projections P_k = [F^(k/m)]_+, the seven-parameter A = P_1 and
  deg_w(F - A^m) <= 3m-4, uniform-chart-reduction-and-n5-witness.md sec. 1 (the shifted
  form of A: chart-system-m3-reduction.md P5); the high-row normal form
  G = P_n + sum_(k<n) lambda_k P_k with every constant retained, same note sec. 2; the
  weighted-leading/projection interchange, uniform-two-n-emptiness-author-proof.md
  sec. 3 (Lemma T) and m3-weighted-collapse-and-pole-endgame.md R1, R2; the m=3 cut
  table and principal-pole lemmas, same note sec. 2, 3, 3b (used as a control only).
FIRST GAP: Lemma P, second layer: after the leading proper part of the tail is killed
  (which forces M^(ceil((j+1)/2)) | V for the leading digit V of E, not V = 0), the next
  layers draw on the lower digits of E, the lower modes lambda_k P_k and the polynomial
  parts; no uniform control of them is proved. Smallest j at which it bites: j = 2.
FALSIFIER: an (F,G) at j = 2 with e != 0 whose tail is killed at every weight above
  -mD + a + b; the hostile controls of section 7 (each survives, see there).
FORBIDDEN INFERENCES: the m=3 table "generalizes"; a fixed-j computation called uniform;
  using the endgame (which assumes r-collapse); dropping the E = constant stratum by
  saturation (it is the Jacobian-zero composition control and is excluded by kappa != 0
  alone); reusing the literal-chart descent slices after the shear without transport.
CHECK: the checker builds F = A^m + E, G = P_n + sum lambda_k P_k, all weighted faces and
  the top Jacobian parts from the definitions and compares with the note's formulas.
```

## 1. Setting, transport through the shear, and exactly which hypotheses are used

Literal d=4 chart (chart-polygon-consequences.md sec. 2, 3; uniform-chart note sec. 1):
F, G in C[r,w_old], total degrees 4m, 4n, top forms (r (r-w_old)^3)^m, (r (r-w_old)^3)^n,
J_(r,w_old)(F,G) = -kappa w_old, kappa != 0, gcd(m,n) = 1, the descent slices (D) of the
ring A_c, and the audited consequences: A_lit = [F^(1/m)]_+ is the seven-parameter
polynomial of the uniform-chart note sec. 1, and G = P_n + sum_(k<n) lambda_k P_k.

**Shear.** w_old = w + r (chart-system-m3-reduction.md P5). This is a polynomial
automorphism of C[r,w] with Jacobian 1. Transport of every input used below:

- total degree and top form: the shear preserves total degree and maps the top form to
  (r(-w)^3)^m = (-r w^3)^m; likewise for G. Hence deg F = 4m, deg_w F = 3m, the unique
  support point of w-degree 3m is (m,3m) with coefficient (-1)^m, and every monomial
  r^i w^j of F has i + j <= 4m.
- Jacobian: J_(r,w)(F,G) = J_(r,w_old)(F,G) = -kappa (r + w).
- root projections: for a Laurent series S in w_old^(-1) with coefficients in C[r],
  S(r, w + r) is a Laurent series in w^(-1) with coefficients in C[r] (w_old^(-1) =
  w^(-1)(1 + r/w)^(-1)), and the shear maps polynomial parts to polynomial parts and
  negative parts to negative parts. So [F^(k/m)]_+ commutes with the shear: A := P_1 in
  the shifted chart is A = -r w^3 + (a r - 1) w^2 + (b r^2 + d r + a) w + e r^3 + f r^2
  + g r + h (P5 of the m=3 reduction note, a triangular relabeling of the seven literal
  parameters), G = P_n + sum lambda_k P_k with the same constants, and
  E := F - A^m has deg_w E <= 3m-4 (from F^(1/m) - A = O(w^(-1))) and total degree
  <= 4m-1 (A^m carries the top form).
- descent: the (1,-1)-weight slices of the literal chart are NOT preserved by the shear
  (r^i w_old^(i+h) spreads over the weights 2l-h, 0 <= l <= i+h). Sections 2 and 3 below
  use no descent condition at all; section 4 names where a transported descent
  statement would be needed (a lower bound on the weight of E), and that place is
  inside the gap. No literal descent slice is reused in its old form anywhere.

**Hypotheses actually used in sections 2 and 3** (a superset of the chart: no descent):

- (H1) F = A^m + E with A as displayed (seven complex parameters, every zero stratum
  retained), deg_w E <= 3m-4, every monomial of E of total degree <= 4m-1.
- (H2) G = P_n + sum_(k<n) lambda_k P_k, P_k = [F^(k/m)]_+ the w-polynomial part of the
  Laurent branch with leading term (-r)^k w^(3k); coefficients in C[r, r^(-1)] are
  allowed (the audited lemma gives C[r] under descent; the argument never needs it).
- (H3) J_(r,w)(F,G) = -kappa (r + w); only its weight is used: for positive integer
  weights (a,b) the right side has weight max(a,b).
- gcd(m,n) = 1, m >= 2, n > m.

Weights. For positive integers (a,b) put r = s^a, w = s^b v, D := a + 3b = wt(r w^3).
A Laurent monomial r^i w^j has weight a i + b j and maps to s^(ai+bj) v^j; inside a fixed
weight, w-degree and v-degree agree, so w-projection and v-projection commute (this is
the audited interchange, Lemma T of the (2,n) proof, R2 of the m=3 note). face_W(P)
denotes the weight-W part of P written as a Laurent polynomial in v.

## 2. The cut lemma, uniform in every coprime (m,n) (AUTHOR PROOF)

**Lemma 2.1 (faces of the root projections).** Fix (a,b) and suppose wt(F) <= mD. Then
wt(P_k) <= kD for every k >= 0, and the weight-kD part of P_k is [H(v)^(k/m)]_(v,+),
where H := face_(mD)(F) is a polynomial of degree 3m with leading coefficient (-1)^m and
the branch is the one with leading term (-1)^k v^(3k).

Proof. F^(k/m) = (-r)^k w^(3k) (1 + u)^(k/m) with u = F/((-r)^m w^(3m)) - 1, a Laurent
polynomial whose monomials have weight wt(monomial of F) - mD <= 0. Every monomial of
every u^l has weight <= 0, so every monomial of the formal series has weight <= kD, and
w-projection keeps a subset. The weight-kD part of (1+u)^(k/m) is (1 + u_0)^(k/m) with
u_0 the weight-0 part of u, a polynomial in v^(-1) without constant term (the only
monomial of F of w-degree 3m is (m,3m)); the series converges v^(-1)-adically to
(H/((-1)^m v^(3m)))^(k/m). Multiply by (-1)^k v^(3k) and project in v (= project in w
inside the weight). The leading term (-1)^k v^(3k) is not projected away. QED

**Lemma 2.2 (top Jacobian).** For any Laurent polynomials P, Q in (r,w) with weights
W_P, W_Q and faces H, K, the weight-(W_P + W_Q - a - b) part of J_(r,w)(P,Q) is
(1/a)(W_P H K' - W_Q H' K)(v) s^(W_P+W_Q-a-b), and every other monomial of J has lower
weight.

Proof. J_(r,w) = J_(s,v) / det(d(r,w)/d(s,v)) = J_(s,v) / (a s^(a+b-1)); expand
P = s^(W_P) H + lower, Q = s^(W_Q) K + lower and differentiate. QED

**Theorem 2.3 (cut lemma).** Assume (H1)-(H3), gcd(m,n) = 1, and fix positive integers
(a,b) with

    (C1) wt(A) <= D            (equivalently: b = 0 or a <= 2b; e = 0 or 2a <= 3b;
                                f = 0 or a <= 3b),
    (C2) wt(E) <= mD.

Then face_(mD)(E) = 0, i.e. wt(E) < mD.

Proof. By (C1) the weight-D part of A is M(v) := face_D(A) = -v^3 + (lower), a cubic
with leading coefficient -1 (the term -r w^3 has weight exactly D). By (C2),
wt(F) = mD and H := face_(mD)(F) = M^m + R with R := face_(mD)(E) (zero if wt(E) < mD),
deg R <= 3m-4 by (H1). By (H2) and Lemma 2.1, wt(G) = nD and K := face_(nD)(G) =
[H^(n/m)]_+ has degree 3n with leading coefficient (-1)^n; the lower modes lambda_k P_k,
k < n, have weight <= kD < nD and do not enter K (every kernel constant is retained and
none matters here). By Lemma 2.2 the weight-((m+n)D - a - b) part of J(F,G) is
(D/a)(m H K' - n H' K). Its weight exceeds max(a,b) = wt(-kappa(r+w)) because
(m+n)D - a - b >= 3(a+3b) - a - b = 2a + 8b > max(a,b). By (H3) it vanishes:

    m H K' = n H' K   in C[v],   so   (K^m / H^n)' = 0,   K^m = c H^n,  c != 0

(c = (-1)^(mn)/(-1)^(mn) = 1 from the leading coefficients; c != 0 is all that is used).
Hence for every root of H of multiplicity mu, m | n mu, and since gcd(m,n) = 1, m | mu:
H = Q^m for a polynomial Q of degree 3, and after absorbing an m-th root of unity,
Q = -v^3 + (lower). Then Q^m - M^m = R with deg R <= 3m-4. If Q != M, write
Q^m - M^m = (Q - M) sum_(i=0)^(m-1) Q^i M^(m-1-i); the sum has degree exactly 3(m-1) with
leading coefficient m (-1)^(m-1) != 0, so deg(Q^m - M^m) >= 3m-3 > 3m-4, contradiction.
Thus Q = M and R = 0. QED

Where each hostile input enters: the vanishing of the top Jacobian is (H3) (the weight
of -kappa(r+w)), the nonzero constant c and deg H = 3m are the top forms, m | mu is
gcd(m,n) = 1, and Q = M is the root-projection bound deg_w E <= 3m-4 of (H1). None of
these is an assumption about a leading coefficient being a perfect power (section 7,
Abhyankar control). Checker P1 verifies Lemmas 2.1 and 2.2 and the equivalence
"top Jacobian part != 0 iff face_(mD)(E) != 0" on random instances at (5,7) and (7,10),
at the weights (3,2), (4,3), (2,1), (3,1), (5,2), (1,2); P2 verifies the triangular
structure behind Q = M at m = 5, 7.

## 3. The polygon invariant: the cut table is a cone condition (AUTHOR PROOF)

Definitions. For E with support supp E, put

    rho(E) := max { (i-m)/(3m-j) : (i,j) in supp E, i > m }   (rho := 0 if no such (i,j)),
    T := { (a,b) > 0 : wt_(a,b)(E) <= mD }  =  { b/a >= rho }   (the closed cone where (C2) holds),
    C_A := { (a,b) > 0 : (C1) holds }  =  { a/b <= r_A },   r_A := min(2 if b != 0, 3/2 if e != 0,
                                                              3 if f != 0), r_A = infinity if b=e=f=0.

The description of T uses j <= 3m-4 < 3m (so monomials with i <= m impose nothing) and is
the reason the invariant is one number: T is a half-plane cone bounded by the ray b/a = rho,
and on that ray the weight-mD part of E is nonzero (the maximizing monomial lies on it).

**Theorem 3.1 (no boundary point of T in C_A).** Under (H1)-(H3), gcd(m,n) = 1:
rho(E) < 1/r_A, i.e. for every (i,j) in supp E with i > m,  r_A (i - m) < 3m - j.
[Repair at integration, from the review: the statement and proof below are for
finite r_A; in the stratum r_A = infinity (b = e = f = 0) the inequality is
read as rho(E) <= 0, i.e. deg_r E <= m, which is what the proof of Corollary
3.2 uses; the ray argument applies verbatim with 1/r_A = 0.]

Proof. If rho >= 1/r_A, the ray b/a = rho contains a positive integer point (a,b) =
((3m-j)/g, (i-m)/g) of C_A (a/b = 1/rho <= r_A) at which (C2) holds with equality and
face_(mD)(E) != 0, contradicting Theorem 2.3. QED

**Corollary 3.2 (r-collapse is equivalent to A linear in r).** Under (H1)-(H3):
deg_r F = m if and only if b = e = f = 0.

Proof. If b = e = f = 0, r_A = infinity and Theorem 3.1 gives rho = 0: deg_r E <= m, so
deg_r F <= m, and = m from the term (-r w^3)^m (no cancellation: it is the unique
monomial of w-degree 3m). Conversely deg_r F = m forces A linear (h2ii endgame note,
Lemma 1.1). QED

What this replaces. In the audited m=3 note the 21 weights (9,8), (8,7), ..., (3,1) and the
order of the cuts (its R4) are the walk along the boundary of T as C_A opens up: the first
row of its table (a/b from 9/8 to 3/2) is Theorem 3.1 with r_A = 3/2, the second row
(a/b in (3/2, 2]) is Theorem 3.1 after e = 0, the third row (a/b in (2,3]) after b = 0, and
the final "exposed upper edge" argument is Corollary 3.2. No table, no digit bounds
deg(W,Y,U,Z,X,V) and no order of substitutions are needed: the cone C_A is the order.
Checker P3 verifies at (5,7) and (7,10): the boundary weight is supporting, face(E) != 0
there, K^m != c H^n (the cut is nontrivial), and rho = 0 exactly when deg_r E <= m.

Consequently the whole of r-collapse, for EVERY coprime (m,n), is the statement

    (S)   e = 0,  then  b = 0,  then  f = 0,

in this order, each to be proved at the single boundary weight of C_A where the face of A
first becomes a squarefree cubic: (3,2) with M = -v^3 + e, (2,1) with M = -v^3 + b v,
(3,1) with M = -v^3 + f. At each of these, Theorem 3.1 with the current r_A gives
wt(E) < mD strictly (the ray a/b = r_A is in C_A, hence off the boundary of T), so
H = M^m exactly and the cut lemma has nothing more to say: (S) needs the tail.

## 4. The squarefree-face step on the family: what is proved and Lemma P

Family data. (m,n) = (2j+1, 3j+1), j >= 2: n = (3m-1)/2, n - m = j, n - 2m = -(j+1) =: -p,
2m > n > m. The three weights, their D and the face of A (squarefree iff the parameter is
nonzero; Theorem 3.1 with the current r_A gives L := wt(E) < mD at each of them):

    (3,2): D = 9,  M = -v^3 + e;   (2,1): D = 5,  M = -v^3 + b v;   (3,1): D = 6,  M = -v^3 + f.

Fix one of them, assume its parameter nonzero, so M has three distinct roots and
H = face_(mD)(F) = M^m exactly. Let S := F^(n/m) + sum_(k<n) lambda_k F^(k/m) (formal Laurent
series at w = infinity, every constant retained) and S_- its negative-w part. Since
J(F, F^(k/m)) = 0 formally and G = S_+, the identity (H3) is equivalent to

    J_(r,w)(F, S_-) = kappa (r + w).                                                    (4.1)

**Lemma 4.1 (E constant is the composition control; here kappa != 0 enters).** If E = c is
constant then G is a polynomial in A and J(F,G) = 0. Proof. F^(k/m) = A^k (1 + c A^(-m))^(k/m)
= sum_l C(k/m,l) c^l A^(k-lm), and for t >= 1, A^(-t) = (-r w^3)^(-t)(1 + O(w^(-1)))^(-t)
has only negative w-powers, so [A^(-t)]_+ = 0. Hence P_k = sum_(l: k-lm >= 0) C(k/m,l) c^l
A^(k-lm) is in C[A] for every k (on the family P_n = A^n + (n/m) c A^j exactly), G is in
C[A], and J(F,G) = m A^(m-1) J(A,G) = 0 != -kappa(r+w). QED. So E is nonconstant, L >= 1.
(Checker P7(b): this control, with e = 1, has deg_r F = 3m and passes every cut of
sections 2 and 3; the cut lemma alone can never prove r-collapse.)

**Lemma 4.2 (the tail on the family, raw weights).** With L = wt(E) < mD,

    S_- = sum_(l>=2) C(n/m,l) [E^l A^(n-lm)]_-  +  sum_(k<m) lambda_k sum_(l>=1) C(k/m,l) [E^l A^(k-lm)]_-
          +  sum_(m<k<n) lambda_k sum_(l>=2) C(k/m,l) [E^l A^(k-lm)]_-

(the l = 1 term of the main mode and of the modes m < k < n is the polynomial A^(k-m) E;
the mode k = m is F itself and has no tail). The term (k,l) has raw weight
kD + l(L - mD), strictly decreasing in l. The leading raw terms are

    main mode:  C(n/m,2) E^2 A^(-p),  weight  2L - pD = 2L - (j+1)D;
    mode k < m: lambda_k (k/m) E A^(k-m),  weight  L - (m-k)D  (largest: L - D at k = m-1);
    mode m<k<n: weight 2L - (2m-k)D < 2L - pD.

Proof: expand each branch as in Lemma 4.1 with E in place of c; the weight of E^l A^(k-lm)
is lL + (k-lm)D by Lemma 2.1 applied to A (wt(A) = D at these weights by (C1)). QED
(Checker P5: at (5,7), (3,2), random E with jD < L < mD, the tail of F^(7/5) is led by
C(7/5,2)[E^2/A^3]_- and the rest has strictly lower weight.)

**Lemma 4.3 (operator identity and resonant weights).** Let phi = s^q R(v)/M(v)^t be a
weight-q proper term (deg R < 3t, t >= 1). Then the weight-(mD + q - a - b) part of
J_(r,w)(s^(mD) M^m, phi) is

    (m/a) s^(mD+q-a-b) M^(m-t-1) ( D M R' - (tD + q) M' R ).                            (4.2)

If it vanishes and M is squarefree, then R = 0 unless q = -kD for some 1 <= k <= t, in
which case R = c M^(t-k), i.e. phi = c s^q M^(-k).

Proof. (4.2) is Lemma 2.2 with W_P = mD, H = M^m and the quotient rule. If the bracket
vanishes, M | M' R, so M | R (gcd(M,M') = 1); with R = M R_1 the bracket becomes
M ( D M R_1' - ((t-1)D + q) M' R_1 ), and the step repeats with t-1. If q is not of the form
-kD, 1 <= k <= t, the step repeats t times and M^t | R, impossible for 0 != R of degree
< 3t. If q = -kD, after t-k steps the bracket reads D M R_(t-k)' = 0, so R_(t-k) is a
constant c and R = c M^(t-k). QED (Checker P4: (4.2) symbolically at m = 5, t = 3; the
operator has full rank 3t = 9 at q = 5, -4, 13 and rank 8 at q = -9, -18, -27.)

Note the sign of m - t - 1 in (4.2): for the main mode's leading term t = p = j+1 and
m - t - 1 = j - 1 >= 1 for j >= 2, so the top Jacobian coefficient is a polynomial in v
with no division; at j = 1 (m = 3, t = 2) it is M^0 (the audited m=3 lemma multiplies by
M^2 for its double poles for the same reason).

**Lemma 4.4 (the tail is killed above weight -D).** At each of the three squarefree
weights, every weight component of S_- of weight q > -D vanishes.

Proof. Let q_1 > q_2 > ... be the weights of the nonzero components phi_(q_i) of S_-
(each a proper rational function of v with denominator a power of M: the weight-q part of
(1+u)^(k/m) is a finite combination of products of the weight components of u divided by
powers of 1 + u_0 = M^m/((-1)^m v^(3m)), then projected). Suppose phi_(q_1), ..., phi_(q_(i-1))
have been shown to vanish and q_i > -D. The weight-(mD + q_i - a - b) part of J(F, S_-) is
the bracket (4.2) of H = M^m with phi_(q_i) (all products of lower parts of F with the
vanished higher components are zero). Its weight exceeds max(a,b) = wt(kappa(r+w)):
mD + q_i - a - b > (m-1)D - a - b >= 2(a+3b) - a - b > max(a,b). By (4.1) it vanishes, and
q_i > -D is not resonant, so Lemma 4.3 gives phi_(q_i) = 0. Induction on i. QED

**Corollary 4.5 (first layer).** Let V := face_L(E), 0 != V, deg V <= 3m-4. If L > jD (so
the main mode's leading raw weight 2L - pD exceeds L - D and every other raw weight, and
2L - pD > -D), then the leading component of S_- is C(n/m,2) [V^2/M^p]_- and Lemma 4.4
forces M^p | V^2, i.e. M^(ceil((j+1)/2)) | V. If jD/2 < L <= jD the same conclusion holds
for the sum of the finitely many leading raw terms of weight max(2L - pD, L - (m-k)D over
the k < m with lambda_k != 0), which is a proper rational function with denominator M^p
that must vanish. If L <= jD/2, Lemma 4.4 imposes nothing at this weight.

**Lemma P (needed; OPEN in its second layer).** At each of (3,2), (2,1), (3,1), in that
order and with the earlier parameters already zero, the parameter of the squarefree face
is zero. Equivalently: no nonconstant E with L < mD has a tail S_- of weight <= -D.
What is proved: Lemmas 4.1-4.4 and Corollary 4.5 (the leading digit of E is divisible by
M^(ceil((j+1)/2)) when L > jD). What is not proved: (i) a lower bound L > jD/2 at the
three weights (at m = 3 it came from W(0) != 0, a residual-row scalar, or from the
descent bound L >= a_w; both are literal-chart statements that must be transported
through the shear, section 1); (ii) the second layer: with V = M^(ceil(p/2)) V_1 the next
components of S_- involve the next weight digits of E, the lower modes and the polynomial
parts removed by the projection, and no uniform control is proved.

## 5. What the structure n = (3m-1)/2 gives, as one formula

Everything n-dependent in sections 2-4 is a function of j:

    p = n - 2m in absolute value = j + 1 (pole order of the first proper term, always l = 2);
    n - m = j (the l = 1 term A^j E is polynomial; the composition P_n = A^n + (n/m) c A^j);
    leading raw weight of the tail:  2L - (j+1)D;   it exceeds -D  iff  L > jD/2;
    it exceeds the strongest lower mode  iff  L > jD;
    Jacobian coefficient of the leading term: polynomial, M^(j-1)(D M R' - ((j+1)D + q) M' R);
    first-layer conclusion: M^(ceil((j+1)/2)) | V;
    resonant weights of the window: q = -D, -2D, ..., -(j+1)D (kernel c M^(-k)).

At j = 1 (m = 3, n = 4 or 5) the audited note's q_0 = max(3L_B - 2D, 2K - 2D) is the
weight 2L - 2D of the l = 2 term written in the two digits B, C (L = D + L_B or K), and its
"simple poles above q_0 must first vanish" is Lemma 4.4. The cuts of sections 2-3 are
n-independent (only gcd(m,n) = 1 enters), exactly as the m=3 note says of its cuts; the
n-dependence is confined to Lemma P, where on the family it is the single number p = j+1.

## 6. First gap

The first unsupported inference would be "Corollary 4.5 forces V = 0". It does not: at
j = 2 (m = 5, p = 3) the face V = M^2 W with W = v^2 (c_0 + c_1 v^3) has degree 11 = 3m-4,
is compatible with the weight (3,2) (only exponents in one residue class mod 3 occur on a
face there), and satisfies rem_(M^3)(V^2) = 0 (checker P6). So the exact gap is Lemma P,
second layer, together with the lower bound L > jD/2 (Lemma P (i)); smallest j at which
it bites: j = 2. At j = 1 the analogous first layer (M | V with V = M B_* + C_*) is also
not decisive by itself; the audited m=3 lemma closes through the finer terms BC/A,
B^3/A^2, C^2/A^2 of the two-digit form, which has no uniform analogue (the remainder has
w-degree 3m-4, not 2). No falsifier of uniform r-collapse was found: the random E tested
at j = 2 with L > jD have a nonzero leading tail component (P5), and the candidate
shapes V = M^2 W are constrained (not excluded) by the next layer.

## 7. Controls (what each does to the argument)

- Abhyankar weight-(1,0) pair C = x^2 y (y+1)^3, D = x y (y+1), dC ^ dD = C dx ^ dy: its top
  Jacobian part vanishes at (1,1), (2,1), (1,2) and its faces are perfect powers (checker
  P7(c)), consistent with the face-level conclusion of Theorem 2.3; the theorem infers
  nothing about C being a monomial in new variables. The step H = Q^m uses (H3) for the
  vanishing, the top forms for c != 0 and deg H = 3m, and gcd(m,n) = 1 for m | mu; the step
  Q = M uses deg_w E <= 3m-4, which the Abhyankar pair does not have. Survives.
- The n=5 witness (m=2): transported through the shear, A = -r w^3 - w^2 (linear),
  E = r w + 1/3, J = (5/8) r^2 recomputed from the definitions, rho = 0, deg_r F = 2
  (P7(a)). It satisfies (H1)-(H3) at the level used here (only the weight of J enters, and
  wt((5/8) r^2) = 2a < (m+n)D - a - b) and every conclusion of sections 2-3; it is excluded
  by rows 0 and 1 only, which this note never uses. No intermediate implication of the
  fixed-n proofs (the remainder condition of the n=3 argument, the digit bounds, the
  W(0) != 0 scalar) is reused. Survives.
- The (32,48) near-Keller control (m,n) = (2,3): in the shifted chart deg_r F = 7 > 2,
  rho = 5/6, boundary weight (6,5), and the top Jacobian part there is NONZERO (P7(d)):
  the control fails the equation the cut uses (its Jacobian has nonzero high rows,
  J_11 = 486 r^4 among them, and the weight-94 part used at (6,5) is nonzero), so it is
  excluded by an actual failure of (H3), not silently. Survives.
- Jacobian-zero compositions F = A^m + c: G = P_n + sum lambda_k P_k is in C[A] with every
  kernel constant retained, J = 0, all cuts pass, deg_r F = 3m when e != 0 (P7(b)). They
  show that kappa != 0 must enter, and it enters exactly once, in Lemma 4.1. Survives.
- Max's finite-row family and the extreme-row control violate the top forms (H1) and are
  not instances; the automorphisms P = x + y^n, Q = y + P^k have J = 1 of weight 0 and
  no chart top form; they are not instances of (H1)-(H2).
- Descent transport: no literal (1,-1)-slice is used after the shear; the only place a
  transported descent statement is needed is the lower bound L > jD/2 of Lemma P (i).

## 8. Checker

`check_h2i_rcollapse_family_opus.py`: 27 checks, 22 s, predictions P1-P7 in the header. The
oracle builds A from its seven parameters, E as a random integer polynomial with the
(H1) support, F = A^m + E, P_k by the binomial series at w = infinity (Laurent in r),
G = P_n + sum lambda_k P_k with random constants, J by differentiation, and every face by
substitution on the full objects; the note's formulas ([H^(n/m)]_+, the Euler bracket,
(4.2), the l = 2 leading term) are compared against them. Predictions all met; no result
differed from its prediction after two bugs of the checker itself were fixed (the sign of
u for odd m in the series, and the exponent m-t-1 in (4.2), first written as m-t-2).
