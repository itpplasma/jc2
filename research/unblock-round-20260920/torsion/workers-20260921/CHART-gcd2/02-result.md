# Constant-leading `(4,6)` charts: `u` is integral (author proof), with the exact producing family

Worker: Fable/Claude (Opus 5), 22 September 2026, at main
`712cac157cef9397eb4439c141eb3b1bd7db293c`. **AUTHOR-PROOF**, no promotion, no git
operations by this worker. Exact algebra replayed by the scripts in this directory
(`receipt.txt`). Consumers: Theorem RL (`research/route-A-20260921/CI-37e70a97-astra/01-…`,
reviewed at scope), packet 03 §5's residual list, PLAN P1-AT.

Summary. (1) The `(4,6)` (and, by symmetry, `(6,4)`) constant-leading class is **not empty**:
`A = Z^4 + (2u^4 - 4u)Z^2 - u^3 Z + u^8 - 3u^5 + 2u^2`, `B = [A^(3/2)]_+ + 2[A^(3/4)]_+`
has `J(A,B) = -(3/4)u^2(u^3-2)(40u^6-61u^3+16) in C[u]\{0}` (§5). So the "next
approximation" cannot end in a contradiction; it must end in an integrality proof.
(2) **Theorem 46.** For every `A, B in C[u][Z]` with one constant leading coefficient, `deg_Z A = 4`,
`deg_Z B = 6` and `J(A,B) = rho(u) in C[u]\{0}`, `u` is integral over `C[A,B]`; moreover, in the
same-face case (`J(A_0,B_0) = 0`) with adapted weight `w`, there is `m in {5,3,1}` with
`deg rho = (m+3)w - 1`, `deg_u Res_Z(A-X,B-Y) = 3(m+2)w`, `deg_u Disc_Z(A-X) = (m+6)w`
for every `X`, and `w in 2Z` (§3-4). The example has `m = 3, w = 2`: degrees `11, 30, 18`.
(3) The proof is a concrete Abhyankar-Moh-type next approximation: the fractional-power
expansion criterion (Lemma E, general `d`), a two-equation Newton-polygon lemma (Lemma N,
proved by hand and certified by an exhaustive tie-line enumeration), and a root-branch
integrality criterion (Lemma R) that replaces the top-face resultant, which vanishes here.
(4) With Theorem RL at its reviewed scope this removes the constant-leading normalization of
the bidegrees `(4,6)` and `(6,4)` from packet 03's residual, **for every missing prime**
whose one-prime extension is smooth (§0). The next residual bidegrees are `(4,10), (6,8),
(6,9), (6,10), (8,12)`; the method is explicit but each needs its own Lemma N (§6).

## 0. Applicability: the chart theorems constrain every missing prime

R1-embedding Part A (blob `573706a2…`, its review `fb0ee7cd…`, Corollary 2 forward direction)
produces, for a Keller map `F` with finite normalization `Y` and **each** missing prime `M_j`:
`X ∪ M_j` is affine (BGV Cor. 11.4(2)); if it is smooth, A.1-A.3 give coordinates with
`x|_{M_j} = infinity`, the chart `theta_j(c,u) = (u^(-q_j), u^(n_j)(c - beta_j(1/u)))`,
`n_j = q_j + e_j`, `P, Q in O(X ∪ M_j)`, hence polynomial pullbacks `A_j = P∘theta_j`,
`B_j = Q∘theta_j in C[c,u]` with `J_(c,u)(A_j,B_j) = -q_j u^(e_j - 1)` (A.4; residue degree
one is not needed for A.3, the review notes). The review's scope conditions: (S1) `beta_j`
must be allowed arbitrary degree modulo `w^n C[w^q]` (a restatement; Lemma 1 holds for every
`beta`); (S2) `e_j >= 2` is not supplied per prime for reducible support, but is not needed
here: Theorem RL and the chart theorems only need `J in C[u]\{0}`, which holds for `e_j = 1`
as well (`J = -q_j`, constant). Theorem RL's reviewed proof consumes only `theta_j` injective,
`theta_j(C[x,y])` normal, `u^(q_j) in Frac` and "`u` integral over `C[A_j,B_j]`". Hence:

**Reading (author level, no new mathematics).** Every reviewed or author-level chart
integrality theorem (CI, WH, Theorem 1', Theorem 2, Theorem 46 below) applies separately to
the chart of each missing prime `M_j` with `X ∪ M_j` smooth, and excludes, through RL, any
Keller map one of whose per-prime chart pairs `(A_j, B_j)` lies in the theorem's class after
the chart automorphism `Z = c + a_(d-1)(u)/(d a_d)` (which needs `a_d in C^*`). What remains
open per prime is only: nonconstant `lc_c(A_j)`, bidegrees not yet covered, and singular
`X ∪ M_j`. This matches the review's own scope statement (its §6: "excludes no Keller member"
is about the *target theorem* of that packet, not about RL's entrance).

## 1. Equivalent forms of integrality

Throughout `A = Z^d + sum_(i<d) a_i(u) Z^i`, `B = sum_(k<=N) b_k(u) Z^k`, `b_N in C^*`
(Fact 0 of the cubic packet: `[Z^(N+d-1)]J = d b_N'`), `J = A_Z B_u - A_u B_Z = rho(u) != 0`.

**Lemma R (resultant criterion).** Let `P(X,Y,u) := Res_Z(A - X, B - Y) in C[X,Y,u]`. Then
`u` is integral over `C[A,B]` iff the leading `u`-coefficient of `P` (as an element of
`C[X,Y][u]`) is a nonzero constant.

Proof. Let `p ⊂ C[X,Y,u]` be the kernel of `X -> A, Y -> B, u -> u`; `p` is prime of height
one (`C[A,B,u]` has dimension 2), hence `p = (P_min)` with `P_min` irreducible. `P in p` (§2.5
of the cubic packet: `P(A,B,u) = 0`). Conversely `p ⊂ sqrt((P))`: `p = (A-X, B-Y) ∩ C[X,Y,u]`
(the kernel of `C[X,Y,u] -> C[Z,u]` is the contraction of the kernel of
`C[X,Y,u][Z] -> C[Z,u]`, which is `(A-X, B-Y)` because `A - X` is monic in `Z`); the module
`F := C[X,Y,u][Z]/(A - X)` is free over `C[X,Y,u]` with basis `1, …, Z^(d-1)`, and `P` is the
determinant of multiplication by `B - Y` on `F`. For `f in p` one has `f·1 = (B-Y)·h` in `F`
for some `h`, so taking norms `f^d = P · N(h)`, i.e. `f in sqrt((P))`. Hence `P_min^k in (P)`
for some `k`, so `P = c P_min^j` for some `j >= 1`, `c in C^*`. Thus `u` is integral over
`C[A,B]` iff `P_min` is monic in `u` up to a constant iff `P` has a constant nonzero leading
`u`-coefficient. ∎

**Lemma B (root branches).** Fix `X_0 in C` and let `Z_1, …, Z_d` be the roots of `A - X_0`
in the field of Puiseux series in `u^(-1)` (`deg_u` = order of pole at `u = infinity`). Then
for each `i`:

    (d/du) B(Z_i(u), u) = rho(u) / A_Z(Z_i(u), u),      A_Z(Z_i) = prod_(j != i) (Z_i - Z_j).

Proof: `A(Z_i(u),u) = X_0` gives `A_Z Z_i' = -A_u`; then
`A_Z (B_Z Z_i' + B_u) = A_Z B_u - A_u B_Z = rho`. The roots are simple: a repeated root
`Z_i(u)` would have `A_Z = 0`, hence `A_u = 0`, along it, so `rho(u) = J(A,B)(Z_i(u),u) = 0`. ∎

Consequently, with `D_i(X_0) := deg_u B(Z_i(u),u)`: if `deg rho - deg A_Z(Z_i) > -1` then
`D_i = deg rho - deg A_Z(Z_i) + 1 > 0` (a Puiseux series with a term of degree `> -1`
integrates to one with a term of degree `> 0`); if `deg rho - deg A_Z(Z_i) < -1` then
`D_i <= 0` and `u` is **not** integral (the branch `Z_i(u)` goes to infinity with `(A,B)`
bounded); the value `-1` is excluded by polynomiality of `B` (no logarithm). Summing,
`sum_i deg A_Z(Z_i; X_0) = deg_u Disc_Z(A - X_0)`.

**Lemma D (assembly).** Suppose that for every `X_0 in C` and every root `Z_i` of `A - X_0`:
(a) `deg rho - deg_u A_Z(Z_i(u),u) > -1`, and (b) `deg_u Disc_Z(A - X_0) = delta` is
independent of `X_0`. Then `u` is integral over `C[A,B]` and
`deg_u Res_Z(A-X,B-Y) = d(deg rho + 1) - delta`.

Proof. For fixed `X_0`, `P(X_0,Y,u) = ± prod_i (B(Z_i(u),u) - Y)` (monic `A - X_0`). By (a)
each factor has `u`-degree `D_i(X_0) > 0` with `Y`-independent leading term, so for every
`Y_0`, `deg_u P(X_0,Y_0,u) = sum_i D_i(X_0) = d(deg rho + 1) - deg_u Disc_Z(A - X_0) = D`,
constant by (b), with leading coefficient `prod_i lc B(Z_i) in C^*`. If `deg_u P = D' > D`
then `p_(D')(X_0,Y_0) = 0` for all `(X_0,Y_0)`, so `p_(D') = 0`: contradiction. So
`deg_u P = D` and `p_D(X,Y)` vanishes nowhere on `C^2`, hence `p_D in C^*`. Lemma R. ∎

Nothing in §1 uses `gcd(d,N)`; the cubic packet's isobaric argument is the special case in
which the top-face resultant is nonzero. In the same-face case that resultant vanishes and
Lemma D is what replaces it.

## 2. Lemma E: the fractional-power expansion criterion (general `d`)

Let `A` be monic of `Z`-degree `d` and put `A^(1/d) := Z (1 + sum_(i<d) a_i Z^(i-d))^(1/d) in
C[u]((Z^(-1)))` (binomial series). The powers `A^(k/d)` (`k in Z`) have leading term `Z^k`
and coefficients in `C[u]`, so every `F in C[u]((Z^(-1)))` has a unique expansion
`F = sum_(k <= k_0) c_k(u) A^(k/d)` (eliminate leading terms; convergent `Z^(-1)`-adically).
The derivations `∂_Z, ∂_u` extend to the Laurent ring, `∂(A^(k/d)) = (k/d) A^(k/d - 1) ∂A`, and

    J(A, c(u) A^(k/d)) = c'(u) A^(k/d) A_Z.                                          (E.1)

**Lemma E.** Let `B in C[u][Z]` have `Z`-degree `N` and expansion `B = sum_(k<=N) c_k A^(k/d)`.
Then `J(A,B) in C[u]` iff `c_k in C` for every `k >= -(d-2)`; in that case
`J(A,B) = d · c_(-(d-1))'(u)`. Equivalently: `J(A,B) in C[u]` iff there are constants
`c_0, …, c_N` (`c_N = lc_Z B`) with

    B = sum_(k=0)^N c_k [A^(k/d)]_+                                                   (E.2)

(`[ ]_+` = polynomial part in `Z`; `c_k` with `d | k` are polynomial shears and drop out of
every condition) such that, with `Theta := sum_(k=0)^N c_k A^(k/d)`, the coefficients
`K_j := [Z^(-j)] Theta` are **constants** for `j = 1, …, d-2`. Then `J = d · ct_(-(d-1))'`
where `ct_(-(d-1)) = -[Z^(-(d-1))](Theta + sum_(j=1)^(d-2) ct_(-j) A^(-j/d))`, `ct_(-j) = -K_j`
(for `d = 4`: `J = -4 K_3' - K_1 a_2'`, using `[Z^(-3)]A^(-1/4) = -a_2/4`, `[Z^(-3)]A^(-1/2) = 0`).

Proof. By (E.1), `J(A,B) = A_Z sum_k c_k' A^(k/d)`, of `Z`-degree `d - 1 + max{k : c_k' != 0}`.
Since `J` is a polynomial in `Z`, `J in C[u]` iff this degree is `<= 0` iff `c_k' = 0` for all
`k > -(d-1)`, and then `J = d c_(-(d-1))' + (negative powers) = d c_(-(d-1))'`. For (E.2):
`B = [B]_+ = sum_k c_k [A^(k/d)]_+` and only `k >= 0` contribute; conversely, given constants,
`B - Theta` has `Z`-degree `<= -1` and re-expands as `sum_(k<=-1) ct_k A^(k/d)`; the
constancy of `ct_(-1), …, ct_(-(d-2))` is equivalent (triangularly) to the constancy of
`K_1, …, K_(d-2)`. ∎

**Gradient structure (used only as a control).** `∂K_j/∂a_i = [Z^(-j-i)] ∂_A Theta =: m_(i+j-1)`,
so `grad K_j` is a Hankel row and the pair corresponds to a polynomial curve `u -> a(u)` on a
fibre of `(K_1, …, K_(d-2))` with `K_(d-1)` nonconstant (`k_formulas.sage` verifies the Hankel
identities for `d = 4`). For `d = 3` Lemma E is the cubic packet's Proposition 4.2
(`R_N = -3K_1`), and `expansion46.sage 3 4 2 3` reproduces Theorem 34's two families
(`g` constant, resp. `f` constant) with `J` given by `3K_2'` (receipt).

For `d = 4`, with `q := a_2/2`, `G := Z^2 + q` (the approximate square root), `L := a_1 Z + r`,
`r := a_0 - q^2`, `A = G^2 + L`, and `N = 6`, `Theta = A^(3/2) + c_5 A^(5/4) + c_4 A + c_3 A^(3/4)
+ c_2 A^(1/2) + c_1 A^(1/4) + c_0`, computer algebra (`k_formulas.sage`) gives

    K_1 = (5/16) c_5 q^3 + (5/32) c_5 a_1^2 + (5/8) c_5 q r + (3/8) c_3 q^2 + (3/4) a_1 r
          + (3/4) c_3 r + (1/2) c_2 a_1 + (1/2) c_1 q,
    K_2 = -(5/32) c_5 q^2 a_1 - (3/8) q a_1^2 + (5/16) c_5 a_1 r - (3/8) c_3 q a_1 + (3/8) r^2
          + (1/2) c_2 r + (1/4) c_1 a_1,
    K_3 = -(5/128) c_5 q^4 - (15/64) c_5 q a_1^2 - (5/32) c_5 q^2 r - (1/16) c_3 q^3 - (1/16) a_1^3
          - (3/4) q a_1 r + (5/32) c_5 r^2 - (3/32) c_3 a_1^2 - (3/8) c_3 q r - (1/2) c_2 q a_1
          - (1/8) c_1 q^2 + (1/4) c_1 r,

and `B = G^3 + (3/2) G L + (3/8) a_1^2 + c_5 [Z^5 + (5/2) q Z^3 + (15/8) q^2 Z + (5/4)(a_1 Z^2 + r Z
+ a_1 q/2)] + c_3 [Z^3 + (3/2) q Z + (3/4) a_1] + c_2 G + c_1 Z + c_4 A + c_0`.
**A `(4,6)` pair is exactly a triple `(q, a_1, r) in C[u]^3` with `K_1, K_2 in C` and
`rho := -4K_3' - K_1 a_2' != 0.**

## 3. `(4,6)`: top faces and the Newton-polygon lemma

Depress `A` (`Z -> Z - a_3/4`, a Jacobian-one automorphism fixing `u`), scale `b_6 = 1`, and
let `w := max(deg a_2/2, deg a_1/3, deg a_0/4) > 0` (positive by Fact 1 of the cubic packet),
`wt Z = W`, `wt u = m_u`, `W/m_u = w`; the cubic packet's degree bound `deg b_k <= (6-k) w`
holds verbatim (it never uses the gcd). Top faces `A_0, B_0` are weighted homogeneous, monic
of degrees `4, 6`, `A_0` depressed and `!= Z^4`.

*Case F (finite top face): `J(A_0,B_0) != 0`.* Then §2.4-2.5 of the cubic packet apply
verbatim (they use only `J(A_0,B_0) != 0`, `A_0(Z,0) = Z^4`, and isobarity): `u` is integral,
`deg_u Res = 24 w`. (Whether this case is nonempty for `(4,6)` is irrelevant.)

*Case S (same face): `J(A_0,B_0) = 0`.* Lemma A's Euler argument gives `B_0^4 = c A_0^6`, so
`B_0^2 = c' A_0^3`; unique factorization: every prime multiplicity in `A_0` is even, so
`A_0 = H^2`, `B_0 = H^3` with `H` monic weighted-homogeneous of `Z`-degree 2; depression
(`Z^3`-coefficient `2·[Z]H = 0`) forces `H = Z^2 + g_0 u^(2w)`, `g_0 != 0` (else `A_0 = Z^4`),
so `2w in Z`. The scaling `u -> lambda u` with `lambda^(2w) = 1/g_0` (an automorphism fixing
`Z`, multiplying `J` by a constant, preserving `C[A,B]` and integrality) normalizes `g_0 = 1`,
so `H = Z^2 + u^(2w)`. In the notation of §2: `deg q = 2w` with `lc q = 1`, `a := deg a_1 < 3w`
(or `a_1 = 0`), `b := deg r < 4w` (or `r = 0`), leading coefficients `alpha`, `beta`.

**Lemma N (leading orders).** In Case S, with `K_1, K_2` constant and `rho != 0`:
`a_1 != 0`, `r != 0`, and exactly one of the following holds, where
`m := max{j in {5,3,1} : c_j != 0}` exists and `C_5 = 5/16, C_3 = 3/8, C_1 = 1/2`
(`C_m = [Z^(-1)] (Z^2 + 1)^(m/2)`):

    (a, b) = (m w / 2, (m+2) w / 2),   c_j = 0 for odd j > m,   beta^2 = alpha^2,
    (3/4) alpha beta = -C_m c_m  (both nonzero).

Moreover `[u^((m+3)w)] K_3 = (35/128) c_5, (5/16) c_3, (3/8) c_1` for `m = 5, 3, 1`, so
`deg K_3 = (m+3) w` and `deg rho = (m+3) w - 1` (the term `K_1 a_2'` of `rho` has degree
`<= 2w - 1`). Consequently `a = mw/2 in Z` and `2w in Z` force `4 | 2w`: **`w in 2Z`**.

Proof. Degrees of the terms of `K_2` (present only when the indicated constant is nonzero):
`T1 = -(5/32)c_5 q^2 a_1 [4w+a]`, `T2 = -(3/8) q a_1^2 [2w+2a]`, `T3 = (5/16)c_5 a_1 r [a+b]`,
`T4 = -(3/8)c_3 q a_1 [2w+a]`, `T5 = (3/8) r^2 [2b]`, `T6 = (1/2)c_2 r [b]`, `T7 = (1/4)c_1 a_1 [a]`;
of `K_1`: `S1 = (5/16)c_5 q^3 [6w]`, `S2 = (5/32)c_5 a_1^2 [2a]`, `S3 = (5/8)c_5 q r [2w+b]`,
`S4 = (3/8)c_3 q^2 [4w]`, `S5 = (3/4) a_1 r [a+b]`, `S6 = (3/4)c_3 r [b]`, `S7 = (1/2)c_2 a_1 [a]`,
`S8 = (1/2)c_1 q [2w]`. A constant polynomial whose terms have a positive maximal degree has
at least two terms of that degree, with cancelling leading coefficients.

(i) `a_1 = 0` is impossible: then `K_2 = T5 + T6` forces `r in C` (else `T5` alone has the
top degree `2b > 0`), then `K_1 = (5/16)c_5 q^3 + (3/8)c_3 q^2 + ((5/8)c_5 r + (1/2)c_1) q + const`
with the distinct positive degrees `6w, 4w, 2w` forces `c_5 = c_3 = 0` and then `c_1 = 0`; then `Theta` is a series in
`A^(1/2) = G(1 + r/G^2)^(1/2)` with `r` constant, which contains only even powers of `Z`, so
`K_3 = 0`, `K_1 = 0` and `rho = 0`. So `alpha != 0` and `T2` is present with nonzero
leading coefficient; let `D_2 >= 2w + 2a > 0` be the top degree of `K_2`.

(ii) `D_2 > 2w + 2a` is impossible. The terms exceeding `2w + 2a` are among `T1` (needs
`a < 2w`), `T3` (`b > 2w + a`), `T5` (`b > w + a`), `T6` (`b > 2w + 2a`); the only tie among
these is `T1 = T5` at `b = 2w + a/2` (`T1 = T3, T1 = T6` need `b >= 4w`; `T3 = T5` needs
`b = a`; `T3 = T6` needs `a = 0`, but then `T5` exceeds `T6`; `T5 = T6` needs `b = 0`). Then
`c_5 != 0`, and in `K_1` the term `S1` (degree `6w`) exceeds `S3` (`4w + a/2 < 5w`), `S5`
(`2w + 3a/2 < 5w`), `S2` (`2a < 4w`) and all others: unique top term, contradiction.

(iii) So `D_2 = 2w + 2a`, all terms have degree `<= 2w + 2a` (in particular `c_5 != 0` forces
`a >= 2w`, and `r != 0` forces `b <= w + a`), and `T2` is cancelled by terms of degree exactly
`2w + 2a`: `T1` iff `a = 2w`; `T4` iff `a = 0`; `T5` iff `b = w + a`; not `T3` (`b = 2w + a`
would make `T5` exceed `D_2`) and not `T6` (`b = 2w + 2a` likewise). Sub-cases:
(iii-1) `a = 2w`, `c_5 != 0`: in `K_1`, `S1 = 6w` exceeds `S2 = 4w`, `S3 <= 5w`, `S4 = 4w`,
`S5 = 2w + b <= 5w`: unique top term, contradiction.
(iii-2) `a = 0`, `c_3 != 0` (so `c_5 = 0` by `a >= 2w`), `b <= w`: in `K_1`, `S4 = 4w`
exceeds `S5, S6 <= w`, `S7 = 0`, `S8 = 2w`: contradiction.
(iii-3) Otherwise `T5` is the only partner: `r != 0`, `b = w + a`, `beta^2 = alpha^2`
(from `-(3/8) alpha^2 + (3/8) beta^2 = 0`). Now `S5 = (3/4) a_1 r` has degree `w + 2a > 0`
and nonzero leading coefficient `(3/4) alpha beta`, so `K_1` needs a partner at its top degree:
if `c_5 != 0` (`a > 2w` by (iii-1)): `S1 = 6w` versus `S5 = w + 2a` (`S3 = 3w + a < 6w`,
`S2 = 2a < 6w`), so `a = 5w/2`, `(5/16)c_5 + (3/4)alpha beta = 0`;
if `c_5 = 0, c_3 != 0`: `S4 = 4w` versus `S5` (`S6 = w + a < 4w`), so `a = 3w/2`,
`(3/8)c_3 + (3/4)alpha beta = 0`;
if `c_5 = c_3 = 0`: `S5 = w + 2a` versus `S8 = 2w` (`S7 = a < w + 2a`), so `c_1 != 0`,
`a = w/2`, `(1/2)c_1 + (3/4)alpha beta = 0`. (If `r = 0`, (iii-3) is unavailable and
(iii-1), (iii-2) fail as shown, so `r != 0`.)

The top coefficient of `K_3` at degree `(m+3)w` is, listing the terms that reach it,
`m = 5`: `-(5/128)c_5 - (3/4) alpha beta = (35/128) c_5`; `m = 3`: `-(1/16)c_3 - (3/4)alpha beta
= (5/16) c_3`; `m = 1`: `-(3/4) alpha beta - (1/8) c_1 = (3/8) c_1` (all other terms of `K_3`
have strictly smaller degree at the stated `(a,b)`). ∎

`newton46.sage` certifies Lemma N independently: it enumerates every rational `(a,b)` at which
two terms of `K_1` and two terms of `K_2` can tie (all pairwise intersections of tie lines,
generic points of coinciding lines, the `r = 0` and `a = 0`/`b = 0` cases), for all 16
zero-patterns of `(c_5,c_3,c_2,c_1)`, solves the leading-coefficient equations, and reports
exactly the three types above with the `K_3` top coefficient a unit on the solution set.

**Root-cluster consequences (every `X_0`).** The top face of `A - X_0` is `A_0 = (Z^2 +
u^(2w))^2` for every `X_0 in C` (weight 0 < 4W), so by the Newton-Puiseux theorem `A - X_0` has
exactly two roots `Z_1, Z_2 = gamma u^w (1 + o(1))` and two roots `Z_3, Z_4 = -gamma u^w(1+o(1))`,
`gamma = i`. Cross-cluster differences have degree exactly `w`, so

    deg_u A_Z(Z_i(u),u) = 2w + deg(Z_i - Z_(i'))  < 3w        (i' the cluster partner).   (N.1)

Finer: `A - X_0` is squarefree over `C(u)` for every `X_0` (a double root `Z_1(u)` would give
`A_Z = A_u = 0` along it, hence `rho(u) = J(A,B)(Z_1(u),u) = 0`), and `G(Z_j)^2 = X_0 - a_1 Z_j - r`.
By Lemma N, `a_1 Z_1 + r = (gamma alpha + beta) u^(a+w)(1 + o(1))` with `gamma alpha + beta != 0`
(`beta = ± alpha`, `gamma = i`, `alpha != 0`); the same for the other cluster with `-gamma`.
Hence for every `X_0`, `deg G(Z_j) = (a + w)/2 =: nu = ((m+2)/4) w` for all four roots. For the
`+` cluster, `G(Z_1) - G(Z_2) = (Z_1 - Z_2)(Z_1 + Z_2)` and
`(G(Z_1) - G(Z_2))(G(Z_1) + G(Z_2)) = -a_1 (Z_1 - Z_2)`, so (as `Z_1 != Z_2`, `Z_1 + Z_2 != 0`)
`G(Z_1) + G(Z_2) = -a_1/(Z_1 + Z_2)` has degree `a - w < nu` (because `a < 3w`). Thus
`G(Z_2) = -G(Z_1)(1 + o(1))`, `G(Z_1) - G(Z_2)` has degree `nu`, and
`deg(Z_1 - Z_2) = nu - w` for every `X_0`; likewise `deg(Z_3 - Z_4) = nu - w`.
Therefore

    deg_u A_Z(Z_i) = w + nu = ((m+6)/4) w,     deg_u Disc_Z(A - X_0) = 8w + 4(nu - w) = (m+6) w,   (N.2)

both independent of `X_0`.

## 4. Theorem 46 and its proof

**Theorem 46.** Let `A, B in C[u][Z]` with `deg_Z A = 4`, `deg_Z B = 6`, at least one of
`lc_Z A, lc_Z B` in `C^*` (then both are, by Fact 0 in either order), and
`J(A,B) = rho(u) in C[u] \ {0}`. Then `u` is integral over `C[A,B]`. In Case S (same top
face) with `m, w` as in Lemma N: `deg rho = (m+3)w - 1`, `deg_u Res_Z(A - X, B - Y) = 3(m+2)w`
with constant leading coefficient, `deg_u Disc_Z(A - X_0) = (m+6)w` for every `X_0`, and
`w in 2Z_(>0)`. By the symmetry `J(B,A) = -J(A,B)` the same holds for `(deg_Z A, deg_Z B) = (6,4)`.

Proof. Depress and scale as in §3. Case F is the cubic packet's argument. In Case S, Lemma E
(with `d = 4, N = 6`) gives constants `c_k` with `K_1, K_2 in C` and
`rho = -4K_3' - K_1 a_2'`; Lemma N gives `m`, `(a,b)`, `deg rho = (m+3)w - 1`, and (N.1)-(N.2).
Verify the hypotheses of Lemma D for every `X_0` and every root `Z_i` of `A - X_0`:
(a) `deg rho - deg A_Z(Z_i) = (m+3)w - 1 - ((m+6)/4) w = (3(m+2)/4) w - 1 >= (9/4) w - 1 > -1`;
(b) `deg_u Disc_Z(A - X_0) = (m+6) w` for every `X_0` by (N.2).
Lemma D then gives integrality and `deg_u Res = 4((m+3)w) - (m+6)w = 3(m+2)w`; each
`D_i = (3(m+2)/4) w`. Finally `w in 2Z` from Lemma N. ∎

Remarks. (1) Only (N.1) is needed for (a): `deg A_Z(Z_i) < 3w <= 4w - 1 + 1 <= deg rho + 1`.
The finer (N.2) is what makes the discriminant degree `X_0`-independent, i.e. what prevents
a special fibre `A = X_0` from carrying a bounded branch. (2) The top-face resultant
`Res_Z(A_0,B_0) = Res(H^2,H^3) = 0` gives nothing; the proof instead computes the true
`u`-degree `3(m+2)w < 24w` of the resultant. (3) The proof is the classical
Abhyankar-Moh/Newton-Puiseux next approximation made explicit: `G = App_2(A)`, `Theta` is the
expansion of `B` in `A^(1/4)`, the second characteristic exponent of the branch at infinity of
every level curve `Z -> (A(Z,c),B(Z,c))` is `m` (their semigroup is `<4, 6, 6+m>`), and Lemma N
identifies the cluster splitting exponent `nu = ((m+2)/4)w`. Novelty relative to the literature
is **unresolved** (NON-CLAIMS).

## 5. The producing family and controls (all executed; `receipt.txt`)

**Existence (falsification of "no `(4,6)` pair").** `t4_reduced.sage 3` solves `K_1, K_2 in C`
for `w = 2` (`q = u^4 + q_2 u^2 + q_1 u + q_0`, `deg a_1 = 3`, `deg r = 5`, `m = 3`) after
saturating by `alpha beta c_3 != 0`: two conjugate 2-parameter components (`lambda := r_5`,
`c_2` free):

    q = u^4 - 2 lambda u,   a_1 = -lambda u^3,   r = lambda u^5 - 2 lambda^2 u^2 - (2/3) c_2,
    c_3 = 2 lambda^2,  c_5 = c_1 = 0     (the other component is its image under `Z -> -Z`: `a_1 = +lambda u^3`, `c_3 = -2 lambda^2`),

`A = (Z^2 + q)^2 + a_1 Z + r`, `B = [A^(3/2)]_+ + c_3 [A^(3/4)]_+ + c_2 G`. `family46.sage`:
`J(A,B) = -(3/4) lambda^2 u^2 (u^3 - 2 lambda)(40u^6 - 61 lambda u^3 + 16 lambda^2)`,
`rho = -4K_3' - K_1 a_2'` (and `-4K_3'` alone is **not** `J`: the `K_1 a_2'` term is
load-bearing in the formula, not in the degrees), `K_1 = -lambda^2 c_2`. For `lambda = 1, c_2 = 0`
(`candidate46.sage`): `Res_Z(A - X, B - Y)` has `u`-degree `30 = 3(m+2)w` with leading
coefficient `1/2`; `Disc_Z(A - X)` has `u`-degree `18 = (m+6)w` with leading coefficient `512`;
`deg rho = 11 = (m+3)w - 1`. So the theorem's three degree formulas are reproduced by an
independent resultant computation on an actual member. **Monomial `J`:** on this family `J`
depends on `lambda` only, with coefficients `24 lambda^5 u^2, -(207/2) lambda^4 u^5,
(423/4) lambda^3 u^8, -30 lambda^2 u^11`; no member has monomial `J` (`family46.sage`,
saturation by `lambda`). The chart hypothesis `J = -q u^(e-1)` is therefore not met by any
member of this family; whether some `(4,6)` pair has monomial `J` is open (it does not matter
for RL, which consumes integrality for every `J in C[u]\{0}`).

**Parity control.** Lemma N predicts no `(4,6)` pair with `w not in 2Z`. Independent full-box
searches (not through Lemma E): `search46.sage 1` (`H = Z^2 + u`, all lower coefficients of
`A` and all `b_k` free within the proven degree bounds, 20 unknowns) and `search46.sage 2`
(`H = Z^2 + u^2`, 36 unknowns) each return a single component on which `J = 0`; the
Lemma-E-based `expansion_radical.sage 4 6 top=1`/`top=2` agree (`J` vanishes on every
component). `t4_reduced.sage 1` (`w = 2, m = 1`): saturated ideal is `(1)`, no member with
`m = 1` at `w = 2`; `t4_reduced.sage 5` (`m = 5`, 21 unknowns) did not finish within 480 s
(no claim either way; the theorem does not need it).

**Mutation controls.**
(M1) `J = 0` pair `(H^2, H^3)`, `H = Z^2 + u^2`: in Lemma E all `K_j` are constants and
`rho = 0`; excluded by hypothesis (the theorem needs `rho != 0` only through Lemma N (i)).
(M2) `(3,4)` reproduction: `expansion_radical.sage 3 4 2 3` / `expansion46.sage 3 4 2 3`
recover exactly Theorem 34's two families with `J = 3K_2'` (cubic case of Lemma E).
(M3) `(2,4)` descends: `B - lambda A^2` has `Z`-degree `< 4` (packet 03's shear), then CI.
(M4) nonconstant leading coefficient is outside scope: `A = u Z^4 + …` breaks Fact 0, the
depression is no longer polynomial, and Lemma E's basis `A^(k/4)` is not in `C[u]((Z^(-1)))`
(coefficients in `C[u, u^(-1)]`); the statement is not claimed there.
(M5) dropping `beta^2 = alpha^2` (Lemma N (iii-3)): `deg(a_1 Z_1 + r)` could drop on one
cluster and (N.2) would fail; the cancellation-freeness is load-bearing for (b) of Lemma D.
(M6) the wrong formula `rho = -4K_3'` is refuted on the family (`family46.sage`); the degree
statements are unaffected because `deg(K_1 a_2') <= 2w - 1 < (m+3)w - 1`.

## 6. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

**SCOPE.** Theorem 46 closes an infinite structural subclass: **all** pairs `A, B in C[u][Z]`
with `Z`-degrees `(4,6)` or `(6,4)`, one constant leading coefficient (the other is then
constant by Fact 0), and `J in C[u]\{0}` (no bound, no genericity, `J` constant allowed). With
Theorem RL (reviewed scope) and the per-prime reading of §0, this removes the constant-leading
normalization of the bidegrees `(4,6)` and `(6,4)` from packet 03 §5's residual for every
missing prime `M_j` with `X ∪ M_j` smooth (any `q_j`, any `e_j >= 1`, any `beta_j`). It is
not a statement about all Keller pairs: the chart entrance (W16 chart production, constant
`lc_c`) is consumed at its own author/review level.

**CONSUMER.** Theorem RL: `u` integral over `C[A_j,B_j] ⊂ theta_j(C[x,y])` contradicts
normality. Composition: per-prime chart (R1 Part A, Corollary 2 forward direction at the
review's scope) -> `lc_c A_j in C^*` hypothesis -> depression `Z = c + a_3(u)/4` -> Theorem 46
-> RL. PLAN P1-AT's "nondividing `gcd > 1` residual" loses its smallest two bidegrees. The
general lemmas E, R, B, D are bidegree-independent and are the intended input for the next
bidegrees.

**MUTATION CONTROLS.** (M1)-(M6) of §5; plus the parity control (`w in 2Z` predicted, full-box
`w = 1/2, 1` searches empty) and the existence control (the family of §5 shows the class is
nonempty, so no argument concluding "no such pair" can be correct).

**RESIDUAL** (strongest surviving constant-leading class). Charts with `gcd(d,N) = g >= 2`,
neither degree dividing the other, and `(d,N) not in {(4,6),(6,4)}`: `(4,10), (10,4), (6,8),
(8,6), (6,9), (9,6), (6,10), (8,12), …`. For each, Lemma E gives `d-2` constant conditions
`K_1, …, K_(d-2) in C` in the `d-1` coefficients of `A` and the constants `c_k` (`d ∤ k`), and
Lemma D reduces integrality to two degree statements: (a) `deg rho + 1 > deg A_Z(Z_i)` on every
root of every `A - X_0`, (b) `X_0`-independence of `deg_u Disc_Z(A - X_0)`. The missing piece
per bidegree is the analogue of Lemma N (the leading orders of the `K_j`, which give
`deg rho` and the cluster-splitting exponents). A uniform Lemma N for all `(d,N)` would close
the whole constant-leading branch; it is not proved. Outside the constant-leading
normalization: nonconstant `h` in `a = alpha h^(d/g)`, `b = beta h^(N/g)` (for coprime
bidegrees a concurrent author-level packet, `…/CHART-nonconstant-leading/` at `77a39a21`,
reduces this to the constant-leading case by `(A,B) = (At,Bt)∘(hZ,u)`; not read or used
here; for `gcd >= 2` no such reduction is claimed); singular `X ∪ M_j`; W16 chart-production
coverage.

**NON-CLAIMS.** No statement for nonconstant leading coefficients; no statement for any
bidegree other than `(4,6)`, `(6,4)` (and the previously covered cubic/coprime/dividing
ones); no classification of all `(4,6)` pairs (only `w = 2, m in {1,3}` were searched
exhaustively: `m = 1` empty, `m = 3` the two components above; `m = 5` at `w = 2` and all
`w >= 4` were not enumerated — the theorem does not need them); no claim that some `(4,6)`
pair has monomial `J`; no promotion of RL or of R1 Part A beyond their recorded scopes;
novelty of Theorem 46 and of Lemma E relative to Abhyankar-Moh's expansion technique
(`AM73-DEF`, `AM73-APPROXROOT-DEF`, `MOH75-POWER` in `docs/literature-statements.yaml`; the
local PDFs were not consulted in this run) is **unresolved**; Lemma N's hand proof and its
enumeration certificate are author-level; JC2 remains OPEN.

## 7. Executed runs (details in `receipt.txt`)

| script | purpose | result |
|---|---|---|
| `search46.sage 1`, `2` | full-box `(4,6)` search, `H = Z^2+u`, `Z^2+u^2` (no Lemma E) | one component each, `J = 0` |
| `expansion46.sage 3 4 2 3` | Lemma E on `(3,4)`; identity `J = 3 ct'` at a random point | Theorem 34's two families; `True` |
| `expansion_radical.sage 4 6 top=1`, `top=2` | Lemma E box, `J` on every component | `J = 0` on all components |
| `k_formulas.sage` | `K_1, K_2, K_3` in `(q,a_1,r)`; Hankel gradient check | formulas of §2; `True` |
| `newton46.sage` | exhaustive tie-line enumeration for Lemma N | exactly the three `(a,b,m)` types; `K_3` top a unit |
| `t4_reduced.sage 1`, `3` | `w = 2` families with `m = 1`, `m = 3` | `m=1`: none; `m=3`: two 2-parameter components |
| `t4_reduced.sage 5` | `w = 2`, `m = 5` (21 unknowns) | timeout 480 s, no output (no claim) |
| `candidate46.sage` | explicit member: `J`, `Res`, `Disc` | `deg J = 11`; `deg_u Res = 30`, lc `1/2`; `deg_u Disc = 18`, lc `512` |
| `family46.sage` | `rho = -4K_3' - K_1 a_2'`; monomial-`J` test | identity `True`; no monomial member |
