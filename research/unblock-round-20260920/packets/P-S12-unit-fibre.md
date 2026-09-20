# P-S12: units on an irreducible Keller fibre (the D0/18 question)

**Author route.** Executor packet for idea `S12-unit-fibre`, Opus 5 executor,
20 September 2026. Sources read: `00-framework.md` (this round),
`research/frontier-parallel-20260920/D0/18-divisible-depth-unit-power-obstruction.md`
sections 3-5, `D0/20-unit-power-degree-and-monodromy.md`,
`docs/exact-plane-curve-obstruction.md`, `docs/route-ledger.md` (D0 unit-power
entry, line 1978ff), `docs/literature-statements.yaml` (`CHAU04-T1`,
`JEL93-T15`). The repository was read only; nothing was written to it.

**Status: PARTIAL.**
Four statements are PROVED-HERE, one is a new exact control
(EXACT-COMPUTATION), and the actual D0/18 target (exclude a unit-power
irreducible Keller fibre) is **NOT** resolved. One previously-hoped route is
shown to be **vacuous** (a genuine no-go, see L5), which is the main negative
news of this packet.

**What is new**

1. **L1** (PROVED-HERE): the puncture/unit dictionary, with the one-puncture
   case; answers the literal question asked.
2. **L2** (PROVED-HERE): `(FIB)` of the framework, which was marked `(F)`
   unreviewed, is proved (it is Riemann-Hurwitz plus Keller unramifiedness).
3. **L3** (PROVED-HERE, modulo the imported `CHAU04-T1`): the identity
   `mu = sum_C deg(Q|_C)` holds for **every** value `c`, not only generic `c`.
   This **repairs the first unsupported bridge of D0/20** recorded in
   `docs/route-ledger.md` line 1990 ("the full restriction-degree equality,
   which invokes a no-A^1 component theorem"): no such theorem is needed;
   `CHAU04-T1`'s degree statement already forbids a *vertical* component of
   the nonproper set, which is all that is used.
4. **L4** (PROVED-HERE): an irreducible Keller fibre with exactly one puncture
   forces `mu = 1`, i.e. `F` is an automorphism. So the passport entry for a
   one-puncture fibre is "counterexample sector empty".
5. **L5** (PROVED-HERE, NEGATIVE): on a unit-power fibre, `(FIB)`/`(ESC)` are
   **equivalent to Riemann-Hurwitz for the unit `z` itself** and therefore
   carry **no** information beyond "`z` is unramified on the affine curve".
   The Euler-characteristic package cannot exclude the D0/18 survivor. This
   closes off the route the task proposed ("can one derive a contradiction
   from `chi(C) = d_C - E_C`?"): the answer is *no, provably not*.
6. **C1** (EXACT-COMPUTATION + PROVED-HERE): `P0 = x^2 y + x` is a submersion
   on all of `A^2` whose fibres `P0 = c`, `c != 0`, are irreducible smooth
   closed plane curves isomorphic to `C^*` with the nonconstant unit `x`; and
   `P0` has **no** polynomial Jacobian mate (complete valuation proof, plus an
   exact degree-<=14 linear search). Calibration: a `C^*` fibre with a
   nonconstant unit is compatible with the *submersion* hypothesis and is
   killed only by the existence of the mate `Q`.
7. **C2** (EXACT-COMPUTATION + PROVED-HERE): the whole
   `docs/exact-plane-curve-obstruction.md` family (smooth closed plane curve,
   genus `g >= 1`, nonconstant units, exact `y dX`) has `(0,0)` as a critical
   point of `H`, hence **no member of that family is the full reduced fibre of
   a Keller polynomial**. The family therefore is not a candidate unit-power
   fibre, and the "exactness does not force rationality" note does not supply
   a D0/18 survivor.

**What this packet does NOT claim.** It does not exclude a unit-power
irreducible Keller fibre; it does not prove JC2 in any sector; it does not
prove the unrestricted D0/18 target; `L3` is conditional on the imported
`CHAU04-T1` (status `QUOTED-CHECKED` in the repository, not reproved here);
`L4` overlaps with the classical Abhyankar-Moh route and is not claimed novel.

---

## 1. Notation

`P,Q in C[x,y]`, `J(P,Q) = kappa in C^*`, `F = (P,Q): X = A^2 -> T = A^2`,
`A = C[P,Q]`, `K = Frac A`, `L = C(x,y)`, `mu = [L:K]`. `S_F` = nonproper
value set (Jelonek). For `c in C` write `F_c = {P = c}` for the **reduced**
fibre and let `C` run over its irreducible components. For each such `C`:
`Cbar` = smooth projective completion, `g = g(Cbar)`, punctures
`p_1,...,p_n = Cbar \ C` (`n >= 1`), `chi(C) = 2 - 2g - n`,
`q = Q|_C`, `d_C = deg(q: Cbar -> P^1)`.
A puncture `p` is a **Q-pole** if `q(p) = infinity`, otherwise an **escaping
puncture** (then `(c, q(p)) in S_F`). `e_p` is the ramification index of `q`
at `p`, i.e. the pole order at a Q-pole and `ord_p(q - q(p))` at an escaping
puncture; `E_C = sum over escaping punctures of e_p`.

Standing Keller facts used, with the place where the hypothesis enters named:

* (K1) `dP ^ dQ = kappa dx ^ dy` nowhere zero, so every reduced fibre
  component `C` is a smooth affine curve and `dq` is nowhere zero **on `C`**.
* (K2) No curve is contracted, so `q` is nonconstant, `d_C >= 1`.
* (K3) Over `T \ S_F`, `F` is finite etale of degree `mu` (Jelonek's
  characterisation of the nonproper set + Ax/Grothendieck; `JEL93-T15`).
* (K4) `CHAU04-T1`: if `S_F != empty`, every irreducible component of `S_F`
  is parameterised by `xi -> (A xi^{m d} + lower, B xi^{m e} + lower)` with
  `m >= 1`, `d = deg P / K >= 1`. In particular the **first target
  coordinate is nonconstant on every component of `S_F`**.

---

## 2. L1 -- the puncture/unit dictionary (PROVED-HERE, classical)

**Statement.** Let `C` be a smooth irreducible affine curve over `C` with
smooth projective completion `Cbar` and punctures `p_1,...,p_n`, `n >= 1`. Let

    Div_0 = { (a_1,...,a_n) in Z^n : sum a_i = 0 }  ( = Z^{n-1} ),
    phi: Div_0 -> Pic^0(Cbar),  phi(a) = class of sum_i a_i p_i .

Then `div: O(C)^* -> Div_0` is a group homomorphism with kernel exactly `C^*`
and image exactly `ker phi`, so

    O(C)^* / C^*  ~=  ker(phi)  (a free abelian group of rank <= n-1).

Consequently:

* (a) `n = 1`  ==>  `O(C)^* = C^*`.
* (b) `g = 0`, `n >= 2`  ==>  `Pic^0(Cbar) = 0`, so `O(C)^*/C^* ~= Z^{n-1}`:
  nonconstant units always exist.
* (c) in general a nonconstant unit exists **iff** some nontrivial degree-zero
  integral combination of the punctures is a principal divisor on `Cbar`,
  i.e. iff the classes `[p_i - p_1]` satisfy a nontrivial relation in
  `Pic^0(Cbar)`.

**Proof.** `C` is smooth, so `C = Cbar \ {p_1,...,p_n}` as a smooth projective
curve minus a finite set, and `O(C) = { h in C(C) : ord_p(h) >= 0 for all
p in C }`. Hence `h in O(C)^*` iff both `h` and `h^{-1}` are regular on `C`,
iff `ord_p(h) = 0` for every `p in C`, iff `div(h)` is supported on
`{p_1,...,p_n}`. Every divisor of a rational function on a projective curve
has degree `0`, so `div(h) in Div_0` under the identification
`sum a_i p_i <-> (a_i)`. The kernel of `div` is the set of rational functions
with no zero and no pole on the projective curve `Cbar`, i.e. morphisms
`Cbar -> P^1 \ {0, infinity} = C^*`; `Cbar` projective and connected, `C^*`
affine, so such a morphism is constant. The image is by definition the set of
principal degree-zero divisors supported on the punctures, i.e. `ker phi`.
`ker phi <= Div_0 ~= Z^{n-1}` is a subgroup of a free abelian group of rank
`n-1`, hence free of rank `<= n-1`. For (a), `Div_0 = 0`. For (b),
`Pic^0(P^1) = 0` so `phi = 0` and `ker phi = Div_0 ~= Z^{n-1}`. []

**Remark.** (b) is the reason the question has content: rationality of `Cbar`
does *not* help. A rational fibre with two or more places at infinity always
carries nonconstant units; the obstruction has to come from `Q`, never from
the abstract curve.

---

## 3. L2 -- `(FIB)` is a theorem (PROVED-HERE; upgrades an `(F)` item)

**Statement.** For a polynomial Keller pair, every `c in C` and every reduced
irreducible component `C` of `{P = c}`:

    d_C = chi(C) + E_C ,    chi(C) = 2 - 2g - n .

**Proof.** `q = Q|_C` extends to a morphism `qbar: Cbar -> P^1` of degree
`d_C >= 1` (K2), separable since `char = 0`. Riemann-Hurwitz:

    2g - 2 = d_C * (2*0 - 2) + sum_{p in Cbar} (e_p - 1) = -2 d_C + R.

By (K1), `dq` is nowhere zero on the affine part `C`, so `e_p = 1` for every
`p in C` and `R = sum_{i=1}^{n} (e_{p_i} - 1)`. Split the punctures into `a`
Q-poles and `b` escaping punctures, `a + b = n`. The Q-poles are exactly the
fibre `qbar^{-1}(infinity)` and their ramification indices are the pole
orders, so they sum to `d_C`. Hence

    R = (d_C - a) + (E_C - b) = d_C + E_C - n,
    2g - 2 = -2 d_C + d_C + E_C - n = -d_C + E_C - n,
    d_C = 2 - 2g - n + E_C = chi(C) + E_C .   []

Note `a >= 1` always, since `d_C >= 1` forces at least one pole. Therefore a
fibre component whose only puncture is escaping is impossible.

---

## 4. L3 -- the degree identity at **every** value (PROVED-HERE modulo `CHAU04-T1`)

**Statement (DEG).** For a polynomial Keller pair `(P,Q)` and **every**
`c in C`,

    mu = sum over reduced irreducible components C of {P = c} of d_C .

Equivalently, using L2, `(ESC)`: `mu = chi(F_c^red) + E(c)` with
`E(c) = sum_C E_C`.

**Proof.** Write `l_c = {(c, v) : v in C} subset T` for the target line.

*Step 1: `l_c` is not contained in `S_F`.* If `S_F` is empty there is nothing
to prove. Otherwise, by (K4), every irreducible component `h_i` of `S_F`
admits a polynomial parameterisation whose **first** coordinate has degree
`m d >= 1`; in particular the first target coordinate `u` is a nonconstant
function on `h_i`. On `l_c` the first coordinate is the constant `c`. So no
component of `S_F` equals or is contained in `l_c`; since `S_F` is a curve
(`JEL93-T15`), `l_c cap S_F` is finite.

*Step 2.* Pick `v in C` with `(c,v) not in S_F` and with `v` outside the
finite set `{ q(p) : p an escaping puncture of some component of F_c }`. By
(K3), `|F^{-1}(c,v)| = mu`.

*Step 3.* Set-theoretically `F^{-1}(c,v) = union_C (q|_C)^{-1}(v)`, the union
over the reduced components of `{P = c}`; the components are pairwise
distinct irreducible curves, so they meet in finitely many points and for
generic `v` no preimage lies on two of them. For each `C`, `qbar^{-1}(v)`
consists of `d_C` points counted with multiplicity; multiplicities are `1`
for generic `v` (separability), and by the choice in Step 2 none of these
points is a puncture. Hence `|(q|_C)^{-1}(v)| = d_C`, and summing gives
`mu = sum_C d_C`. Both sides are independent of `v`, so the identity holds
for the given `c`. []

**Corollary L3'.** If `{P = c}` is irreducible with reduced structure `C`,
then `d_C = deg(Q|_C) = mu`.

**Relation to D0/20.** `D0/20` equation (2) asserts exactly `[C(C):C(q)] = N`
for the irreducible fibre; `[C(C):C(q)] = d_C`, so L3' is that statement.
`docs/route-ledger.md` (D0 unit-power entry, 20 September 2026) records
"the first unsupported bridge is the full restriction-degree equality, which
invokes a no-`A^1`-component theorem for the nonproper-value curve". The proof
above does **not** invoke such a theorem: it only needs that no component of
`S_F` is a *vertical* line `{u = c}`, and `CHAU04-T1`'s degree statement gives
that directly, because the first coordinate of Chau's parameterisation has
degree `m d >= 1 > 0`. A component of `S_F` **may** be an `A^1` (Jelonek's
theorem says all of them are polynomial curves); it just cannot be one on
which `P` is constant. This is a strictly weaker input and it is available at
`QUOTED-CHECKED` status in `docs/literature-statements.yaml`.

**Where the Keller hypothesis is load-bearing.** Step 1 is exactly where
`J = const` enters, and the script `P-S12-unit-fibre-deg.py` shows the
identity **fails** for the standing non-Keller control `F_m = (x, x y^m + y)`
at `c = 0`, because there `{x = 0}` *is* a component of `S_{F_m}`. See
section 8.

---

## 5. L4 -- the one-puncture answer (PROVED-HERE)

**Statement (the question literally asked).** Let `C` be a reduced irreducible
component of a Keller fibre `{P = c}` with exactly one Q-pole and no escaping
puncture, i.e. `n = 1`. Then `O(C)^* = C^*`.

*Proof.* `n = 1`, apply L1(a). []

**Statement L4' (the passport entry for a one-puncture fibre).** With the same
hypotheses:

    E_C = 0,  chi(C) = 1 - 2g,  d_C = 1 - 2g  (by L2),  and d_C >= 1 (K2),

so `g = 0`, `d_C = 1`, `C ~= A^1` and `Q|_C : C -> A^1` is an isomorphism.
The passport row is `(g, n, chi(C), d_C, E_C) = (0, 1, 1, 1, 0)`.

**Statement L4'' (consequence).** If for some `c` the reduced fibre `{P = c}`
is **irreducible** and has exactly one place at infinity, then `mu = 1` and
`F` is an automorphism.

*Proof.* By L4', `d_C = 1`. By L3' (the fibre being irreducible), `mu = d_C`,
so `mu = 1`, and `mu = 1` is equivalent to `F` being an automorphism
(framework section 1). []

Equivalently: **for a Keller counterexample, every irreducible fibre of `P`
has at least two places at infinity**, hence by L1 the unit group of a
one-puncture fibre question is empty in the counterexample sector -- the
`O(C)^* = C^*` case that would kill D0/18 outright (D0/18 section 3) is
exactly the case that also kills the counterexample by itself, so it cannot
be reached by assuming only "one puncture".

**Honesty note (novelty).** L4'' is *not* new mathematics. `n = 1` and `g = 0`
give `C ~= A^1`, and a closed curve in `A^2` isomorphic to `A^1` is a
coordinate line by Abhyankar-Moh-Suzuki; `P - c` then being irreducible and
reduced makes `P` a coordinate, so `mu = 1`. What is new here is only that the
same conclusion follows from `(FIB)` + `(DEG)` **without** Abhyankar-Moh, which
makes it a usable internal cross-check of the framework identities.

---

## 6. L5 -- the Euler package is VACUOUS on a unit-power fibre (PROVED-HERE, negative)

This is the main result of the packet and it is a no-go for the route the
task proposed.

**Setting.** `C` a reduced irreducible component of a Keller fibre, `z` a
nonconstant unit in `O(C)^*`, `d >= 1`, and `Q|_C = z^d`. Write
`div_{Cbar}(z) = sum_i a_i p_i` (supported on the punctures by L1), and

    R = { i : a_i > 0 },  S = { i : a_i < 0 },  N = { i : a_i = 0 },
    r = |R|, s = |S|, n_0 = |N|,  L = sum_{i in R} a_i = -sum_{i in S} a_i
      = deg( z: Cbar -> P^1 ).

**(i) `z` is unramified on the affine curve `C`.** `q = z^d` has
`dq = d z^{d-1} dz`. By (K1) `dq` is nowhere zero on `C`, and `z` is a unit so
`z^{d-1}` is nowhere zero on `C`; hence `dz` is nowhere zero on `C`.

**(ii) Puncture bookkeeping.** For `i in R`, `q` has a zero of order `d a_i`,
so `p_i` is an escaping puncture with `Q`-value `0` and
`e_{p_i}(q) = d a_i`. For `i in S`, `p_i` is a `Q`-pole of order `d|a_i|`.
For `i in N`, `z(p_i) in C^*`, so `q(p_i) = z(p_i)^d != 0` is finite, `p_i` is
an escaping puncture, and

    e_{p_i}(q) = ord_{p_i}( z^d - z(p_i)^d )
               = ord_{p_i}( prod_{j=0}^{d-1} ( z - w^j z(p_i) ) )
               = ord_{p_i}( z - z(p_i) )  =  e_{p_i}(z),

`w` a primitive `d`-th root of unity, because only the `j = 0` factor vanishes
at `p_i`. Therefore

    d_C = d L,        E_C = d L + R_0,     R_0 := sum_{i in N} e_{p_i}(z).

**(iii) The content of `(FIB)`.** Substituting into L2:

    d L = chi(C) + d L + R_0   <==>   R_0 = -chi(C) = 2g - 2 + n.      (*)

**(iv) `(*)` is exactly Riemann-Hurwitz for `z` and is implied by (i).**
Apply Riemann-Hurwitz to `zbar: Cbar -> P^1`, of degree `L`. By (i) the only
ramification is at punctures. The ramification indices at punctures are `a_i`
(`i in R`), `|a_i|` (`i in S`), `e_{p_i}(z)` (`i in N`), and
`sum_R a_i = sum_S |a_i| = L`. So

    2g - 2 = -2L + (L - r) + (L - s) + (R_0 - n_0) = -(r + s + n_0) + R_0
           = -n + R_0,

which is `(*)`. Conversely `(*)` gives back the same Riemann-Hurwitz relation.

**Conclusion (L5).** On a unit-power fibre, `(FIB)` (equivalently `(ESC)`
restricted to that fibre) is **logically equivalent** to Riemann-Hurwitz for
the unit `z`, which is already a consequence of the single Keller input (i)
"`dz` nowhere zero on `C`". Therefore:

* **no contradiction whatsoever can be derived from `chi(C) = d_C - E_C` on a
  unit-power fibre**, and
* the Euler-characteristic identities impose **no** constraint linking `d`,
  `g`, `n` beyond `(*)`; in particular `d` is completely unconstrained by them.

The only nonvacuous numerical output of the whole package on this fibre is the
one that comes from L3' and not from `(FIB)`:

    mu = d_C = d * L,   hence  d | mu  and  L = mu / d.               (**)

`(**)` is `D0/20` equations (3)-(4), now with the `no-A^1-component` bridge
replaced by `CHAU04-T1` (section 4).

**The identity `(*)` is not just consistent, it is realised.** Take the
`docs/exact-plane-curve-obstruction.md` curve of genus `g >= 1`:
`Cbar: z^2 = f(X)`, `f = X^{2g+1} - X`, `C = Cbar \ {f p = 0}`, `p = f'`.
Then `div(z) = sum_{f(x)=0} (that Weierstrass point) - (2g+1) * infinity`, so
`L = 2g+1`, `r = 2g+1`, `s = 1`. The punctures over `{p = 0}` are `4g` in
number (`p` has `2g` simple roots, each with two preimages because
`res(f,p) != 0`), they are the neutral set `N`, and at each of them the local
parameter is `X - x_0` with `f'(x_0) = p(x_0) = 0`, `f''(x_0) = p'(x_0) != 0`
(`res(p,p') != 0`), so `e(z) = ord(z - z(p_i)) = ord(f(X) - f(x_0)) / 1 = 2`.
Hence `n = (2g+1) + 4g + 1 = 6g + 2`, `chi(C) = -8g`, `R_0 = 2 * 4g = 8g`, and
`(*)` holds **exactly**, for every `d >= 1`. The resultant nonvanishings used
are computed in section 9.

So there is a smooth closed irreducible plane curve, of every genus `g >= 1`,
with a nonconstant unit `z`, on which `y dX` is exact, and whose entire
`(FIB)`/unit-power bookkeeping is consistent for every `d`. Whatever kills
D0/18 is not in this package. (That curve is nevertheless *not* a Keller
fibre -- section 9 -- but for a completely different reason.)

---

## 7. C1 -- the explicit two-puncture unit control and its calibration

The task asks for "a smooth affine plane curve with two punctures and a
nonconstant unit, and whether it can be a fibre of some Keller-type pair".

**The curve.** `P0 = x^2 y + x = x(xy+1)`, and for `c != 0`

    C_c = { P0 = c }  subset A^2 .

* `P0 - c = x^2 y + (x - c)` is of degree one in `y` with coefficients
  `x^2` and `x - c`, which are coprime for `c != 0`; hence `P0 - c` is
  irreducible (a degree-one primitive polynomial in `y` over `C[x]`). So
  `C_c` is an irreducible reduced closed plane curve.
* `P0` is a **submersion on all of `A^2`**: `P0_x = 2xy+1`, `P0_y = x^2`, and
  `x = 0` forces `P0_x = 1`. (Groebner check in section 8:
  `(P0_x, P0_y) = (1)`.)
* `x` is invertible on `C_c`: `x * ((xy+1)/c) = 1` there. The map
  `t -> (t, (c-t)/t^2)` is an isomorphism `C^* -> C_c` with inverse
  `(x,y) -> x`. So `C_c ~= C^*`: genus `0`, exactly `n = 2` punctures
  (`t = 0` and `t = infinity`), and by L1(b)

      O(C_c)^* / C^*  ~=  Z,  generated by the nonconstant unit  x .

**So: the object the task asks for exists, it is the fibre of a genuine
submersion, and it sits in the plane as a smooth closed curve.**

**But `P0` has no polynomial Jacobian mate (PROVED-HERE).**

*Statement.* There is no `Q in C[x,y]` and no `kappa in C^*` with
`J(P0, Q) = kappa`.

*Proof.* Rescaling `Q` we may take `kappa = 1`. Let
`D = J(P0, -) = (2xy+1) d/dy - x^2 d/dx` as a derivation of `C(x,y)`.
Then `D(x) = -x^2`, so `D(1/x) = -x^{-2} D(x) = 1` (verified symbolically:
`J(P0, 1/x) = 1`).

Suppose `J(P0,Q) = 1` with `Q` polynomial, and put `g = Q - 1/x in C(x,y)`.
Then `D(g) = 0`, i.e. `dg ^ dP0 = 0`, so `g` is constant on every fibre of
`P0` on which it is defined. The generic fibre of `P0` is irreducible (above),
so `g` descends: `g = A(P0)/B(P0)` with `A, B in C[T]` coprime.

Let `w` be the divisorial valuation of `C(x,y)` along the prime divisor
`{x = 0}` and `v` the one along `{xy + 1 = 0}` (both irreducible). Then:

* `w(P0) = 1` and `v(P0) = 1`, since `P0 = x (xy+1)` is the product of the two
  corresponding primes.
* For `c != 0`, `w(P0 - c) = 0` (restrict to `x = 0`: `P0 - c = -c != 0`) and
  `v(P0 - c) = 0` (on `xy+1 = 0` one has `P0 = 0`, so `P0 - c = -c != 0`).

Write `A(T) = T^alpha Ahat(T)`, `B(T) = T^beta Bhat(T)` with
`Ahat(0), Bhat(0) != 0` and `min(alpha,beta) = 0`. Factoring `Ahat, Bhat` into
linear factors `T - c` with `c != 0` and using the two bullets,

    w(g) = alpha - beta = v(g).                                       (C1-1)

Now compute the two sides independently. `Q` is a polynomial, so `w(Q) >= 0`,
while `w(1/x) = -1`; two valuations being different, `w(g) = w(Q - 1/x) = -1`.
On the other hand `x` is a unit at the generic point of `{xy+1 = 0}` (the two
curves `x = 0` and `xy+1 = 0` are disjoint), so `v(1/x) = 0`, and `v(Q) >= 0`
gives `v(g) >= 0`. Substituting into (C1-1):

    -1 = w(g) = v(g) >= 0,

a contradiction. []

*Independent computational confirmation.* An exact linear solve over `Q` for
`Q` of total degree `<= 14` finds no solution (section 8); the same solver
finds the mates of the positive controls and reproduces the full
`J(P0,Q) = 0` solution space `C + C * P0`, and the mutation
`P1 = P0 o (x, y+x) = x^3 + x^2 y + x` (a right-equivalent submersion, so it
must also have no mate) is confirmed mate-free up to degree `10`.

**Calibration verdict for C1.**

1. A smooth closed irreducible plane curve with two punctures and a
   nonconstant unit exists and is a fibre of a submersion. So the
   *submersion* half of the Keller hypothesis does **not** obstruct units.
   (This is the fibre-level analogue of "P-only arguments are killed by
   Briancon's polynomial", framework section 4.)
2. It is **not** a fibre of an automorphism: a coordinate has all fibres
   `~= A^1`, whose unit group is `C^*` by L1(a).
3. For this particular `P0` the obstruction is exactly the nonexistence of the
   mate `Q`, proved above by a two-prime valuation argument on the *reducible*
   fibre `P0 = 0 = {x = 0} U {xy+1 = 0}`. Note the mechanism: the unit-carrying
   fibres are the generic ones, and what kills the pair lives on the special
   fibre. This is a warning for D0/18-style arguments that look only at the
   literal fibre `P = 0`.

---

## 8. Scripts, exact commands and outputs

All scripts live next to this packet. `python3 -c "import sympy;
print(sympy.__version__)"` -> `1.14.0`. All arithmetic is exact over `Q`.

### 8.1 `P-S12-unit-fibre-mate.py` (C1)

Command (run from the packet directory):

    python3 P-S12-unit-fibre-mate.py

Full output (45 lines, not truncated):

```
== target P0 = x^2*y + x ==
P0 submersion (ideal(P0_x,P0_y) = (1)): True
J(P0, 1/x) = 1
P0 irreducible: (1, [(x, 1), (x*y + 1, 1)])
P0(t,(c-t)/t^2) - c = 0
unit check on fibre: x*(x*y+1)/c - 1 = 0

== mate search for P0, J = 1 ==
  deg <=  1 : NO SOLUTION
  deg <=  2 : NO SOLUTION
  deg <=  3 : NO SOLUTION
  deg <=  4 : NO SOLUTION
  deg <=  5 : NO SOLUTION
  deg <=  6 : NO SOLUTION
  deg <=  7 : NO SOLUTION
  deg <=  8 : NO SOLUTION
  deg <=  9 : NO SOLUTION
  deg <= 10 : NO SOLUTION
  deg <= 11 : NO SOLUTION
  deg <= 12 : NO SOLUTION
  deg <= 13 : NO SOLUTION
  deg <= 14 : NO SOLUTION

== positive controls (mate must exist) ==
  P = x                  deg<=6 : y
  P = y + x^5            deg<=6 : -x
  P = y + x^2 + x^3      deg<=6 : -x

== solver sanity: J(P0,Q) = 0 must have nonconstant solutions ==
  J=0, deg<=4 : 0  (0 = only the trivial branch after zeroing free params)
  general J=0 solution space (deg<=4): d_0_0 + d_2_1*x**2*y + d_2_1*x

== mutation control: P0 twisted by the automorphism (x,y)->(x,y+x) ==
  P1 = x**3 + x**2*y + x  submersion: True
  deg <=  1 : NO SOLUTION
  deg <=  2 : NO SOLUTION
  deg <=  3 : NO SOLUTION
  deg <=  4 : NO SOLUTION
  deg <=  5 : NO SOLUTION
  deg <=  6 : NO SOLUTION
  deg <=  7 : NO SOLUTION
  deg <=  8 : NO SOLUTION
  deg <=  9 : NO SOLUTION
  deg <= 10 : NO SOLUTION
```

Reading of the output:
* **positive controls**: the solver finds `y` for `P = x`, `-x` for
  `P = y + x^5` and for `P = y + x^2 + x^3`. It is therefore not vacuously
  returning `NO SOLUTION`.
* **solver sanity / kernel control**: the general degree-<=4 solution of
  `J(P0,Q) = 0` is `d_0_0 + d_2_1 (x^2 y + x) = C + C*P0`, exactly
  `ker D` in that degree range. The linear algebra is right.
* **mutation control**: the right-equivalent `P1 = x^3 + x^2 y + x` is also
  mate-free up to degree 10, as it must be (mates transport under source
  automorphisms).
* **negative result**: no mate for `P0` up to degree 14. Combined with the
  valuation proof of section 7, the bounded search is a confirmation, not the
  evidence.

### 8.2 `P-S12-unit-fibre-deg.py` (L3, positive / negative / mutation controls)

The script computes `mu` and each `deg(Q|_C)` as the exact `C`-dimension of a
zero-dimensional quotient ring `C[x,y]/(f, Q - d)` at random rational `d`
(standard-monomial count from a `grevlex` Groebner basis), and checks

    mu  ==  sum over reduced irreducible components C of {P = c} of deg(Q|_C)

at `c = 0, 1, -2` for six pairs. Command:

    python3 P-S12-unit-fibre-deg.py

Full output (50 lines, not truncated):

```
=== identity (Keller, mu=1) ===
  P = x    Q = y    J = 1
  mu (generic # preimages) = 1
  c=0   sum_C deg(Q|_C) = 1    [deg(Q|{x=0})=1 (mult 1 in P-c)]  ->  OK
  c=1   sum_C deg(Q|_C) = 1    [deg(Q|{x - 1=0})=1 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 1    [deg(Q|{x + 2=0})=1 (mult 1 in P-c)]  ->  OK

=== shear (Keller, mu=1) ===
  P = x    Q = x**3 + y    J = 1
  mu (generic # preimages) = 1
  c=0   sum_C deg(Q|_C) = 1    [deg(Q|{x=0})=1 (mult 1 in P-c)]  ->  OK
  c=1   sum_C deg(Q|_C) = 1    [deg(Q|{x - 1=0})=1 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 1    [deg(Q|{x + 2=0})=1 (mult 1 in P-c)]  ->  OK

=== finite non-Keller (x, y^2) ===
  P = x    Q = y**2    J = 2*y
  mu (generic # preimages) = 2
  c=0   sum_C deg(Q|_C) = 2    [deg(Q|{x=0})=2 (mult 1 in P-c)]  ->  OK
  c=1   sum_C deg(Q|_C) = 2    [deg(Q|{x - 1=0})=2 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 2    [deg(Q|{x + 2=0})=2 (mult 1 in P-c)]  ->  OK

=== G_2 = (xy, y^2), J = 0 ===
  P = x*y    Q = y**2    J = 2*y**2
  mu (generic # preimages) = 2
  c=0   sum_C deg(Q|_C) = 2    [deg(Q|{x=0})=2 (mult 1 in P-c); deg(Q|{y=0})=0 (mult 1 in P-c)]  ->  OK
  c=1   sum_C deg(Q|_C) = 2    [deg(Q|{x*y - 1=0})=2 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 2    [deg(Q|{x*y + 2=0})=2 (mult 1 in P-c)]  ->  OK

=== G_3 = (xy, y^3), J = 0 ===
  P = x*y    Q = y**3    J = 3*y**3
  mu (generic # preimages) = 3
  c=0   sum_C deg(Q|_C) = 3    [deg(Q|{x=0})=3 (mult 1 in P-c); deg(Q|{y=0})=0 (mult 1 in P-c)]  ->  OK
  c=1   sum_C deg(Q|_C) = 3    [deg(Q|{x*y - 1=0})=3 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 3    [deg(Q|{x*y + 2=0})=3 (mult 1 in P-c)]  ->  OK

=== F_2 = (x, x y^2 + y), non-Keller quasi-finite ===
  P = x    Q = x*y**2 + y    J = 2*x*y + 1
  mu (generic # preimages) = 2
  c=0   sum_C deg(Q|_C) = 1    [deg(Q|{x=0})=1 (mult 1 in P-c)]  ->  *** FAILS (DEG) ***
  c=1   sum_C deg(Q|_C) = 2    [deg(Q|{x - 1=0})=2 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 2    [deg(Q|{x + 2=0})=2 (mult 1 in P-c)]  ->  OK

=== F_3 = (x, x y^3 + y), non-Keller quasi-finite ===
  P = x    Q = x*y**3 + y    J = 3*x*y**2 + 1
  mu (generic # preimages) = 3
  c=0   sum_C deg(Q|_C) = 1    [deg(Q|{x=0})=1 (mult 1 in P-c)]  ->  *** FAILS (DEG) ***
  c=1   sum_C deg(Q|_C) = 3    [deg(Q|{x - 1=0})=3 (mult 1 in P-c)]  ->  OK
  c=-2  sum_C deg(Q|_C) = 3    [deg(Q|{x + 2=0})=3 (mult 1 in P-c)]  ->  OK

```

Reading of the output:
* **positive controls (identity, shear, `(x,y^2)`)**: `(DEG)` holds at every
  tested `c`, including `c = 0`.
* **positive controls with `J = 0` (`G_2 = (xy,y^2)`, `G_3 = (xy,y^3)`)**:
  `(DEG)` still holds at the degenerate value `c = 0`, where the fibre is
  reducible and the component `{y = 0}` is contracted and contributes
  `deg(Q|_C) = 0`. This checks the bookkeeping of the sum over components.
* **negative / mutation controls (`F_2, F_3 = (x, x y^m + y)`, the standing
  non-Keller quasi-finite family)**: `(DEG)` **FAILS** at `c = 0` and only
  there, `sum_C deg(Q|_C) = 1 < m = mu`. This is precisely the configuration
  `{x = 0} subset S_F` which Step 1 of the proof of L3 excludes for a Keller
  pair via `CHAU04-T1`. The control therefore shows that the Keller hypothesis
  is genuinely load-bearing in L3 and that the script is able to detect a
  failure of the identity.


---

## 9. C2 -- the exact-plane-curve family is not a Keller fibre (PROVED-HERE)

`docs/exact-plane-curve-obstruction.md` builds, for every `g >= 1`, a smooth
closed irreducible plane curve `C = {H = 0}` of genus `g` with nonconstant
units `f, p, z` and with `Y dX` exact. Section 6 above shows that this family
also satisfies the *entire* unit-power `(FIB)` bookkeeping exactly. So it is
the natural candidate for a D0/18 survivor. It is not one:

**Statement.** For every `g >= 1` the point `(0,0)` is a critical point of
`H` with `H(0,0) = -1`. Consequently `H` is not a submersion on `A^2`, and
`C = {H = 0}` is **not** the full reduced fibre of any Keller polynomial `P`.

*Proof.* `n = 2g+1 >= 3`, `f = X^n - X`, `p = f' = n X^{n-1} - 1`,
`p' = n(n-1) X^{n-2}`, `W = p^2 Y + p'`, `H = 4 f W^2 - p^6`. At `X = 0`:
`f(0) = 0`, `p(0) = -1`, `p'(0) = 0` (here `n >= 3` is used), so
`W(0,0) = p(0)^2 * 0 + p'(0) = 0`. Then

    H(0,0)   = 4*0*0 - (-1)^6 = -1,
    H_Y      = 8 f W p^2,                       H_Y(0,0) = 0   (f(0)=0),
    H_X      = 4 f' W^2 + 8 f W W_X - 6 p^5 p', H_X(0,0) = 0
               (W(0,0)=0, f(0)=0, p'(0)=0).

So `(0,0)` is a critical point of `H`. Now suppose `P` is Keller and the
reduced fibre `{P = c}` equals `C` and is irreducible. Then `P - c` and `H`
have the same zero set and `H` is irreducible, so `P - c = lambda H^k` for
some `lambda in C^*`, `k >= 1`. If `k >= 2` then `P_x = lambda k H^{k-1} H_x`
vanishes on `C`, contradicting (K1); so `k = 1` and `P = lambda H + c`. Then
`P_x(0,0) = P_y(0,0) = 0`, contradicting the Keller identity
`P_x Q_y - P_y Q_x = kappa != 0` at `(0,0)`. []

*Scope.* The argument uses that `C` is the **whole** reduced fibre. If `C` were
only one component of a reducible fibre, `P - c = lambda H G` and the critical
point of `H` at `(0,0)` (which is off `C`, since `H(0,0) = -1`) could be
absorbed by `G`. D0/18 assumes `P` irreducible, so the relevant case is the
one excluded.

Command:

    python3 P-S12-unit-fibre-hyperell.py

Full output (57 lines, not truncated):

```
sympy 1.14.0
=== g = 1, n = 3 ===
  f = X**3 - X,  p = 3*X**2 - 1,  p' = 6*X
  deg H = 13
  res(f,p)  = -4  -> f, p have no common zero
  res(p,pp) = -36  -> p, p' have no common zero
  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p'^2 != 0
  (2 f W)^2 - f*p^6 - f*H == 0 : True
  --- submersion test for H on A^2 ---
  H(0,0)   = -1
  H_X(0,0) = 0
  H_Y(0,0) = 0
  => (0,0) is a critical point of H with critical value -1 : H is NOT a submersion on A^2.

=== g = 2, n = 5 ===
  f = X**5 - X,  p = 5*X**4 - 1,  p' = 20*X**3
  deg H = 24
  res(f,p)  = -256  -> f, p have no common zero
  res(p,pp) = -160000  -> p, p' have no common zero
  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p'^2 != 0
  (2 f W)^2 - f*p^6 - f*H == 0 : True
  --- submersion test for H on A^2 ---
  H(0,0)   = -1
  H_X(0,0) = 0
  H_Y(0,0) = 0
  => (0,0) is a critical point of H with critical value -1 : H is NOT a submersion on A^2.

=== g = 3, n = 7 ===
  f = X**7 - X,  p = 7*X**6 - 1,  p' = 42*X**5
  deg H = 36
  res(f,p)  = -46656  -> f, p have no common zero
  res(p,pp) = -5489031744  -> p, p' have no common zero
  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p'^2 != 0
  (2 f W)^2 - f*p^6 - f*H == 0 : True
  --- submersion test for H on A^2 ---
  H(0,0)   = -1
  H_X(0,0) = 0
  H_Y(0,0) = 0
  => (0,0) is a critical point of H with critical value -1 : H is NOT a submersion on A^2.

=== g = 4, n = 9 ===
  f = X**9 - X,  p = 9*X**8 - 1,  p' = 72*X**7
  deg H = 48
  res(f,p)  = -16777216  -> f, p have no common zero
  res(p,pp) = -722204136308736  -> p, p' have no common zero
  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p'^2 != 0
  (2 f W)^2 - f*p^6 - f*H == 0 : True
  --- submersion test for H on A^2 ---
  H(0,0)   = -1
  H_X(0,0) = 0
  H_Y(0,0) = 0
  => (0,0) is a critical point of H with critical value -1 : H is NOT a submersion on A^2.

=== g = 5, n = 11 ===
  f = X**11 - X,  p = 11*X**10 - 1,  p' = 110*X**9
  deg H = 60
  res(f,p)  = -10000000000  -> f, p have no common zero
  res(p,pp) = -259374246010000000000  -> p, p' have no common zero
  on {f=0}: H = -p^6 != 0 ;  on {p=0}: H = 4 f p'^2 != 0
  (2 f W)^2 - f*p^6 - f*H == 0 : True
  --- submersion test for H on A^2 ---
  H(0,0)   = -1
  H_X(0,0) = 0
  H_Y(0,0) = 0
  => (0,0) is a critical point of H with critical value -1 : H is NOT a submersion on A^2.

--- mutation control: a genuine submersion must pass the same test ---
  P = X            (P_X,P_Y) = [1]  submersion: True
  P = X^2 Y + X    (P_X,P_Y) = [1]  submersion: True
  P = Y + X^3      (P_X,P_Y) = [1]  submersion: True
--- mutation control: a non-submersion must fail it ---
  P = X Y          (P_X,P_Y) = [X, Y]  submersion: False
  P = X Y - 1      (P_X,P_Y) = [X, Y]  submersion: False
  P = X^2 Y        (P_X,P_Y) = [X**2, X*Y]  submersion: False
```

Reading of the output:
* `res(f,p) != 0` and `res(p,p') != 0` for `g = 1..5`: `f` and `p` have no
  common zero and `p` has only simple roots, which is what makes `f`, `p` units
  on `C` (on `{f=0}`, `H = -p^6 != 0`; on `{p=0}`, `H = 4 f p'^2 != 0`) and
  what makes `e(z) = 2` at each of the `4g` neutral punctures in section 6.
* `(2 f W)^2 - f p^6 - f H == 0` is the identity `z^2 = f` on `C` for
  `z = 2 f W / p^3`.
* `H(0,0) = -1`, `H_X(0,0) = H_Y(0,0) = 0` for `g = 1,...,5`: the critical
  point, as proved above for all `g`.
* mutation controls: the submersion test returns `(P_X,P_Y) = (1)` for the
  genuine submersions `X`, `X^2 Y + X`, `Y + X^3`, and a nonunit ideal for
  `XY`, `XY - 1`, `X^2 Y`. The test is not vacuous in either direction.

---

## 10. The attempt on the actual D0/18 target, and where it stops

The task asked whether `(FIB)` gives a contradiction or a construction on
`d_C = d * deg(z)`, `chi(C) = d_C - E_C`. Section 6 answers the first half:
**provably not a contradiction**. What remains is the attempt that goes one
step further, using `(ESC)` *locally* and the missing-sheet budget `(E2)`.
It gets a conditional exclusion of one stratum, and stops at a named place.

**The stratum.** Take the D0/18 survivor with `n_0 = 0`, i.e. every puncture
of `C` is a zero or a pole of `z`. By `(*)` of section 6, `chi(C) = 0`, so
`(g,n) = (0,2)` and `C ~= C^*`. Then `r = s = 1`, `div(z) = L p_1 - L p_2`,
`z` is a coordinate power on `C^*`, `Q|_C = const * t^{dL}` and by `(**)`
`mu = dL`. The single escaping puncture `p_1` has `Q`-value `0`, so
`(0,0) in S_F` and, since `n_0 = 0`, **`(0,0)` is the only escaping value of
this fibre**. Also `E_C = d_C = mu`.

**The intended contradiction.** `(ESC)` in its local form (framework section 3)
reads `E(c) = sum_i m_i nu_i(c)` with `nu_i(c) = #(h_i cap {P = c})`. By
`CHAU04-T1`, `P` restricted to the normalisation `h_i^nu ~= A^1` is a
nonconstant polynomial of degree `m'_i r >= 1`, hence **surjective**: every
component of `S_F` meets the line `{P = 0}`. If every meeting point carried an
escaping puncture, all `k` components would have to pass through `(0,0)` and
only there, giving `nu_i(0) = 1` for all `i` and

    mu = E(0) = sum_i m_i * 1 = sum_i m_i ,

which contradicts `(E2)`'s budget `sum_i m_i <= mu - 1`.

**First unsupported step (exact).** The step

> every point of `S_F cap {P = c}` carries at least one escaping puncture of
> the reduced fibre `{P = c}`

is **not proved here and is not proved in the framework**. Only the inclusion
in the opposite direction is unconditional: the escaping values of `{P = c}`
lie in `S_F cap {P = c}`. The claimed converse is exactly the local
computation of framework section 3 ("on `Y` near a point `y` of `E_j` over
`q`, the fibre curve is `z^{e_j} = s^I` ..."), which is an `(F)` item, and the
same paragraph states that "the singular-point corrections are the part to be
worked out exactly". In the stratum above all `k` components of `S_F` would
pass through `(0,0)`, so for `k >= 2` the point `(0,0)` is a singular point of
`S_F` and the local formula is exactly in its uncontrolled regime.

A second, independent conditionality: `(E2)` is `INDEPENDENT-PASS with scope`
only under "the `E_j` are disjoint smooth affine lines".

**What survives as a conditional statement (CONJECTURE, clearly labelled).**
Let `(P,Q)` be a Keller counterexample whose fibre `{P = 0}` is irreducible and
carries a unit `z` with `Q|_{P=0} = z^d`, `d >= 2`, and with `n_0 = 0`.
Assume (a) the framework's local `(ESC)` formula holds at `(0,0)`, and (b)
`(E2)` holds at its stated scope. Then `sum_i m_i = mu` contradicts
`sum_i m_i <= mu - 1`, so the stratum is empty. **Neither (a) nor (b) is
established here**, and the complementary stratum `n_0 >= 1` (where `chi(C) < 0`
and `C` has higher genus or more punctures) is untouched.

**Two unconditional by-products of the attempt** (both PROVED-HERE, given
`CHAU04-T1`):

* **B1.** Every irreducible component of `S_F` meets every line `{P = c}`,
  because `P` is a nonconstant polynomial on `h_i^nu ~= A^1` (Jelonek) of
  degree `m'_i r >= 1` (Chau), hence surjective onto `C`.
* **B2.** In the `n_0 = 0` stratum, `(0,0)` is an omitted value of `F`
  (`z` is a unit, so `Q|_C` never vanishes on `C`; and no other fibre meets
  `{P=0}`), and the *whole* retained degree over the generic point of
  `{P = 0}` is `mu` by L3'. So the missing weight at `(0,0)` is `mu` while the
  missing weight along the generic point of `{P=0}` is `0`: the omission is
  strictly codimension two. This is `D0/20` section 6, now with the
  restriction-degree input repaired (section 4).

---

## 11. Status table

| # | Statement | Status |
|---|---|---|
| L1 | `O(C)^*/C^* ~= ker(Div_0 -> Pic^0(Cbar))`; `n=1 => O(C)^*=C^*`; `g=0,n>=2 => Z^{n-1}` | PROVED-HERE (classical) |
| L2 | `(FIB)`: `d_C = chi(C) + E_C` for every Keller fibre component | PROVED-HERE (upgrades framework `(F)`) |
| L3 | `(DEG)`: `mu = sum_C d_C` at **every** value `c` | PROVED-HERE, conditional on imported `CHAU04-T1` |
| L3' | irreducible fibre `=> deg(Q\|_C) = mu` | same; **repairs D0/20's first unsupported bridge** |
| L4 | one Q-pole and no escaping puncture `=> O(C)^* = C^*` | PROVED-HERE |
| L4' | one-puncture fibre component: `(g,n,chi,d_C,E_C) = (0,1,1,1,0)`, `C ~= A^1` | PROVED-HERE |
| L4'' | irreducible one-puncture fibre `=> mu = 1` (automorphism) | PROVED-HERE (not novel; = Abhyankar-Moh route) |
| L5 | on a unit-power fibre `(FIB)` `<=>` Riemann-Hurwitz for `z`: **vacuous** | PROVED-HERE (negative / no-go) |
| L5(**) | `mu = d * deg(z)`, hence `d \| mu` | PROVED-HERE given L3' |
| C1 | `P0 = x^2y+x` is a submersion with irreducible `C^*` fibres carrying the nonconstant unit `x`, and has **no** polynomial Jacobian mate | PROVED-HERE + EXACT-COMPUTATION (deg <= 14) |
| C2 | no member of the `exact-plane-curve-obstruction` family is the full reduced fibre of a Keller `P` | PROVED-HERE + EXACT-COMPUTATION (`g = 1..5`) |
| S1 | `n_0 = 0` stratum of D0/18 is empty | CONJECTURE, conditional on the `(F)` local `(ESC)` formula at a singular point of `S_F` and on `(E2)`'s scope |
| target | an irreducible Keller fibre cannot carry a nonconstant unit `z` with `Q\|_C = z^d` | **OPEN** -- not resolved, and L5 shows the Euler package alone cannot resolve it |

---

## 12. Controls run

**Positive.** identity `(x,y)`; shear `(x, y+x^3)`; finite `(x,y^2)`;
`G_2=(xy,y^2)`, `G_3=(xy,y^3)` (contracted component contributes `0`);
mate solver finds `y`, `-x`, `-x` for `P = x`, `y+x^5`, `y+x^2+x^3`; submersion
test returns `(1)` for `x`, `x^2y+x`, `y+x^3`.

**Negative.** `F_2, F_3 = (x, x y^m + y)`: `(DEG)` fails exactly at `c = 0`,
the value where `{x=0} subset S_F`, i.e. exactly where the Keller input of L3
is unavailable. Submersion test returns a nonunit ideal for `xy`, `xy-1`,
`x^2y`.

**Mutation.** `P1 = P0 o (x, y+x) = x^3 + x^2 y + x` (right-equivalent to `P0`,
must also be mate-free): confirmed mate-free to degree `10`. Kernel control:
the full `J(P0,Q) = 0` solution space in degree `<= 4` is recovered as
`C + C*P0`, which is the correct `ker J(P0,-)` in that range, so the linear
solver is not silently returning empty systems.

**Controls NOT run.** No modular, floating-point or random-jet experiment was
used anywhere; all computations are exact over `Q`. No Lean, no repository
gate, no `scripts/gate.py`, no independent second implementation of the
Groebner dimension count. Nothing was written to `/home/ert/proj/jc2`.

---

## 13. Literature comparison

* **L1** is the standard exact sequence
  `0 -> C^* -> O(C)^* -> Div_0({punctures}) -> Pic^0(Cbar)` for a smooth affine
  curve; textbook (e.g. the unit theorem for affine curves / Rosenlicht).
  Not novel; written out because D0/18 section 4 leaves "smooth affine curves
  can have nonconstant units" unquantified and the precise criterion is what
  the passport needs.
* **L2** is Riemann-Hurwitz for `Q|_Cbar`; the only nonstandard ingredient is
  the Keller input `dq != 0` on `C`. This is exactly the framework's `(FIB)`,
  which was marked `(F)`; it is now proved.
* **L3** uses `JEL93-T15` (Jelonek 1993, nonproper value set is a curve /
  finite etale off `S_F`) and `CHAU04-T1` (Chau, Ann. Polon. Math. 84 (2004),
  Theorem 1), both at `QUOTED-CHECKED` status in
  `docs/literature-statements.yaml`. I did **not** read the primary Chau text
  in this round; the statement is used exactly as recorded there, including its
  recorded frame caveat (`deg = deg_y`), and the only consequence extracted is
  "the first target coordinate is nonconstant on every component of `S_F`",
  which is frame-independent because right composition does not move the
  target. *Verify at theorem level before this becomes load-bearing for a
  published claim.*
* **L4''** coincides with the classical consequence of Abhyankar-Moh-Suzuki
  (a closed `A^1` in `A^2` is a coordinate). No novelty claimed; the value is
  that the framework identities reproduce it, which is a real cross-check of
  `(FIB)` + `(DEG)`.
* **L5** has no literature counterpart that I checked; it is a statement about
  *this* framework's identities, not about the mathematics of plane curves.
  It is a no-go, so priority is not an issue.
* **C2** concerns an internal repository construction
  (`docs/exact-plane-curve-obstruction.md`, author construction of
  9 September 2026, review pending). I did not re-verify its genus claim; I
  verified the unit and `z^2 = f` claims by resultants and by an exact
  polynomial identity, and I added the new submersion test.

---

## 14. Admissibility filter (framework section 4)

* (a) The conclusions are not equivalent to JC2 for the pair: L1-L5 are
  statements about a single fibre and about `mu`; the target stays open.
* (b) The Keller hypothesis is used in named places: `dP ^ dQ` nowhere zero
  (L2, L5(i)); non-contraction (L2, `d_C >= 1`); finite-etale-off-`S_F` and
  `CHAU04-T1` (L3); constancy of `J` at a point (C2).
* (c) Finite decisive tests were run: three exact scripts, section 8 and 9.
* (d) `docs/route-ledger.md` was grepped for `unit`, and the D0 unit-power
  entry (line 1978ff) is the live record this packet addresses; the
  `blocked_inferences` block of `docs/proof-graph.yaml` was grepped for
  `unit`, `puncture`, `fibre`, `restriction`, `degree`, `line`, `nonproper`,
  `euler`: no entry blocks this route. The route is not a P-only argument and
  not a fixed-jet argument.
