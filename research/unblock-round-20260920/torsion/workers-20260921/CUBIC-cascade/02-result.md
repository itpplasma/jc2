# Constant-leading depressed cubic charts: `u` is integral for every `N`

Worker: Fable/Claude (Opus), 21 September 2026, at main
`dca22cf13728cb7b454c6df171c989a2a4c62204`. **AUTHOR-PROOF**, no promotion.
Exact algebra replayed by the scripts in this directory (`receipt.txt`).
Consumers: Theorem RL of `research/route-A-20260921/CI-37e70a97-astra/01-…`
(reviewed at scope), packet 03's residual list, PLAN Q3, and the external
note's "next theorem" (`research/external-intake/grok-20260921/grok.md` §8).

Summary. (1) For every `N >= 1`, every pair `A = Z^3 + f Z + g`, `B` of
`Z`-degree `N` with constant leading coefficients and `J(A,B) in C[u]\{0}`
has `u` integral over `C[A,B]` (Theorem 1; `3 | N` by the in-class descent,
§3). (2) The proof does not go through the curve `R_N(f,g) = delta` at all:
adapted weights make the top faces weighted homogeneous, and the Jacobian
hypothesis alone forces the top-face map to be finite (Lemma A). (3) The
cascade of `grok.md` §4 is proved and made explicit for all `N`
(`B = [sum_k c_k A^(k/3)]_+`, `R_N = -3 [Z^(-1)] sum_k c_k A^(k/3)`), the
exact `R_N` are tabulated (§4), and the polynomial points of `R_N = delta`
are classified (§5): the note's bridge "every polynomial point is a
reparametrization of the weighted top face" is **false** (nodal deformations
for all `N`, and for `N ≡ 2 mod 6` a two-parameter family of exotic points with
`deg f = deg g` on a line component), yet all of them satisfy Theorem 1
(§6, verified members). (4) The same proof gives the coprime-bidegree
extension (Theorem 2, §2.6, author level, verified on `(4,5)` members).

## 1. Setting and two elementary facts

`A = Z^3 + f(u) Z + g(u)`, `B = sum_{k=0}^N b_k(u) Z^k` in `C[Z,u]`, `b_N in C^*`
(we scale `b_N = 1`; `C[A,B]` is unchanged). `J := A_Z B_u - A_u B_Z`. The
coefficient of `Z^m` in `J` is, with `b_k := 0` for `k > N` or `k < 0`,

    c_m = 3 b_{m-2}' + f b_m' - m f' b_m - (m+1) g' b_{m+1}.        (1.1)

Fact 0 (leading coefficient). `c_{N+2} = 3 b_N'`. So whenever `A` is monic in
`Z` and `J in C[u]`, the leading coefficient of `B` is automatically constant.
(This is packet 03's equation `d a b' - N a' b = 0` with `a` constant.)

Fact 1. If `J in C[u]\{0}` then `f, g` are not both constant: otherwise
`A_u = 0`, `J = (3Z^2 + f) B_u` is `Z`-free only if `B_u = 0`, giving `J = 0`.

## 2. Theorem 1 and its proof

**Theorem 1.** Let `N >= 1` with `3 ∤ N`. Let `A = Z^3 + f Z + g` and
`B = Z^N + sum_{k<N} b_k Z^k` in `C[Z,u]` with `J(A,B) = rho(u) in C[u]\{0}`.
Then `u` is integral over `C[A,B]`.

### 2.1 Degree bound from the top of the cascade

Put `w := max(deg f / 2, deg g / 3) > 0` (`deg 0 = -infinity`, `deg c = 0` for
`c in C^*`; `w > 0` by Fact 1). Claim: `deg b_k <= (N-k) w` for all `k`.
`c_{N+1} = 3 b_{N-1}' = 0` gives `b_{N-1} in C`. `c_N = 3 b_{N-2}' - N f' = 0`
gives `b_{N-2} = (N/3) f + const`, `deg <= 2w`. For `2 <= m <= N-1`, (1.1) gives
`3 b_{m-2}' = -f b_m' + m f' b_m + (m+1) g' b_{m+1}`, whose degree is at most
`max(deg f + deg b_m, deg g + deg b_{m+1}) - 1 <= max(2w + (N-m)w, 3w + (N-m-1)w) - 1
= (N-m+2) w - 1` by induction, hence `deg b_{m-2} <= (N-m+2) w`. (No integration
in closed form is needed here; only that an antiderivative raises the degree by
one. For `N in {1,2}` the equations with a negative index `m-2 < 0` read
`b_{m-2} = 0` and impose constraints instead of bounds, e.g. `f' = 0` for
`N = 1`; the bound `deg b_k <= (N-k)w` for `0 <= k <= N` still holds, and these
two cases are anyway covered by Theorem CI with the roles of `A, B` swapped.)

### 2.2 Adapted weights and top faces

Let `W := 6w = max(3 deg f, 2 deg g)`, a positive integer. Grade `C[Z,u]` by
`wt(Z) = W`, `wt(u) = 6`, and write `P^top` for the highest-weight homogeneous
component of `P != 0`. Then

    A_0 := A^top = Z^3 + f^top Z + g^top,

where `f^top` is the leading term of `f` if `3 deg f = W` and `0` otherwise, and
`g^top` is the leading term of `g` if `2 deg g = W` and `0` otherwise; by the
definition of `W`, `(f^top, g^top) != (0,0)`, so **`A_0 != Z^3`**. By 2.1,
`wt(b_k Z^k) = 6 deg b_k + kW <= 6(N-k)w + kW = NW = wt(Z^N)`, so

    B_0 := B^top = Z^N + (weight-NW parts of the b_k Z^k),

monic in `Z` of degree `N`. `A_0, B_0` are weighted homogeneous of weights
`3W, NW`, and `A_0` has zero `Z^2`-coefficient.

### 2.3 Lemma A (finiteness of the top-face map from the Jacobian alone)

**Lemma A.** Let `A_0, B_0 in C[Z,u]` be weighted homogeneous for positive
integer weights `(wt Z, wt u) = (W, 6)`, of weights `3W` and `NW`, monic in
`Z` of degrees `3` and `N`, with `3 ∤ N`, `A_0` having zero `Z^2`-coefficient
and `A_0 != Z^3`. Then `J(A_0, B_0) != 0`.

Proof. Suppose `J(A_0,B_0) = 0`. Let `E := W Z d/dZ + 6 u d/du`; then
`E A_0 = 3W A_0`, `E B_0 = NW B_0`. Since `d_Z A_0 = 3Z^2 + f^top != 0`, put
`lambda := d_Z B_0 / d_Z A_0 in C(Z,u)`. From `J = 0`,
`d_Z A_0 · d_u B_0 = d_u A_0 · d_Z B_0`, so `d_u B_0 = lambda d_u A_0`. Hence
`E B_0 = lambda E A_0`, i.e. `NW B_0 = 3W lambda A_0`, so
`lambda = N B_0 / (3 A_0)`. Therefore `3 d_Z B_0 / B_0 = N d_Z A_0 / A_0` and
`3 d_u B_0 / B_0 = N d_u A_0 / A_0`. The rational function `Phi := B_0^3 / A_0^N`
satisfies `d_Z Phi = Phi (3 d_Z B_0/B_0 - N d_Z A_0/A_0) = 0` and `d_u Phi = 0`,
so `Phi = c in C^*` (characteristic zero). Thus `B_0^3 = c A_0^N` in the UFD
`C[Z,u]`. For every irreducible factor `p` of `A_0` with multiplicity `e >= 1`,
`3 mult_p(B_0) = N e`, so `3 | e` because `3 ∤ N`. Hence `A_0 = c' H^3` with
`H in C[Z,u]`; comparing `Z`-degrees and leading coefficients, `H = Z + h(u)`
and `c' = 1`. The `Z^2`-coefficient of `(Z + h)^3` is `3h`, which must vanish,
so `A_0 = Z^3`: contradiction. ∎

### 2.4 The top-face map has no zero off `u = 0`

`J(A,B) = J(A_0,B_0) + (terms of weight < (N+2)W - 6)`, because
`A_Z B_u = (A_0)_Z (B_0)_u + lower` and `A_u B_Z = (A_0)_u (B_0)_Z + lower`.
By Lemma A the first term is nonzero, so it is the top weight component of
`J(A,B) = rho(u)`, i.e.

    J(A_0,B_0) = rho_top u^(deg rho),   rho_top in C^*,   6 deg rho = (N+2)W - 6.

Claim: `A_0, B_0` have no common zero `(Z_0,u_0)` with `u_0 != 0`. Otherwise
`gamma(t) := (t^W Z_0, t^6 u_0)` satisfies `A_0(gamma(t)) = t^(3W) A_0(Z_0,u_0) = 0`
and `B_0(gamma(t)) = 0` for all `t`; differentiating at `t = 1`, the gradients
`grad A_0`, `grad B_0` at `(Z_0,u_0)` are both orthogonal to the nonzero vector
`(W Z_0, 6 u_0)`, hence linearly dependent, so `J(A_0,B_0)(Z_0,u_0) = 0`,
contradicting `rho_top u_0^(deg rho) != 0`. Consequently, for every `u_0 != 0`
the monic univariate polynomials `A_0(Z,u_0)`, `B_0(Z,u_0)` are coprime and
`Res_Z(A_0,B_0)(u_0) != 0`.

### 2.5 Resultant and the monic equation

For monic `p = Z^3 + sum_{i<3} a_i Z^i`, `q = Z^N + sum_{k<N} b_k Z^k`, the
resultant `Res(p,q) = prod_{p(z)=0} q(z)` is a polynomial in the `a_i, b_k`,
isobaric of weight `3N` for `wt(a_i) = 3 - i`, `wt(b_k) = N - k` (from
`Res(t^(-3) p(tZ), t^(-N) q(tZ)) = t^(-3N) Res(p,q)`). The coefficients of
`A_0`, `B_0` are weighted homogeneous in `u` of weights `(3-i)W`, `(N-k)W`,
so `Res_Z(A_0,B_0) in C[u]` is weighted homogeneous of weight `3NW`, nonzero
by 2.4, hence

    Res_Z(A_0,B_0) = rho_res u^(NW/2),   rho_res in C^*.

Introduce `X, Y` with `wt X = 3W`, `wt Y = NW`. The coefficients of `A - X`
and `B - Y` have weights `<= (3-i)W`, `<= (N-k)W`, with top parts the
coefficients of `A_0 - X`, `B_0 - Y`. By isobarity, `Res_Z(A - X, B - Y) in
C[u,X,Y]` has all terms of weight `<= 3NW` and its weight-`3NW` component is
`Res_Z(A_0 - X, B_0 - Y)`. The monomial `u^(NW/2)` has weight `3NW`, so it occurs
only in that component, where its coefficient is obtained at `X = Y = 0`:
`rho_res`. Every other monomial of `Res_Z(A - X, B - Y)` has `u`-degree
`< NW/2`. Hence

    P(T) := Res_Z(A - X, B - Y)|_(u -> T) = rho_res T^(NW/2) + sum_{i < NW/2} r_i(X,Y) T^i.

Finally `P(u)|_(X = A, Y = B) = 0`: at every point `(z_0,u_0)`, `Z = z_0` is a
common root of `A(Z,u_0) - A(z_0,u_0)` and `B(Z,u_0) - B(z_0,u_0)`. So `u`
satisfies the monic equation `rho_res^(-1) P(u) = 0` over `C[A,B]`. ∎

### 2.6 Theorem 2 (coprime bidegrees; same proof, author level)

Let `d, N >= 1` with `gcd(d,N) = 1`, `A = Z^d + sum_{i<d} a_i(u) Z^i` with
`a_{d-1} = 0`, `B in C[Z,u]` of `Z`-degree `N`, `J(A,B) in C[u]\{0}`. Then `u`
is integral over `C[A,B]`.

If `d=1`, depression gives `A=Z`.  Since `J=B_u=rho(u)`, one has
`b_k'=0` for every `k>=1`, while `b_0'=rho!=0`.  Thus the positive-degree
`b_k` are constant and

    b_0(u) = B - (b_N Z^N + sum_(k=1)^(N-1) b_k Z^k)

lies in `C[A,B]` and is nonconstant.  After scaling by its leading
coefficient, the equation `b_0(T)-b_0(u)=0` is monic in `T`, so `u` is
integral over `C[A,B]`.  In the remainder assume `d>=2`.

Here is the full degree argument, included because the first Luna audit found
the former one-sentence generalization too compressed to certify.  Write
`B = sum_{k=0}^N b_k Z^k`, with `b_k=0` outside this range.  The coefficient of
`Z^m` in the Jacobian is

    c_m = d b_(m-d+1)'
          + sum_(i<d) i a_i b_(m-i+1)'
          - sum_(i<d) (m-i+1) a_i' b_(m-i+1).                 (2.6.1)

The top row gives `b_N in C^*`, which we scale to one.  If all `a_i` were
constant, `J=A_Z B_u` could be `Z`-free only when it vanished.  Thus

    w := max_(i<d, a_i != 0) deg(a_i)/(d-i) > 0.

Descending in `j=m-d+1`, equation (2.6.1) solves for `d b_j'` using only
coefficients `b_(j+d-i)` with larger index.  Assuming their already obtained
bounds, every summand has degree at most

    deg(a_i) + deg(b_(j+d-i))' <= (N-j)w - 1,

and the terms with `a_i'` obey the same inequality.  Integration therefore
gives `deg b_j <= (N-j)w` (a zero right side only makes `b_j` constant).

Choose a positive integer `D` for which `W := Dw` is integral (for example a
multiple of `lcm(1,...,d)`), and set `wt(u)=D`, `wt(Z)=W`.  The highest-weight
forms `A_0,B_0` have weights `dW,NW`, are monic of `Z`-degrees `d,N`, and
`A_0 != Z^d`; the last assertion is exactly the definition of `w`.  If
`J(A_0,B_0)=0`, the weighted Euler derivation gives

    B_0^d = c A_0^N.

Unique factorization and `gcd(d,N)=1` force `A_0=c'H^d`.  Monicity makes
`H=Z+h(u)` and `c'=1`; the missing `Z^(d-1)` coefficient gives `dh=0`, so
`A_0=Z^d`, a contradiction.  Hence `J(A_0,B_0) != 0`.  The radial-orbit
argument of 2.4 shows that `A_0,B_0` have no common zero off `u=0`.
The nonzero weighted-homogeneous top resultant must be `c u^K`, where
`K=dNw`; if `K` is not an integer, the hypothesized pair cannot exist and the
case is vacuous.  Isobaricity of the resultant, now of coefficient-weight
`dN`, then shows that `Res_Z(A-X,B-Y)` has a nonzero constant leading
coefficient as a polynomial in `u`; substituting `X=A,Y=B` supplies a monic
equation for `u` over `C[A,B]`, exactly as in 2.5.

Depression `Z -> Z - a_{d-1}/(d a_d)` is a Jacobian-one chart automorphism
when `a_d in C^*`. Verified on explicit `(4,5)` members in `receipt.txt`
(`check_d4.py`). This general theorem remains at author level pending review
of this expanded text. It would remove the constant-leading normalization of
every coprime bidegree in packet 03's residual; it says nothing about
nonconstant leading factors or nondividing `gcd(d,N)>1`.

## 3. `3 | N`: the divisibility descent stays inside the class

Let `A` be as above and `3 | N`. Packet 03's reviewed lemma gives
`b_N / 1 = lambda in C^*` and `B' := B - lambda A^(N/3)` of `Z`-degree `N' < N`,
with `J(A,B') = J(A,B)` and `C[A,B'] = C[A,B]`. By Fact 0 applied to `(A,B')`
the leading coefficient of `B'` is again constant, so `(A,B')` is again a
constant-leading pair. `N' = 0` is impossible: `J(A,B') = A_Z B'_u` is
`Z`-free only if `B'_u = 0`, i.e. `J = 0`. Iterating, one reaches `N'' >= 1`
with `3 ∤ N''` and Theorem 1 applies (it covers `N'' in {1,2}` as well; those
cases also follow from CI with the roles of `A, B` interchanged). Hence:

**Theorem 1'.** For every `N >= 1`, every `A = Z^3 + f Z + g`, `B` of
`Z`-degree `N` with `J(A,B) in C[u]\{0}` has `u` integral over `C[A,B]`.

**Corollary (with Theorem RL, reviewed scope).** There is no pair
`P, Q in C[x,y]` whose W16 pullbacks `A = P∘theta, B = Q∘theta` lie in `C[c,u]`,
have `deg_c A = 3` with `lc_c(A) in C^*`, and `J_(c,u)(A,B) in C[u]\{0}`; in
particular no Keller pair (`J = q kappa u^(n-q-1)`). The depression
`Z = c + a_2(u)/3` is a Jacobian-one chart automorphism fixing `u`, and the
leading coefficient of `B` is constant by Fact 0, so no separate assumption on
`B` is needed. This removes the constant-leading normalization of **every**
bidegree `(3,N)` in packet 03's residual (and `(N,3)` by symmetry of RL).

## 4. The cascade: exact structure for all `N`

Although not needed for Theorem 1, the cascade of `grok.md` §4 is exact for
every `N` and has a closed form (`cascade.py`, `formal_power.py`; replayed for
`N <= 14`, closedness for `N <= 20`).

**Proposition 4.1 (cascade closes).** Write `P_m := -(F d_F b_m - m b_m)/3`,
`Q_m := -(F d_G b_m - (m+1) b_{m+1})/3` with `F, G` independent variables. If
`b_m, b_{m+1} in C[F,G]`, the `Z^m`-equation `c_m = 0` reads
`b_{m-2}' = P_m(f,g) f' + Q_m(f,g) g'`. The 1-form `P_m dF + Q_m dG` is closed
iff `d_G b_m = d_F b_{m+1}`; a direct computation gives
`d_G P_m - d_F Q_m = ((m+1)/3)(d_G b_m - d_F b_{m+1})`, and if `b_m, b_{m+1}`
are the potentials of the two previous closed forms then
`d_G b_m - d_F b_{m+1} = -(F/3)(d_G b_{m+2} - d_F b_{m+3})`. Since
`b_{N+2} = b_{N+1} = 0`, `b_N = 1`, `b_{N-1} = c_{N-1}`, `b_{N-2} = (N/3)F + c_{N-2}`
are closed at `m = N+1, N, N-1, N-2`, induction on decreasing `m` shows that
every step is exact: `b_{m-2} = Phi_m(f,g) + c_{m-2}` with `Phi_m in Q[F,G,c]`,
and the `Z^1`-coefficient is `c_1 = (d/du) R_N(f,g)` for an explicit
`R_N in Q[F,G,c]`. Thus **`J in C[u]` iff `R_N(f,g) = delta` for some
`delta in C`**, and then `J = c_0`.

**Proposition 4.2 (closed form).** With `c_N := 1` and `c_k := 0` for `3 | k`,

    B   = [ sum_{k<=N} c_k A^(k/3) ]_+ ,          R_N = -3 [Z^(-1)] sum_k c_k A^(k/3),
    J   = -3 (d/du) [Z^(-2)] sum_k c_k A^(k/3),

where `A^(k/3) := Z^k (1 + F Z^(-2) + G Z^(-3))^(k/3)` is the formal binomial
series, `[Z^j] A^(k/3) = sum_{2i+3l = k-j} mult(k/3; i,l) F^i G^l` with
`mult(x; i,l) = x(x-1)...(x-i-l+1)/(i! l!)`, and `[ ]_+` keeps `Z^j, j >= 0`.
Proof: `Bhat := sum c_k A^(k/3)` satisfies `{A, Bhat} = 0` termwise;
`{A, Bhat_+} = -{A, Bhat_-}` has `Z`-degree `<= 1` with `Z^1`-coefficient
`-3 beta_{-1}'` and `Z^0`-coefficient `-3 beta_{-2}'` (`beta_j := [Z^j] Bhat`);
uniqueness of the cascade up to the constants identifies `c_k` with the
coefficient of `Z^k` contributed by `A^(k/3)`. Verified symbolically for
`N <= 14` (`formal_power.py`: `b_k`, `R_N`, `J` all match; `c_k` with `3 | k`
never enter `R_N`, consistent with the polynomial shears `A^(k/3)`).

Consequences. The top face of `R_N` (all `c_k = 0`) is
`R_N^0 = -3 sum_{2i+3l = N+1} mult(N/3; i,l) F^i G^l`; every monomial with
`2i + 3l = N+1` has a **nonzero** coefficient when `3 ∤ N` (a generalized
binomial `binom(N/3, i+l)` with non-integer `N/3`), and `R_N^0 = 0` when
`3 | N` (then `i + l > N/3` kills `mult`), the divisibility case.

Table (`cascade.py 4 5 7 8 10 11`; `c_k` are the integration constants,
`c_{N-1}` is the `Z^(N-1)`-coefficient of `B`; overall scale is a unit):

| N | R_N |
|---|---|
| 4 | `-4FG/3 - c1 F - 2 c2 G` |
| 5 | `5F^3/27 - 5G^2/3 - (4/3) c4 FG - c1 F - 2 c2 G` |
| 7 | `7F^4/81 - 14FG^2/9 + (5/27) c5 F^3 - (5/3) c5 G^2 - (4/3) c4 FG - c1 F - 2 c2 G` |
| 8 | `40F^3G/81 - 40G^3/27 + (7/81) c7 F^4 - (14/9) c7 FG^2 + (5/27) c5 F^3 - (5/3) c5 G^2 - (4/3) c4 FG - c1 F - 2 c2 G` |
| 10 | `70F^4G/243 - 140FG^3/81 + (40/81) c8 F^3G - (40/27) c8 G^3 + (7/81) c7 F^4 - (14/9) c7 FG^2 + (5/27) c5 F^3 - (5/3) c5 G^2 - (4/3) c4 FG - c1 F - 2 c2 G` |
| 11 | `-44F^6/2187 + 220F^3G^2/243 - 110G^4/81 + (70/243) c10 F^4G - (140/81) c10 FG^3 + (7/81) c7 F^4 - (14/9) c7 FG^2 + (40/81) c8 F^3G - (40/27) c8 G^3 + (5/27) c5 F^3 - (5/3) c5 G^2 - (4/3) c4 FG - c1 F - 2 c2 G` |

Top faces: `-4FG/3`; `5(F^3 - 9G^2)/27`; `7F(F^3 - 18G^2)/81`;
`40G(F^3 - 3G^2)/81`; `70FG(F^3 - 6G^2)/243`; `-22(2F^6 - 90F^3G^2 + 135G^4)/2187`
(`N = 4,5,7,8,10,11`); zero for `N = 6, 9, 12, ...`. The note's table (`FG`;
`F^3, G^2`; `F^4, FG^2`; `F^4 c, F^3G, G^3`) is confirmed, with the exact
coefficients. Note that `c_{N-1}` enters `R_N` iff `3 ∤ N-1`, i.e. the
"`gamma F^4`" term of the note exists for `N = 8` but not for `N = 10`.

## 5. Polynomial points of `R_N = delta` (falsification phase; not used by Theorem 1)

Fix `3 ∤ N`. Let `(f,g)` be a polynomial solution of `R_N(f,g) = delta` with
`(a,b) := (deg f, deg g)`. The `u`-degree of a monomial `F^i G^l` is `ai + bl`;
the monomials of maximal `u`-degree must cancel, so either at least two of them
tie, or the unique maximal one has a vanishing coefficient (possible only for a
monomial whose coefficient is an integration constant).

**Proposition 5.1 (Newton polygon of `R_N - delta`).** For `a, b >= 1`:
(i) if `3a != 2b`, the maximal `u`-degree among the top-face monomials
(`2i + 3l = N+1`, all coefficients nonzero by §4) is attained uniquely, by
`F^((N+1)/2)` or `F^((N-2)/2) G` when `3a > 2b` and by the `G`-heaviest one when
`3a < 2b`; a lower-weight monomial `F^i G^l` (`2i + 3l <= N`, coefficient a
constant `c_k`) can tie with it only when `N` is even, `a = b` and
`(i,l) = (N/2, 0)` (coefficient `c_{N-1}`, present iff `3 ∤ N-1`). Hence
polynomial points with `f, g` both nonconstant have `3 deg f = 2 deg g`, except,
for `N ≡ 2 (mod 6)` and `c_{N-1} != 0`, possibly `deg f = deg g`.
(ii) `a = 0` (`f` constant, the (AD) family of CI): possible only when
`3 | N-1` (coefficient of the `G`-heaviest monomial `F G^((N-1)/3)` cancels
against `c_{N-2} G^((N-1)/3)`), never when `3 | N+1`.
(iii) `b = 0` (`g` constant, the Theorem 34(b) family): possible only when `N`
is even (`F^(N/2)` term absent from the top face, its coefficient `c_{N-1}` or
`0` cancels), never when `N` is odd.
Proof of (i): write `L(i,l) = ai + bl = (a/2)(2i+3l) + l(b - 3a/2)`. On the
top face `2i+3l = N+1` this is strictly monotone in `l` when `3a != 2b`, so the
maximum is unique there. A lower monomial (`2i+3l <= N`) has
`L <= aN/2 + l(b - 3a/2)`; for `3a > 2b` and `l >= 1` this is
`<= a(N-3)/2 + b < a(N-2)/2 + b <= L(top)`, while for `l = 0` it is `<= aN/2`,
which reaches `L(top)` only if `N` is even, `(i,l) = (N/2,0)` and `a >= b`;
`a > b` makes that monomial the unique maximum (so `c_{N-1} = 0` is forced and
the top face then wins uniquely), `a = b` gives the tie. For `3a < 2b` the
`G`-heaviest top monomial strictly dominates every lower monomial
(`l <= floor(N/3)`, and `L(top) - L(i,l) > 0` termwise). (ii), (iii) are the
same comparison restricted to `a = 0`, `b = 0`. `newton_box.py` certifies
(i)-(iii) mechanically for every
`(a,b) in [0,8]^2` and `N in {5,7,8,10,11}` (receipt): for `N = 5, 7, 10, 11`
the only admissible directions are `3a = 2b`, `a = 0` (only `N = 7, 10`) and
`b = 0` (only `N = 8, 10`); for `N = 8` additionally `a = b` with `c_7 != 0`.

**Proposition 5.2 (exotic line for `N ≡ 2 mod 6`).** In case `a = b = k` the
ordinary-degree form of `R_N - delta` is `F^((N-2)/2)(a_N G + c_{N-1} a_{N-1} F)`
(`a_N = -3 mult(N/3; (N-2)/2, 1)`, `a_{N-1} = -3 mult((N-1)/3; N/2, 0)`), so the
point at infinity `[a_N : -c_{N-1} a_{N-1} : 0]` is a simple point of the
projective closure. A polynomial parametrization has a single place at infinity,
so its component meets the line at infinity only there, with multiplicity 1,
hence is a **line** `L: c_{N-1} a_{N-1} F + a_N G = e`. For `N = 8`
(`exotic_line.py`, receipt): after the weight scaling `c_7 = 1`, requiring
`L | R_8 - delta` is a linear system with the two-parameter solution

    c_5 = -(8640 e - 343)/1600,   c_4 = -7(34560 e - 343)/51200,
    c_2 = (-512000 delta + 12597120 e^3 - 750141 e^2)/(2073600 e),
    c_1 = 7(-320 delta + 19683 e^3)/(25920 e),        e, delta free (e != 0),

and `(f,g) = ((40/81) t + f_0, (e - (7/81) f_0)(81/40) - (7/81) t)` for an
arbitrary polynomial `t(u)`. These are exact polynomial points of `R_8 = delta`
with `deg f = deg g`, **not** reparametrizations of the weighted face
`F^3 = 3G^2`: the exotic points the note asked about exist. For them
`W = 3 deg t`, `A_0 = Z^3 + (40/81) t^top Z` (the `g`-term is subdominant), and
Theorem 1 applies; the verified member has `Res_Z(A-X,B-Y)` of `u`-degree
`12 deg t = NW/2` with leading coefficient `-2^43 5^21 / 3^63`.

**Proposition 5.3 (`3a = 2b` families; nodal deformations).** With
`f = s^2 + f_0`, `g = beta s^3 + g_2 s^2 + g_1 s + g_0` (shift of `s` kills the
`s`-term of `f`; weight scaling normalizes the leading coefficient of `f`;
`beta` a root of `R_N^0(1, beta) = 0`), `families.py` solves
`R_N(f,g) = delta` exactly:
`N = 5`: `beta = 1/3`, one family, `(g_2, g_1, g_0)` free,
`f_0 = 2g_1 - 3g_2^2`, `c_4 = -5g_2/2`, `c_2 = -5(g_0 - 2g_1g_2 + 3g_2^3)/3`,
`c_1 = 5(6g_0g_2 + g_1^2 - 12g_1g_2^2 + 9g_2^4)/9`, `delta` explicit. For
`g_1 != 0` the curve `R_5 = delta` is a **nodal** Weierstrass cubic and `(f,g)`
its polynomial parametrization; the cusp `g_1 = 0` is the weighted face. (These
are the only polynomial points: `R_5 - delta` is an irreducible Weierstrass
cubic, so its polynomial points exist iff it is singular, and then the primitive
parametrization has degrees `(2,3)`; every solution is `(F_0(s(u)), G_0(s(u)))`.)
`N = 7`: `beta = sqrt2/6`, two families with `(g_1, g_0)` free, `g_2 = 0`,
`f_0 = 3 sqrt2 g_1/2` resp. `5 sqrt2 g_1/2`; here `R_7 - delta = (F - e)·(cubic)`
is forced (the `(2,3)` component is a cubic and the cofactor is the vertical
line of the (AD) family), so a `3a = 2b` solution exists only when the (AD)
family also exists. `N = 8`: three families with `(g_2, g_0)` free: one with
`c_7 = 0` and two with `c_7 = -16 g_2/7 != 0`, the cubic cofactors of the
exotic line of 5.2. `N = 10, 11`: `families.py` did not finish in sympy
(N = 10: `solve` timeout at 480 s; N = 11: nested radicals, `beta^2 =
(45 ± sqrt(1755))/135`); the weighted-face members and reparametrizations
were verified instead (§6), which is all Theorem 1 needs.

**Conclusion of the falsification phase.** The strengthening "every polynomial
point is a polynomial reparametrization of the weighted top face" (grok.md §4)
is refuted for every `N` (nodal deformations, e.g. `N = 5`, `g_1 != 0`) and, in
the stronger sense of a different degree ratio, for `N = 8` (Proposition 5.2);
the smallest exact countercontrol is `N = 8`, `c_7 = 1`, `e = 3`, `delta = 2`,
`t = u`. None of these is a counterexample to integrality: Theorem 1 does not
use the curve. Bridge (ii) of the note is therefore unnecessary rather than
repaired.

## 6. Verified members (receipt.txt; `run_verify.py`, `check_n11.sage`, `check_d4.py`)

For each member the verifier recomputes `B` from the cascade with the stated
constants, checks `R_N(f,g)` constant and `J in C[u]\{0}`, forms the adapted
weights, and checks the three exact claims of the proof: `J(A_0,B_0)` is a
nonzero monomial in `u`, `Res_Z(A_0,B_0) = rho_res u^(NW/2)`, and
`Res_Z(A - X, B - Y)` has `u`-degree `NW/2` with leading coefficient the
constant `rho_res`. Members: `N = 4` Theorem 34(b) with `s = u^2 + u`;
`N = 5` cusp face, nodal (`g_1 = 2`), nodal with `g_2 = 3` and `s = u^2 + u`;
`N = 7` nodal family 1 with `s = u`, `s = u^2 + u`, and the (AD) `f`-constant
family with `g = u^3 + u`; `N = 8` `g`-constant family with `f = u^3 + u`, the
exotic line with `t = u^2 + u`, and the `c_7 != 0` cubic family; `N = 10`
weighted face with `s = u`, `s = u^2 + u` (with nonzero shears `c_9, c_6`), and
the `g`-constant family; `N = 11` weighted face over `Q(sqrt1755)` with
`s = u`, `s = u^2 + u` (Sage); `(d,N) = (4,5)` three weighted members and their
`s = u^2 + u` reparametrizations (Theorem 2). See §6.1 (appended from the
executed log).

## 7. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

**SCOPE.** Theorem 1' closes the entire structural class: all charts
`A, B in C[Z,u]` with `deg_Z A = 3`, `lc_Z(A) in C^*`, any `deg_Z B = N >= 1`,
any `f, g, b_k`, with `J in C[u]\{0}` (no bound, no genericity). Theorem 2
(author level, same proof) closes every coprime bidegree `(d,N)` with one
monic component. Through RL this removes the constant-leading normalization
of packet 03's residual for every `(3,N)`, `(N,3)`, and (Theorem 2) every
coprime `(d,N)`; the bidegrees `(3,4), (3,5), (3,7), (3,8), (4,5), (5,7), ...`
named as open in `01-theorem34…md` §5 and `grok.md` §3 are closed in that
normalization.

**CONSUMER.** Theorem RL (reviewed scope, `review-ci-20260921/`): `u` integral
over `C[A,B]` with `A = P∘theta, B = Q∘theta in C[c,u]` contradicts normality
of `C[x,y]`. Composition: depress `A` by the chart automorphism; Fact 0; §3
descent if `3 | N`; Theorem 1; RL. Packet 03 §5's "first unresolved
implication" loses its constant-leading branch; PLAN Q3's integrality lane
receives an all-degree exclusion. The external note's §8 dependency list
("Route A's algebraic residual starts at `min(d,N) >= 4`, first case `(4,5)`")
becomes: constant-leading residual starts at `gcd(d,N) >= 2` with neither
degree dividing the other, first case `(4,6)`.

**MUTATION CONTROLS** (all executed, receipt):
(M1) wrong integration constant `b_2 -> b_2 + u` in a Theorem 34(b) member:
`J` acquires `Z`-degree `> 0` (the cascade forcing is load-bearing).
(M2) `3 | N`: `(A, A^2 + Z)` with `f` constant has `J = -g' in C[u]`, and the
weighted face `R_6^0 = 0` gives no constraint; Theorem 1's Lemma A would fail
(`B_0 = A_0^2`), and the descent `B - A^2 = Z` is what closes it.
(M3) coprimality in Lemma A: `(A_0,B_0) = ((Z^2+u^2)^2, (Z^2+u^2)^3)` is weighted
homogeneous with `J = 0`, `B_0^2 = A_0^3`, and `A_0` is not a cube; Lemma A's UFD
step produces `A_0 = H^2`, no contradiction: `gcd(d,N) = 1` is load-bearing.
(M4) depression: `A_0 = (Z+u)^3`, `B_0 = (Z+u)^N` has `J = 0`; the zero
`Z^2`-coefficient is load-bearing (it is supplied by the chart automorphism).
(M5) `J in C[u]`: the exotic line member with `c_1` perturbed by `1` has
`R_8` nonconstant and `J` of positive `Z`-degree; the hypothesis, not the
family shape, drives §2.4. (M6) positive: N = 4 reproduces Theorem 34
(`cascade.py 4`: `p, q, r`, `(2.1)`, `J = s' 2s(2s+kappa)/9`, `2/729`);
(AD) `f` constant reproduces CI's conclusion (N = 7 member).

**RESIDUAL** (strongest surviving constant-leading class). Charts with
`gcd(deg_Z A, deg_Z B) = g >= 2` and neither degree dividing the other, after all
divisibility shears: smallest `(4,6)`, then `(6,4)`, `(4,10)`, `(6,8)`, `(6,9)`,
`(6,10)`, `(8,12)`, ... In these the top faces satisfy `B_0^(d/g) = c A_0^(N/g)`,
i.e. both are powers of one weighted-homogeneous `H` of `Z`-degree `g`
(e.g. `A_0 = (Z^2 + h_0 u^(2w))^2` for `(4,6)`), and `J(A_0,B_0) = 0`: the
top-weight part of `rho(u)` then comes from lower faces, and the finiteness
argument needs the next approximation (Abhyankar-Moh type). Outside the
constant-leading normalization: nonconstant `h` in `a = alpha h^(d/g)`,
`b = beta h^(N/g)` (packet 03 §3), including the coprime case `a = alpha h^d`,
where `Z' = hZ` is only a rational chart change; multiple missing primes and
singular normalizers (no chart adapter).

**NON-CLAIMS.** No statement for nonconstant leading coefficients; no
statement for `gcd(d,N) >= 2` without divisibility; Theorem 2 is not the
assigned target and has only `(4,5)` computational controls; no promotion of
Theorem RL beyond its reviewed scope; the classification §5 for `N = 10, 11`
was not completed by the solver (only the Newton-polygon certificate and the
weighted members); the closed form 4.2 is proved in outline and verified to
`N <= 14`; novelty of Theorem 1 relative to the classical Jacobian/approximate-
root literature (Abhyankar-Moh; "one variable at infinity" charts) is
**unresolved** and must be checked before any publication claim; JC2 remains
OPEN.

### 6.1 Executed member table (from `receipt.txt`, `run_verify.py`, wall 5 s)

| member | N | deg f, deg g | W | J(A_0,B_0) | deg_u Res = NW/2 | leading coeff | all steps |
|---|---|---|---|---|---|---|---|
| N=4 Thm34(b) s=u^2+u | 4 | 2,0 | 6 | `8*u**5/9` | 12 = 12 | `2/729` | True |
| N=5 cusp face s=u | 5 | 2,3 | 6 | `35*u**6/27` | 15 = 15 | `-49/19683` | True |
| N=5 nodal (g1=2) s=u | 5 | 2,3 | 6 | `35*u**6/27` | 15 = 15 | `-49/19683` | True |
| N=5 nodal g2=3 s=u^2+u | 5 | 4,6 | 12 | `70*u**13/27` | 30 = 30 | `-49/19683` | True |
| N=7 fam1 nodal s=u (scaled) | 7 | 2,3 | 6 | `1232*u**8/81` | 21 = 21 | `-123904/531441` | True |
| N=7 fam1 nodal s=u^2+u (scaled) | 7 | 4,6 | 12 | `2464*u**17/81` | 42 = 42 | `-123904/531441` | True |
| N=7 (AD) f=const g=u^3+u | 7 | 0,3 | 6 | `-14*u**8/3` | 21 = 21 | `8/729` | True |
| N=8 g=const f=u^3+u | 8 | 3,0 | 9 | `-40*u**14/81` | 36 = 36 | `-250/14348907` | True |
| N=8 exotic line t=u^2+u | 8 | 2,2 | 6 | `-8192000000*u**9/847288609443` | 24 = 24 | `-4194304000000000000000/1144561273430837494885949696427` | True |
| N=8 fam1 (c7!=0) s=u (scaled) | 8 | 2,3 | 6 | `520*u**9` | 24 = 24 | `21125/27` | True |
| N=10 WH face s=u | 10 | 2,3 | 6 | `38080*u**11` | 30 = 30 | `812048384/27` | True |
| N=10 WH face s=u^2+u | 10 | 4,6 | 12 | `76160*u**23` | 60 = 60 | `812048384/27` | True |
| N=10 g=const f=u^3+u | 10 | 3,0 | 9 | `-70*u**17/243` | 45 = 45 | `-686/387420489` | True |
| N=11 face s=u (Sage, K=Q(r), r^2=1755) | 11 | 2,3 | 6 | `(-208440375 r - 8732134125)/2 · u^12` | 33 = 33 | `-(31506893047058203125 r + 1319909452627426171875)/2` | True |
| N=11 face s=u^2+u (Sage) | 11 | 4,6 | 12 | `(-208440375 r - 8732134125)(u+1/2)u^12(u+1)^12` | 66 = 66 | same | True |

Theorem 2 controls (`check_d4.py`): three weighted `(4,5)` members (`beta = 0, gamma = alpha^2/8`; `beta = ±sqrt(-2 alpha^3)/2, gamma = 3 alpha^2/8`, `alpha = 3`) and their `s = u^2+u` reparametrizations: `J in C[u]\{0}`, `deg_u Res = dNw in {20, 40}`, leading coefficients `59049/524288`, `-7144929/262144`, all constant. Mutation controls M1-M6: see `receipt.txt` (`run_verify.py`, `controls.py`, `cascade.py 4`).
