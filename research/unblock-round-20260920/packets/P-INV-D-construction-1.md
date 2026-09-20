# P-INV-D-construction-1 — Missing divisors as divisorial valuations at infinity

**Author route.** Executor slot for idea `INV-D-construction-1`, hostile-screen narrowing
of 20 September 2026 (`screen-INV-D-construction.md` §1). Notation from `00-framework.md`.
Repository `/home/ert/proj/jc2` read only; nothing in it was edited.

**Status.** PARTIAL.
- T1 (i), T2 (ii), Lemma J, Corollary T, Theorem D1, Corollary D2: **PROVED-HERE**.
- The `(v(x),v(y),w)` table, the residue-index semigroup `D` and the `(r,s)` compatibility
  table: **EXACT-COMPUTATION** (commands and full output pasted in §7).
- The exclusion of *all* depth-1 missing divisors: **OPEN**. Only `v_j(g) = 0` and
  `v_j(g) < 0` are excluded here; `v_j(g) > 0` with `q >= 2` survives. §8 gives the exact
  first unsupported step.

**What is new.**
1. `v_j(P) = v_j(Q) = 0` for every missing divisor is written out with the Chau input
   isolated, and the ratio `deg(Q|_{E_j}) : deg(P|_{E_j}) = s : r` is recorded as an
   exact control, *uniform in j*.
2. **Lemma J**: `v_j(dx ^ dy) = e_j - 1` for every missing divisor of a Keller pair
   (`e_j` = ramification index of `pi: Y -> T` along `E_j`). This is new here — greps
   `key polynomial`, `valuation at infinity`, `Favre`, `Jonsson`, `log discrepancy`
   return 0 hits in `docs/route-ledger.md` and `docs/proof-graph.yaml`, and the single
   `ramification divisor` hit (`proof-graph.yaml:8294`) is a different object.
3. The monomial (toric) exclusion is upgraded from "both weights negative is impossible"
   to the full trichotomy, with the **exact equation** `v_j(x) + v_j(y) = e_j >= 1` for
   any missing divisor that is monomial in some polynomial coordinate system.
4. **Theorem D1**: for a depth-1 valuation at infinity with key polynomial `g = y^q - c x^p`
   the set of `(v(x), v(y), w)` admitting a nonconstant `f` with `v(f) = 0` is exactly
   `{ (-lam q, -lam p, w) : lam > 0, w <= 0 }`, i.e. exactly `v(g) >= 0`.
   **Corollary D2**: `v(g) = 0` is impossible for a missing divisor of a Keller pair,
   because there `R_v = C[g]` and `P, Q in C[g]` force `J(P,Q) = 0`.
   So a depth-1 missing divisor has `v_j(g) > 0` strictly: `E_j` lies over the branch
   at infinity cut out by the key polynomial.
5. The residue field of such a `v` is computed: `kappa(v) = C(eta)` and `res(f)` is a
   *polynomial* in `eta`, so `deg(P|_{E_j})` and `deg(Q|_{E_j})` are forced into an
   explicit numerical semigroup `D/e` (for `W' = 1`, `D = <p,q>`).

**What it does NOT claim.**
- It does not close JC2, does not exclude any `mu`, and produces no candidate pair.
- It is not a detector: no quantity here vanishes iff `F` is an automorphism.
- Nothing here excludes depth-`>= 2` valuations, nor depth-1 with `q >= 2` and `v(g) > 0`.
- The `(r,s)` table is a *small-`m`* constraint only: every `D/e` computed has `gcd = 1`,
  hence contains all large integers.
- `deg(P|_{E_j}) = f_j m'_i r` is a degree on the **normalization** of `E_j` (equivalently
  the degree of the rational map `P|_{E_j}: E_j --> P^1`); it is not `deg P = Kr`.
- `mu = [L:K]` is a field degree throughout, never a polynomial degree.
- **No bounded-degree Keller search was run, and none would be informative**: see §8.

**Respected blocked inference** (`docs/proof-graph.yaml:9013-9016, as of this run`), quoted verbatim:

> `id: inequality_z_e_z_1_applies_divisors` / `status: BLOCKED-INFERENCE` /
> `reason: 'The inequality a_Z>=e_Z+1 applies to divisors dominating the generic target
> line at infinity. It is not asserted for affine dicritical boundary divisors.'`

Nothing below asserts `a_Z >= e_Z + 1` for the `E_j`. Lemma J is an *equality*
`v_j(dx ^ dy) = e_j - 1` proved from `K_Y = pi^* K_T + R` on the normal surface `Y`,
about the log-canonical order of `dx ^ dy` along `E_j`, not about `a_Z` versus `e_Z + 1`
for a divisor dominating the target line at infinity. The two statements are about
different divisors and are not combined anywhere in this packet.

---

## 1. Standing data and quantifiers

Fix a Keller pair `P, Q in B = C[x,y]` over `C`, `J(P,Q) = 1`, `A = C[P,Q]`,
`K = Frac A`, `L = Frac B = C(x,y)`, `mu = [L:K] < infinity`, `Cbar` the integral
closure of `A` in `L`, `Y = Spec Cbar`, `pi: Y -> T = Spec A` the induced finite map.
`deg P = K r`, `deg Q = K s`, `gcd(r,s) = 1`. Assume `mu >= 2` (otherwise `F` is an
automorphism and every statement below is vacuous).

Classical inputs used, with the place each one enters named:

- **(Z)** Zariski Main Theorem: `F` is quasi-finite (it is etale), `B` is normal, so
  `F` factors as `X = Spec B --(open immersion)--> Y --(finite)--> T`.
  Used in T1 only. *Keller input: etaleness, to get quasi-finiteness.*
- **(N)** Noether finiteness: `A` is a polynomial ring (`P,Q` algebraically independent
  because `J != 0`), `L/K` is finite separable (char 0), hence `Cbar` is a finite
  `A`-module and `Y` is a normal affine surface. Used in T1.
- **(JEL)** Jelonek 1993 `[JEL93-T15]`: every component `h_i` of the nonproper set
  `S_F` is a polynomial curve, `h_i^nu = A^1`. Used in T2.
- **(CHAU)** Chau 2004 `[CHAU04-T1]`, quoted from
  `docs/literature-statements.yaml` entry `CHAU04-T1`, line 38 ff., `status: QUOTED-CHECKED`:
  *"If `A_f` is non-empty then every irreducible component of `A_f` is parameterized by
  `xi -> (A xi^{md} + lower, B xi^{me} + lower)` for some `m in N`"*, under
  `J(P,Q) = const != 0`, `gcd(d,e) = 1`. In our notation `(d,e) = (r,s)` and
  `m = m'_i >= 1`. Used in T2 **and nowhere else**. *Keller input: constancy of `J`.*
  Caveat recorded in the registry and inherited here: Chau states this in a frame with
  `deg = deg_y`, and notes the conclusion is coordinate-free; the frame change must be
  carried explicitly if the monomial leading form is wanted. We use only the two
  *degrees* `m'_i r`, `m'_i s`, which are among the invariant data.
- **(H)** Codimension-1 Hurwitz for a finite separable morphism of normal varieties:
  `K_Y = pi^* K_T + R`, `R = sum_D (e_D - 1) D`. Used in Lemma J.
  *Keller input: `J = 1`, so `dP ^ dQ = dx ^ dy` exactly.*

Everything is over `C`; "curve" means reduced irreducible 1-dimensional.

---

## 2. Theorem T1 — the missing divisors and the shape of `Cbar`

> **Theorem T1.** Let `mu >= 2`. Then
> (a) `Cbar subseteq B` as subrings of `L`, and the inclusion is strict;
> (b) `Y \ Spec B` is a nonempty finite union of prime divisors `E_1, ..., E_nu` of `Y`
>     (`nu >= 1`), each of which is a curve;
> (c) each local ring `R_j := O_{Y, eta_j}` at the generic point `eta_j` of `E_j` is a
>     DVR of `L`; write `v_j := ord_{E_j}` for its normalized valuation;
> (d) **no `v_j` has a center on `X = A^2`**: for each `j` there is `f in B` with
>     `v_j(f) < 0`. (In this sense every `v_j` is a divisorial valuation *at infinity*.)
> (e) `Cbar = { f in B : v_j(f) >= 0 for j = 1, ..., nu }`.

**Status: PROVED-HERE.**

**Proof.**

*(a)* By (Z) the open immersion `j: Spec B -> Y` identifies `Spec B` with a dense open
subscheme of the integral scheme `Y`, and restriction of global sections is the injection
`Cbar = O_Y(Y) -> O_Y(Spec B) = B`. Both are subrings of `L` and the injection is the
identity on `L`, so `Cbar subseteq B`. Strictness: if `Cbar = B` then `Spec B -> Y` is an
open immersion between affine schemes with the same coordinate ring, hence an isomorphism,
so `F = pi` is finite; a finite etale map onto the simply connected `T = A^2` is an
isomorphism, giving `mu = 1`, contradiction. (Note the direction: `Cbar subseteq B`.
The set in (e) is an intersection *inside* `B`; it is not a growth condition producing a
ring larger than `B`.)

*(b)* `Y \ Spec B` is closed and nonempty by (a). Let `Z` be an irreducible component,
and suppose `codim_Y Z = 2`, i.e. `Z = {y}` for a closed point `y`. Choose an affine open
`W = Spec R subseteq Y` containing `y` with `W cap (Y \ Spec B) = {y}`; `R` is a normal
noetherian domain of dimension 2 and `y` corresponds to a maximal ideal `m`. Then
`W \ {y} subseteq Spec B`. `Y` is affine, hence separated, so the intersection of the two
affine opens `W` and `Spec B` is affine; that intersection is exactly `W \ {y}`. But a
normal noetherian domain of dimension 2 satisfies Serre's `S_2`, so `depth_m R >= 2` and
Hartogs gives `O_W(W \ {y}) = R`. An affine scheme is determined by its ring, so
`W \ {y} = Spec R = W`, contradicting `y in W`. Hence every component of `Y \ Spec B`
has codimension 1; there are finitely many because `Y` is noetherian. Each is a curve
since `dim Y = 2`.

*(c)* `Cbar` is integrally closed in `L = Frac Cbar` (Frac `Cbar = L`: for `l in L`,
`l` is algebraic over `K`, so `a l` is integral over `A` for some `a in A \ {0}`, whence
`l = (al)/a in Frac Cbar`). So `Y` is normal, and the local ring at a codimension-1 point
is a 1-dimensional normal noetherian local domain, i.e. a DVR with fraction field `L`.

*(d)* Suppose `v_j(f) >= 0` for all `f in B`, i.e. `B subseteq R_j`. Since `Y` is affine,
the ring map `Cbar -> R_j` gives a morphism `phi: Spec R_j -> Y` sending the closed point
to `eta_j`. The factorization `Cbar subseteq B subseteq R_j` shows `phi` factors through
`Spec B ⊆ Y`, so `eta_j in Spec B` — contradicting `eta_j in Y \ Spec B`. Hence some
`f in B` has `v_j(f) < 0`.

*(e)* `Cbar` is a normal noetherian domain, so `Cbar = intersection over height-1 primes
q of Cbar of (Cbar)_q`, i.e. `Cbar = intersection over codimension-1 points xi of Y of
O_{Y,xi}`. The codimension-1 points of `Y` are those lying in the open `Spec B` together
with `eta_1, ..., eta_nu` (by (b)); for `xi in Spec B` one has `O_{Y,xi} = B_xi` because
`Spec B -> Y` is an open immersion. Since `B` is normal, `intersection over codim-1 points
xi of Spec B of B_xi = B`. Therefore
`Cbar = B cap R_1 cap ... cap R_nu = { f in B : v_j(f) >= 0 for all j }`. ∎

---

## 3. Theorem T2 — every missing divisor is a common dicritical, with ratio `s : r`

> **Theorem T2.** Let `mu >= 2`, `E_j` a missing divisor, `h_i := pi(E_j)` its image
> component of `S_F`, `f_j := deg(E_j -> h_i)`, `m'_i >= 1` Chau's integer for `h_i`.
> Then
> (a) `v_j(P) = v_j(Q) = 0` for every `j = 1, ..., nu`;
> (b) `P|_{E_j}` and `Q|_{E_j}` are **nonconstant**; writing `nu_j: A^1 -> E_j` for the
>     normalization (JEL: `E_j` is a rational affine curve), `P ∘ nu_j` and `Q ∘ nu_j` are
>     polynomials in one variable with
>         `deg(P|_{E_j}) = f_j m'_i r`,   `deg(Q|_{E_j}) = f_j m'_i s`;
> (c) hence for **every** `j`, `deg(Q|_{E_j}) : deg(P|_{E_j}) = s : r`, the same ratio.

**Status: PROVED-HERE**, conditional on the imported statements (JEL) and (CHAU) at the
scope quoted in §1.

**Proof.**

*(a), `>= 0`.* `P, Q in A subseteq Cbar = O_Y(Y)`, so `P` and `Q` are regular at `eta_j`:
`v_j(P) >= 0`, `v_j(Q) >= 0`. (This half uses no Keller input beyond the existence of
`Cbar`.)

*(b).* `pi` is finite, so it contracts no curve; `pi(E_j)` is a curve, a component `h_i`
of the nonproper set `S_F` (this is the definition of the missing divisors in the
framework §1, with `e_j, f_j` the ramification index and residue degree). `E_j -> h_i` is
finite and surjective of degree `f_j >= 1`.

By (JEL), `h_i^nu = A^1`; by (CHAU), a normalizing parametrization is
`xi |-> (a xi^{m'_i r} + lower, b xi^{m'_i s} + lower)` with `a, b != 0` and `m'_i >= 1`.
On `T = Spec C[P,Q]` the function `P` is the first coordinate, so

    P|_{h_i^nu}(xi) = a xi^{m'_i r} + (lower order),      deg = m'_i r,
    Q|_{h_i^nu}(xi) = b xi^{m'_i s} + (lower order),      deg = m'_i s.

Since `r >= 1` and `m'_i >= 1` we get `m'_i r >= 1`, so `P|_{h_i}` is **nonconstant**;
likewise `Q|_{h_i}` (`s >= 1`). This is the only place Chau enters, and it enters exactly
as the inequality `m'_i r >= 1`.

The finite surjection `E_j -> h_i` induces a finite surjection of normalizations
`A^1 = E_j^nu -> h_i^nu = A^1` of the same degree `f_j` (normalization is functorial for
finite dominant maps of curves, and the degree is the degree of the induced field
extension, unchanged by normalization). A finite surjective map `A^1 -> A^1` of degree
`f_j` is a polynomial of degree `f_j`. Hence `P ∘ nu_j = (P|_{h_i^nu}) ∘ (E_j^nu -> h_i^nu)`
is a polynomial of degree `m'_i r · f_j`, and likewise for `Q`. Both are nonconstant.

*(a), `= 0`.* `v_j(P) > 0` would mean `P in m_{eta_j}`, i.e. `P` vanishes identically on
`E_j`, contradicting (b). So `v_j(P) = 0`, and the same for `Q`.

*(c).* Divide the two degrees in (b): `f_j m'_i` cancels. ∎

**Remarks (what T2 is and is not).**
- T2(a) says every `E_j` is a **common dicritical divisor** of the pencils `P = c` and
  `Q = c'`: it is not contracted by either. T2(c) says the two dicritical degrees are
  locked in the ratio `s : r` *simultaneously for all `j`*, with the same `r, s` that are
  read off `deg P` and `deg Q`. That uniformity is the reusable exact control.
- The conclusion `v_j(P) = 0` only needs `P|_{E_j} != 0`; Chau gives the stronger
  nonconstancy, which is what (b) and (c) need. Both are recorded because the weaker one
  survives without Chau's degree statement and the stronger one does not (§6, mutation).
- `deg(P|_{E_j})` is a degree on `E_j^nu`, equivalently the degree of the rational map
  `P|_{E_j} : E_j --> P^1`. It is unrelated to `deg P = K r` as a polynomial on `A^2`.

---

## 4. Lemma J and the monomial (toric) corollary

> **Lemma J.** For a Keller pair and every missing divisor `E_j`,
>     `v_j(dx ^ dy) = e_j - 1 >= 0`,
> where `e_j >= 1` is the ramification index of `pi: Y -> T` along `E_j` and
> `v_j(dx ^ dy)` means the order along `E_j` of the rational 2-form `dx ^ dy` on the
> normal surface `Y` (well defined in codimension 1).

**Status: PROVED-HERE.**

**Proof.** `pi: Y -> T` is finite and separable (char 0) between normal varieties, so in
codimension 1, `K_Y = pi^* K_T + R` with `R = sum_D (e_D - 1) D` over prime divisors `D`
of `Y`, `e_D` the ramification index of `pi` at `D`. On `T = A^2` the 2-form
`omega_T = dP ^ dQ` trivializes `K_T`, so `div_Y(pi^* omega_T) = R`. Keller gives
`dP ^ dQ = J(P,Q) · dx ^ dy = dx ^ dy` identically on `L`, so `pi^* omega_T = dx ^ dy` as
rational 2-forms on `Y`. Taking the order along `E_j`:
`v_j(dx ^ dy) = mult_{E_j}(R) = e_j - 1`. ∎

*Non-Keller form.* Without `J = const` the same computation gives
`v_j(dx ^ dy) = e_j - 1 - v_j(J)`; this is the version checked on the control `F_2`
in §6 (`0 = 1 - 1 - 0`).

> **Corollary T (monomial/toric exclusion).** Let `E_j` be a missing divisor of a Keller
> pair and suppose that in **some** polynomial coordinate system `(x', y')` on `A^2`
> (i.e. after a polynomial automorphism of `A^2`) the valuation `v_j` is **monomial**:
> `v_j(sum c_{ab} x'^a y'^b) = min_{c_{ab} != 0} (A a + B b)` with `A = v_j(x')`,
> `B = v_j(y')`. Then:
> (T1) `A >= 0` and `B >= 0` is impossible;
> (T2) `A <= 0` and `B <= 0` with `(A,B) != (0,0)` is impossible;
>      in particular **no `E_j` is monomial in any fixed coordinate system with both
>      weights negative**;
> (T3) consequently exactly one of `A, B` is negative, and
>      `A + B = e_j >= 1` exactly (Lemma J), with the independent lower bound
>      `A + B >= 1` from the graded-Jacobian argument below.

**Status: PROVED-HERE.** (The statement is automorphism-invariant: if `phi` is a
polynomial automorphism then `(P ∘ phi, Q ∘ phi)` is again Keller with the same `J`, and
`v_j ∘ phi^*` is again `ord` of a missing divisor of the transported pair.)

**Proof.**

*(T1).* If `A, B >= 0` then `v_j(f) >= 0` for every `f in C[x', y'] = B`, so `v_j` has a
center on `A^2`, contradicting Theorem T1(d).

*(T2), case `A < 0` and `B < 0`.* Put `a = -A > 0`, `b = -B > 0`. For a nonconstant
`f`, the `(a,b)`-weighted top part `f^{top} = sum_{a alpha + b beta = D} c_{alpha beta}
x'^alpha y'^beta` with `D = deg_{a,b} f` is a nonzero polynomial (a nonempty sum of
**distinct** monomials with nonzero coefficients — no cancellation is possible), and
`D >= min(a,b) > 0` because `f` has a monomial with `(alpha,beta) != (0,0)`. Hence
`v_j(f) = -D < 0`. Applying this to `f = P` (nonconstant, since `J(P,Q) = 1 != 0` forces
both `P` and `Q` nonconstant) contradicts `v_j(P) >= 0`, which is Theorem T2(a) — in fact
only the trivial half `P in Cbar` is used.

*(T2), case exactly one weight `0`.* Say `B = 0`, `A = -a < 0` (the case `A = 0` is
symmetric). Then `v_j(f) = -a · deg_{x'}(f)`, so `{ f in B : v_j(f) >= 0 } = C[y']`.
By Theorem T2(a) both `P` and `Q` lie in this set, i.e. `P, Q in C[y']`, hence
`J(P,Q) = 0`, contradicting `J = 1`. **This second argument is genuinely necessary**: the
one-line degree argument of the previous case is FALSE here, as the script output in §7
records explicitly (`v_{(0,-1)}(x^3) = 0` for the nonconstant `x^3`). The inventor's
corollary as originally phrased covers only the strict case; the boundary case needed the
Jacobian.

*(T3), the bound `A + B >= 1` without Lemma J.* Assume `A < 0 < B` (the other mixed case
is symmetric) and `gcd(|A|,|B|) = 1` (true for `v_j = ord_{E_j}`, whose value group is
`Z`). Grade `C[x',y']` by `w(x'^alpha y'^beta) = A alpha + B beta`, so
`v_j = min` of `w` on the support. For weight-homogeneous `f, g` of weights `u, t`,
`J(f,g)` is weight-homogeneous of weight `u + t - A - B` (or zero), because `w(∂_{x'} h)
= w(h) - A` and `w(∂_{y'} h) = w(h) - B` on monomials. By Theorem T2(a),
`v_j(P) = v_j(Q) = 0`; let `in P`, `in Q` be the weight-`0` parts. A monomial of weight
`0` satisfies `A alpha + B beta = 0`, so `(alpha, beta) = t (|B|, |A|)`, `t >= 0`; hence
`in P` and `in Q` both lie in `C[ x'^{|B|} y'^{|A|} ]` and are algebraically dependent, so
`J(in P, in Q) = 0`. Collecting `J(P,Q) = sum_{u,t} J(P_u, Q_t)` by weight, the weight
`-A-B` component is exactly `J(in P, in Q) = 0`, so every monomial of `J(P,Q)` has weight
`>= -A-B+1` (the value group is `Z`). But `J(P,Q) = 1` has weight `0`. Therefore
`-A-B+1 <= 0`, i.e. `A + B >= 1`.

*(T3), the exact value.* Let `(A,B)` be primitive (`gcd(|A|,|B|) = 1`) and let `v_j` be
the corresponding monomial valuation. On the toric surface containing the ray `(A,B)`,
`div(dx'/x' ^ dy'/y') = - sum_rho D_rho`, hence
`div(dx' ^ dy') = sum_rho (<u_rho,(1,1)> - 1) D_rho` and `v_j(dx' ^ dy') = A + B - 1`.
Since `dx' ^ dy' = dx ^ dy` up to a nonzero constant (a polynomial automorphism of `A^2`
has constant Jacobian), Lemma J gives `A + B - 1 = e_j - 1`, i.e. `A + B = e_j >= 1`.
∎

**Toric formula cross-checks** (pasted in §7): `P^2`, line at infinity, `(A,B)=(-1,-1)`,
`div(dx^dy) = -3 L_inf`, formula gives `-3`; blow-up of the origin, `(A,B)=(1,1)`,
`div(dx^dy) = E`, formula gives `1`.

**What Corollary T does NOT exclude** (stated honestly, since nobody was proposing toric
`E_j`):
- it does not exclude a monomial `v_j` with mixed signs. `A < 0 < B` with `A + B = e_j`
  is *consistent* with everything proved here, e.g. `(A,B) = (-1,2)`, `e_j = 1`;
- it does not exclude a `v_j` that is monomial only after a **non-polynomial** (formal,
  analytic or birational) change of variable — the corollary is about polynomial
  coordinate systems on `A^2`;
- it does not exclude any depth-`>= 1` valuation (§5 treats depth 1 separately);
- it says nothing about `mu`, about `k = #components(S_F)`, or about the passport;
- the class excluded is small, and its exclusion is not evidence about JC2.

---

## 5. Depth-1 valuations with key polynomial `g = y^q - c x^p`

### 5.1 Setup and the shape of the data

Fix integers `p, q >= 1` with `gcd(p,q) = 1`, and `c in C^*`. Rescaling
`(x,y) -> (nu x, mu y)` puts `c = 1`, so we take `g = y^q - x^p` in all computations.
Let `v_0` be the monomial valuation with `v_0(x) = a`, `v_0(y) = b`. For `g` to be a
*key polynomial* over `v_0` (i.e. for `v(g)` to be raisable above `v_0(g)`) one needs the
two terms of `g` to have equal `v_0`-value:

    q b = p a ,   hence   (a, b) = (-lam q, -lam p)  for a unique lam in Q.

`p, q >= 1` forces `a` and `b` to have the **same sign**. If `lam < 0` then `a, b > 0` and
also `v(g) > v_0(g) > 0`, so `v >= 0` on all of `B` and `v` is centered on `A^2`, excluded
by T1(d). Hence for a valuation at infinity

    **lam > 0,  v(x) = -lam q < 0,  v(y) = -lam p < 0.**

Write `W := v(g)`, so the task's parameter is `w = -W`. The key-polynomial condition is
`W > v_0(g) = -lam p q`. Every `f in C[x,y]` has a unique `g`-expansion
`f = sum_{k >= 0} f_k g^k` with `deg_y f_k < q` (`g` is monic in `y` of degree `q`), and

    v(f) = min_{k : f_k != 0} ( v_0(f_k) + k W ) = min_k ( -lam n_k + k W ),
    n_k := max_{x^alpha y^beta in supp f_k} ( q alpha + p beta )  >= 0.

That this is a valuation is the standard key-polynomial (MacLane/Vaquié) statement;
it is re-verified numerically in §7 (Control A: 0 multiplicativity failures and 0
ultrametric failures over 11 parameter sets).

### 5.2 Theorem D1 — the exact admissible set

> **Theorem D1.** With the notation above (`lam > 0`, `W > -lam p q`), there exists a
> **nonconstant** `f in C[x,y]` with `v(f) = 0` **if and only if** `W >= 0`, i.e. iff
> `w <= 0`. Explicitly, the exact set is
>
>     { ( v(x), v(y), w ) } = { ( -lam q, -lam p, w ) : lam in Q_{>0}, w in Q, w <= 0 },
>
> with `gcd(p,q) = 1`, `p, q >= 1`. (The key-polynomial condition `w < lam p q` is then
> automatic.)

**Status: PROVED-HERE** (and EXACT-COMPUTATION for the table in §7).

**Proof.** `v(f) = 0` means: `-lam n_k + k W >= 0` for every `k` with `f_k != 0`, with
equality for at least one such `k`.

*`W < 0`.* For `k = 0`: `-lam n_0 >= 0` with `lam > 0, n_0 >= 0` forces `n_0 = 0`, i.e.
`f_0 in C`. For `k >= 1`: `-lam n_k + k W <= k W < 0`, so no such `k` may occur, i.e.
`f_k = 0` for all `k >= 1`. Hence `f = f_0 in C` is constant. No nonconstant `f` exists.

*`W = 0`.* The condition reads `-lam n_k >= 0` for all `k`, i.e. `n_k = 0` for all `k`,
i.e. every `f_k` is a constant: `f in C[g]`. Conversely every nonconstant element of
`C[g]` has `v = 0`. So nonconstant `f` exist, and
    `{ f : v(f) >= 0 } = C[g]` exactly.

*`W > 0`.* `f = 1 + g` has `v(f) = min(0, W) = 0` and is nonconstant. ∎

> **Corollary D2.** If `E_j` is a missing divisor of a Keller pair and `v_j` is depth-1
> with key polynomial `g = y^q - c x^p` as above, then `v_j(g) > 0` **strictly**.

**Status: PROVED-HERE.** By T2(a), `v_j(P) = v_j(Q) = 0` and `P, Q` are nonconstant, so
`W >= 0` by D1. If `W = 0` then, by the `W = 0` case of the proof,
`{ f : v_j(f) >= 0 } = C[g]`, so `P, Q in C[g]` are algebraically dependent and
`J(P,Q) = 0`, contradicting `J = 1`. Hence `W > 0`. ∎

Geometrically: the missing divisor lies over the branch at infinity determined by the key
polynomial; `g` is a *positive*-valuation element, not a pole.

### 5.3 The residue field and the residue degrees

Assume `W > 0`. Put `d = gcd(lam, W)` (after clearing denominators so that `lam, W in Z`),
`lam = d lam'`, `W = d W'`, `gcd(lam', W') = 1`.

> **Proposition D3.** (a) A term `f_k g^k` contributes to the residue of an element of
> value `0` iff `lam n_k = k W`, i.e. iff `k = lam' t` and `n_k = W' t` for some integer
> `t >= 0`.
> (b) For such a `k`, the `v_0`-initial form of `f_k` is a **single** monomial
> `x^{alpha_t} y^{beta_t}` determined by `q alpha_t + p beta_t = W' t`, `0 <= beta_t < q`,
> `alpha_t >= 0`. Such a monomial exists iff
>
>     t in D := { t >= 0 : W' t >= p · ( (p^{-1} W' t) mod q ) } ,
>
> a numerical semigroup; for `W' = 1`, `D = <p, q>`, the semigroup generated by `p, q`.
> (c) `kappa(v) = C(eta)` for a single `eta`, and with `e := gcd(D \ {0})` the residue of
> any `f` with `v(f) = 0` is a **polynomial** in `eta` whose degree lies in `D/e`.
> (d) Therefore, for a depth-1 missing divisor of a Keller pair, with `m := f_j m'_i >= 1`,
>
>     r m in D/e   and   s m in D/e .

**Status: PROVED-HERE** for (a), (b), (d); (c) is PROVED-HERE for the statement
`kappa(v) = C(eta)` and `res(f) in C[eta]`, see the argument below.

**Proof.** (a) is immediate from `v(f) = min_k(-lam n_k + kW)`: a term contributes to the
residue iff its value equals `0`. `lam n_k = k W` with `gcd(lam',W') = 1` gives
`lam' | k`, `k = lam' t`, `n_k = W' t`.

(b) `n_k` is the max of `q alpha + p beta` over the support of `f_k`, and
`deg_y f_k < q` forces `0 <= beta < q`. Given `n = W' t`, `p beta ≡ n (mod q)` has the
unique solution `beta = (p^{-1} n) mod q` in `[0,q)`, and then
`alpha = (n - p beta)/q` must be `>= 0`. So the extremal monomial is unique and exists iff
`W' t >= p beta`, which is the definition of `D`. `D` is closed under addition because the
product of two value-`0` elements has value `0` and index `t + t'`.

(c) Set `zeta_t :=` class in `kappa(v)` of `x^{alpha_t} y^{beta_t} g^{lam' t}` for `t in D`.
Two value-`0` elements with the same index differ by a value-`0` monomial of `C[x,y]`;
a monomial `x^alpha y^beta` has `v = 0` iff `q alpha + p beta = 0` iff
`(alpha,beta) = t(p,-q)`, and `c x^p / y^q = 1 - g/y^q` with
`v(g/y^q) = W + lam p q > 0`, so its residue is the **constant** `c^{-t}`. Hence
`zeta_t zeta_{t'} = const · zeta_{t+t'}`, and `res(f) = sum_{t in D} c_t zeta_t` for every
`f` of value `0`. Since every element of `kappa(v)` is a ratio of residues of value-`0`
elements, `kappa(v) = C( zeta_t : t in D )`. The relations `zeta_t^{t'} = const ·
zeta_{t'}^{t}` and rationality of `kappa(v)` (trdeg 1, and `kappa(v) = C(E_j)` with `E_j`
rational by JEL) give a single `eta` with `zeta_t = const · eta^{t/e}`, `e = gcd(D\{0})`.
So residues are polynomials in `eta` of degree in `D/e`.

(d) `deg(P|_{E_j})` is the degree of the rational function `res(P) in C(E_j) = kappa(v)`,
i.e. its degree as a map to `P^1`; for a polynomial in `eta` that is `deg_eta`. By T2(b)
this equals `f_j m'_i r`, and similarly for `Q` with `s`. ∎

**Honest reading.** Each `D/e` computed in §7 is a numerical semigroup with `gcd = 1`, so
it contains all sufficiently large integers. (d) is therefore a constraint on **small**
`m = f_j m'_i` only, and never excludes an `(r,s)` outright in the range computed. It is
an exact control, not an exclusion.

### 5.4 The case `q = 1` is completely settled

If `q = 1` then `g = y - c x^p` and `y' := y - c x^p` is a **polynomial automorphism** of
`A^2` (a triangular shear, Jacobian 1). In the coordinates `(x, y')` the valuation `v` is
*monomial*, with `A = v(x) = -lam`, `B = v(y') = W`. Corollary T(T3) then gives exactly

    W = v_j(g) = e_j + lam >= lam + 1  ,   with  gcd(lam, W) = 1.

**Status: PROVED-HERE.** So for `q = 1` the depth-1 data is pinned to a one-parameter
family by `e_j`, and Corollary D2 (`W > 0`) is recovered and sharpened. This is also the
only case in which `v(dx ^ dy)` is known here; see §8.

---

## 6. Controls

All commands were run in
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/`
with `python3` and `sympy 1.14.0`. Full outputs are in §7.

**Positive control 1 — identity and shear.** `J(x,y) = 1`, `J(x, y + x^5) = 1`, `mu = 1`,
`Cbar = A = B`, no missing divisor. T1(e) reads `B = B` (empty intersection), T2 and
Corollary T are vacuous, and *every* divisorial valuation at infinity is admissible
because there is nothing for it to be `ord_{E_j}` of. PASS (the theorems say nothing,
as they must).

**Positive control 2 — `(x, y^2)`, finite, non-etale.** `A = C[x, y^2]`; `C[x,y]` is
integrally closed and finite over `A` with basis `1, y`, so `Cbar = B`, `Spec B = Y`,
`nu = 0`. T1(e) reads `B = B`. PASS.

**Negative control — `F_2 = (x, x y^2 + y)`, quasi-finite, NOT Keller.**
`J = 1 + 2xy`. `z := xy` satisfies `z^2 + z - uv = 0` with `(u,v) = (P,Q)` (verified
symbolically: the expression is `0`), so `Cbar = C[u,v,z]/(z^2+z-uv) = A + A z`, finite
over `A`, `Frac = C(x,y)` (`y = z/u`), and `Y` is **smooth** (the script solves
`F = F_u = F_v = F_z = 0` and gets the empty set), hence normal, hence the integral
closure. `mu = 2`. An exact rational chart along `E = {u = 0, z = -1}` is

    (x, y) = ( w(w-1)/v , v/w ) ,      v_E = ord_w ,

verified by `xy - z = 0` and `xy^2 + y - v = 0`. It gives

    v_E(x) = +1 ,  v_E(y) = -1 ,  v_E(xy) = 0 ,  v_E(xy^2+y) = 0 ,  v_E(J) = 0 .

So `v_E(P) = v_E(x) = 1 > 0` and `P|_E = x|_E = 0` is **constant**: Theorem T2(ii) is
**FALSE** for `F_2`. This is exactly the failure of (ii) without Chau. PASS.

Two by-products of this control, both used above:
- `v_E(xy + 1) = 1` while `min(v_E(xy), v_E(1)) = 0`, and `v_E(xy^2 + y) = 0` while each
  of its two monomials has `v_E = -1`. So `v_E` is **not** a monomial valuation, and the
  cancellation is real. This is the concrete warning behind Corollary T's phrase
  "monomial in some coordinate system".
- Lemma J non-Keller form: `dx ^ dy = (-1/v) dv ^ dw` has `ord_w = 0`;
  `e_E = v_E(u) = 1`; `v_E(J) = 0`; and `0 = 1 - 1 - 0`. PASS.

**Membership control for T1(e) on `F_2`.** `Cbar = C[x, xy, xy^2+y]`. On monomials,
`v_E(x^i y^j) = i - j` and `x^i y^j = u^{i-j} z^j in Cbar` iff `i >= j`; the script prints
`v_E(x)=1, v_E(xy)=0, v_E(xy^2+y)=0, v_E(y)=-1, v_E(xy^2)=-1, v_E(x^2y^3)=-1,
v_E(x^3y^2)=1`, all consistent with T1(e). Note `xy^2 = Q - y` has `v_E = -1` and indeed
`xy^2 not in Cbar` because `y not in Cbar`. PASS.

**Mutation control 1 — drop Chau's `m'_i r >= 1`.** `h = pi(E) = {u = 0}` is parametrized
by `v |-> (0, v)`, so `P|_h = u|_h ≡ 0` and `deg_P(h) = 0`, i.e. `m' r = 0`. With Chau
this is impossible; without it, `v_E(P) = 1 > 0` is realized. Therefore T2(ii) is false
without the Chau input, and the Keller hypothesis enters T2 exactly through
`m'_i r >= 1`. PASS (the mutation breaks the theorem, as required).

**Mutation control 2 — drop the value hypothesis in Corollary T(T3).** With
`(A,B) = (-1,1)` (so `A + B = 0 < 1`) the pair `(P,Q) = (x,y)` has `J = 1` of weight `0`,
violating the bound `>= -A-B+1 = 1`. It does not contradict T3 because `v(x) = -1 != 0`:
T3 consumes `v_j(P) = v_j(Q) = 0` (Theorem T2), not merely `P, Q in R_v`. PASS.

**Refutation control — the naive form of the monomial corollary.** The one-line degree
argument does **not** prove the case with one weight equal to `0`: the script exhibits
`v_{(0,-1)}(x^3) = 0` for the nonconstant `x^3`, and similarly for `(A,B) = (-1,0)`.
The original phrasing "for `v(x) = -a`, `v(y) = -b` with `a,b > 0`" is correct precisely
because it excludes this boundary; the boundary is closed here by a separate Jacobian
argument (§4). REFUTED-as-stated for the extended version, REPAIRED in §4.

**Mutation control 3 — drop `deg_y f_k < q` in the `g`-expansion.** Dropping the normal
form makes every index `t` admissible (`D = Z_{>=0}`) and the whole `(r,s)` table becomes
vacuous. So the table is carried entirely by the `g`-expansion normal form. PASS.

**Control A — is the `g`-expansion formula a valuation?** Over 11 parameter sets
`(p,q,lam,W)` and 40 random pairs each: `0` multiplicativity failures
(`v(fh) = v(f) + v(h)`) and `0` ultrametric failures (`v(f+h) >= min`). PASS.

**Control B — `W = 0` forces `R_v = C[g]`.** For `(p,q,lam) in {(1,1,1),(2,3,1),(3,4,2)}`
the script prints `v(x) < 0`, `v(y) < 0`, `v(g) = 0`, `v(g^2+g) = 0`, `v(xg) < 0`,
`v(g+x) < 0`, confirming that any admixture of a non-`C[g]` factor drops the value below
`0`. PASS.

---

## 7. Scripts, exact commands and full outputs

All four scripts live next to this packet. Working directory for every command:
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/`.
Environment: `python3 -c "import sympy; print(sympy.__version__)"` -> `1.14.0`.
No output below is truncated (each is under 60 lines).

### 7.1 Controls

```
$ python3 P-INV-D-construction-1-controls.py
sympy 1.14.0
=== POSITIVE CONTROL 1: identity and shear ===
J(x,y)          = 1
J(x, y+x**5)    = 1
both Keller, mu=1, A=Cbar=B, no E_j: (i),(ii) vacuously true; every divisorial valuation at infinity is unconstrained.

=== POSITIVE CONTROL 2: (x, y**2), finite non-etale ===
J(x,y**2)       = 2*y  (vanishes on y=0, not Keller)
A = C[x,y^2]; C[x,y] is integrally closed and finite over A (basis 1,y),
so Cbar = C[x,y] = B, Spec B = Y, no missing divisor.  (i) reads B = B.

=== NEGATIVE CONTROL: F_2 = (x, x*y**2+y) ===
J(P2,Q2)        = 2*x*y + 1   -> NOT constant, F_2 is not Keller
z=xy: z^2+z-uv with (u,v)=(P2,Q2) gives 0  -> z integral over A, deg 2
singular points of Y: solve(F=0, grad F=0) -> []  -> Y is SMOOTH, hence normal
Cbar = C[u,v,z]/(z^2+z-uv) = A + A z is finite over A, normal, Frac = C(x,y)
   (y = z/u), so it IS the integral closure; mu = [L:K] = 2.

local chart of Y along E: (x,y) = (w(w-1)/v, v/w); v_E = ord_w
   check x*y - z : 0
   check x*y**2+y - v : 0
   valuations v_E:
     v_E(x         ) = 1
     v_E(y         ) = -1
     v_E(x*y       ) = 0
     v_E(x*y**2+y  ) = 0
     v_E(x*y+1     ) = 1
     v_E(x*y**2    ) = -1
     v_E(J=1+2xy   ) = 0
   => v_E(x)=+1 > 0 and x|_E = 0 is CONSTANT: (ii) FAILS for F_2.
   => v_E(x*y+1)=1 but min(v_E(xy),v_E(1))=0: v_E is NOT a monomial valuation.
   => v_E(x*y**2+y)=0 but each monomial has v_E=-1: cancellation, non-monomial.

=== LEMMA J CONTROL (v_E(dx^dy) = e_E - 1 - v_E(J)) ===
  d(x)^d(y)  = (-1/v) dv^dw,  ord_w = 0
  d(P)^d(Q)  = ((1 - 2*w)/v) dv^dw,  ord_w = 0
  e_E = v_E(u) = 1   (u is the local equation of h={u=0} at its generic point)
  v_E(J) = 0
  check: v_E(dx^dy) = e_E - 1 - v_E(J)  ->  0 = 1 - 1 - 0

=== MUTATION CONTROL: drop Chau's m'_i r >= 1 ===
h = pi(E) = {u=0}, parametrised v |-> (0,v).  P|_h = u|_h = 0,
so deg_P(h) = 0, i.e. 'm' r = 0'.  With Chau (m'_i r >= 1) this is impossible;
without it, v_E(P) = 1 > 0 is realised.  So (ii) is FALSE without Chau: the
Keller hypothesis enters exactly through Chau's parametrisation degrees.

=== MEMBERSHIP CONTROL for Theorem 1 (i) on F_2 ===
Cbar = C[u,v,z] = C[x, xy^2+y, xy].  Claim (i): Cbar = {f in C[x,y] : v_E(f)>=0}.
   f=x        v_E= 1
   f=xy       v_E= 0
   f=xy^2+y   v_E= 0
   f=y        v_E=-1
   f=xy^2     v_E=-1
   f=x^2y^3   v_E=-1
   f=x^3y^2   v_E= 1
   monomials: v_E(x^i y^j) = i-j, and x^i y^j = u^{i-j} z^j in Cbar iff i>=j. OK
   xy^2 = v - y has v_E=-1 and is NOT in Cbar (since y is not). OK
```

### 7.2 Monomial (toric) corollary

```
$ python3 P-INV-D-construction-1-monomial.py
sympy 1.14.0
=== (M2a) both weights STRICTLY < 0: no nonconstant f has v(f) >= 0 ===
=== (M2b) exactly one weight 0: the naive form is FALSE, see below ===
   (M2a) nonconstant f with v(f) >= 0 found: 0  (expected 0)

   (M2b) one weight zero, e.g. (A,B)=(0,-1): v(f) = -deg_y(f), so
      f = x**3         v_{(0,-1)}(f) = 0
      f = 2 - 3*x**4   v_{(0,-1)}(f) = 0
      f = x*y          v_{(0,-1)}(f) = -1
      => {v >= 0} = C[x] exactly.  The degree argument does NOT apply here;
      the case is closed instead by J: v(P),v(Q) >= 0 forces P,Q in C[x],
      hence J(P,Q) = 0, contradicting the Keller hypothesis.  Same for (A,B)=(-1,0).

=== (M3) mixed signs: minimal weight of J(P,Q) when v(P)=v(Q)=0 ===
  (A,B)   min weight of J(P,Q)   predicted bound -A-B+1   J(inP,inQ)
  (-1, 1)  1                      1                        0
  (-1, 2)  0                      0                        0
  (-1, 3)  -1                     -1                       0
  (-2, 3)  0                      0                        0
  (-3, 2)  2                      2                        0
  (2, -1)  0                      0                        0
  (3, -2)  0                      0                        0
  (-3, 5)  -1                     -1                       0

  => in every sampled case min weight of J >= -A-B+1; J(inP,inQ)=0 always,
     because inP,inQ are polynomials in the single weight-0 monomial x^|B| y^|A|.
     J(P,Q)=1 has weight 0, so A+B >= 1 is forced.

=== MUTATION: drop v(P)=0, take v(P)=-1 ===
  P=x (v=-1), Q=y (v=1), J=1, weights of J: [0]
  weight of J = 0 < -A-B+1 = 1 : the bound is FALSE once v(P)!=0,
  and indeed (x,y) IS a Keller pair with A+B = 0.  So the hypothesis v(P)=v(Q)=0
  So (M3) genuinely consumes Theorem 2 (ii) (v_j(P)=v_j(Q)=0), not just P,Q in R_v.

=== TORIC log-canonical formula v(dx^dy) = A+B-1, cross-checks ===
  P^2, line at infinity: (A,B)=(-1,-1), div(dx^dy) = -3 L_inf ; A+B-1 = -3
  blow-up of the origin, E: (A,B)=(1,1), div(dx^dy) = 1*E ; A+B-1 = 1
  weighted blow-up (A,B)=(2,3): A+B-1 = 4  (standard toric discrepancy 4)
```

### 7.3 Depth-1 admissibility: the (v(x), v(y), w) table

```
$ python3 P-INV-D-construction-1-depth1.py
sympy 1.14.0

=== CONTROL A: the g-expansion formula really defines a valuation ===
   multiplicativity failures: 0   ultrametric failures: 0  (expect 0,0)

=== TABLE: (v(x), v(y), w=-v(g)) and existence of nonconstant f with v(f)=0 ===
  p  q  lam   W=v(g)   w=-v(g)  v(x)    v(y)    key-poly ok   nonconst f, v(f)=0 ?
  1  1  1    2        -2       -1      -1      True          YES: -x + y + 1
  1  2  1    1        -1       -2      -1      True          YES: -x + y**2 + 1
  2  3  1    1        -1       -3      -2      True          YES: -x**2 + y**3 + 1
  2  3  1    2        -2       -3      -2      True          YES: -x**2 + y**3 + 1
  3  2  1    1        -1       -2      -3      True          YES: -x**3 + y**2 + 1
  2  5  1    3        -3       -5      -2      True          YES: -x**2 + y**5 + 1
  1  1  1    0        0        -1      -1      True          YES: -x + y
  2  3  1    0        0        -3      -2      True          YES: -x**2 + y**3
  1  1  1    -1       1        -1      -1      False         none found
  2  3  1    -2       2        -3      -2      True          none found
  3  4  2    3        -3       -8      -6      True          YES: -x**3 + y**4 + 1
  predicted by the theorem: YES iff W >= 0.  (rows with W<0 must read 'none found')

=== CONTROL B: W = 0 forces R_v = C[g], hence J(P,Q) = 0 ===
  p=1 q=1 lam=1 : v(x)=-1, v(y)=-1, v(g)=0, v(g^2+g)=0, v(x*g)=-1, v(g+x)=-1
  p=2 q=3 lam=1 : v(x)=-3, v(y)=-2, v(g)=0, v(g^2+g)=0, v(x*g)=-3, v(g+x)=-3
  p=3 q=4 lam=2 : v(x)=-8, v(y)=-6, v(g)=0, v(g^2+g)=0, v(x*g)=-8, v(g+x)=-8
  every element of value >= 0 has all n_k = 0, i.e. all f_k constant: f in C[g].
  P,Q in C[g] are algebraically dependent => J(P,Q) = 0, contradiction. W=0 EXCLUDED.
```

### 7.4 Residue-index semigroup D and the (r,s) compatibility table

```
$ python3 P-INV-D-construction-1-degrees.py
/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/P-INV-D-construction-1-degrees.py:15: SyntaxWarning: "\{" is an invalid escape sequence. Such sequences will not work in the future. Did you mean "\\{"? A raw string is also an option.
  So with e := gcd(D\{0}) the residue field is C(eta) and res(f) is a polynomial in
=== residue-index semigroup D and its gaps ===
 p  q lam  W  | lam'=lam/d W'=W/d | e=gcd(D\0) | D/e gaps (<=30)          | D/e first terms
 1  1  1   1  | 1          1      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 1  1  1   2  | 1          2      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 1  2  1   1  | 1          1      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 1  2  1   2  | 1          2      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 2  3  1   1  | 1          1      | 1          | [1]                      | [0, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  3  1   2  | 1          2      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 2  3  1   3  | 1          3      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 3  2  1   1  | 1          1      | 1          | [1]                      | [0, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 2  5  1   1  | 1          1      | 1          | [1, 3]                   | [0, 2, 4, 5, 6, 7, 8, 9, 10, 11]
 2  5  1   3  | 1          3      | 1          | [1]                      | [0, 2, 3, 4, 5, 6, 7, 8, 9, 10]
 5  2  1   1  | 1          1      | 1          | [1, 3]                   | [0, 2, 4, 5, 6, 7, 8, 9, 10, 11]
 3  4  2   3  | 2          3      | 1          | []                       | [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
 3  5  1   1  | 1          1      | 1          | [1, 2, 4, 7]             | [0, 3, 5, 6, 8, 9, 10, 11, 12, 13]
 3  5  1   2  | 1          2      | 1          | [1, 2]                   | [0, 3, 4, 5, 6, 7, 8, 9, 10, 11]
 4  5  1   1  | 1          1      | 1          | [1, 2, 3, 6, 7, 11]      | [0, 4, 5, 8, 9, 10, 12, 13, 14, 15]
 5  6  1   1  | 1          1      | 1          | [1, 2, 3, 4, 7, 8, 9, 13 | [0, 5, 6, 10, 11, 12, 15, 16, 17, 18]
 7  8  1   1  | 1          1      | 1          | [1, 2, 3, 4, 5, 6, 9, 10 | [0, 7, 8, 14, 15, 16, 21, 22, 23, 24]

=== (r,s) compatibility: least m >= 1 with r m and s m both in D/e ===
  p  q lam  W  | (1,2) (1,3) (2,3) (2,5) (3,4) (3,5) (4,5) (5,6) (1,1)
  1  1  1   1   |     1     1     1     1     1     1     1     1     1
  1  1  1   2   |     1     1     1     1     1     1     1     1     1
  1  2  1   1   |     1     1     1     1     1     1     1     1     1
  1  2  1   2   |     1     1     1     1     1     1     1     1     1
  2  3  1   1   |     2     2     1     1     1     1     1     1     2
  2  3  1   2   |     1     1     1     1     1     1     1     1     1
  2  3  1   3   |     1     1     1     1     1     1     1     1     1
  3  2  1   1   |     2     2     1     1     1     1     1     1     2
  2  5  1   1   |     2     2     2     1     2     2     1     1     2
  2  5  1   3   |     2     2     1     1     1     1     1     1     2
  5  2  1   1   |     2     2     2     1     2     2     1     1     2
  3  4  2   3   |     1     1     1     1     1     1     1     1     1
  3  5  1   1   |     3     3     3     3     2     1     2     1     3
  3  5  1   2   |     3     3     2     2     1     1     1     1     3
  4  5  1   1   |     4     4     4     2     3     3     1     2     4
  5  6  1   1   |     5     5     5     3     4     2     3     1     5
  7  8  1   1   |     7     7     7     7     7     7     6     6     7

Reading: an entry m means the FIRST admissible f_j m'_i is m; '-' (none <= 40)
would exclude that (r,s) for that valuation.  Every D/e here is a numerical
semigroup of gcd 1, so it contains all large integers: the constraint is a
SMALL-m constraint only.  This is an exact but weak control, as stated.

=== mutation control: pretend the residue monomial may have b >= q ===
(dropping 0 <= b < q makes every t admissible, D = Z_{>=0}, all constraints vanish)
  p=2 q=3 W=1 : true D (first 12) = [0, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12] ; mutated = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
  p=3 q=5 W=1 : true D (first 12) = [0, 3, 5, 6, 8, 9, 10, 11, 12, 13, 14, 15] ; mutated = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]
So the constraint is carried entirely by the normal form deg_y f_k < q of the
g-expansion; dropping it destroys the table (mutation control PASSES).
```

**How to read 7.3.** The row `p=1 q=1 lam=1 W=-1` has `key-poly ok = False`
(`W > -lam p q` fails), so it is not a legitimate depth-1 valuation at all; the
meaningful negative row is `p=2 q=3 lam=1 W=-2`, which is a legitimate key-polynomial
valuation and where the bounded search finds **no** nonconstant `f` with `v(f)=0`,
as Theorem D1 predicts. Every row with `W >= 0` produces one explicitly
(`y^q - x^p + 1` for `W > 0`, `y^q - x^p` for `W = 0`). The search is a *check on a
proved theorem*, not a search for a Keller pair: see section 8.

---

## 8. No bounded-degree search; first unsupported step; literature; consumers

### 8.1 No bounded-degree Keller search was run

The inventor's original "decisive test" — generate `R_v` in bounded degree and solve the
linear/quadratic system for a pair in `R_v` with constant Jacobian — **was not run, by
instruction and on the merits**. Heitmann forces `K = gcd(deg P, deg Q) >= 16` for any
counterexample, so a search in any degree range an Opus agent can enumerate today can
only return automorphisms and shears, which are already standing controls. A null result
in such a range is not evidence for or against JC2, and reporting one would inflate.
The three scripts above do enumerate small polynomials, but only to *check theorems that
are proved independently* (the valuation axioms for the `g`-expansion, the admissibility
criterion of D1, the weight bound of T3). None of them searches for a Keller pair, and
none of them is offered as evidence about the existence of a counterexample.

### 8.2 First unsupported step

**The first unsupported step is the value of `v(dx ^ dy)` for a depth-1 valuation with
`q >= 2`.** Lemma J gives `v_j(dx ^ dy) = e_j - 1` for *every* missing divisor of a
Keller pair. For a monomial valuation the left-hand side is `A + B - 1` (toric
log-canonical formula, cross-checked in §7.2), which is what turns Corollary T into the
exact equation `A + B = e_j`. For a depth-1 valuation with key polynomial `g = y^q - c x^p`
I do **not** have a proved formula for `v(dx ^ dy)` in terms of `(p, q, lam, W)`.

- For `q = 1` the question is settled, because the shear `y' = y - c x^p` is a polynomial
  automorphism and reduces the case to the monomial one (§5.4): `W = e_j + lam`.
- For `q >= 2` the natural guess `v(dx ^ dg) = v(x) + v(g) - 1`, combined with
  `dx ^ dg = q y^{q-1} dx ^ dy`, would give
  `v(dx ^ dy) = -lam q + W - 1 + lam p (q-1)`, hence
  `W = e_j + lam q - lam p (q - 1)`. This guess **reproduces the proved `q = 1` answer**
  and nothing else; it is **CONJECTURE**, not used anywhere above, and it is exactly the
  step a follow-up should either prove (via the quasi-monomial/log-discrepancy calculus
  of Favre–Jonsson's valuative tree at infinity, or an explicit toroidal model) or refute.
  If it is proved, it combines with Corollary D2 (`W > 0`) and `e_j >= 1` into an exact
  Diophantine constraint on `(p, q, lam, e_j)` for every depth-1 missing divisor.

**Lemmas that survive regardless of that step**: T1, T2, Lemma J, Corollary T, D1, D2,
D3, and the `q = 1` case of §5.4. None of them depends on the conjectural formula.

### 8.3 Literature comparison

- **T1** is a restatement, not a new theorem. `Cbar = O_Y(Y) = B cap (cap_j {v_j >= 0})`
  is the standard Zariski/Bass–Connell–Wright picture of the quasi-finite factorization,
  written out with the inclusion direction `Cbar subseteq B` fixed. Registry: (Z), (N)
  in §1. *Verify at theorem level* only for the exact form of Zariski Main Theorem cited.
- **T2** refines the repository's dicritical description of missing divisors by pinning
  the two dicritical degrees to `f_j m'_i r` and `f_j m'_i s`. The degree pair comes from
  `[CHAU04-T1]`, quoted at theorem level above from
  `docs/literature-statements.yaml` entry `CHAU04-T1`, line 38 ff. (`status: QUOTED-CHECKED`), and from
  `[JEL93-T15]`. The new part is the valuation-theoretic packaging `v_j(P) = v_j(Q) = 0`
  and the uniformity of the ratio over `j`.
- **Lemma J** is codimension-1 Hurwitz applied to `pi: Y -> T` with `dP ^ dQ = dx ^ dy`.
  Classical ingredients; the application to the missing divisors of a Keller pair is not
  recorded in the repository (greps in §8.5). It is a *log-canonical* statement about
  `dx ^ dy`; it is **not** the blocked inequality `a_Z >= e_Z + 1` (see the quotation in
  the header), which concerns divisors dominating the generic target line at infinity.
- **Corollary T** is the standard "a monomial valuation with negative weights kills every
  polynomial" observation; the `A + B = e_j` sharpening is the new part and depends on
  Lemma J.
- **D1/D2/D3** are elementary MacLane/Vaquié key-polynomial computations. The valuative
  tree at infinity (Favre–Jonsson) is the natural home for them; the repository has **no**
  record of that framework (0 grep hits), so priority for the specific statements D2/D3
  is **unverified** and should be checked against the valuative-tree literature before
  any claim of novelty. Marked *memory-based, verify at theorem level*.

### 8.4 Consumers

- **INV-D-construction-8, step 6**: the exact value data
  `v_j(P) = v_j(Q) = 0`, `deg(P|_{E_j}) = f_j m'_i r`, `deg(Q|_{E_j}) = f_j m'_i s`,
  ratio `s : r` uniform in `j`; plus Lemma J (`v_j(dx ^ dy) = e_j - 1`) as an independent
  exact control on any divisorial frame it constructs; plus D2 (`v_j(g) > 0`) and D3
  (`r m, s m in D/e`) as admissibility filters on depth-1 frames.
- **The A0 divisorial-frames lane**: Lemma J and Corollary T(T3) (`A + B = e_j` for a
  monomial frame) are the two reusable exact identities. T1(d) ("no `v_j` has a center on
  `A^2`") is the precise sense in which the frames are at infinity.

### 8.5 Ledger and blocked-inference checks (re-run for this packet)

```
$ cd /home/ert/proj/jc2 && grep -n -i "key polynomial\|valuation at infinity\|Favre\|Jonsson\|log discrepancy" docs/route-ledger.md docs/proof-graph.yaml docs/literature.md
(no output)
$ grep -n -i "ramification divisor" docs/route-ledger.md docs/proof-graph.yaml
docs/proof-graph.yaml:8294:    The complete pole and ramification divisors, quotient/norm argument,
$ grep -n -A 4 "inequality_z_e_z_1_applies_divisors" docs/proof-graph.yaml
9013:- id: inequality_z_e_z_1_applies_divisors
9014-  status: BLOCKED-INFERENCE
9015-  reason: 'The inequality a_Z>=e_Z+1 applies to divisors dominating the generic target line at infinity. It is not asserted for affine dicritical boundary divisors.'
9016-  imported_from: docs/history/proof-graph-r25-source-degree.yaml
9017-- id: heitmann_s_theorem_2_25_corner_list
```

`dicritical` hits in `docs/route-ledger.md` are the "Dicritical terminality control"
entry at line 3808, which refutes a *terminality* bridge for arbitrary SNC
compactifications ("Blowing up two smooth points of an existing finite dicritical
boundary component ... adds two boundary leaves and raises the dicritical valence. Thus
tree topology and the Keller identity do not force terminality."). Nothing in this packet
asserts terminality, minimality of a compactification, or any statement about tree
topology: T1–T2 and Lemma J are statements about the fixed normal surface `Y = Spec Cbar`,
which is intrinsic to `(P,Q)` and is not a choice of compactification. Corollary T and
§5 quantify over *hypothetical* shapes of `v_j` and exclude two of them; they do not
select a model.

---

## 9. One-line summary

For every Keller pair with `mu >= 2`, every missing divisor is a common dicritical of both
pencils with `v_j(P) = v_j(Q) = 0`, degrees `f_j m'_i r` and `f_j m'_i s`, and satisfies
`v_j(dx ^ dy) = e_j - 1`; no `v_j` is monomial with both weights `<= 0` (and a monomial
`v_j` must satisfy `v_j(x) + v_j(y) = e_j >= 1`); a depth-1 `v_j` with key polynomial
`g = y^q - c x^p` must have `v_j(g) > 0` strictly, and for `q = 1`, `v_j(g) = e_j + lam`.
JC2 remains open and nothing here bears on whether a counterexample exists.
