# Result: the monomial-Jacobian chart target is JC2 on an explicit class; exact reformulation, calibrated search, residual

21 September 2026. Fable/Claude worker (Opus 5). **AUTHOR/EVIDENCE level;
not independently reviewed; no promotion.** Base `9f9e3e58`. Scripts:
`chart_ring.py`, `controls.py`, `keller_search.py`, `run_grid.py`,
`kummer_jet.py`; runs in `receipt.txt`.

Status in one line: the target is NOT proved and NOT refuted. What is new is
(1) an exact lemma showing that the target's `mu > 1` clause is vacuous, so
the target is literally unrestricted JC2 restricted to the class of Keller
maps with a smooth affine one-prime extension `A^2 u M` (and therefore no
bounded-degree search can find a member: MOH83-DEG100 / GGHV22-125);
(2) the exact finite-dimensional description of the chart ring and a
calibrated Groebner search confirming emptiness at small parameters, with
solver controls that are nonempty; (3) the `e`-jet structure of the chart
map along `M`, the `mu_e`-invariant descent, and the exact obstruction to
invariance; (4) the exact residual with its smallest open parameters.

Input correction received mid-task (main `8037da93`, Astra's
`research/route-A-20260921/SF-958d25f2-astra/03-cyclic-chart-source-guard.md`):
for `q > 1` the `mu_q`-cover `Y~ -> Y` of W14 A.2 is NOT globally etale; it
is branched along the retained line `x = 0` (`Omega = C[w,y]/(q w^{q-1}) dw`)
and, when `Y` is singular, at the quotient point. Nothing below uses global
etaleness: Lemma 1 is the bare substitution; Lemma 2.2 only uses the
smooth open `Y~_0 = A^2_{w,y} u M~_0` near the ONE central line, where the
cover is etale over the smooth `Y` along `M`; the chart identity
`Jac_(c,u)(x o theta, y o theta) = q u^{n-q-1}` is checked directly. W14's
wording "connected etale cover / source Euler on the cover" is not consumed.

Notation as in `01-target-and-bridge.md`: `theta(c,u) = (u^{-q}, u^n(c -
beta(1/u)))`, `n = q + e`, `O := O(Y(q,n,beta)) = {g in C[x,y] : g o theta
in C[c,u]}` (W14 (A.2.1)), `Pi = F o theta = (A,B)`, `Jac_(c,u)(A,B) := A_c
B_u - A_u B_c`.

## 1. Lemma 1 (the `mu > 1` clause is vacuous)

**Lemma 1.** Let `q >= 1`, `n >= 1`, `beta in w C[w]` be ARBITRARY (the
torsor may be trivial, the gcd condition may fail, `e = n - q` may be `<= 1`).
Let `Pi in C[c,u]^2` and suppose there is a polynomial map `F = (P,Q) in
C[x,y]^2` with `F o theta = Pi` (this is condition (R)). Then:

(a) `P, Q in O`, and `O` is a proper subring of `C[x,y]` with `x notin O`.

(b) `C[P,Q] != C[x,y]`; `F` is not an automorphism of `A^2`.

(c) `Jac_(c,u)(Pi) = q u^{n-q-1} (Jac_(x,y) F) o theta` (exact transport
identity; `controls.py` C4 verifies it on the classical and `F_e` controls).

(d) If moreover `Jac_(c,u)(Pi) = lambda u^{n-q-1}` with `lambda in C^*`,
then `F` is a Keller map (`Jac F = lambda/q`) that is not an automorphism;
hence `mu = [C(x,y):C(P,Q)] > 1` (a birational Keller map is an
automorphism: BGV Lemma 6.2 as recorded in the dossier; classical) and `F`
is a counterexample to unrestricted JC2.

Proof. (a) `g -> g o theta` (the substitution `x = u^{-q}`, `y = u^n(c -
beta(1/u))`) is an injective ring homomorphism `C[x,y] -> C[c,u,u^{-1}]`
(no branch choice is involved; `theta` is a polynomial map), so `O` is a
subring; `P o theta = Pi_1 in C[c,u]`
gives `P in O`; `x o theta = u^{-q} notin C[c,u]` gives `x notin O`.
(b) If `C[P,Q] = C[x,y]` then `x in C[P,Q] subset O`, contradicting (a).
(c) Chain rule with `Jac_(c,u)(x o theta, y o theta) = q u^{n-q-1}`
(`chart_ring.py` self-test, W14 A.3). (d) From (c) the Jacobian of `F` is
the constant `lambda/q`; (b) gives non-automorphism; the rest is the cited
classical fact. QED.

**Corollary 1 (exact form of the target).** For `e >= 2` and admissible
`(q,n,beta)`, the target theorem is equivalent to

    K(q,n,beta) := { (P,Q) Keller pair : P, Q in O(Y(q,n,beta)) } = EMPTY.

Every element of `K(q,n,beta)` is a JC2 counterexample; by MOH83-DEG100
(and GGHV22-125) no element has `max(deg P, deg Q) <= 100`. Since `P in O`
with `a = deg_y P` forces `deg_x P_j <= (n j + (a-j) d)/q <= n a/q` for
every `y^j`-coefficient `P_j` (Lemma 2), `deg P <= a (n+q)/q`, so any member
has `max(a,b) >= ceil(101 q/(2q+e))`. A search bounded in `(a,b)` below
these values is a calibration, never a discovery instrument.

**Corollary 2 (geometric scope; author level through W14 A.1--A.3).** Let
`F` be any Keller non-automorphism, `Y_F` its finite normalization, `M_j` a
missing prime with image `C_j`, index `e_j`. `X u M_j` is affine (BGV Cor.
11.4(2)) and sphere-like. If `X u M_j` is SMOOTH, then W14 A.1--A.3 applied
to it give `X u M_j = Y(q_j, q_j + e_j, beta_j)` with nontrivial torsor and
separated gcd condition, where `q_j = -v_{M_j}(x')` for a fibration
coordinate `x'`, and `P, Q in O(X u M_j)`. Hence

    target theorem  ==>  for every Keller non-automorphism every X u M_j is
    SINGULAR, i.e. (BGV 11.2(6),(7), dossier Section 10.1--10.2) carries
    exactly one cyclic quotient point on M_j, of order n_j > 1 dividing
    every pole order -v_{M_j}(x') of a polynomial coordinate x' with a pole
    along M_j, lying over a non-immersion point of M_j -> C_j.

In particular the target implies: no Keller non-automorphism has a
polynomial coordinate with a SIMPLE pole (`q_j = 1`) along a missing prime
(BGV 11.2(2): `q = 1` forces a line bundle, hence smoothness). Conversely,
if every `X u M_j` is singular for every Keller non-automorphism, the target
holds for all `(Pi, beta)` whose restriction `Pi(c,0)` is nonconstant
(then the chart valuation is a missing-prime valuation of `F` and
`Y(q,n,beta) = X u M_j`; the residue degree `f_j = deg(M_j -> C_j)` is
unrestricted). The contracted case `Pi(c,0) = const` gives a Keller
non-automorphism whose chart valuation is centred at a point of `Y_F` and is
covered by Corollary 1 only.

Consequence for the consumers: in the reviewed one-bad sector, W14 derives
`Y` smooth from the reviewed normalizer germs (`v = 1` at the unibranch
point, regularity over nodes and smooth points); hence that sector is
excluded IF AND ONLY IF `K(q, q+e, beta) = EMPTY` for its `(q, beta)`, i.e.
exactly the target. The same holds for the BP22 equality sector with
irreducible support and for the Route-A one-prime residue-one endpoint (there
smoothness is an additional hypothesis). Nothing below closes any of them.

## 2. Lemma 2 (exact finite description of the chart ring; the `(w,y)` model)

**Lemma 2.1 (regularity as a triangular linear system).** Write `P = sum_j
P_j(x) y^j`, `a = deg_y P`, `beta(w) = sum_{k=k_0}^{d} b_k w^k` with `b_{k_0}
b_d != 0`, `1 <= k_0 <= d <= n-1`. Then `P in O` iff for every `s >= 0`

    sum_{j >= s} C(j,s) P_j(w^q) (-beta(w))^{j-s} w^{-n j} in C[w^{-1}]     (R_s)

(this is W14 (A.4.1) with `pi_{jm}` replaced by the `x,y` data). The system
is triangular in `j` from the top: `(R_a)` is `q deg P_a <= n a`; `(R_s)`
involves `P_s, ..., P_a` and bounds `deg P_s <= (n s + (a-s) d)/q`. Hence
`V_a := O cap {deg_y <= a}` is a finite-dimensional space computed exactly by
`chart_ring.regular_subspace(q, n, beta, floor(n a/q), a)`; for `q = 1` the
condition is `deg_x [ (d/dy)^s P (x, phi(x)) ] <= n s` for all `s`, with the
central arc `phi(x) = -beta(x) x^{-n} in x^{-1} C[x^{-1}]`.

**Lemma 2.2 (two-chart model).** `Y(q,n,beta)~_0` (W14 A.2) is covered by
the two affine planes `A^2_{w,y}` and `A^2_{c,u}` glued along `w u = 1`,
`c = y w^n + beta(w)`. Put `G(w,y) := F(w^q, y)`. Then `G in C[w^q, y]^2`,
`Jac_(w,y) G = q kappa w^{q-1}`, and `Pi(c,u) = G(1/u, u^n(c - beta(1/u)))`.
For `q = 1`: `O = C[x,y] cap C[x^{-1}, z]` inside `C[x^{+-1}, y]`, where
`z := y x^n + beta(x)` is the polynomial giving the chart coordinate `c`; the
target for `q = 1` reads: there are no `A, B in C[c,u]` with `Jac_(c,u)(A,B)
= kappa u^{n-2}` such that `A(z, 1/x), B(z, 1/x) in C[x,y]`.

**Lemma 2.3 (valuative form).** `v := v_M` is the divisorial valuation at
infinity of `C(x,y)` with generic arc `y = -sum_k b_k x^{-(n-k)/q} + c
x^{-n/q}` (`c` transcendental); `v(x) = -q`, `v(y) = n - d > 0`,
`v(z) = 0` for `q = 1`. `O = {g : v(g) >= 0}`. The integers `q` (pole order
of the fibration coordinate) and `n = q + e` (from `K_Y = (e-1)M`) are
invariants of the pair `(X, v)`; `beta` depends on the coordinates, changing
by scaling under `x -> lambda x`, `y -> nu y`, and by trivial-torsor terms
`w^{>= n}` under `y -> y + p(x)`. With the monomial valuation `v_0(x^i y^j) = -q i + (n-d) j` one has
`v >= v_0`, so `v(P) >= 0` forces either `supp P subset {q i <= (n-d) j}`
(the lower-right boundary of the Newton polygon of `P` has slope `>= q/(n-d)
> 0` in the `(i,j)` plane) or `v_0(P) < 0` with the `v_0`-initial form of
`P` vanishing on the leading term `y = -b_d x^{-(n-d)/q}` of the arc (an
edge of slope `q/(n-d)`). Either way the pair has positive-slope Newton
data, the situation LANG91-EQ identifies with JC2 itself; this is
consistent with Corollary 1 and explains why no classical Newton-polygon
theorem excludes the class outright.

Exact checks (`controls.py`): the classical `(x, xy^2-y)` in the W14 swapped
frame `(q,n,beta) = (1,2,-w)` and the W14 controls `F_e = (g^2+y, g^{2e-1})`,
`g = x^{e+1}y + x`, on `Y(1,e+1,w)` for `e = 2,3,4` have both components in
`O`, chart Jacobians `-2cu-1`, `-3c^2u(3cu-2)`, `-5c^4u^2(4cu-3)`,
`-7c^6u^3(5cu-4)`: the monomial-Jacobian condition fails EXACTLY through the
interior factor `(2e-1)c^{2e-2}((e+1)cu-e)`, as required of a control.

## 3. Calibrated Groebner search (evidence only)

System: `P in V_a`, `Q in V_b` with `P(0,0) = Q(0,0) = 0`, `Jac_(x,y)(P,Q)
= 1` (`kappa` scaled into `P`); unknowns = coordinates in the exact bases;
reduced Groebner basis by `msolve -g 2` over `F_32003` (and `Q` for the
smallest cases); `[1]` = EMPTY. Exact results are in `receipt.txt`; summary:

- Solver controls (must be NONEMPTY): no regularity, `(a,b) = (1,1)`:
  NONEMPTY; regularity on `P` only or on `Q` only at `(2,1)` for
  `(q,n,beta) = (1,3,w)` and `(2,5,w^2)`: NONEMPTY (these contain `(y,-x)`).
- Target (`full`): EMPTY for every finished case: `(q,n,beta) = (1,3,w)`,
  `(1,3,w^2)`, `(1,3,w+3w^2)`, `(2,4,w)`, `(2,4,w^3)` (`e=2`); `(1,4,w)`,
  `(1,4,w^2)`, `(1,4,w^3)`, `(1,4,2w-w^3)`, `(2,5,w^2)`, `(2,5,w+w^2)`,
  `(3,6,w)` (`e=3`); `(a,b)` up to the bounds recorded in `receipt.txt`
  (cases that exceeded the 300 s bound are listed as TIMEOUT, not as empty).
- Degenerate calibrations: `e = 1` (`(1,2,-w)`, `(2,3,w)`) and trivial torsor
  `beta = 0` (`(1,3,0)`, `(2,5,0)`): EMPTY in every case, instantly. As
  Lemma 1 predicts, these sectors contain no automorphisms; the coordinator's
  expectation "solutions there are automorphisms" is corrected: `x notin O`
  in every frame, so no automorphism ever has both components in `O`.

Interpretation: consistent with Corollary 1 (all cases have `deg <= 100`),
and a positive check that the chart derivation (R), the transport identity
and the basis computation are mutually consistent. No universal statement is
inferred from these runs.

## 4. Structure along `M`: jets, invariance, descent

**Lemma 3 (`e`-jet of `Pi` along `u = 0`).** Let `Pi in C[c,u]^2` with
`Jac_(c,u) Pi = u^{e-1} g(c,u)`, `g(c,0) != 0`, and `Pi_0(c) := Pi(c,0)`
with `Pi_0' != 0`. Then there are `gamma_1, ..., gamma_{e-1} in C(c)`, with
poles only at the common zeros of the two components of `Pi_0'` (the
non-immersion parameters of the image curve), such that

    Pi(c,u) == Pi_0( c + sum_{k=1}^{e-1} gamma_k(c) u^k )   (mod u^e).

Proof. At a point `(c_0,0)` with `Pi_0'(c_0) != 0`, `g(c_0,0) != 0`: choose
target coordinates `(U,V)` near `Pi(c_0,0)` with `V = 0` the image of
`u = 0` and `U(Pi(c,0)) = c`. Then `V o Pi = u^k h(c,u)`, `h(c,0) != 0`, and
`Jac Pi = u^{k-1}(k h(c,0) + O(u))`, so `k = e`. With `c' := U o Pi`,
`u' := u h^{1/e}` (a local coordinate system: its Jacobian at `(c_0,0)` is
`h^{1/e} != 0`), `Pi = Psi(c', u'^e)` where `Psi` is the coordinate change
`(U,V) -> (Pi_1,Pi_2)`, and `Psi(c',0) = Pi_0(c')`, `c'(c,0) = c`. Reducing
mod `u'^e = u^e * unit` gives the congruence with locally analytic
`gamma_k`. The congruence is an identity of polynomials in `u` of degree
`< e` with coefficients in `C(c)` once the `gamma_k` are determined by the
recursion `gamma_k Pi_0' = Pi^{(k)} - [terms in gamma_{<k}]` (division by
whichever component of `Pi_0'` is nonzero), which produces a single rational
function regular wherever some component of `Pi_0'` is nonzero; it holds on
the dense set where the local normal form applies (`g(c,0) != 0`), hence
identically. QED. (`kummer_jet.py` verifies the recursion exactly on
`Psi(c+u+2u^2, u^3)`, on the `F_e` controls, and on a mutation with a
Jacobian zero of lower order, which fails at the predicted order.)

The lemma is a necessary condition only; the `F_e` controls satisfy it
trivially (`gamma_k = 0`). It is recorded because it is the exact local
input that any "Pi factors through `(c,u^e)`" argument must globalise.

**Lemma 4 (`mu_e`-invariant case).** If `Pi in C[c, u^e]^2`, i.e. `Pi =
Phi(c, u^e)` with `Phi in C[c,v]^2`, then `Phi` is a Keller map
(`Jac Phi = lambda/e`) and `Phi` is NOT an automorphism; `[C(c,v):C(Phi)] =
q mu / e`. Proof: `Jac_(c,u) Pi = e u^{e-1} (Jac Phi)(c,u^e)`; if `Phi` were
an automorphism, `Phi^{-1} o F = (c,u^e) o theta^{-1} = (y x^{n/q} +
beta(x^{1/q}), x^{-e/q})` would be polynomial, which it is not. QED.
So the invariant case does not close either: it produces a second Keller
non-automorphism (of smaller degree when `q < e`), not a contradiction, and
`Phi` need not lie in any `K(q',n',beta')`.

**Remark (invariance is not forced).** The local normal form of Lemma 3
gives, on a neighbourhood `N'` of the immersion locus of `u = 0`, a unique
analytic automorphism `tau` of order `e` fixing `u = 0` pointwise with
`Pi o tau = Pi` (uniqueness of the local deck transformation with a fixed
generator `zeta` makes the local ones agree on overlaps). `Pi` is of the
form `Psi(mu c + h(u), u^e)` (Keller `Psi`, `h in C[u]`) iff `tau` extends
to a polynomial automorphism of `A^2` (then, by the classical linearisation
of finite-order plane automorphisms, not registered here, `tau` is conjugate
to `(c,u) -> (c, zeta u)` with the conjugating map preserving `u = 0`, and
the Jacobian condition forces the triangular form). A polynomial `tau` is a
deck transformation of the generic cover `C(c,u)/C(A,B)`, which for a
non-Galois `F` need not exist. Hence the factorisation route of task item 3
has, as its exact first bridges, (a) the extension of `tau` across the
finitely many non-immersion parameters and (b) its algebraicity; nothing
here proves either. A
monomial-Jacobian map that is NOT of the form `Psi(mu c + h(u), u^e)` exists
outside the class: `Pi = (cu, (lambda/(e-1) + mu c^{e-1}) u^{e-1})` has
`Jac = lambda u^{e-1}` and contracts `u = 0`, which no Keller `Psi` can
produce; its `F` is not polynomial (`lambda x^{1-e}/(e-1)` term), so it is
not a member of `K`.

## 5. SCOPE

No member of any sector is excluded. Quantifier coverage: none removed; the
universal producer is identified exactly (Corollary 1) and its geometric
extent is made explicit (Corollary 2: it is the smooth-`X u M_j` part of
all of JC2, not only the one-bad sector). Lemma 1 applies to every
`(q, n, beta)` including degenerate ones.

## 6. CONSUMER

(i) The reviewed one-bad reduction + PLAN H_A: the sector is excluded iff
`K(q, q+e, beta) = EMPTY` for its data; the `mu > 1` and "Y normalization"
clauses can be dropped from the target statement (Lemma 1), which makes it
a pure two-polynomial statement. (ii) BP22 `I = Lambda = 1` equality sector
and `C_20260921_CA_TWO_TRACE_ENDPOINT`: same. (iii) Corollary 2 is a new
exact necessary condition for JC2 counterexamples IF the target is proved,
and conversely an exact route description: proving "every `X u M_j` is
singular" for all Keller non-automorphisms is equivalent to the
non-contracted part of the target. (iv) `docs/route-ledger.md` control: the
degenerate calibrations are not automorphism sectors.

## 7. MUTATION CONTROLS

1. Drop the Keller condition: `F_e` (regular, `Jac = u^{e-1} * interior
   factor`), classical `(x, xy^2-y)` (regular, `e = 1`, non-monomial
   Jacobian).
2. Drop regularity on one side: solver returns NONEMPTY (automorphisms).
3. `e = 1`, `beta = 0`: EMPTY (Lemma 1), not automorphism sectors.
4. Jet lemma mutation: Jacobian zero of order `e-2` fails the `e`-jet
   congruence at order `e-1` (`kummer_jet.py` (iii)).
5. Contracting monomial-Jacobian map outside the class (Section 4 Remark).

## 8. RESIDUAL

Exactly `K(q, q+e, beta) != EMPTY` for some admissible data, i.e. a Keller
pair `(P,Q)`, `a = deg_y P > b = deg_y Q >= 1` (WLOG after `GL_2`), with
(R_s) for all `s` for both `P` and `Q`, `e >= 2`, some `b_k != 0` with `1 <=
k <= n-1`, `gcd(q, {k-n : b_k != 0}) = 1`; `max(a,b) >= ceil(101 q/(2q+e))`
(MOH83-DEG100 through Lemma 2.1); in the one-bad sector additionally `mu =
2e`, `e >= 3`, and (source-Euler on a generic fibre `Z_lambda` of `P` in
`Y`, author level, from Riemann--Hurwitz for the finite map `Q: Z_lambda ->
A^1` of degree `mu` ramified exactly at the `a' = deg Pi_1(c,0)` points of
`Z_lambda cap M` with index `e`) `a'(e-1) = mu - 2 + 2g + r`, `r >= 1`, so
`a' >= 3` and `(e-1) | (2g + r)`, where `g` is the genus of `Z_lambda` and
`r >= 1` the number of punctures of the smooth affine curve `Z_lambda` (the
places at infinity of the plane curve `{P = lambda}` not filled by `M`);
in general `a'(e-1) >= mu - 1`. Two further exact facts (author level):
by W14 A.7 (`P_a^b = const Q_b^a`, `a, b >= 1`) `deg Pi_1(c,0) = a` iff
`deg Pi_2(c,0) = b` (both leading coefficients saturate `deg P_a = na/q`,
`deg Q_b = nb/q`, or neither); and in the one-bad sector the image curve has
degree `max(a',b') >= 2e-1` (tangent at the `A_{2e-2}` point, W14 (E3)), so
`max(a,b) >= mu - 1`. Smallest parameters not
excluded by anything recorded here: `(q,e) = (1,3)` with `a >= 21`; the
calibrated search finishes every `(a,b) <= (4,3)` for the twelve
`(q,n,beta)` listed in Section 3 except the `k_0 = 1` or `w^2` torsors
`(1,3,w)`, `(1,4,w)`, `(1,4,w^2)` at `b >= 2` with `a >= 3` or `4`
(300 s timeouts), plus `(5,1)` for `(1,3,w)`; all finished cases EMPTY.

## 9. NON-CLAIMS

No exclusion of any Keller member; no proof that `K(q,n,beta)` is empty for
any `(q,n,beta)` beyond the finite calibrated cases; no proof that `Pi`
factors through `(c,u^e)`; no proof that every `X u M_j` is singular; no
trace-regularity theorem; no JC2 statement. Lemma 1 is elementary and
exact; Corollary 2 depends on W14 A.1--A.3 (author level, BGV imports at the
reviewed Thm 11.2(5) scope plus Lemma 11.1 / Thm 11.2(1),(2),(3.c),(6),(7)
read in the primary PDF by the W14 worker, not by this worker).
