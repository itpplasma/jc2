# Nonconstant leading coefficients reduce to the constant-leading chart theorem (coprime bidegree)

Worker: Fable/Claude (Opus), 22 September 2026, at main
`712cac157cef9397eb4439c141eb3b1bd7db293c`. **AUTHOR-PROOF**, no promotion.
Exact algebra replayed by `cascade_nonconstant.py`, `check_reduction.py`
(`receipt.txt`). Consumers: Theorem RL of
`research/route-A-20260921/CI-37e70a97-astra/01-…` (reviewed at scope),
Theorem 2 / Theorem 1' of `CUBIC-cascade/02-result.md` (reviewed at the
constant-leading scope), packet 03's residual list, PLAN P1-AT,
`grok.md` "Not removed".

Summary. (1) For every polynomial pair `A, B in C[Z,u]` with coprime
`Z`-degrees `(d,N)` and `J(A,B) in C[u]\{0}`, the leading coefficients are
`alpha h^d, beta h^N` and **every** lower coefficient is divisible by the
matching power of `h`: `A, B in C[hZ, u]` (Theorem 2). The proof is a
lowest-weight-face argument at each root of `h`; it uses neither (AD), nor
weighted homogeneity, nor a polynomial depression, nor the cascade. (2) Hence
`(A,B) = (At,Bt) o (hZ,u)` with `(At,Bt)` a constant-leading coprime pair with
`J = rho/h in C[u]\{0}`; the injection `V -> hZ`, `u -> u` identifies its
generated ring with the original `C[A,B]`, and the reviewed
constant-leading theorem gives `u` integral over `C[A,B]` (Theorem 3). With
RL: no Keller pair has a W16 chart pullback with coprime `c`-degrees, for any
leading coefficient; via the reviewed divisibility descent the same holds for
all `(3,N)`, `(N,3)`. (3) The chart-intrinsic form of `h` for actual pullbacks
is `h = u^(na) P_a(u^(-q))` (Proposition 1); the theorem forces `h | u^(e-1)`,
i.e. `P_a` a monomial, but the chart is excluded anyway. (4) The direct
"redo Lemma A with `h`" route is blocked at an exact place (section 6); the
reduction sidesteps it. (5) `gcd(d,N) >= 2` is untouched; the exact surviving
face structure is recorded (RESIDUAL).

## 1. Setting and the leading-coefficient structure

`A = sum_{i<=d} a_i(u) Z^i`, `B = sum_{k<=N} b_k(u) Z^k` in `C[Z,u]`,
`a_d b_N != 0`, `d, N >= 1`, `J := A_Z B_u - A_u B_Z = rho(u) in C[u]\{0}`.
The `Z^m` coefficient of `J` is `c_m = sum_{i+k=m+1} (i a_i b_k' - k a_i' b_k)`.

**Step 0 (packet 03 section 3, reproved).** `c_{d+N-1} = d a_d b_N' - N a_d' b_N
= 0` gives `(b_N^d / a_d^N)' = 0`, so `b_N^d = lambda a_d^N`, `lambda in C^*`.
If `gcd(d,N) = 1`, unique factorisation in `C[u]` gives

    a_d = alpha h^d,   b_N = beta h^N,   h in C[u] monic, alpha, beta in C^*.   (1.1)

`h` is constant iff `a_d` is; the residual of packet 03 is `deg h >= 1`.

## 2. Proposition 1: leading coefficients of actual chart pullbacks

Let `theta(c,u) = (u^(-q), u^n (c - beta(1/u)))` (W14 A.2/A.4, `n = q+e`,
`beta in C[w]`, `beta(0) = 0`) and `P = sum_{j<=a} P_j(x) y^j in C[x,y]`,
`a = deg_y P`, `A := P o theta in C[c,u]`. Since only `j = a` contributes to
`c^a`,

    lc_c(A) = u^(na) P_a(u^(-q)) = u^(na - qD) P_a^rev(u^q),   D = deg P_a,
    P_a^rev(s) := s^D P_a(1/s),  P_a^rev(0) = lc(P_a) != 0.                   (2.1)

Consequences (exact, `check_reduction.py` C1): (i) `lc_c(A) in C[u]` iff
`qD <= na` (this is `(R_a)` of ONE-PRIME Lemma 2.1); (ii)
`ord_0 lc_c(A) = na - qD`, and the nonzero roots of `lc_c(A)` are the `q`-th
roots of `1/x_j` over the nonzero roots `x_j` of `P_a`, with the symmetry
`lc_c(A)(zeta u) = zeta^(na) lc_c(A)(u)` for `zeta^q = 1`; (iii) `lc_c(A)` is a
monomial iff `P_a` is a monomial, and constant iff `P_a = p x^(na/q)` exactly
(then `deg_c ptilde = a`, A.4). (iv) Invariances: chart automorphisms
`c -> kappa c + gamma(u)` scale `lc_c(A)` by `kappa^a`; source changes
`y -> lambda y + p(x)` scale `P_a` by `lambda^a`; `x -> lambda x` rescales the
roots of `P_a`; target shears change `P` and hence `P_a` (after the reviewed
divisibility descent the pair may have a different `h`). So the root set of
`P_a` modulo `x -> lambda x`, i.e. the root set of `h` modulo `u -> lambda u`,
is intrinsic to the normalised chart pair. (v) For a Keller source, A.7 gives
`P_a^b = const Q_b^a`, so with `g = gcd(a,b)`: `P_a = p S^(a/g)`,
`Q_b = q' S^(b/g)`, `S in C[x]` monic, and the `h` of (1.1) (general `g`) is
`h = u^(ng) S(u^(-q))` up to a constant, a polynomial because its `(a/g)`-th
power is. Nothing in the chart forces `S` to be a monomial a priori; for
`g = 1` Theorem 2 forces it a posteriori (Corollary 4.2), and the chart is then
excluded anyway.

## 3. Theorem 2: the reduction `A, B in C[hZ, u]`

**Theorem 2.** Let `A, B in C[Z,u]`, `d = deg_Z A >= 1`, `N = deg_Z B >= 1`,
`gcd(d,N) = 1`, `J(A,B) = rho in C[u]\{0}`, and `h` as in (1.1). Then
`h^i | a_i` for `0 <= i <= d` and `h^k | b_k` for `0 <= k <= N` in `C[u]`.
Equivalently there are `At, Bt in C[V,u]` with

    A = At(hZ, u),  B = Bt(hZ, u),  lc_V At = alpha,  lc_V Bt = beta,
    J_(V,u)(At, Bt) = rho / h in C[u] \ {0};   in particular  h | rho.      (3.1)

**Proof.** *Step 1 (transport over `K = C(u)`).* Put `alpha_i := a_i/h^i`,
`beta_k := b_k/h^k in K`, `At := sum alpha_i V^i`, `Bt := sum beta_k V^k in
K[V]`, so `A = At(hZ,u)`, `B = Bt(hZ,u)`. With `A_Z = h At_V`,
`A_u = h' Z At_V + At_u` (and the same for `B`), the chain rule gives

    J_(Z,u)(A,B) = h ( At_V Bt_u - At_u Bt_V ) = h J_(V,u)(At,Bt),          (3.2)

so `J_(V,u)(At,Bt) = rho/h in K`. The `alpha_i, beta_k` can have poles only at
roots of `h`, and `alpha_0 = a_0`, `beta_0 = b_0` have none. The claim is that
none of them has a pole. Fix a root `u_0` of `h`, `t := u - u_0`, and let `v`
be the `t`-adic valuation on `K subset C((t))`. Suppose some `alpha_i` or
`beta_k` has `v < 0`.

*Step 2 (weights and lowest faces).* With `v(0)=+infinity`, let
`mu_A := max({0} union {(-v(alpha_i))/(d-i): 0<=i<d, alpha_i!=0})`,
`mu_B := max({0} union {(-v(beta_k))/(N-k): 0<=k<N, beta_k!=0})`, and
`mu := max(mu_A, mu_B) > 0`, a rational number. Grade `C((t^(1/r)))[V]`
(`r` a common denominator) by `w(t) = 1`, `w(V) = -mu`. For
`F = sum phi_i V^i in K[V]` let `F^low` be the sum of the terms
`in(phi_i) V^i` (`in` = leading `t`-term) over the `i` attaining
`min_i (v(phi_i) - i mu)`. Since `v(alpha_i) >= -(d-i) mu` for all `i` and
`v(alpha_d) = 0`, `At^low` has weight `-d mu`, contains `alpha V^d`, and its
other terms are indexed by `crit_A := {i < d : v(alpha_i) = -(d-i) mu}`;
`crit_A != EMPTY` iff `mu_A = mu`. Because `v(alpha_0) >= 0 > -d mu`,
`0 notin crit_A`. Likewise `Bt^low` has weight `-N mu`, contains `beta V^N`,
`crit_B subset {1,...,N-1}`, and `crit_B != EMPTY` iff `mu_B = mu`. At least
one of `crit_A, crit_B` is nonempty, and **both `At^low` and `Bt^low` have
zero `V^0`-coefficient.** Every term of `At_V Bt_u` and of `At_u Bt_V` has
weight `>= w_J := (-d mu + mu) + (-N mu - 1)`, and the weight-`w_J`
component of `J_(V,u)(At,Bt)` is exactly `J_(V,u)(At^low, Bt^low)`.

*Step 3 (the face Jacobian is nonzero).* Suppose `J(At^low,Bt^low) = 0`. The
derivation `E := t d/dt - mu V d/dV` has `E At^low = -d mu At^low`,
`E Bt^low = -N mu Bt^low`. As `At^low_V != 0`, put
`lambda := Bt^low_V / At^low_V`; then `Bt^low_t = lambda At^low_t`, hence
`E Bt^low = lambda E At^low`, i.e. `lambda = N Bt^low / (d At^low)`. So
`d dBt^low/Bt^low = N dAt^low/At^low` for both partials, and
`Phi := (Bt^low)^d / (At^low)^N` has `Phi_V = Phi_t = 0`, so `Phi = c in C^*`
(characteristic zero: `Phi_V = 0` puts `Phi` in `C((t^(1/r)))`, then
`Phi_t = 0` makes it constant). Thus `(Bt^low)^d = c (At^low)^N` in the UFD
`C[t^(+-1/r)][V]` (faces are Laurent polynomials in `t^(1/r)`). With
`gcd(d,N) = 1`, every irreducible factor of `At^low` has multiplicity
divisible by `d`, so `At^low = alpha H^d` for `H` monic of `V`-degree one,
`H = V + gamma`, `gamma in C[t^(+-1/r)]`; weighted homogeneity gives
`gamma = gamma_0 t^(-mu)`. The `V^0`-coefficient of `At^low` is `alpha gamma^d`,
which vanishes because `0 notin crit_A`; so `gamma = 0`, `At^low = alpha V^d`,
`crit_A = EMPTY`, and then `Bt^low = c' V^N`, `crit_B = EMPTY`: contradiction.
Hence `J(At^low, Bt^low) != 0`.

*Step 4 (contradiction with `rho/h`).* By Step 2, `J(At^low,Bt^low)` is the
weight-`w_J` component of `J_(V,u)(At,Bt) = rho/h`. The right side is a
Laurent series in `t` alone, whose weight components are `V`-free monomials.
So `J(At^low,Bt^low)` equals its own `V^0`-coefficient. But all four factors
in `At^low_V Bt^low_t - At^low_t Bt^low_V` are polynomials in `V`, so
`[V^0]` of each product is the product of the `[V^0]`'s, and
`[V^0] Bt^low_t = d/dt [V^0] Bt^low = 0`, `[V^0] At^low_t = 0`. Hence
`[V^0] J(At^low,Bt^low) = 0`, so `J(At^low,Bt^low) = 0`, contradicting Step 3
(`check_reduction.py` C3 verifies the `[V^0]` identity symbolically).

Therefore no `alpha_i, beta_k` has a pole: all lie in `C[u]`, i.e.
`h^i | a_i`, `h^k | b_k`. Then `At, Bt in C[V,u]`, and by (3.2)
`J_(V,u)(At,Bt) = rho/h in C[V,u] cap C(u) = C[u]`, so `h | rho`. ∎

Remarks. (a) The proof never uses the cascade, (AD), or any `u`-degree
bound; it uses only the top Jacobian equation (for (1.1)), polynomiality of
the constant terms `a_0, b_0`, `gcd(d,N) = 1` (Step 3 only), and the full
identity `J = rho(u)` (Step 4). (b) `gcd(d,N) = g >= 2` breaks Step 3 only:
one gets `At^low = alpha H^(d/g)`, `Bt^low = c H^(N/g)` with `H` weighted
homogeneous, monic of `V`-degree `g`, `H(0) = 0`, `H != V^g`
(`check_reduction.py` C7 exhibits `H = V^2 + V/t`). (c) Step 4 is the same
mechanism as CUBIC-cascade 2.4 (a face Jacobian that must be `u`-only), now
applied at a finite root of `h` instead of at `u = infinity`.

## 4. Theorem 3: integrality, and the RL exclusion for every leading coefficient

**Theorem 3.** Let `A, B in C[Z,u]` with `Z`-degrees `d, N >= 1`,
`gcd(d,N) = 1`, `J(A,B) in C[u]\{0}`, and arbitrary (constant or
nonconstant) leading coefficients. Then `u` is integral over `C[A,B]`.

**Proof.** By Theorem 2, `A = At(hZ,u)`, `B = Bt(hZ,u)` with
`At, Bt in C[V,u]`, `lc_V At = alpha`, `lc_V Bt = beta` constants, coprime
`V`-degrees `(d,N)`, and `J_(V,u)(At,Bt) = rho/h in C[u]\{0}`. The injective
map `phi:C[V,u] -> C[Z,u]`, `phi(V)=hZ`, `phi(u)=u`, identifies
`C[At,Bt]` with the original `C[A,B]` and fixes `u`; applying `phi` to a
monic integrality equation therefore transfers integrality without changing
the source ring. Scale `At -> At/alpha`, `Bt -> Bt/beta` (ring unchanged) and apply the
Jacobian-one automorphism `sigma: V -> V - at_(d-1)/d` of `C[V,u]` fixing
`u` (`at_(d-1)` the `V^(d-1)` coefficient of `At/alpha`, a polynomial since
the leading coefficient is now `1`); the Jacobian becomes
`rho/(alpha beta h)`, still in `C[u]\{0}`, and is unchanged by `sigma`. `(At o sigma, Bt o sigma)` is a depressed monic pair with coprime
degrees and Jacobian in `C[u]\{0}`, so `u` is integral over
`C[At o sigma, Bt o sigma] = sigma^*(C[At,Bt])` by CUBIC-cascade Theorem 2
(for `d = 3` also Theorem 1'; for `min(d,N) <= 2` also CI). Since
`sigma^*(u) = u` and `sigma^*` is a ring automorphism, `u` is integral over
`C[At,Bt]`, hence over `C[A,B]` through `phi`. ∎

**Corollary 4.1 (RL, all leading coefficients).** There are no
`P, Q in C[x,y]` whose W16 pullbacks `A = P o theta`, `B = Q o theta` lie in
`C[c,u]`, have `J_(c,u)(A,B) in C[u]\{0}`, and have positive coprime `c`-degrees
`(deg_y P, deg_y Q)`; in particular no Keller pair (`J = q kappa u^(n-q-1)`)
has such a one-prime chart. Proof: Theorem 3 gives `u` integral over
`C[A,B]`; Theorem RL (reviewed at scope) gives `u^q = 1/x in C[x,y]`. If one
`c`-degree is zero, coprimality forces the other to be one and the reviewed
RL low-degree case applies directly; if both are zero, the Jacobian vanishes.
Thus the same exclusion holds with zero degrees allowed in the wording. ∎

**Corollary 4.2 (descent).** The same holds whenever the reviewed
divisibility descent of packet 03 (`B -> B - lambda A^m` when `N = m d`, or
symmetrically) ends at a coprime pair; in particular for all `(p,N)` and
`(N,p)`, `N >= 1` and `p` prime, with any leading coefficients. Proof: each descent step is a
polynomial target shear preserving `C[A,B]`, `J`, and the chart origin; it
strictly lowers `N`, and the leading-coefficient form (1.1) is recomputed
from Step 0 for the new pair. If a step reaches `Z`-degree `0`, the new
component is a nonconstant polynomial in `u` alone (`J != 0`), and `u` is
integral over `C[A,B]` directly; for `d >= 2` this cannot happen
(CUBIC-cascade section 3). For `d = p` prime the chain therefore ends at a
positive degree `N'` with `p !| N'`, so `gcd(p,N')=1` and Theorem 3 applies. ∎

**Corollary 4.3 (actual charts, informational).** For a chart pullback with
coprime `c`-degrees, Theorem 2 and (2.1) give `h | rho = -q u^(e-1)`, so
`h = u^r`, `0 <= r <= e-1`, `P_a` (and `Q_b`) are monomials, and `A, B in
C[u^r c, u]`. This is only a description of a class that Corollary 4.1 shows
to be empty; it is recorded because the `gcd >= 2` residual keeps (2.1).

## 5. Lemma R (resultant criterion; auxiliary, used by the checks)

**Lemma R.** Let `A, B in C[Z,u]` be algebraically independent (e.g.
`J != 0`), `R(X,Y,T) := Res_Z(A(Z,T) - X, B(Z,T) - Y)` (Sylvester, formal
degrees `d, N`), and `m(X,Y,T)` the irreducible polynomial of the closure of
the image of `(Z,u) -> (A,B,u)`. Then `R = const * prod_(h(t_i)=0) (T-t_i)^(s_i)
* m^k`, `k >= 1`, and `u` is integral over `C[A,B]` iff `lc_T m in C^*` iff
`lc_T R in C^*`.

Proof. `R(x_0,y_0,t_0) = 0` iff `A(.,t_0)-x_0`, `B(.,t_0)-y_0` have a common
root or both leading coefficients vanish, i.e. `h(t_0) = 0` (zero first
Sylvester column). So `V(R) = {h(T)=0} cup closure(image) = {h=0} cup V(m)`,
which fixes the irreducible factors; `m` involves `T` because
`m(A,B,u) = 0` with `A,B` independent. `C[A,B,u] = C[X,Y,T]/(m)` (the kernel
is a height-one prime in a UFD), and a hypersurface is finite over
`C[X,Y]` iff its equation is `T`-monic up to a unit. ∎ The checks use
`lc_u Res_Z(A-X,B-Y)` as the integrality oracle (C2, C8, cascade
`--integral`); on the reduced pairs of C2 the factorisation is
`h(u)^(dN) * m` with `lc_u = 2`, exactly as the lemma predicts.

## 6. Where the "redo Lemma A with `h`" route breaks

With weights `wt(u) = 1`, `wt(Z) = lambda`, `delta = deg h`: (i) at
`lambda = -delta` the top faces are `F(Z u^delta), G(Z u^delta)` for
univariate `F, G`, so `J(A_0,B_0) = 0` identically and the face Jacobian
carries no information; (ii) for any other slope, `J(A_0,B_0) = 0` and the
Euler argument give `A_0 = alpha (h_top Z + eta u^(delta+lambda))^d`, and
removing `eta` needs the shift `Z -> Z - (eta/h_0) u^lambda`, which is not a
chart automorphism when `lambda < 0` or `lambda notin Z` (exactly the
nonconstant-`h` situation); (iii) the isobaric resultant argument needs the
top faces to be the full `Z`-degree faces, which fails for `lambda < -delta`.
Theorem 2 replaces all of this by the local face argument at finite roots of
`h`, after which the reviewed constant-leading top-face theorem applies
verbatim. The `u -> infinity` faces are never needed for the reduction.

## 7. Falsification and computational evidence (`receipt.txt`)

Falsification phase (before the proof). `cascade_nonconstant.py` computes,
for `d = 3, 4, 5` and symbolic lower coefficients, the general solution
`B = [sum c_k A^(k/d)]_+` of the `Z^(>=d-1)` equations over `C(u)`
(uniqueness: the step-`j` operator `b_j -> d a_d b_j' - j a_d' b_j =
d alpha h^(d+j-1) (b_j/h^j)'` has kernel `C h^j`, realised by `c_j A^(j/d)`),
imposes polynomiality of every `b_j` top-down (exact remainder conditions),
then the remaining `Z^(>=1)` Jacobian conditions, and reports for every
terminal branch whether `h^i | a_i`, `h | rho`, and (`--integral`) Lemma R on
a random integer specialisation. Full-pipeline runs: `(3,4)` with
`h = u, u+1, u(u-1), u^2` (ansatz), `u^3` (ansatz tuned to the leading-order
test); `(3,5)`; `(4,5)` with `h = u` and `h = u+1`. **Every** terminal branch
of these runs satisfies the divisibility; every branch with `J != 0` has
`h | rho` and `u` integral; the `h = u^3` ansatz with `u^6 !| a_2` has no
branch at all. Polynomiality-stage-only runs (`--polyonly`): `(3,5)` and
`(3,7)` with larger `u`-degrees and `(3,4)` with `h = u^2` and all lower
coefficients free (`D = 4`) again satisfy the divisibility on every branch;
`(4,5)`, `h = u+1` and `(5,7)`, `h = u` show the necessary-condition caveat
(i) below.
Cases where an intermediate polynomiality condition has an irrational root
(`h = u^3`: `54 s^2 - 36 s + 5 = 0` for `s = a_1`-leading over `a_2`-leading
squared) were re-run with the algebraic root inserted explicitly (C9). Two
caveats on the instrument. (i) The polynomiality stage of the `Z^(>=d-1)`
equations is only a necessary-condition filter: for `d = 4` it admits
branches with `h^3 !| a_3` (e.g. `(4,5)`, `h = u+1`, `a_2 = -(12/5) h^2`,
`a_3 = 1`), which the remaining `Z^1, Z^2` conditions kill, exactly as the
proof (which uses the full identity) requires; the independent oracle
confirms that this branch has no mate (C11). (ii) The full pipeline uses a
heuristic factor-and-branch (with explicit vanishing-denominator branches)
that can lose branches with algebraic parameters; it exhibits members and
never certifies absence. The decisive exact instrument is the
bounded-degree linear oracle of `check_reduction.py` (C4, C9, C11, with the
sanity control C10 showing that it does find mates when they exist).

Independent oracle `check_reduction.py` (20 exact checks, all PASS): C1
(2.1) for three `(q,n,beta)`; C2 Lemma R on reduced pairs `(WH pair) o (hZ,u)`
for four `h`; C3 the `[V^0]` identity of Step 4; C4 the polynomial
`A = u^6 Z^3 + 6 u^3 Z^2 + 12 Z + u^2 + 1` (`h = u^2`, `u^4 !| a_2`) has no
polynomial mate of `Z`-degree `4` or `5` with `deg_u b_k <= 12` (bounded
linear algebra: every `Z`-free `J` is `0`); C9 the same for `h = u^3`,
`A = u^9 Z^3 + u^5(1+u) Z^2 + u (q_0 + 2u - u^2) Z + 3 + u` with the algebraic
`q_0 = 1/3 + sqrt(6)/18` passing the leading-order test, `deg_u b_k <= 14`;
C10 oracle sanity (mates are found for a reduced pair); C11 the `(4,5)`
polynomiality-stage branch above has no mate (`deg_u b_k <= 10`); C12 the same for a `(5,7)`, `h = u` branch with `u^4 !| a_4`; C5-C8
controls (section MUTATION CONTROLS).

## SCOPE

Theorem 2 and Theorem 3 close an infinite structural subclass with no
numerical cutoff: every polynomial chart pair with coprime `Z`-degrees
`(d,N)` and `J in C[u]\{0}`, for every leading coefficient `h` (any degree,
any roots, any multiplicities) and every `u`-degree of the lower
coefficients. Via Corollary 4.2, also every `(3,N)`, `(N,3)`, and every pair
whose divisibility descent ends coprime. Composed with RL, this removes the
"nonconstant leading coefficient" entry of packet 03 section 3 for these
bidegrees from the Route-A chart residual; the constant-leading entry for
them was already removed by CUBIC-cascade. Not closed: nondividing
`gcd(d,N) >= 2` (constant or nonconstant `h`), several primes, singular
normalizers, and source-to-chart coverage.

## CONSUMER

Exact composition: Theorem 2 (this packet) -> constant-leading coprime pair
`(At,Bt)` with `J in C[u]\{0}` -> CUBIC-cascade Theorem 2 / Theorem 1'
(reviewed at the constant-leading scope, PLAN P0-RV/P1-AT) -> `u` integral
over `C[A,B]` -> Theorem RL (reviewed, `review-ci-20260921/`) -> no chart
pullback. Direct consumers: PLAN P1-AT ("seek a polynomial mechanism for
nonconstant leading factors"), packet 03 section 5, `grok.md` "Not
removed". Corollary 4.3 feeds the `gcd >= 2` residual owner with the exact
form (2.1) of `h`.

## MUTATION CONTROLS (`check_reduction.py`, all exact)

- Jacobian hypothesis (Step 4): C6, `A = u^3 Z^3 + Z`, `B = u^4 Z^4 + u`:
  `J notin C[u]`, `u !| a_1`, the divisibility fails.
- Polynomial constant terms (Step 2, `0 notin crit`): C5, the Laurent pair
  `A = (u^2 Z + 2/u)^3 + u^2 + 1`, `B = u^2 Z + 2/u` has `J = -2u^3 in C[u]`,
  but `a_0` has a pole and the divisibility fails.
- `gcd(d,N) = 1` (Step 3 only): C7, the faces `H^2, H^3` with
  `H = V^2 + V/t` have `J = 0`, zero `V^0`-coefficients and a pole; Steps
  3-4 cannot exclude them (this is the exact `gcd >= 2` failure mode).
- Prediction test (divisibility fails => no mate): C4 `h = u^2`,
  `A = (u^2 Z + 2/u)^3 - 8/u^3 + u^2 + 1` (a polynomial, (AD) over `C(u)`
  with rational shift, `u^4 !| a_2`): no polynomial mate of `Z`-degree `4, 5`
  up to `deg_u b_k <= 12`; C9 `h = u^3` with `u^6 !| a_2` tuned to pass the
  leading-order face test: no mate up to `deg_u b_k <= 14`.
- Constant `h`: Theorem 2 is vacuous and Theorem 3 is CUBIC-cascade
  Theorem 2 verbatim (no double counting).
- (AD) with nonconstant `h` (CI's own class): C8, `A = (u^2 c + u)^3 + u^5`,
  `B = u^2 c + u`, `J = -5u^6`, divisibility holds, `u` integral; CI's
  classification `h = h_0 u^r`, `h | rho` is reproduced.
- Chart controls with `J notin C[u]` (`R1-embedding` C.2 family `F_e`,
  constant `h`) are outside both hypotheses and are not used.

## RESIDUAL

Strongest surviving class: chart pairs with `g := gcd(d,N) >= 2`, `d !| N`,
`N !| d` (smallest `(4,6)`), any leading coefficient. Exact shape at a root
`u_0` of `h` where some `a_i/h^(i/g)` or `b_k/h^(k/g)` has a pole (over
`K(h^(1/g))`): the lowest faces satisfy `At^low = alpha H^(d/g)`,
`Bt^low = beta' H^(N/g)` with `H` weighted homogeneous, monic of `V`-degree
`g`, `H(0) = 0`, `H != V^g` (Step 3 with `gcd = g`); the `V^0` argument of
Step 4 is consistent with such faces. For actual charts, `h = u^(ng)
S(u^(-q))` with `S` from `P_a = p S^(a/g)` (Proposition 1(v)). The
constant-leading `gcd >= 2` case is `CHART-gcd2/`'s task; a joint statement
would need an argument for faces of this `H`-power form.

## NON-CLAIMS

- Nothing for `gcd(d,N) >= 2` without divisibility, constant or not.
- No exclusion of any source without RL's retained polynomiality; the
  chart-intrinsic Theorem 3 is an integrality statement, not a Keller
  exclusion by itself. For actual pullbacks `u` is never integral (the branch
  `c = y_0 u^(-n) + beta(1/u)`, `u -> infinity` keeps `(A,B)` bounded), which
  is exactly why RL turns Theorem 3 into an exclusion.
- No claim that the cascade branching is exhaustive at any stage, and no
  claim that polynomiality of the `Z^(>=d-1)` cascade alone forces the
  divisibility (it does not for `d >= 4`, C11); Theorem 2 uses the full
  Jacobian identity and does not depend on the cascade at all.
- No novelty claim: face/valuation arguments of this type are classical
  (Abhyankar-Moh style); the exact reduction statement may be known. No
  literature comparison was done.
- No independent review; author-level, tool-limited. Not a proof of JC2 or
  of the one-prime sector.
