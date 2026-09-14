# H2(ii), general m: the leading-order endgame under r-collapse, and the exact residual set

14 September 2026 (Opus, packet h2ii-general-m-endgame, escalation from the Sonnet
attempt `h2ii-general-m-endgame-sonnet-20260914.md`, cherry-picked as e1b274a; Luna
review of that note read: FAIL on the terminal claim, Lemmas 1 and 2 accepted).
**Reviewed 14 September (GPT Luna, max effort, independent oracle from the
definitions for m = 4, 5, 6; log in `controller-uniform/reviews/h2ii-opus.md`):
CONDITIONAL-PASS under the hypotheses r-collapse, the audited root-projection,
high-row and finite-moment inputs, and the claim restricted to coprime m < n outside
R; the one requested repair, the tied-weight integrality bridge before (4.1), is
inserted in section 4. Status after review: PROVED HERE at that scope; the
equality-order endgame on R stays OPEN. Sections 1 to 6 proved; P6 is a finite
cross-check, not the universal proof.** Terminal claim (emptiness on R) OPEN.
Original header: AUTHOR PROOF of the following, conditional on
r-collapse and the audited inputs named in the packet: for every m >= 4 and every n > m
coprime to m OUTSIDE the residual set R of section 6, the residual system has no
solution with kappa != 0. The residual set is named exactly (four one-parameter
families); on it the argument reaches an equality-order endgame at the row I_2, the
general-m analogue of (3,4). It contains the GGV gcd=16 family (2j+1, 3j+1), j >= 2.**
Checker `check_h2ii_general_m_endgame_opus.py`, 79 exact checks, 16 s, independent
oracles (moments from the definition, tails by direct series, D_j by direct substitution).

## Working packet

```
TERMINAL CLAIM: for every m >= 3 and every n > m coprime to m, under r-collapse
  (deg_r F = m in the shifted d=4 chart), the residual rows I_1' = b, I_2' = a,
  I_j' = 0 (3 <= j <= m-1) with G = sum_k c_k [F^(k/m)]_+ have no solution, kappa != 0.
ESTABLISHED (cited with section): shifted chart and r-collapse consequences (a)-(c),
  s-coordinate-reduction.md sec. 1; polynomial root projections, the seven-parameter
  A = P_1 and F - A^m of w-degree <= 3m-4, uniform-chart-reduction-and-n5-witness.md
  sec. 1 (the shifted form of A: chart-system-m3-reduction.md, P5); moment rows (4)
  and triangular relation (5), finite-moment-coordinates-all-m.md sec. 2; triple root
  M = -(w-alpha)^3, same note sec. 3; the m=3 pattern, m3-weighted-collapse-and-pole-
  endgame.md sec. 4 (used as a consistency check only, never as a general-m step).
FIRST GAP: the equality-order endgame at I_2 on the residual set R of section 6
  (lambda = 5/(n+m-2), theta = 0, the tied local polynomial of pattern P); the
  leading-order information is exhausted there, exactly as at (3,4).
FALSIFIER: an explicit solution at leading order at some (m,n) not in R; a row whose
  bound is attained outside the two named cases; the hostile controls (section 10).
FORBIDDEN INFERENCES: "nonzero in every case checked"; truncating tails without the
  weighted bound (section 4 gives it); using r-collapse for m >= 4 as proved (it is the
  hypothesis); Laurent-in-s steps (F stays a polynomial in s); citing the m=3 cascade
  (s-coordinate-reduction.md sec. 6) as a general-m step (not done: section 4 is proved
  for every m); assuming each row's leading coefficient is individually nonzero
  (false: the tied set can cancel a row; only the joint vanishing is excluded).
CHECK: (a) moments from the definition at (4,5),(4,7),(5,6),(5,7) against the
  valuation lemma (P2, P3); (b) the pole bounds and identities of sections 1-2 (P1, P3);
  (c) the case split and the residual enumeration by brute force from the local tails
  (P5, P6, P7); (d) controls (P9).
```

Notation. v = w - alpha, M = -v^3. For a nonzero Laurent polynomial P in v, ord(P) is its
pole order at v = 0 (negative when P vanishes there); ord(0) = -infinity. Weights:
wt(D_j) = m - j. Binomial coefficients C(x,i) with x rational.

## 1. The general-m pole bounds from the high-row normal form (packet item 4)

Shifted chart (s-coordinate-reduction.md sec. 1): F, G in C[r,w], deg 4m, 4n, top forms
(-r w^3)^m, (-r w^3)^n, J_(r,w)(F,G) = -kappa(r+w). Hypothesis (r-collapse): deg_r F = m.
Consequence (a) of that section: [r^m]F = M^m with M a cubic, deg_r G = n, [r^n]G = c M^n
(this is where the top r-row of the Jacobian, the top forms and gcd(m,n) = 1 enter).

**Lemma 1.1 (A is linear in r).** Let A = [F^(1/m)]_+ be the w-polynomial part of the
root at w = infinity with leading term -r w^3. Then A = r M~(w) + N(w).

Proof. Write F = sum_i f_i(r) w^i, f_(3m) = (-r)^m. Under r-collapse deg_r f_i <= m, so
phi_i := f_i/(-r)^m is a Laurent polynomial in r without positive powers. The binomial
series (1 + sum_(i<3m) phi_i w^(i-3m))^(1/m) has w-coefficients that are polynomials in
the phi_i, hence Laurent polynomials in r without positive powers; times -r w^3, every
w-coefficient of F^(1/m) has r-degree at most one. A is a polynomial in (r,w) (audited
root-projection lemma), so its w-coefficients are polynomials in r of degree <= 1. QED

The audited seven-parameter form of A (uniform-chart note sec. 1, m-independent) becomes,
after the elementary substitution w_old = w + r and a relabeling of the parameters
(recorded in chart-system-m3-reduction.md, P5), A = -r w^3 + (a r - 1) w^2 +
(b r^2 + d r + a) w + e r^3 + f r^2 + g r + h; Lemma 1.1 forces b = e = f = 0, so

    M~ = -w^3 + a w^2 + d w + g,     N = -w^2 + a w + h.

**Lemma 1.2 (M~ = M and the remainder).** F = A^m + E with deg_w E <= 3m-4 (audited:
F^(1/m) - A = O(w^-1)). Then M~ = M and [r^m]E = 0.

Proof. [r^m]A^m = M~^m, [r^m]F = M^m, and deg_w [r^m]E <= 3m-4. If M~ != M then
M~^m - M^m = (M~ - M) sum_(i=0)^(m-1) M~^i M^(m-1-i) has w-degree >= 3(m-1) = 3m-3,
because the second factor has degree exactly 3m-3 with leading coefficient m(-1)^(m-1).
Contradiction. QED

With the triple root M = -(w-alpha)^3 (finite-moment note sec. 3; uses only r-collapse
and kappa != 0): a = 3 alpha, d = -3 alpha^2, g = alpha^3, and

    N = -v^2 + alpha v + H,   H := h + 2 alpha^2.

**Definitions and bounds.** E_k := [r^k]E in C[w], deg E_k <= 3m-4 for k <= m-1, E_m = 0.
Hence F_k = C(m,k) M^k N^(m-k) + E_k for 0 <= k <= m. Put

    theta := E_(m-1) / (m M^(m-1)),      T_0 := F_(m-1)/(m M^(m-1)) = N + theta,
    R_j := F_j / M^j = C(m,j) N^(m-j) + E_j/M^j        (0 <= j <= m-2).

(B1) theta lies in v^-1 C[v^-1]: deg_w E_(m-1) <= 3m-4 < 3m-3 = deg M^(m-1). So theta = 0
     iff E_(m-1) = 0, and otherwise k := ord(theta) satisfies 1 <= k <= 3m-3.
(B2) ord(E_j/M^j) <= 3j, hence ord(R_j) <= 3j; R_0 = F_0 is a polynomial.
(B3) ord(T_0) = k when theta != 0 (N is regular); T_0 = N when theta = 0.
(B4) T_0 has polynomial part -v^2 + alpha v + H and no other positive powers.

At m = 3 these are the audited statements "A = rM + N, F_2 = 3M^2 N + E_2, R = F_1/M of
pole order at most three, F_0 polynomial" (m=3 note sec. 4); (B1) is the general form
of "T = -v^2 + alpha v + H + t/v" there.

## 2. The Tschirnhausen form in E-coordinates (checked P1)

With s = M r + T_0 we have r M + N = s - theta, so

    F = (s - theta)^m + sum_(k=0)^(m-1) E_k (s - T_0)^k / M^k,

and for 0 <= j <= m-2

    D_j = C(m,j) (-theta)^(m-j) + sum_(k=j)^(m-1) C(k,j) (E_k/M^k) (-T_0)^(k-j),    (2.1)

while [s^(m-1)]F = -m theta + E_(m-1)/M^(m-1) = 0. (2.1) is Sonnet's Lemma 1 after
substituting F_k/M^k = C(m,k) N^(m-k) + E_k/M^k; it is re-derived here and checked by
direct substitution. Every D_j is a Laurent polynomial in v.

Two exact consequences. Evaluating F at r = 0, i.e. s = T_0,

    F_0 = T_0^m + sum_(j=0)^(m-2) D_j T_0^j    is a polynomial in w.          (2.2)

When theta = 0 (so s = M r + N), expanding s^j in r gives, for 0 <= k <= m-2,

    E_k / M^k = sum_(j=k)^(m-2) C(j,k) N^(j-k) D_j,                             (2.3)

a unipotent triangular relation with regular coefficients, and (2.1) is its inverse.

## 3. The residual rows and their exact right-hand-side orders (checked P4)

J_(r,w) = M J_(s,w) (chain rule, s_r = M), so J_(s,w)(F,G) = -kappa(r+w)/M = a s + b with

    a = -kappa/M^2 = -kappa v^-6,    b = kappa ( (v+alpha) v^-3 + T_0 v^-6 ).

By finite-moment-coordinates-all-m.md sec. 2, equations (3)-(5): with
I_j := Res_s(G F_s F^(-j/m)) the residual system is exactly

    I_1' = b,   I_2' = a,   I_j' = 0  (3 <= j <= m-1),                             (3.1)

and, writing S = sum_k c_k F^(k/m) = G + T, T = sum_(l>=1) t_l s^-l, u = 1/s,
Phi(u) = 1 + sum_j D_j u^(m-j), Psi_j(u) := (m + sum_i i D_i u^(m-i)) Phi(u)^(-j/m),

    I_j = -Res_s(T F_s F^(-j/m)) = -[u^(m-j)] T(u) Psi_j(u)
        = -m t_(m-j) - sum_(l=1)^(m-j-2) t_l psi_(j,m-j-l),   psi_(j,p) := [u^p] Psi_j.   (3.2)

(Psi_j = m + O(u^2) since Phi = 1 + O(u^2).) All I_j and t_l are polynomials in the D_j
with constant coefficients (the c_k enter linearly), hence Laurent polynomials in v.

**Exact orders.** Since I_j is a Laurent polynomial, (3.1) integrates termwise:
- I_j is a constant for 3 <= j <= m-1 (for m >= 4; empty at m = 3);
- I_2 = kappa/(5 v^5) + const, so ord(I_2) = 5 exactly (kappa != 0);
- b has no v^-1 term ([v^5]T_0 = 0 by (B4)), and: if theta != 0, ord(b) = 6 + k and
  ord(I_1) = 5 + k; if theta = 0, b = kappa(v^-2 + alpha v^-3 - v^-4 + alpha v^-5 + H v^-6)
  and ord(I_1) = 5 if H != 0, 4 if H = 0 != alpha, 3 if H = alpha = 0. In all theta = 0
  cases ord(I_1) <= 5. (The packet's "or 2" for the regular case is 3, 4 or 5.)

At m = 3, (3.2) reads I_2 = -3 t_1, I_1 = -3 t_2 and (3.1) is (7) of the m=3 note.

## 4. The valuation lemma and the Key Lemma (checked P2, P3, P8)

**Weights.** t_l^((k)) := [u^(k+l)] Phi^(k/m) is weighted homogeneous of weight k + l in
the D_j (each monomial of [u^p]Phi^(k/m) has weight p); psi_(j,p) has weight p; hence
by (3.2) the top-mode moment I_j^((n)) is weighted homogeneous of weight n + m - j, and
the full I_j = sum_k c_k I_j^((k)) is a sum of homogeneous pieces of weights k + m - j,
k <= n, c_n = 1.

**Definition.** lambda := max { ord(D_j)/(m-j) : D_j != 0 }. J* := { j : ord(D_j) = (m-j) lambda }
(the tied set); delta_j := [v^(-(m-j) lambda)] D_j for j in J* (nonzero by definition),
delta_j := 0 otherwise. F_loc(z) := z^m + sum_(j in J*) delta_j z^j.

**Lemma 4.1 (lambda > 0).** If every D_j were regular at v = 0, every t_l and I_j would
be a polynomial in v, contradicting ord(I_2) = 5. So lambda > 0 and J* is nonempty.

**Lemma 4.2 (valuation lemma).** Let P be weighted homogeneous of weight W with constant
coefficients. Then ord(P(D)) <= W lambda, and if W lambda is an integer,
[v^(-W lambda)] P(D) = P(delta).

Proof. A monomial prod D_j^(e_j) of weight W = sum e_j (m-j) has ord <= sum e_j ord(D_j)
<= sum e_j (m-j) lambda = W lambda, with equality in the second step iff every j with
e_j > 0 lies in J*. If so, its coefficient at v^(-W lambda) is prod delta_j^(e_j); if not,
its order is < W lambda and the coefficient is zero. Sum over monomials. QED

**Corollary 4.3.** ord(I_j) <= (n+m-j) lambda for every j, and when (n+m-j) lambda is an
integer, [v^(-(n+m-j) lambda)] I_j = I_j^loc := I_j^((n))(delta), the top-mode moment of
F_loc (the modes k < n have ord <= (k+m-j) lambda < (n+m-j) lambda and contribute nothing
at that order). Likewise t_l^loc := t_l^((n))(delta) = [z^-l] F_loc(z)^(n/m), and (3.2)
holds verbatim for the loc quantities.

**Lemma 4.4 (finite no-gap lemma; m3 note sec. 4, proof included).** Let f be monic of
degree m, gcd(m,n) = 1, p = [f^(n/m)]_+, T = f^(n/m) - p = sum_(l>=1) t_l z^-l. If
t_1 = ... = t_(m-1) = 0 then f = (z - c)^m.

Proof. m f (f^(n/m))' = n f' f^(n/m) exactly, so W := m f p' - n f' p = -(m f T' - n f' T).
The right side has z-degree <= m-2, and its coefficients are linear combinations of
t_1, ..., t_(m-1) (a term z^m t_l z^(-l-1) or z^(m-1) t_l z^-l reaches degree >= 0 only
for l <= m-1) (checked P8). So W, a polynomial, vanishes; then (p^m/f^n)' = 0, p^m = c f^n,
and at every root of f of multiplicity mu, m | n mu, hence m | mu; deg f = m. QED

**Key Lemma 4.5.** Not all of I_1^loc, ..., I_(m-1)^loc vanish.

Proof. Suppose they all vanish. By (3.2) for the loc quantities, I_(m-1)^loc = -m t_1^loc,
I_(m-2)^loc = -m t_2^loc, and I_j^loc = -m t_(m-j)^loc - sum_(l<=m-j-2) t_l^loc psi(delta):
induction on l = m-j gives t_1^loc = ... = t_(m-1)^loc = 0. By Lemma 4.4, F_loc = (z-c)^m;
F_loc has no z^(m-1) term, so c = 0 and every delta_j = 0, contradicting J* != empty. QED

Integrality bridge (added at integration, from the review): for every tied index
d_i = (m-i) lambda = ord(D_i) is an integer, and every monomial of weighted degree W
in the tied delta_i alone has v-exponent sum_i e_i d_i = lambda W; hence when lambda W
is not an integer the corresponding local homogeneous polynomial is identically zero.
Applied to W = n+m-j this turns Key Lemma 4.5 (some I_j^loc is nonzero) into: the
nonzero I_j^loc occur only at indices with (n+m-j) lambda an integer, and there
Corollary 4.3 identifies the coefficient at the bound.

So there is a j in {1, ..., m-1} with (n+m-j) lambda an integer and

    ord(I_j) = (n+m-j) lambda   exactly.                                          (4.1)

This is the all-m replacement of the m=3 statement "the highest mode's tail orders exceed
the bounds": the leading coefficient of a single row CAN vanish (the tied set can cancel
inside a row), but the m-1 leading coefficients cannot vanish jointly. Which row carries
the pole is decided below by the right-hand sides.

## 5. The case split (checked P5)

From section 3 and (4.1): j >= 3 is impossible (ord(I_j) = 0 < (n+1) lambda <= (n+m-j) lambda).
Hence one of

    (A)  (n+m-2) lambda = 5,        (B)  (n+m-1) lambda = ord(I_1).

Independently, Corollary 4.3 at j = 2 with ord(I_2) = 5 gives the lower bound

    lambda >= 5/(n+m-2).                                                          (5.1)

**Lemma 5.1 (F_0 polynomial).** If theta != 0 then lambda >= k = ord(theta).
Proof. In (2.2), ord(T_0^m) = mk. For the sum to cancel it some D_j T_0^j has order >= mk,
i.e. ord(D_j) >= (m-j)k, so lambda >= k. QED

Now let m >= 4; then n >= 5 and n + m - 2 >= 7.
- (B), theta = 0: lambda <= 5/(n+m-1) < 5/(n+m-2) <= lambda. Impossible.
- (B), theta != 0: lambda = (5+k)/(n+m-1) >= k gives 5 >= k(n+m-2) >= 7. Impossible.
- (A), theta != 0: lambda = 5/(n+m-2) >= k >= 1 gives n + m <= 7. Impossible.

**Proposition 5.2.** For m >= 4, every solution has theta = 0 (E_(m-1) = 0, T_0 = N,
F_(m-1) = m M^(m-1) N exactly), lambda = 5/(n+m-2) < 1, and, since ord(I_1) <= 5 <
(n+m-1) lambda and ord(I_j) = 0 for j >= 3,

    I_1^loc = 0,   I_j^loc = 0 (3 <= j <= m-1),   I_2^loc = kappa/5 != 0.       (5.2)

By the triangular induction of Lemma 4.5, (5.2) is equivalent to the tail pattern

    (P)  t_l^loc = 0 for l in {1,...,m-1} \ {m-2},   t_(m-2)^loc != 0.

At m = 3 the same arithmetic leaves exactly n = 4 with k = 1 (and lambda = 1): (B) needs
5 >= k(n+1), (A) with theta != 0 needs n + 1 <= 5; and (A) with theta = 0 is excluded by
the argument of section 6, which applies verbatim at m = 3: Lemma 6.1 leaves only j = 1,
d_1 = 10/(n+1) integral forces n in {4, 9}, n = 9 is not coprime, and at n = 4 the
singleton has d_1 = 2, so t_1^loc = 0 against (P) (the m = 3 brute force in P6 is
empty). This reproduces the audited m=3 result: every n >= 5 excluded at leading order,
(3,4) an equality-order endgame with T_0 of simple pole (m3 note secs. 4-5). The cascade
tool's observation (controller message: on the collapsed m=3 systems the contradiction is always "kappa/15 = 0 at v^-5 of row 1")
is exactly the input used here: ord(I_2) = 5 with coefficient kappa/5 (I_2 = -3 t_1 at m=3)
is the one exact order that forces lambda > 0 and the lower bound (5.1); the leading
coefficients enter only through Lemma 4.5.

## 6. The residual set (checked P6, P7)

Assume m >= 4, theta = 0, lambda = 5/(n+m-2), and (P). For j in J*, d_j := ord(D_j) =
(m-j) lambda = 5(m-j)/(n+m-2) is a positive integer, and d_j <= 5m/(2m-1) < 3 (n >= m+1),
so d_j in {1, 2}; for fixed d the index j is determined, hence |J*| <= 2, and if J* =
{j_1, j_2} with d_(j_1) = 1, d_(j_2) = 2 then m - j_2 = 2(m - j_1).

**Lemma 6.1 (0 is never tied).** With theta = 0, (2.1) gives D_0 = E_0 + sum_(k>=1)
(E_k/M^k)(-N)^k with E_0 a polynomial, so ord(D_0) <= max(0, max_(k>=1) ord(E_k/M^k)),
and (2.3) gives ord(E_k/M^k) <= max_(j>=k) ord(D_j). Hence ord(D_0) <= max(0, max_(j>=1)
ord(D_j)) <= max_(j>=1) (m-j) lambda < m lambda. QED

**Singletons J* = {j}, j >= 1.** F_loc^(n/m) = sum_(i>=0) C(n/m, i) delta^i z^(n - i(m-j)),
all C(n/m, i) != 0 (n/m is not an integer). The tail indices are l = i(m-j) - n. The index
m-2 requires i(m-j) = n+m-2 = 5(m-j)/d_j, so d_j = 1 and i = 5 (d_j = 2 gives t_(m-2)^loc
= 0, contradicting (P)). With d_j = 1, n = 4m - 5j + 2, and i = 4 gives the index j - 2,
which must not lie in [1, m-1]: j <= 2 (i = 6 gives 2m-2-j >= m, i <= 3 lower still).
With Lemma 6.1:

    (S1) j = 1: (m, 4m-3), coprime iff 3 does not divide m;
    (S2) j = 2: (m, 4m-8), coprime iff m is odd.

**Pairs J* = {j_1, j_2}, a := m - j_1, m - j_2 = 2a, n = 5a - m + 2, j_2 = 2 j_1 - m >= 1.**
So j_1 >= (m+1)/2, hence j_1 >= 3, and j_1 <= m-2 forces m >= 5.
F_loc^(n/m) = z^n (1 + delta_1 u^a + delta_2 u^(2a))^(n/m): the tail indices are l_i = (i-5)a + m - 2 with coefficient
c_i := [t^i](1 + delta_1 t + delta_2 t^2)^(n/m) = delta_1^i c_i(nu; 1, x), nu = n/m,
x = delta_2/delta_1^2. Since l_4 = j_1 - 2 >= 1, (P) requires c_4 = 0; l_3 = j_2 - 2 >= 1
iff j_2 >= 3, and then also c_3 = 0. Explicitly (P7)

    c_4 = C(nu,2) x^2 + 3 C(nu,3) x + C(nu,4),   c_5 = 3 C(nu,3) x^2 + 4 C(nu,4) x + C(nu,5),
    Res_x(c_3, c_4) = -nu^3 (nu-2)(nu-1)^3 (2nu-1)/72,
    Res_x(c_4, c_5) = -nu^4 (nu-3)(nu-2)^2 (nu-1)^4 (2nu-3)^2 (2nu-1)/43200,
    disc_x(c_4)     =  nu^2 (nu-2)(nu-1)^2 (2nu-3)/12.

For nu = n/m with n > m >= 4 coprime, nu is not an integer and nu != 1/2, 3/2, so none
vanishes. Hence j_2 >= 3 is impossible (c_3 = c_4 = 0 has no common root), while for
j_2 in {1, 2} the equation c_4 = 0 has two distinct roots x, at both of which c_5 != 0,
so (P) holds there. The gcd conditions give

    (D1) j_2 = 1: m odd, n = (3m-1)/2, i.e. (2j+1, 3j+1), j >= 2 (always coprime);
    (D2) j_2 = 2: m = 4i, n = 6i - 3, i >= 2, coprime iff 3 does not divide i.

**Theorem 6.2 (leading-order endgame, m >= 4; AUTHOR PROOF, conditional on r-collapse
and the audited inputs).** Let R := (S1) u (S2) u (D1) u (D2). For every m >= 4 and n > m
coprime to m with (m,n) not in R, the residual system (3.1) has no solution with
kappa != 0. For (m,n) in R every solution has theta = 0, T_0 = N, every D_j of pole order
at most two, lambda = 5/(n+m-2), and the tied local polynomial of pattern (P): for (S1),
(S2) a single D_j (j = 1 resp. 2) with a simple pole; for (D1), (D2) D_(j_1) with a simple
pole and D_(j_2) with a double pole, delta_(j_2)/delta_(j_1)^2 one of the two roots of c_4.

Proof: sections 4-6, with the brute-force cross-check P6 (3 <= m <= 13, n <= 60): the set
of (m,n) admitting a tied configuration with (P), computed from the local tails by direct
series expansion, equals R restricted to m >= 4 and is empty at m = 3.

Smallest members: (4,13); (5,7), (5,12), (5,17); no case at m = 6; (7,10), (7,20), (7,25);
(8,9), (8,29); (9,13), (9,28). The packet's list: (4,5), (4,7), (5,6) are excluded;
(5,7), (7,10) are in (D1). At (5,7): delta_1/delta_3^2 in {1/5, 2/5}.

**Remark (GGV).** (D1) is precisely GGV's gcd=16 family (2j+1, 3j+1) of
prior-art-chart-endgame-20260914.md, Theorem 1 (with (3,4) as j = 1, where the tie is
J* = {0,1} with theta of simple pole instead). So the B>20 milestone needs exactly the
equality-order endgame of the first gap, for the family (D1); (4,5), (5,6), and all of
m = 6 are closed at leading order but are not on the milestone path. The residual set
does not restrict the terminal claim: it is where the present argument stops.

## 7. What was learned

The correct all-m statement is not "each row's leading pole coefficient is nonzero" but
"the m-1 leading coefficients cannot vanish jointly" (Key Lemma 4.5): the tied set can
cancel individual rows, and this is what happens on R. The single exact input is
ord(I_2) = 5 with coefficient kappa/5; the rows I_j = const (j >= 3) give the triangular
reduction to two tail coefficients, and the exact order of I_1 kills every theta != 0
stratum for m >= 4 through Lemma 5.1. The residual families are forced by integrality of
5(m-j)/(n+m-2) alone, and the GGV family appears as the j_2 = 1 pair.

## 8. Checker

`check_h2ii_general_m_endgame_opus.py` (79 checks, 16 s): P1 identities (2.1)-(2.3) by
direct substitution at m = 4, 5; P2 valuation lemma, leading coefficients, triangular
identity and Key Lemma on random Laurent D_j with all lower modes at (4,5), (4,7), (5,6),
(5,7), moments from the definition Res_s(G F_s F^(-j/m)); P3 T_0-dominant instances built
from (N, theta, E_k) with the bounds (B1)-(B3) at (4,5,k=4), (5,6,k=5), orders (n+m-j)k
exactly and leading part (z-tau)^(m-1)(z+(m-1)tau); P4 exact right-hand-side orders;
P5 case-split arithmetic (m = 4..12, and m = 3 leaving (4,1)); P6 brute-force residual set
from the local tails, equal to R, empty at m = 3; P7 the three resultant factorizations;
P8 the no-gap mechanism; P9 all controls. Predictions were written before the run; every
result matched. Sonnet's Lemma 2 (tied coefficients g_(n+1..n+m-1) nonzero) is not used:
Lemma 4.4 replaces it and covers every tied set.

Upstream: s-coordinate-reduction.md secs. 1-2; finite-moment-coordinates-all-m.md secs. 2-3;
uniform-chart-reduction-and-n5-witness.md sec. 1; chart-system-m3-reduction.md P5;
m3-weighted-collapse-and-pole-endgame.md secs. 4-5 (consistency only);
prior-art-chart-endgame-20260914.md (remark only). No claim on r-collapse, H2(i), B>20, JC2.

## 9. First gap

The equality-order endgame at I_2 on R: with theta = 0, all D_j of pole order <= 2,
lambda = 5/(n+m-2) and the local polynomial of pattern (P), the next order of the rows
(I_j = const for j >= 3 at every order; I_2 = kappa/(5v^5) + const; ord(I_1) in {3,4,5}
tied to (H, alpha); polynomiality (2.2)-(2.3); the descent bounds on E) must be shown
inconsistent. At (3,4) this needed the invariant/Bezout argument of the m3 note sec. 5;
for (D1) it is GGV's open ODE (3.8) in another chart. Not attempted here. Everything
before it is proved above; nothing here decides the residual cases either way.

## 10. Controls

- Abhyankar (1,0), C = x^2 y (y+1)^3, D = x y (y+1): J(C,D) = C (P9), never
  -kappa(r+w) with kappa != 0. The only "power" step here is Lemma 4.4, which visibly uses
  gcd(m,n) = 1 (m | mu), and it is applied to F_loc, whose existence (lambda > 0) is forced
  by ord(I_2) = 5, i.e. by J = -kappa(r+w) through a = -kappa/M^2 and by the top r-row
  giving F_m = M^m; with kappa = 0 the argument yields nothing (see the composition control).
- Completion control F = r^8 + alpha w, G = (4/3)r^9 + (3/2) alpha r w: J = -(3/2)alpha^2 w,
  but deg_w F = 1 and the top form is r^8, not (r w^3)^2; it never reaches the s-reduction.
- Max's finite-row family (N = 0..4): J != -kappa w and [r^7 w]F = 0, so the leading form
  H^2 fails; outside the chart hypotheses.
- (32,48) near-Keller: J_11 = 486 r^4 != 0, fails the high rows before the normal form
  G = sum c_k P_k that section 3 assumes.
- Extreme-row control: deg_w F = 3 != 6 and row-2 defect 36(9 tau - 5) at both roots;
  outside the residual system.
- Jacobian-zero composition F = A^3 + b, G = A^4 + (4/3) b A in the collapsed chart:
  J = 0, kappa = 0, and every D_j is regular: Lemma 4.1 (lambda > 0) is exactly the step
  that needs kappa != 0; the argument correctly proves nothing about it.
- Automorphisms P = x + y^n, Q = y + P^k: J = 1 with pure-power top forms; not in the chart.
- n=5 witness of the uniform-chart note: J = 5 r^2/8, fails row 0 and the kappa scalar; its
  right-hand side is not a s + b with a = -kappa/M^2, so (3.1) does not hold for it.

