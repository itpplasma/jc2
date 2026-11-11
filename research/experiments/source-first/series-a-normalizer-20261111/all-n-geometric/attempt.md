# Series A for all n: what the nodal-cubic geometry constrains, and where a proof has to act

2026-11-11. Read base: `7dc359372` plus the uncommitted packet [`../result.md`](../result.md),
whose notation and Theorem 5 are used, and the algebraic supplement
[`../higher-n/notes.md`](../higher-n/notes.md). Author-only; no independent review.
Scripts and logs: section 9.

**Verdict.**

1. Non-existence for all n is NOT proved. No solution was found either.
2. Proved here, for every n, with complete arguments:
   - Every pair of the series-A shape is a *symmetric* cubic family followed by
     a shear along the axes of the cubics. Equations (I), (II) concern the
     symmetric part only and contain beta only through g = r beta^2 (Theorem 1).
   - Each solution of the symmetric problem is itself a finite map of degree
     3 deg U from the same surface Y onto the plane, with the same nodal
     cubics and the same two curves mapped isomorphically onto lines
     (Theorem 2).
   - A Keller pair is a symmetric solution with one extra property: g/r is the
     square of a polynomial vanishing at 0. Its first-order consequence is
     U'(0) = -3, which says that the critical curve of the symmetric map is
     tangent to E at the point where E meets E' (section 4).
   - Counting the double points of the branch curve S through the residual
     preimage of S is the same statement as the genus formula of S (Lemma A,
     Remark 6.1). The Pluecker characters of S are consistent for all n
     (Proposition 4).
   - On the quotient of E by v -> -v the symmetric problem becomes two
     equations for two polynomials, under a genericity assumption (Theorem 3).
3. Computed, not proved in general: symmetric solutions exist for
   deg U = 1, ..., 5; the first is a three-sheeted map branched along a
   three-cuspidal quartic. Since they exist for deg U = 1, 3, 5 (n = 0, 1, 2),
   an argument that uses only the structure they share with a Keller pair
   cannot exclude series A.
4. A sufficient statement that remains open (Conjecture C): no polynomial
   solution of the symmetric problem has U'(0) = -3. It holds for
   deg U <= 7.

**BEFORE/AFTER.** No new case is excluded. `../higher-n/notes.md` excludes
n <= 7 by elimination; nothing here goes beyond that.

**Overlap.** Conjecture C and the counts of symmetric solutions are also in
`../higher-n/notes.md`, section 5, found independently on the algebraic side
(there also: a 2-adic lead towards Conjecture C). This note adds the geometric
meaning, the maps of Theorem 2 and sections 5-8.

## 1. Setting

Y is the surface of `../result.md`: two planes with coordinates (x,y) and
(t,X) glued by t = 1/x, X = x^3 y - x (the second fibre coordinate is called w
there; the letter w is needed below for something else). E = {t = 0}. The
chart (r,v) of `../result.md`, section 3, is the complement of a curve E';
with eta = X - t one has v = 1/eta and r = ((t+eta) eta - 1) eta^2 near E', so
E' = {eta = 0}, and E, E' meet in the single point e0 = {t = eta = 0}. The
fibre r = 0 is L0 + 2E', L0 = {r = 0} in the chart. The coordinate ring is
A = C[r, rv, rv^2, rv^3 + v]. In the chart E is r v^4 + v^2 - 1 = 0,
parametrised by nu = 1/v, r = nu^4 - nu^2.

A pair of series A is, in the coordinate w = v + beta(r),

    P = a r w^3 + A2 w^2 + a U w + A0,   Q = b r w^2 + C0,   A2(0) = 0,

with J(P,Q) = -a b (r (w-beta)^4 + (w-beta)^2 - 1), which is equivalent to
(I), (II) with C0' = -b V. Jacobians are with respect to (r,w); ' is d/dr;
g := r beta^2; mu = 6n+3 is the degree of the map; (p,q) are the coordinates
of the target plane.

## 2. Symmetric part and shear

**Theorem 1.** Let P, Q be as displayed, with arbitrary polynomials A2, U, A0,
C0 in r and A2(0) = 0. Put m = A2/(b r), alpha = A0 - m C0, V = -C0'/b and

    P_- = a w (r w^2 + U),        P_+ = alpha(r) + m(r) Q.

Then P = P_- + P_+, and

    J(P_-, Q) = a b ( -r w^4 + (2 r U' - U + 3 r V) w^2 + U V )      (even in w),
    J(P_+, Q) = 2 b r w ( alpha' + m' Q )                             (odd in w).

Hence, for a polynomial beta, J(P,Q) = -a b (r (w-beta)^4 + (w-beta)^2 - 1) if
and only if

    (odd)   beta = b r m'/(2a),   alpha' = a beta (2 r beta^2 + 1)/r - m' C0,
    (even)  r U V = r - g - g^2,   2 r U' - U + 3 r V + 6 g + 1 = 0,   g = r beta^2.

*Proof.* Direct expansion; the even part of r (w-beta)^4 + (w-beta)^2 - 1 is
r w^4 + (6g+1) w^2 + (g^2+g)/r - 1 and its odd part is
-4 r beta w^3 - (4 r beta^3 + 2 beta) w (`verify_decomposition.py`). QED

Geometrically: for fixed r != 0 the image of the line is the nodal cubic
b^3 r X1^2 = a^2 X2 (X2 + b U)^2 with X2 = Q - C0, X1 = P - P_+ = P_-. The line
X1 = 0, that is p = alpha(r) + m(r) q, is the axis of the cubic, and w -> -w is
its reflection. P_+ moves the axis; P_- and Q describe the cubic relative to
its axis. The odd equations only define beta and alpha from the slope m of the
axis and can always be solved. All the content is in the even equations
together with the link g = r beta^2 = (b^2/4a^2) r^3 m'^2.

**The symmetric problem (E).** Polynomials U, V, g in r with g(0) = 0 and

    r U V = r - g - g^2,        2 r U' - U + 3 r V + 6 g + 1 = 0.

Then U(0) = 1. With K = U - g, (E) is equivalent to U(0) = K(0) = 1 and

    (III)   3 (K^2 - K - r) = 2 U (r U - r)'

(identity: (III) = 3 (first equation) - U (second equation)). Write d = deg U
and u_d, g_d for leading coefficients. Comparing degrees in the two equations
gives deg g = d, deg V = d - 1 and g_d = gamma u_d with
3 gamma^2 - 6 gamma = 2d - 1.

**Corollary.** A pair of series A with parameter n exists if and only if (E) has
a solution with d = 2n+1 for which g/r is the square of a polynomial vanishing
at 0.

The condition beta(0) = 0 cannot be dropped: for a constant beta with
beta^4 = 3/4, U = 1 - 3 (1 + beta^2) r and V = 1 - beta^2 solve (I), (II)
(d = 1). The cubic family exists, but its axes have slope m = (2 a beta/b) log r.

## 3. The symmetric solutions are maps: controls

**Theorem 2.** Let (U, V, g) solve (E), d = deg U >= 1, C0 = -b int V, and in the
chart (r,v) of Y put P_- = a v (r v^2 + U), Q = b r v^2 + C0. Then:

(a) P_-, Q lie in A and J(P_-, Q) = -a b j_g with
    j_g = r v^4 + (6g+1) v^2 + (g^2+g)/r - 1.
(b) F_- = (P_-, Q): Y -> C^2 is finite of degree 3d.
(c) For c != 0, F_- maps {r = c} onto the nodal cubic
    b^3 c p^2 = a^2 (q - C0(c)) (q - C0(c) + b U(c))^2 (cuspidal exactly at the
    roots of U). It maps L0 and E' isomorphically onto the parallel lines
    q = C0(0) and q = C0(0) - b, and commutes with v -> -v, p -> -p.
(d) For d odd and polynomials m, alpha with deg m <= (d-1)/2, deg alpha <= (3d-1)/2,
    the sheared pair (P_- + alpha + m Q, Q) is again finite of degree 3d from Y
    (for all but at most two values of the top coefficient of alpha), with Jacobian
    -a b j_g + 2 b r v (alpha' + m' Q).

*Proof.* (a) U(0) = 1 gives P_- = a (r v^3 + v) + a ((U-1)/r) (r v); the Jacobian
is Theorem 1. (b) On the graph, G := b^3 r p^2 - a^2 (q - C0)(q - C0 + bU)^2 = 0.
Its degree in r is 3d, with leading coefficient a^2 l (b u_d - l)^2, where
l = b gamma^2 u_d/d is the leading coefficient of C0. This is a nonzero constant:
gamma != 0, and gamma^2 = d would force d^2 - 34 d + 1 = 0. So r is integral over
C[P_-, Q]; then so are r v^2 = (Q - C0)/b, r v (its square is r times r v^2) and
r v^3 + v = P_-/a - ((U-1)/r) r v. G is irreducible (it is linear in p^2 and
r (q - C0) is not a square), and v = p b/(a (q - C0 + bU)) on the graph, so the
degree is 3d. (c) The first statement is the definition of G. On L0,
F_- = (a v, C0(0)). On E' = {eta = 0}: P_- = a t and Q = C0(0) - b
(`special_curves.py`). (d) The same argument with p replaced by
p - alpha(r) - m(r) q; the degree bounds keep the leading coefficient in r
constant. QED

**Computed.** Numbers of solutions of (E) (`count_III.log`, modulo 1000003;
the eliminants in `h0_values.log` are exact over Q for d <= 4;
`../higher-n/notes.md` has d <= 6 and exactness for d <= 5):

| d | solutions of exact degree d | all solutions of degree <= d, with multiplicity |
|---|---|---|
| 1 | 2 | 2 |
| 2 | 2 | 6 |
| 3 | 4 | 20 |
| 4 | 10 | 70 |
| 5 | 28 | 252 |

These are 2 Catalan(d-1) and binomial(2d, d); no proof for general d.
For d = 1: g = h r with h^2 = 3/4, U = 1 - 3(1+h) r, V = 1 - h.

Geometry of F_-, computed for one solution each with d = 1, 2, 3 modulo 10009
(`controls.log`, `lemmaA_check.log`): j_g is irreducible, F_- maps its zero
curve birationally onto the branch curve, and F_- has 3, 12, 21 cusps. For
d = 1 the branch curve is a rational quartic with three cusps. In general j_g
is quadratic in v^2 with discriminant 32 g^2 + 8 g + 4 r + 1 of degree 2d; if
this discriminant and (g^2 + g - r)/r are squarefree and the critical curve is
smooth, Riemann-Hurwitz gives for odd d a critical curve of genus 3d - 3 with
four places over r = infinity, hence 9d - 6 cusps by the Euler characteristic
2 of Y.

**Consequence (what cannot obstruct).** Let d = 2n+1 and suppose (E) has a
solution of exact degree d (true for n = 0, 1, 2). Then the following
properties of a hypothetical series-A map hold for the map of Theorem 2, by
(a)-(d): the fibration by lines mapped to nodal cubics with the same equation;
the cusps of the cubics at the roots of U; the node curve r v^2 + U = 0;
finiteness and the degree 6n+3; a critical curve that meets every line in four
points, with the cubics tangent to the branch curve there; L0 and E' mapped
isomorphically onto parallel lines, with the fibre of Q over the first line
equal to L0 plus a hyperelliptic curve; for a general shear as in (d), the
Newton polygons. For d <= 3 the computation adds: a simple fold along an
irreducible critical curve mapped birationally to the branch curve, hence
monodromy generated by transpositions and equal to the full symmetric group.
An argument using only these facts proves nothing. What the controls do not
share: the critical curve is rational with one place at infinity, its
complement in Y is a plane, and the branch curve has 6n cusps.

## 4. Where the rationality of E enters

By the Corollary the only additional requirement is that g/r is the square of a
polynomial vanishing at 0. In the family of maps (P_- + lambda P_+, Q),
lambda in C, the Jacobian is -a b ((1+lambda) j(w) + (1-lambda) j(-w))/2 with
j the quartic of E in the coordinate w. So the critical curve of the symmetric
part (lambda = 0) is the middle member of the pencil spanned by E and its
mirror image under the reflection of the cubics.

**First-order condition.** For a solution of (E), the coefficients of r^1 in the
two equations give V(0) = 1 - g'(0) and U'(0) = -3 - 3 g'(0). In the
coordinates (t, eta) at e0 the critical curve of the map F_- of Theorem 2 is,
to first order,

    t + (U'(0) + 2 V(0) + 1) eta = t - 5 g'(0) eta = 0

(`special_curves.py`). Hence the following are equivalent: g'(0) = 0;
U'(0) = -3; V(0) = 1; the critical curve of F_- is tangent to E = {t = 0} at
e0. A series-A pair has g = O(r^3), so it needs this tangency.

**Conjecture C.** No polynomial solution of (E) has g'(0) = 0, that is,
U'(0) = -3.

Conjecture C implies that series A is empty for every n; it is sufficient, not
necessary (the square condition is stronger). Status: true for d <= 7. This is
in `../higher-n/notes.md`, section 5, and was confirmed here independently in
two ways. The ideal of (III) with U'(0) = K'(0) = -3 is the unit ideal over Q
for d <= 5 (`h0_zero.log`). And the weighted-homogeneous system
3 (K^2 - K - lam r) = 2 U (r U - r)' with U'(0) = K'(0) = -3 lam (weight 1 for
lam, weight j for the coefficients of r^j) has only the zero solution modulo
1073741827 for d <= 7, and modulo 2147483629 for d = 7 (`h0_zero_hom.log`).
The second test is valid in characteristic 0: a nonzero solution over the
algebraic numbers could be rescaled by the weighted action to be integral at
the prime with a unit coordinate, and would reduce to a nonzero solution.
With the condition imposed, (III) has 2d - 1 equations in 2d - 2 unknowns for
every d; so a structural reason is needed. None was found here. On the
computed solutions g'(0) is far from 0: for d <= 4 it is near -0.867 for half
of them and has real part >= 0.866 for the others (`h0_values.log`).

## 5. The symmetric problem on E modulo v -> -v

Let tau be a coordinate with r = tau^2 - tau; in a series-A pair tau = nu^2 is
the coordinate on E modulo v -> -v. Write bar for tau -> 1 - tau and
N(f) = f fbar. Then K^2 - K - r = (K - tau)(K - 1 + tau).

**Theorem 3.** Let U, K be polynomials in r with U(0) = K(0) = 1, U squarefree
and U(-1/4) != 0. Then (III) holds if and only if there are polynomials u, z in
tau with

    U = N(u),     K = u zbar + 1 - tau,     (N1)  3 N(z) = 2 (r U - r)'.

Then deg u = deg z = d := deg U, z(1) = 0, z(0) = u(0), u(0) u(1) = 1, and

    (N2)  u zbar - ubar z = 2 tau - 1.

Conversely, polynomials u, z in tau with (N1), (N2), u(0) u(1) = 1 and
z(1) = 0 define a solution U = N(u), K = u zbar + 1 - tau. The rational
function psi = z/u = (K - tau)/U has degree d and

    psi = c - sum_i c_i/(tau - tau_i),   c^2 = 2(d+1)/3,   c_i = 1/U'(r_i),

where tau_i = 1 - K(r_i) runs over the roots of u and r_i = tau_i^2 - tau_i over
the roots of U. Moreover psi(0) = 1, psi(1) = 0 and

    g'(0) = 1 + psi'(0) = 1 + sum_i c_i/tau_i^2 = -1 + (1/3) sum_i 1/r_i.

With s_i = tau_i - 1/2 and zeta_j the roots of z shifted by -1/2,
sum_i s_i^k = sum_j zeta_j^k for all odd k <= 2d - 3.

*Proof.* If (III) holds, U divides (K - tau)(K - 1 + tau), and the two factors
have no common zero except possibly tau = 1/2, which is excluded. Each pair of
roots tau_0, 1 - tau_0 of U (as a polynomial in tau) therefore splits: exactly
one of them, called tau_i, is a zero of K - 1 + tau, and the other is a zero of
K - tau. Let u be the product of the tau - tau_i, scaled so that N(u) = U, and
z = (K - tau)/ubar. Then u zbar = K - 1 + tau and ubar z = K - tau; subtracting
gives (N2), multiplying gives N(u) N(z) = K^2 - K - r, which is (N1). The values
at tau = 0, 1 follow from K(0) = U(0) = 1. Conversely (N2) says that
K := u zbar + 1 - tau is invariant under bar, so it is a polynomial in r with
K - 1 + tau = u zbar and K - tau = ubar z; then (N1) is (III), and the two
normalisations give U(0) = K(0) = 1. The residue of (K - tau)/U at tau_i is
(1 - 2 tau_i)/(U'(r_i)(2 tau_i - 1)); at 1 - tau_i the numerator vanishes. The
value at infinity is k_d/u_d, and (III) gives 3 k_d^2 = 2 (d+1) u_d^2.
psi'(0) = U'(0) - K'(0) - 1. For the power sums: K - tau, written as a
polynomial in s = tau - 1/2 (so r = s^2 - 1/4), has the roots -s_i and zeta_j
and no odd coefficient except that of s. QED

(All identities checked numerically to 80 digits on every solution with
d <= 3: `spinor_checks.log`. Without squarefreeness the factorisation still
holds with u = gcd(U, K - 1 + tau); only the simple-pole formula needs it.)

In this form Conjecture C reads: psi'(0) != -1, or sum_i 1/r_i != 3 over the
roots of U. For a series-A pair, in addition u(nu^2) = u_E(nu) u_E(-nu), where
u_E divides 1 + nu beta(r); the roots of u_E are the points of E at which a
cuspidal cubic has its cusp, and beta(r_i)^2 = 1/tau_i there. The function
r v^2 + K(r) on Y restricts on E to u zbar.

## 6. The double points of S: one count, not two

**Lemma A.** Let F be a holomorphic map between surfaces, E a smooth curve on
which the Jacobian vanishes, (t, eps) coordinates with E = {eps = 0}, and
gamma(t) = F(t, 0) non-constant with image curve S = {f = 0}. Write
gamma' = g_0 T with T a nowhere vanishing tangent field along gamma, and
df(xi) = phi det(T, xi) along gamma for all vectors xi. Then on E

    2 g_0 (f(F)/eps^2) = phi (Jac(F)/eps).

*Proof.* Expand F = gamma + eps F_1 + eps^2 F_2 + ... . The Jacobian vanishes on
E, so F_1 = c T for a function c, and
Jac/eps = 2 g_0 det(T, F_2) - c^2 det(T, T') on E. On the other side
f(F)/eps^2 = df(F_2) + (c^2/2) Hess f(T,T) on E, and differentiating df(T) = 0
along gamma gives g_0 Hess f(T,T) = -df(T') = -phi det(T, T'). QED (Checked
exactly on the degree-3 control map at 198 points: `lemmaA_check.log`.)

**Corollary.** For a finite map F: Y -> C^2 whose critical curve E is smooth and
reduced and is mapped birationally onto S, write F^*S = 2E + R. Then for every
point s of S the intersection numbers of E with R at the points over s add up
to 2 delta_s(S).

*Proof.* The order of f(F)/eps^2 on E at a point is the intersection number
with R, Jac/eps is a unit, and the orders of phi/g_0 at the points over s add
up to 2 delta_s (the classical conductor formula for f_y(gamma)/x'). QED

**Remark 6.1 (at infinity).** Let Ybar be a smooth completion of Y on which F
extends to a morphism Fbar to the projective plane and the closure Ebar of E
is smooth; D_i the boundary curves, L a line, d_S = deg S. The canonical class
of Ybar is -3 Fbar^*L + Ebar + sum a_i D_i, so adjunction on Ebar gives
2 Ebar^2 = 3 d_S - 2 - a with a = sum a_i (D_i . Ebar). With
Fbar^*S = 2 Ebar + Rbar + sum s_i D_i the projection formula gives
d_S^2 = 2 Ebar^2 + Rbar . Ebar + s with s = sum s_i (D_i . Ebar). Lemma A at all
points of Ebar gives Rbar . Ebar + s - a = 2 delta(S), the sum over all singular
points of the closure of S. Eliminating Ebar^2:
2 delta(S) = (d_S - 1)(d_S - 2).

So the count of pairs of points of E with the same image through the residual
curve R (2 for each ordinary cusp, 2 for each node) is equivalent to the genus
formula of S, whatever the boundary data are. It gives no new equation for
the number of nodes.

## 7. The characters of the branch curve

Notation: p(nu), q(nu) are P|E, Q|E as polynomials in nu;
q = q_0(r) + b (nu^2 - 1) + 2 b nu (nu^2 - 1) beta(r) with q_0 = C0 + b r beta^2
of degree 2n+1 and r = nu^4 - nu^2.

**Proposition 4.** Suppose a series-A pair exists, n >= 1. Then:

(i) deg p = 12n+4, deg q = 8n+4, and nu -> (p, q) is birational onto S.
(ii) S has degree 12n+4, one place at infinity of multiplicity 4n whose tangent
is the line at infinity with contact 12n+4, and 6n cusps: p' and q' have a
common factor of degree exactly 6n.
(iii) With (p~, q~) = (p', q') divided by this common factor: the tangent
direction p~/q~ of S along E has degree 6n+3 = mu; the class of S is 14n+7; the
direction map has 8n+5 ramification points on E (the flexes of S, with
multiplicity).
(iv) These numbers satisfy Pluecker's relations for a rational curve in both
directions. Of the 8n+3 zeros of q', 6n are the cusps and 2n+3 are tangencies
with lines q = const: two on the line F(L0), one on F(E') (at e0), and one for
each root of V.

*Proof.* (i) Degrees: on E, w/r^n tends to the leading coefficient beta_n of
beta, so the leading coefficients of p, q are the values at xi = beta_n of the
edge polynomials p_e, q_e of `../result.md`, section 8 (the leading forms of
P, Q are r^(3n+1) p_e(w/r^n), r^(2n+1) q_e(w/r^n)). The leading form of the
Jacobian gives (3n+1) p_e q_e' - (2n+1) p_e' q_e = -a b (xi - beta_n)^4. If p_e
or q_e vanished at beta_n, to orders k <= 3 and l <= 1 (q_e = b xi^2 + const and
beta_n != 0), the left side would vanish there to order exactly
k + l - 1 <= 3, because (3n+1) l - (2n+1) k is not zero; but the right side
vanishes to order 4. Birational: if the
parametrisation factored through a polynomial lambda(nu) of degree k > 1,
then k divides gcd(12n+4, 8n+4) = 4. The coefficient of nu^(8n+3) in q
vanishes, so lambda, taken monic, has no term of degree k-1; for k = 2 this
makes q even. For k = 4, lambda = nu^4 + c2 nu^2 + c1 nu, and the odd part of q
would have degree 8n+1 unless c1 = 0; it has degree 4n+3. In both cases q
would be even, but its odd part 2 b nu (nu^2-1) beta is not zero. (ii) The
place at infinity: (i). Cusps: for a finite map of degree mu with smooth
reduced critical curve E, chi(Y) = mu - chi(E) - sum over E of
(local degree - 2), and chi(Y) = 2, chi(E) = 1 (this is the count of
`../result.md`, section 8). In local coordinates F = (x, phi(x,y)) the local
degree minus 2 is the order of vanishing of the derivative of F|E. (iii)
Degrees 6n+3 and 2n+3. The dual curve is nu -> [q~ : -p~ : p~ q - q~ p], of
degree (12n+3) + (8n+4) - 6n, the leading coefficients not cancelling because
12n+4 != 8n+4. The direction map has 2(6n+3) - 2 ramification points, 4n - 1
of them at infinity. (iv) Class = 2(12n+3) - 6n - (4n-1);
degree = 2(14n+6) - (8n+5) - (8n+3), the dual place at infinity having
multiplicity 8n+4; and 8n+3 = 6n + 2n + 3. QED

Only the first characteristic pair of S at infinity, (12n+4, 8n+4), is fixed by
the degrees. The finer semigroup, and with it the number of nodes
(12n+3)(6n+1) - delta_infinity - 6n, depends on lower-order terms of the
solution; section 6 shows that the residual curve gives no second equation
for it.

## 8. The four suggested mechanisms

1. *Envelope, duality, Pluecker, semigroup.* Proposition 4: consistent for all
   n. The semigroup at infinity beyond the first pair was not determined; it
   would only fix the number of nodes.
2. *Double-point locus.* Lemma A, its Corollary and Remark 6.1: equivalent to
   the genus formula.
3. *Curves mapped to lines.* Besides L0, also E' is mapped isomorphically onto a
   line, parallel to F(L0) at distance b in q; the preimages of the two lines
   are L0 + H and E' + H' with H, H' hyperelliptic. In the plane Y minus E the
   two curves are (x^2 y - 1)^2 = y (a line minus two points) and
   x^4 y = x^2 + 1 (a line minus one point), and
   r = ((x^2 y - 1)^2 - y)(x^4 y - x^2 - 1)^2 (`special_curves.py`). The
   theorems on Keller maps injective on a curve (Abhyankar-Moh-Suzuki with
   Gwozdziewicz) need a closed embedded line in the plane; neither curve is
   one. In the plane Y minus E', L0 is a coordinate line, but there the map is
   not etale. The maps of Theorem 2 have the same two lines, so the lines alone
   give nothing.
4. *Monodromy.* A fibre q = const carries 8n+4 meridians, enough to generate
   the symmetric group on 6n+3 letters. At infinity they form 2n+1 clusters of
   four whose products are 5-cycles, as prescribed by the Belyi function on the
   Newton edge (leading-order description, not checked by computation). The
   maps of Theorem 2 have full symmetric monodromy for the same cubic family
   (d <= 3). A criterion of Nori type for an abelian fundamental group of the
   complement is not available: the place of S at infinity alone has
   infinitely near points of multiplicities 4n (three times) and 4 (n times),
   which uses up the positivity such a criterion needs (rough estimate, not
   worked out; recorded only so that it is not retried naively).

## 9. Files

| file | content |
|---|---|
| `verify_decomposition.py`, `.log` | Theorem 1, identity (III) = 3 (I) - U (II), symmetrised Jacobian |
| `controls.sage`, `.log` | Theorem 2 on one solution each over GF(10009), d = 1, 2, 3: Jacobian, finiteness, genus, cusps, birationality of the critical curve |
| `count_III.sage`, `.log` | numbers of solutions of (E), d <= 5, modulo 1000003 |
| `h0_values.sage`, `.log` | eliminant over Q and values of g'(0), d <= 4 |
| `h0_zero.sage`, `.log` | (III) with U'(0) = K'(0) = -3: unit ideal over Q, d <= 5 |
| `h0_zero_hom.sage`, `.log` | weighted-homogeneous form modulo p, d <= 7: only the zero solution |
| `h0_zero_msolve.sage`, `.log` | affine form modulo two primes, d <= 9: unit ideal (evidence only for d = 8, 9) |
| `spinor_checks.sage`, `.log` | Theorem 3 numerically, d <= 3 |
| `lemmaA_check.sage`, `.log` | Lemma A on the degree-3 control map; its branch quartic |
| `special_curves.py`, `.log` | r = L e'^2, the chart at e0, F_- on E', first-order data at e0 |

Each run takes under two minutes.

## 10. Limits

- Conjecture C is open for d >= 8; so is the weaker statement that g/r is never
  the square of a polynomial vanishing at 0 for d = 2n+1 >= 3. Either would
  settle series A.
- Existence of solutions of (E) of exact degree d, and their number, are
  computed for d <= 5 only; the geometry of the controls beyond Theorem 2 is
  computed for d <= 3 in one characteristic.
- Theorem 3 assumes U squarefree with U(-1/4) != 0 (true for all computed
  solutions).
- Proposition 4 uses the Euler characteristic 2 of Y and the leading forms of
  `../result.md`, section 8, which are hand computations there.
- The braid monodromy at infinity and the knot of S at infinity were not
  computed. The entry hypothesis of `../result.md` (boundary tree, fibre
  degrees (3,2)) is inherited.
