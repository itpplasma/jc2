# P-S09 — Infinity asymmetry of the P-pencil and the Q-pencil against S_F

**Author route.** Executor packet for idea S09 (`infinity-asymmetry`), Opus
agent, 20 September 2026. Repository `/home/ert/proj/jc2` read-only; all work
under `scratchpad/unblock/`.

**Status.** Mixed, itemised per statement below:

| # | statement | status |
|---|---|---|
| L1 | puncture dichotomy `n_inf(C) = n_Q(C) + n_esc(C)` | PROVED-HERE |
| L2 | fibrewise Riemann–Hurwitz (FIB) of the framework | PROVED-HERE (uses Keller) |
| L3 | `sum_C d_C = mu` for every `c` with the line `P=c` not inside `S_F` | PROVED-HERE |
| L4 | `I_O(hbar_i, {P=c}) = m'_i (s-r)` for every `c`; `I_O(hbar_i, L_inf) = m'_i s`; Q-lines meet `hbar_i` only affinely, in `m'_i s` points | PROVED-HERE (given Chau's parametrisation) |
| L5 | tangent cone of `hbar_i` at `O` is `L_inf^{m'_i(s-r)}`; the P-lines are **transverse** to the branch, not tangent | PROVED-HERE (corrects the task statement) |
| L6 | blown-up picture: `Sbar'_F . E = m'_i(s-r)` concentrated over `P = infinity`; `Sbar_F . E' = 0` for the Q-pencil | PROVED-HERE |
| L7 | `E(c) = r W` for generic `c`, `E'(d) = s W` for generic `d` — the generic case of the framework's (ESC) | PROVED-HERE modulo two named classical imports (I1),(I4) |
| L8 | `mu = chi(F_gen) + rW = chi(F'_gen) + sW`; the integer `t` of Chau 1999 Thm C equals `-W` | PROVED-HERE on top of L2,L3,L7 |
| L9 | `lambda_P = rW-(mu-1)`, `lambda_Q = sW-(mu-1)`, `rW >= mu+2`, `sW >= mu+2` | CONDITIONAL (imports Suzuki–Hà–Lê and CHAU99-T46) |
| L10 | `n_esc(F_gen) = r*Phi`, `n_esc(F'_gen) = s*Phi`, `Phi = sum_i m'_i sum_{j/i} f_j` | PROVED-HERE (same proof as L7) |
| L11 | ramification inequality `r*Sigma_ram <= 2mu - 2 + 2 g_P`, `s*Sigma_ram <= 2mu - 2 + 2 g_Q` | CONDITIONAL (uses L7,L10 and primitivity) |
| L12 | Puiseux data of `hbar_i` at `O` versus the branches at infinity of the P-fibres | **OPEN / negative** — see §7.3, with the exact first unsupported step |
| L13 | `r*Sigma_ram >= mu-1+2g_P`; a counterexample has a **ramified** missing divisor (`e_j >= 2` for some `j`) | PROVED-HERE modulo (I1),(I4) |
| — | numerical verification of L1–L5 and of the corrected identity `mu = chi + E + R` on five controls | EXACT-COMPUTATION |

**What is new.** (i) An exact intersection-theoretic account of the asymmetry
between the two pencils at the single point at infinity of `S_F`, including the
correction that the P-lines are *transverse* to the branch of `S_F` at `O`
(the excess `m'_i(s-r)` is the multiplicity of the branch, not a tangency).
(ii) A complete proof of the *generic* case of the framework's unreviewed
identity (ESC), from which (iii) the unnamed integer `t` in Chau 1999
Theorem C is identified as `t = -W = -sum_i m_i m'_i`, and (iv) the passport
bound `sum_i m_i m'_i >= (mu+2)/r`. (v) L13: a Keller counterexample must have
at least one **ramified** missing divisor, `e_j >= 2`, quantitatively
`r * sum_i m'_i sum_{j/i} f_j (e_j-1) >= mu - 1 + 2 g_P`. (vi) A negative
result on the idea itself: after the single blowup resolving the base point of
the P-pencil, the point at infinity of the line `P=c` is not on the closure of
`S_F` for any finite `c`, so the shared point `[0:1:0]` carries no information
beyond the degree counts (§7.3).

**What it does NOT claim.** Nothing here excludes any counterexample; every
statement is a *constraint on the passport*, and none of them is a detector,
let alone a mechanism. The singular-point corrections of (ESC) (non-generic
`c`, singular points of `S_F`, tangential P-lines) are **not** proved here —
only the generic case is. (E1) is not touched. The relation asked for in
task item (c) between the Puiseux data of `h_i` at infinity and the branches
at infinity of the P-fibres is **not** established; §7 records why, and what
the actual obstruction is.

---

## 1. Setting and conventions

Notation is the framework's (`00-framework.md`). `P,Q in C[x,y]`, `J(P,Q)=1`,
`F=(P,Q): X = A^2 -> T = A^2`, `mu = [L:K]`, `deg P = K r`, `deg Q = K s`,
`gcd(r,s)=1`, and throughout §§3–7 we assume **`s > r >= 1`** (the case
`r=s=1` is `deg P = deg Q` and is excluded by the standing hypothesis
`gcd(r,s)=1, r<s` unless `r=s=1`, which forces an automorphism by the classical
equal-degree results and is not the sector under study).

Target coordinates: `(u,v)` on `T`, so `u = P`-value and `v = Q`-value.
Compactify `T subset P^2` with homogeneous coordinates `[u:v:w]`, `T = {w != 0}`,
`L_inf = {w=0}`.

* **P-lines** are the target lines `{u = c}`; their closures `{u = c w}` all
  pass through `O := [0:1:0]`. The pencil of lines through `O` is exactly
  `{ {u = cw} : c in C } union {L_inf}`.
* **Q-lines** are the target lines `{v = d}`; their closures `{v = dw}` all pass
  through `O' := [1:0:0]`.
* Chau (CHAU04-T1 / CHAU04-C2, registry `docs/literature-statements.yaml`):
  each component `h_i` of `S_F` is the image of a proper polynomial
  parametrisation `xi -> (a_i(xi), b_i(xi))` with
  `deg a_i = m'_i r`, `deg b_i = m'_i s`, and `Sbar_F cap L_inf = {O}`.
  We use this as an **imported hypothesis** (QUOTED-CHECKED in the registry);
  every statement below that consumes it is marked.

Two elementary remarks used repeatedly.

* **(R1) Properness of `P` and of `Q` on each `h_i^nu = A^1`.** Since
  `deg a_i = m'_i r >= 1` and `deg b_i = m'_i s >= 1`, both `P|_{h_i^nu}` and
  `Q|_{h_i^nu}` are non-constant polynomials in one variable, hence proper.
  In particular, **along `S_F`, `|P| -> infinity` if and only if
  `|Q| -> infinity`**, and this happens only at the single place at infinity.
* **(R2) `h_i` is not a P-line and not a Q-line**, because `deg a_i >= 1` and
  `deg b_i >= 1`. Hence Bezout applies to `hbar_i` against every line of either
  pencil.

---

## 2. (a) The puncture dichotomy — L1, L2, L3

**L1 (PROVED-HERE).** *Let `c in C` and let `C` be an irreducible component of
the fibre `{P = c} subset X = A^2`. Let `Cbar` be the smooth completion of `C`
and `n_inf(C) = #(Cbar \ C)` its number of punctures. Then every puncture `p`
is of exactly one of two kinds:*

* *a **Q-pole**: `Q -> infinity` along the branch; the image of the branch
  converges in `P^2` to `O = [0:1:0]`, the point at infinity of the P-line
  `{u=cw}`, which is also the unique point of `Sbar_F cap L_inf`;*
* *an **escaping puncture**: `Q` has a finite limit `d`, and then
  `(c,d) in S_F`.*

*Hence `n_inf(C) = n_Q(C) + n_esc(C)`.*

**Proof.** `C` is a smooth affine curve (`dP` is nowhere zero, so every fibre of
`P` is smooth and reduced), closed in `A^2`. A puncture `p` of `Cbar` is a place
of the function field of `C` at which the coordinate functions `x,y` are not
both regular, i.e. a branch along which `(x,y) -> infinity` in `A^2`. Let `t` be
a local parameter at `p`. `Q|_C` is a rational function on `Cbar`; either it has
a pole at `p` or a finite value `d = Q(p)`. These are exclusive and exhaustive.

*First case.* `P ≡ c` on `C`, so the image of the branch is
`[c : Q(t) : 1] = [c/Q(t) : 1 : 1/Q(t)] -> [0:1:0] = O`. That `O` is the unique
point of `Sbar_F` on `L_inf` is Chau's CHAU04-C2 (imported).

*Second case.* `F(branch) -> (c,d) in T`, while the source branch leaves every
compact subset of `A^2`. Hence `F` is not proper over any neighbourhood of
`(c,d)`, i.e. `(c,d) in S_F` by definition of the non-properness set. ∎

**L2 (PROVED-HERE, framework identity (FIB)).** *With the notation above, put
`d_C := deg(Q|_C : Cbar -> P^1)`, `g` the genus of `Cbar`, and for a puncture
`p` let `e_p` be the ramification index of `Q` at `p`. Then `d_C` is finite and*

        d_C = chi(C) + E_C ,    E_C := sum over escaping punctures of e_p ,
        chi(C) = 2 - 2g - n_inf(C) .

**Proof.** `Q|_C` is non-constant: otherwise `F` would contract `C`, impossible
because a contracted curve `{g=0}` satisfies `g | J` and `J` is a nonzero
constant. So `Q|_C : Cbar -> P^1` is a finite morphism of some degree `d_C >= 1`.

*No affine ramification (this is where Keller enters).* At every point
`z in C`, `dP` and `dQ` are linearly independent, because
`dP ^ dQ = J dx ^ dy` and `J != 0`. The tangent line `T_z C` is `ker dP_z`, so
`dQ|_{T_z C} != 0`, i.e. `Q|_C` is unramified at `z`. Thus all ramification of
`Q|_C : Cbar -> P^1` sits over `Q = infinity` or at the escaping punctures.

Riemann–Hurwitz for `Q|_C`:
`2g - 2 = -2 d_C + sum_{all points} (e - 1)`. The points with `e > 1` lie in
`Cbar \ C`. Over `infinity`, the fibre of `Q|_C` is exactly the set of Q-poles,
so `sum_{Q-poles} e_p = d_C` and those points contribute `d_C - n_Q(C)`. The
escaping punctures contribute `E_C - n_esc(C)`, where `e_p = ord_p(Q - Q(p))`.
Hence
`2g - 2 = -2 d_C + (d_C - n_Q) + (E_C - n_esc) = -d_C - n_inf(C) + E_C`,
i.e. `d_C = 2 - 2g - n_inf(C) + E_C = chi(C) + E_C`. ∎

*Remark (sharpness).* Without the Keller hypothesis the identity is **false**:
the correct general form is `d_C = chi(C) + E_C + R_C` with `R_C` the total
affine ramification of `Q|_C`. Control 4 in §6 exhibits
`F_2 = (x, x y^2 + y)` with `R_C = 1`, and control 5 exhibits `(x,y^2)` with
`R_C = 1`. Both are EXACT-COMPUTATION.

**L3 (PROVED-HERE).** *If the line `{u=c}` is not contained in `S_F`, then*
`sum_{C component of {P=c}} d_C = mu`.
*For a Keller pair this holds for **every** `c`.*

**Proof.** `F` is étale, so over every point `(c,d) notin S_F` the fibre
`F^{-1}(c,d)` is finite with exactly `mu` points (the covering
`X \ F^{-1}(S_F) -> T \ S_F` is finite étale of degree `mu`). The line `{u=c}`
meets `S_F` in a proper closed subset by hypothesis, so for all but finitely
many `d` we have `(c,d) notin S_F`, and then
`mu = #F^{-1}(c,d) = sum_C #{z in C : Q(z)=d} = sum_C d_C`
for `d` also avoiding the finitely many branch values of the maps `Q|_C`.
For a Keller pair no `h_i` is a P-line by (R2), so no P-line lies in `S_F`. ∎

*Control.* In `F_2 = (x, xy^2+y)` (non-Keller) the line `u=0` **is** the
non-properness set and there `sum_C d_C = 1 < 2 = mu`; §6 control 4. This shows
the hypothesis of L3 is not decorative.

---

## 3. (b) The two pencils at infinity — L4, L5

Fix a component `h = h_i` of `S_F`, write `m' = m'_i`, and let
`xi -> (a(xi), b(xi))`, `deg a = m'r`, `deg b = m's`, be Chau's **proper**
parametrisation (imported; properness is the caveat recorded at DERIVED-NOGRAPH
in the registry and is used essentially — see the mutation control M3 in §6).

Because the parametrisation is proper, `hbar` (the projective closure) has
degree `deg hbar = max(m'r, m's) = m' s`, the normalisation of `h` is `A^1` with
the single place at infinity `xi = infinity`, and distinct parameters give
distinct branches.

**Local place at `O`.** Work in the chart `v != 0` with coordinates
`(U,W) = (u/v, w/v)`, so that `O = (0,0)`, `L_inf = {W=0}` and the P-line
`{u=cw}` is `{U = cW}`. With `t := 1/xi`,

        U(t) = a(1/t)/b(1/t) = (A/B) t^{m'(s-r)} (1 + O(t)),
        W(t) = 1/b(1/t)      = (1/B) t^{m' s}     (1 + O(t)),

where `A,B` are the leading coefficients of `a,b`. So the place at `O` is the
single branch `gamma` with

        ord_t U = m'(s-r),     ord_t W = m' s.

**L4 (PROVED-HERE, given Chau).**

        I_O(hbar, {u = c w}) = m'(s-r)   for every c in C  (including c=0),
        I_O(hbar, L_inf)     = m' s ,
        I_{O'}(hbar, {v = d w}) = 0 ,
        sum over affine points q of I_q(hbar, {u=c}) = m' r ,
        sum over affine points q of I_q(hbar, {v=d}) = m' s .

**Proof.** For a line `L` and a curve `h`, `L` smooth, the local intersection
multiplicity at a point `q` equals the sum over the branches of `h` at `q` of
`ord(L o branch)` (standard; smoothness of one of the two curves is what makes
the branchwise valuation computation legitimate). At `O` the curve has the
single branch `gamma`, and
`ord_t(U - cW) = min(m'(s-r), m's) = m'(s-r)` because `s-r < s` — the two
leading terms cannot cancel, for any `c`, since their `t`-orders differ.
`ord_t(W) = m's` gives the second line. `O'` is not on `hbar`: the leading form
of the homogenised equation is a power of `u` (Chau: unique point at infinity
`O`), so `hbar cap L_inf = {O}` and `O' notin hbar`.
For the affine counts: the affine intersections of `{u=c}` with `h`, summed
over affine `q` with multiplicity, equal `sum_{xi in C} ord_xi(a(xi)-c) = deg a
= m'r`; likewise `deg b = m's` for `{v=d}`. Bezout closes the loop:
`m'r + m'(s-r) = m's = 1 * deg hbar` and `m's + 0 = m's`. ∎

**L5 (PROVED-HERE; corrects the task statement).** *The tangent cone of `hbar`
at `O` is `L_inf^{m'(s-r)}`. The multiplicity of `hbar` at `O` is `m'(s-r)`.
Consequently the P-lines are **transverse** to the branch `gamma` at `O` — they
realise the minimum possible intersection number `mult_O(hbar)` — and the only
tangent line of `hbar` at `O` is the line at infinity, with contact
`I_O = m's`.*

**Proof.** `mult_O(hbar) = min over lines L through O of I_O(hbar, L)`, and by
L4 this minimum is `m'(s-r)`, attained by every P-line, while `L_inf` gives the
strictly larger value `m's`. A branch of multiplicity `mult` has tangent cone
`ell^{mult}` where `ell` is the unique line with `I_O > mult`; here
`ell = L_inf`. ∎

*Why this matters.* The task formulation ("the P-lines are tangent to `S_F` at
infinity to that order") would suggest that the excess of `m'(s-r)` over `1` is
a contact phenomenon that could be broken by moving `c`. It is not: it is the
multiplicity of the singular branch of `Sbar_F` at `O`, identical for every `c`,
including `c=0`. Any argument that tries to gain information by choosing a
special `c` at infinity is therefore dead on arrival. This is the first exact
control this packet contributes.

---

## 4. The resolved pencils — L6

Let `Z := Bl_O P^2` with exceptional curve `E ≅ P^1` and
`sigma: Z -> P^2`. The pencil of lines through `O` becomes a morphism
`p: Z -> P^1` whose fibres are the strict transforms of the lines through `O`;
`E` is a section of `p`, and `Ltilde_inf = p^{-1}(infinity)`. The affine target
is `T = Z \ (E union Ltilde_inf)`.

**Explicit coordinates (useful, PROVED-HERE).** On the chart of `Z` containing
all of `E` except the point `E cap Ltilde_inf`, put `zeta := U/W` and `W`.
Then `zeta = (u/v)/(w/v) = u/w = P` and `W = w/v = 1/Q`. So

        near E, Z has coordinates (P, 1/Q),  E = {1/Q = 0},  p = first coord.

`E` is thus literally *the locus of points at infinity of the P-lines*,
coordinatised by the value of `P`.

**L6 (PROVED-HERE, given Chau).** *Let `h'_i` be the strict transform of
`hbar_i` in `Z` and `omega := E cap Ltilde_inf`. Then*

        h'_i . p^{-1}(c) = m'_i r   for every finite c, all of it affine;
        h'_i . E = m'_i (s-r),  concentrated at the single point omega,
        i.e. over P = infinity;
        for every finite c,  p^{-1}(c) cap E = {epsilon_c}  is NOT on h'_i .

*For the Q-pencil, blow up `O'` instead: since `O' notin Sbar_F`, the strict
transform of `Sbar_F` is `Sbar_F` itself and*

        Sbar_F . E' = 0 ,   Sbar_F . (Q-line fibre) = m'_i s, all of it affine.

**Proof.** `h'_i = sigma^* hbar_i - mult_O(hbar_i) E` and
`p^{-1}(c) = sigma^*(line) - E`. Using L4–L5,
`h'_i . p^{-1}(c) = m's - m'(s-r) = m'r` and `h'_i . E = mult_O = m'(s-r)`.
The branch `gamma` has tangent `L_inf` (L5), so its strict transform meets `E`
at the point of `E` corresponding to the direction `L_inf`, namely `omega`;
therefore the whole intersection with `E` sits at `omega`, and `epsilon_c` for
finite `c` is not on `h'_i`. For `Q`, `O' notin Sbar_F` by L4. ∎

**Reading of L6 — this is the asymmetry, stated exactly.**

1. In the *unresolved* target `P^2`, the point at infinity of every P-line is
   the point `O` at which `Sbar_F` meets `L_inf`; the point at infinity of every
   Q-line is `O' notin Sbar_F`. So the P-pencil and `S_F` collide at infinity,
   the Q-pencil does not.
2. *After a single blowup* the collision disappears: for every finite `c`,
   `Sbar_F` misses the point at infinity of the line `P=c`. The collision is
   entirely a base-point artefact and carries **no** extra information beyond
   the numbers `m'_i r`, `m'_i (s-r)`, `m'_i s`.
3. The only genuinely asymmetric residue is the *count*:
   a P-line meets `S_F` in `m'_i r` affine points, a Q-line in `m'_i s`.
   Everything downstream (§5) is a consequence of this single ratio `r : s`.
4. By (R1), on `S_F` itself `P` and `Q` blow up together; the source-side
   counterpart is L1: for a P-fibre, the Q-pole punctures map to
   `epsilon_c in E` and the escaping punctures map to affine points of `S_F`;
   by L6 these two boundary loci are **disjoint** in `Z` for every finite `c`.

---

## 5. Escape counts — L7–L11

### 5.1 Imports used in this subsection

* **(I1) [classical, framework §1]** `A = C[P,Q] subset B`, `Cbar` = integral
  closure of `A` in `L`, `Y = Spec Cbar`; `X = Spec B -> Y` is an open
  immersion and `pi: Y -> T` is finite of degree `mu`; `Y \ X` is a union of
  irreducible curves `E_j`, `pi(E_j) = h_{(j)}` a component of `S_F`, with
  ramification index `e_j` along `E_j` and residue degree `f_j`, and
  `m_i = sum_{j over i} e_j f_j`.
* **(I4) [classical: local structure of a finite normal cover branched along a
  smooth divisor; Abhyankar / purity]** Let `q` be a smooth point of `S_F` lying
  on exactly one component `h_i`. Choose a small bidisc `D = D_sigma x D_tau`
  around `q` with `S_F cap D = {sigma = 0}`. Since `pi` is finite étale of
  degree `mu` over `T \ S_F` (this uses that `F` is étale and proper over
  `T \ S_F`, so `pi^{-1}(T\S_F) = F^{-1}(T\S_F) subset X`), and
  `pi_1(D^* x D) = Z`, the preimage `pi^{-1}(D)` is the disjoint union of
  normal local pieces `V_a ≅ D x D`, with `pi|_{V_a}(z,tau) = (z^{e_a}, tau)`,
  one piece per cycle of the local monodromy permutation. For generic `q in h_i`
  the pieces not contained in `X` are exactly those whose centre lies on some
  `E_j` over `q`: for each `j` over `i` there are `f_j` of them, each with
  `e_a = e_j`.

### 5.2 The generic-value escape identity

**L7 (PROVED-HERE modulo (I1),(I4); this is the generic case of (ESC)).**
*For all but finitely many `c in C`,*

        E(c) := sum over components C of {P=c} of E_C  =  r W ,
        W := sum_i m_i m'_i ,

*and symmetrically `E'(d) = s W` for all but finitely many `d`.*

**Proof.** Exclude the finitely many `c` in: (i) the `P`-values of the singular
points of `S_F` and of the pairwise intersections of components; (ii) the
`P`-values of the critical points of `P|_{h_i^nu}` (there are `m'_i r - 1` of
them with multiplicity); (iii) the `P`-values of the critical points of
`Q|_{h_i^nu}`. For such `c`, by L4 the line `{u=c}` meets `S_F` in exactly
`nu_i(c) = m'_i r` distinct points on each `h_i`, all smooth points of exactly
one component, all transverse, and at none of them is the Q-line tangent to
`h_i`.

Fix such a `q in h_i cap {u=c}`. Take local coordinates `(sigma, tau)` at `q`
with `sigma` a local equation of `h_i`; by transversality we may take
`tau = u - c`. Apply (I4). The local fibre `{u=c}` is `{tau=0}`, whose preimage
in a piece `V_a` is the disc `{tau=0}` with coordinate `z`.

* If `V_a subset X`, this disc is an ordinary affine piece of the fibre: no
  puncture.
* Otherwise `V_a cap (Y \ X) = {z=0}` is a piece of some `E_j`, so
  `V_a \ {z=0} subset X` is a punctured disc **inside** `X`. It has no limit
  point in `X` (its limit in `Y` is the centre `y_a notin X`, and `X` is open
  in the Hausdorff space `Y`), hence it leaves every compact of `A^2` and is a
  branch at infinity of `{P=c}`, i.e. a puncture `p` of the component of
  `{P=c}` containing it. Along it `Q -> Q(y_a) = v(q)`, finite: by L1 this is
  an **escaping** puncture.
* Its escape order: `Q - v(q) = alpha sigma + beta tau + h.o.t.` with
  `alpha != 0` precisely because the Q-line through `q` is not tangent to `h_i`
  at `q` (exclusion (iii)). Pulling back to `V_a cap {tau=0}` gives
  `alpha z^{e_a}(1+O(z))`, so `e_p = e_a`.

Conversely every escaping puncture of `{P=c}` has a finite limit value
`(c,d) in S_F` (L1); since `pi` is finite, hence proper, the branch converges in
`Y` to a point over `(c,d)`, which cannot lie in `X`, hence lies on some `E_j`;
so it is one of the pieces above. The correspondence branch ↔ missing piece
`V_a` is bijective.

Summing over the pieces above one such `q in h_i`:
`sum_{V_a missing} e_a = sum_{j over i} f_j e_j = m_i`. Summing over the
`m'_i r` points of `h_i cap {u=c}` and over `i`:
`E(c) = sum_i m_i * m'_i r = r W`.
The Q-statement is the same proof with `nu'_i(d) = deg b_i = m'_i s`. ∎

**L10 (PROVED-HERE, same proof).** Counting *punctures* instead of weights, the
number of missing pieces over one generic `q in h_i` is `sum_{j over i} f_j`,
hence

        n_esc(F_gen) = r * Phi,  n_esc(F'_gen) = s * Phi,
        Phi := sum_i m'_i sum_{j over i} f_j  >= 1 .

**L8 (PROVED-HERE on top of L2, L3, L7).** For generic `c` and `d`,

        mu = chi(F_c) + r W ,      mu = chi(F'_d) + s W ,
        s (mu - chi(F_gen)) = r (mu - chi(F'_gen)) .

**Proof.** Sum L2 over the components of `{P=c}` and use L3:
`mu = sum_C d_C = sum_C chi(C) + sum_C E_C = chi(F_c) + E(c)`, then L7. ∎

### 5.3 Consequences for the passport

**L9 (CONDITIONAL).** Imports: Suzuki–Hà–Lê (`chi(F_gen) = 1 - mu_tot -
lambda_P`, framework §1, "treat as imported hypothesis"; `mu_tot = 0` for a
Keller `P` because `dP` is nowhere zero) and CHAU99-T46 (registry, parallel
reader, QUOTED-CHECKED, *not* spot-checked here). Then

        lambda_P = r W - (mu - 1) ,      lambda_Q = s W - (mu - 1) ,
        lambda_Q - lambda_P = (s - r) W >= 0 ,
        and, for a counterexample,  rW >= mu + 2  and  sW >= mu + 2 ,
        hence   W = sum_i m_i m'_i  >=  (mu + 2)/r .

**Derivation.** `chi(F_gen) = 1 - lambda_P` and L8 give
`lambda_P = rW - (mu-1)`. `P` is **primitive** for a Keller pair (if
`P = g(P_1)` with `deg g >= 2` then `J(P,Q) = g'(P_1) J(P_1,Q)` vanishes on
`{g'(P_1)=0}`), so the generic fibre `F_gen` is irreducible: `k_P = 1`.
CHAU99-T46 (applied to `Q`, and to `P` by the symmetry of the Keller condition)
says a counterexample needs at least four punctures on the generic fibre, so
`chi(F_gen) = 2 - 2g_P - n_P <= -2`, i.e. `rW = mu - chi(F_gen) >= mu + 2`. ∎

*Consistency with Chau 1999 Theorem C.* CHAU99-THMC states
`deg P (chi_Q - mu) = deg Q (chi_P - mu)`, i.e. `chi_P = mu + r t`,
`chi_Q = mu + s t` for **one** integer `t`. L8 gives exactly this with

        t = -W = -sum_i m_i m'_i .

This is a two-way control: Chau's theorem is an independent published check of
L8, and L8 identifies Chau's unnamed integer in terms of the missing-sheet
passport. CHAU99-T46 forces `t < 0` in the registry's reading, matching
`W >= 1`. **Status of the identification: PROVED-HERE modulo (I1),(I4) and the
registry reading of CHAU99-THMC ("verify at theorem level": the registry marks
CHAU99-THMC as read by a parallel reader and not spot-checked).**

**L11 (CONDITIONAL, uses L7, L10 and `k_P = k_Q = 1`).** Put

        Sigma_ram := W - Phi = sum_i m'_i sum_{j over i} f_j (e_j - 1)  >= 0 .

Then, with `g_P, g_Q` the genera of the generic fibres of `P` and of `Q`,

        r * Sigma_ram  <=  2 mu - 2 + 2 g_P ,
        s * Sigma_ram  <=  2 mu - 2 + 2 g_Q .

**Derivation.** `n_inf(F_gen) = 2 - 2g_P - chi(F_gen) = 2 - 2g_P - mu + rW`
(L8, `k_P=1`). Subtract the escaping punctures (L10):
`n_Q(F_gen) = 2 - 2 g_P - mu + r(W - Phi)`. Every Q-pole has `e_p >= 1` and
`sum_{Q-poles} e_p = sum_C d_C = mu` (L3 and the proof of L2), so
`n_Q(F_gen) <= mu`, which is the claim. ∎

*Reading.* If the generic fibres are rational (`g_P = g_Q = 0`) then
`Sigma_ram <= (2mu-2)/s`: the missing divisors can carry only a bounded total
ramification. Equality `Sigma_ram = 0` (all `e_j = 1`, every missing sheet
unramified) is not excluded by anything here.

---

## 6. Computations and controls

Everything in this section is EXACT-COMPUTATION: the exact command and the
pasted output. Python 3 with `sympy 1.14.0`
(`python3 -c "import sympy; print(sympy.__version__)"` → `1.14.0`).

### 6.1 Script 1 — Bezout / infinity intersections (tests L4, L5)

File: `P-S09-infinity-asymmetry-bezout.py`.
Two **independent** methods are used for every intersection number at `O`:
M1 from the parametrisation (`ord_t` of the line pulled back to the place at
infinity), M2 from the implicit equation (the resultant-derived `F(u,v)`,
homogenised, restricted to the line in the chart `v=1`). Agreement of M1 and M2
is the internal cross-check; disagreement is expected exactly for the improper
parametrisation M3.

Command:

    cd <scratchpad>/unblock && python3 P-S09-infinity-asymmetry-bezout.py

Output (full output is 60+ lines; the per-curve summary lines are reproduced
verbatim below, the three repeated `M1`/`M2` lines per curve and per `c` are
omitted and were all mutually consistent except where noted for M3):

```
--- C1 Chau (r,s)=(2,3), m'=1, cusp:  a=xi**2   b=xi**3
    deg a = 2, deg b = 3; implicit deg = 3; proper param = True
    points at infinity [u:v:0] (with leading-form multiplicity): [((0, 1), 3)]
    affine int. with P-line u=7/3: 2 with multiplicity, 2 distinct (= deg a: True)
    affine int. with Q-line v=-5/2: 3 with multiplicity, 3 distinct (= deg b: True)
    place at [0:1:0]: ord_t(U)=1, ord_t(W)=3  -> mult=1, I(L_inf)=3
      M1  I_[0:1:0](h, u=0w) = 1   (deg b - deg a = 1: True)
      M2  I_[0:1:0](h, u=0w) = 1
      M2  I_[0:1:0](h, L_inf) = 3  (= deg b: True)
    BEZOUT P-pencil: affine 2 + infinity 1 = 3  vs deg 3: True
    BEZOUT Q-pencil: affine 3 + infinity 0 = 3  vs deg 3: True
--- C2 Chau (2,3), m'=1, generic:  a=xi**2 + xi   b=xi**3 + 2*xi**2 - xi + 5
    deg a = 2, deg b = 3; implicit deg = 3; proper param = True
    affine int. with P-line u=7/3: 2 with multiplicity, 2 distinct
    affine int. with Q-line v=-5/2: 3 with multiplicity, 3 distinct
    place at [0:1:0]: ord_t(U)=1, ord_t(W)=3  -> mult=1, I(L_inf)=3
    BEZOUT P-pencil: affine 2 + infinity 1 = 3  vs deg 3: True
    BEZOUT Q-pencil: affine 3 + infinity 0 = 3  vs deg 3: True
--- C3 Chau (2,5), m'=1:  a=xi**2 - 3   b=xi**5 + xi**2 + 1
    deg a = 2, deg b = 5; implicit deg = 5; proper param = True
    affine int. with P-line u=7/3: 2 with multiplicity, 2 distinct
    affine int. with Q-line v=-5/2: 5 with multiplicity, 5 distinct
    place at [0:1:0]: ord_t(U)=3, ord_t(W)=5  -> mult=3, I(L_inf)=5
    BEZOUT P-pencil: affine 2 + infinity 3 = 5  vs deg 5: True
    BEZOUT Q-pencil: affine 5 + infinity 0 = 5  vs deg 5: True
--- C4 Chau (3,4), m'=1:  a=xi**3 + xi   b=xi**4 - 2
    place at [0:1:0]: ord_t(U)=1, ord_t(W)=4  -> mult=1, I(L_inf)=4
    BEZOUT P-pencil: affine 3 + infinity 1 = 4  vs deg 4: True
    BEZOUT Q-pencil: affine 4 + infinity 0 = 4  vs deg 4: True
--- C5 Chau (2,3), m'=2:  a=xi**4 + xi   b=xi**6 + xi**3 + 1
    deg a = 4, deg b = 6; implicit deg = 6; proper param = True
    place at [0:1:0]: ord_t(U)=2, ord_t(W)=6  -> mult=2, I(L_inf)=6
    BEZOUT P-pencil: affine 4 + infinity 2 = 6  vs deg 6: True
    BEZOUT Q-pencil: affine 6 + infinity 0 = 6  vs deg 6: True
--- M1 MUTATION graph (1,3):  a=xi   b=xi**3
    place at [0:1:0]: ord_t(U)=2, ord_t(W)=3  -> mult=2, I(L_inf)=3
    BEZOUT P-pencil: affine 1 + infinity 2 = 3  vs deg 3: True
--- M2 MUTATION swapped (3,2):  a=xi**3 + xi   b=xi**2
    points at infinity: [((-1, 0), 3)]        <-- the point is [1:0:0], not [0:1:0]
    affine int. with P-line u=7/3: 3 ; with Q-line v=-5/2: 2
--- M3 MUTATION improper param (4,6) of the (2,3) cusp:  a=xi**4   b=xi**6
    deg a = 4, deg b = 6; implicit deg = 3; proper param = False
    place at [0:1:0]: ord_t(U)=2, ord_t(W)=6
      M1  I_[0:1:0](h, u=0w) = 2        <-- parametric method, counts the map degree
      M2  I_[0:1:0](h, u=0w) = 1        <-- implicit method, counts the curve
      M2  I_[0:1:0](h, L_inf) = 3  (= deg b: False)
    BEZOUT P-pencil: affine 4 + infinity 2 = 6  vs deg 3: False
--- M4 MUTATION: implicit curve u*v - 1 (two points at infinity) ---
    deg = 2, points at infinity = [((0, 1), 1), ((-1, 0), 1)]
    chart v=1: G(U,W) = U - W**2
    I_[0:1:0](h, u=0w) = 2 ; I_[0:1:0](h, u=1w) = 1 ; I_[0:1:0](h, u=7/3w) = 1
    -> Bezout 2 = 1 affine + 1 at [0:1:0] for BOTH pencils:
       the asymmetry disappears when the curve has two points at infinity.
```

**Control verdicts.**

* *Positive* (C1–C5): `I_O(hbar,{u=cw}) = m'(s-r)`, `I_O(hbar,L_inf) = m's`,
  `mult_O = m'(s-r)`, affine counts `m'r` / `m's`, both Bezout balances — all
  confirmed, for `m'=1` and `m'=2`, and for `(r,s) = (2,3), (2,5), (3,4)`.
  M1 and M2 agree everywhere.
* *Mutation M1* (a graph `(1,3)`): the intersection formula still holds. So L4
  is **not** a consequence of Chau's theorem alone — it is plain Bezout. Chau's
  input is only (i) the single point at infinity `[0:1:0]` and (ii) the degree
  pair `(m'r, m's)`. Recorded to avoid over-attributing.
* *Mutation M2* (degrees swapped): the point at infinity moves to `[1:0:0]` and
  the roles of the two pencils swap exactly. The asymmetry is driven by
  `s > r`, nothing else.
* *Mutation M3* (improper parametrisation `(xi^4, xi^6)` of the `(2,3)` cusp):
  M1 and M2 **disagree** and both Bezout balances **fail**. This is the exact
  control for the properness caveat recorded at DERIVED-NOGRAPH in the registry:
  `m'` must be read off the *proper* parametrisation.
* *Mutation M4* (`uv=1`, two points at infinity): both pencils lose one
  intersection to infinity; the asymmetry vanishes. This isolates CHAU04-C2
  ("one point at infinity") as the load-bearing import for L4/L6.

### 6.2 Script 2 — explicit target geometry (worked example)

File: `P-S09-infinity-asymmetry-example.py`. Command:

    cd <scratchpad>/unblock && python3 P-S09-infinity-asymmetry-example.py

Full output (24 lines, nothing omitted):

```
implicit equation F(u,v) = 0 :
   -u**3 + 4*u**2 - u*v + 3*u + v**2 - 12*v + 35
  total degree: 3  irreducible: True
affine singular points: [{u: 2, v: 7}]
   parameters over it: [(-2,), (1,)]  -> a node (two branches)
homogenisation H(u,v,w):
   -u**3 + 4*u**2*w - u*v*w + 3*u*w**2 + v**2*w - 12*v*w**2 + 35*w**3
H(u,v,0) = -u**3  -> unique point at infinity [0:1:0]
chart v=1 (coords U=u/v, W=w/v), G(U,W) = -U**3 + 4*U**2*W + 3*U*W**2 - U*W + 35*W**3 - 12*W**2 + W
  lowest-degree form of G: 1 -> mult_O(h) = that number
  tangent cone at O: W  (W=0 is the line at infinity)

P-line u = 7/3 :
  affine parameters: {-sqrt(93)/6 - 1/2: 1, -1/2 + sqrt(93)/6: 1}  total multiplicity 2
  G(c0*W, W) = W*(1379*W**2 - 387*W + 27)/27 -> I_O = 1
  Bezout: 2 + 1 = 3 = deg h   (s - r = 1 lost at infinity)

Q-line v = -5/2 :
  affine parameters: deg = 3 , distinct = 3
  the Q-line u-chart: it misses [0:1:0]; it meets w=0 at [1:0:0],
  and H(1,0,0) = -1 != 0 -> no intersection at infinity
  Bezout: 3 + 0 = 3 = deg h
```

**The example in words.** `h = { -u^3 + 4u^2 - uv + 3u + v^2 - 12v + 35 = 0 }`
is an irreducible nodal cubic, the image of the Chau-shaped proper
parametrisation `xi -> (xi^2+xi, xi^3+2xi^2-xi+5)` with `(r,s) = (2,3)`,
`m' = 1`. Its node is at `(u,v) = (2,7)` (parameters `xi = -2, 1`); its unique
point at infinity is `O = [0:1:0]`, where it is **smooth** (`mult_O = 1`) with
tangent `L_inf` and contact `I_O(h, L_inf) = 3 = s` (an inflection of the
cubic at `O`). Every P-line `u=c` meets it in `2 = r` affine points and once
transversally at `O`; every Q-line `v=d` meets it in `3 = s` affine points and
nowhere at infinity. This is the smallest honest picture of the target geometry
of the idea; note that for `m'(s-r) = 1` the closure of `S_F` is *smooth* at
infinity, so "the P-lines are tangent to `S_F` at infinity" is simply false
here — they are transverse, and `L_inf` is the tangent (L5).

*Caveat.* This cubic is an explicit curve with the Chau degree shape; it is
**not** known to be, and is very probably not, the non-properness set of any
Keller pair. It is a geometry control, not a candidate.

### 6.3 Script 3 — fibrewise identities on five maps (tests L1, L2, L3, L7)

File: `P-S09-infinity-asymmetry-fibres.py`. Fibre components are supplied by
hand as rational parametrisations; the script verifies `P|_C`, computes `d_C`,
`chi`, every puncture with its type (Q-pole / escape) and order, the total
affine ramification `R_C`, and checks both `d_C = chi + E_C + R_C` and
`sum_C d_C = mu`, and `mu = chi + E + R`. Command:

    cd <scratchpad>/unblock && python3 -u P-S09-infinity-asymmetry-fibres.py

Output (57 lines; reproduced in full except the three identical repeated lines
of control 3's Q-fibre, marked `[x3]`):

```
=== POSITIVE CONTROL 1: identity (x,y), mu=1, S_F empty ===
-- P-fibre u=5/2
   C: P|_C = 5/2, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check d_C = chi+E+R: True]
   TOTALS: sum d_C=1 (mu=1: True) chi=1 E=0 R=0   mu = chi+E+R ? True
-- Q-fibre v=3 (roles swapped: second function is P)
   C: P|_C = 3, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check d_C = chi+E+R: True]
   TOTALS: sum d_C=1 (mu=1: True) chi=1 E=0 R=0   mu = chi+E+R ? True
=== POSITIVE CONTROL 2: shear (x, y+x^3), mu=1, S_F empty ===
-- P-fibre u=5/2
   C: P|_C = 5/2, Q|_C = t + 125/8
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]
   TOTALS: sum d_C=1 (mu=1: True) chi=1 E=0 R=0   mu = chi+E+R ? True
-- Q-fibre v=3 (roles swapped)
   C: P|_C = 3, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]
   TOTALS: sum d_C=1 (mu=1: True) chi=1 E=0 R=0   mu = chi+E+R ? True
=== CONTROL 3: G_3 = (xy, y^3), mu=3, S_F = {v=0} (a Q-line) ===
-- P-fibre u=5/2 (c!=0)
   hyperbola: P|_C = 5/2, Q|_C = t**3
      d_C=3 chi=0 punctures=[(0, 'escape', 3, 0), (oo, 'Q-pole', 3)] E_C=3 R_C=0  [check: True]
   TOTALS: sum d_C=3 (mu=3: True) chi=0 E=3 R=0   mu = chi+E+R ? True
-- Q-fibre v=d (d!=0): 3 lines y=z, z^3=d (one shown, x3 by symmetry)
   line y=z: P|_C = z**3, Q|_C = t*z
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]   [x3]
   TOTALS: sum d_C=3 (mu=3: True) chi=3 E=0 R=0   mu = chi+E+R ? True
=== NEGATIVE CONTROL 4: F_2 = (x, x y^2 + y), J=2xy+1 NOT constant,
    mu=2, S_F = {u=0} (a P-line).  Expect R>0, i.e. (FIB) fails. ===
-- P-fibre u=5/2 (c!=0)
   line x=c: P|_C = 5/2, Q|_C = 5*t**2/2 + t
      d_C=2 chi=1 punctures=[(oo, 'Q-pole', 2)] E_C=0 R_C=1  [check: True]
   TOTALS: sum d_C=2 (mu=2: True) chi=1 E=0 R=1   mu = chi+E+R ? True
-- P-fibre u=0 (this line IS S_F: sum d_C = 1 < mu)
   line x=0: P|_C = 0, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]
   TOTALS: sum d_C=1 (mu=2: False) chi=1 E=0 R=0   mu = chi+E+R ? False
-- Q-fibre v=3 (d!=0) (roles swapped)
   C*: P|_C = 3, Q|_C = (3 - t)/t**2
      d_C=2 chi=0 punctures=[(0, 'Q-pole', 2), (oo, 'escape', 1, 0)] E_C=1 R_C=1  [check: True]
   TOTALS: sum d_C=2 (mu=2: True) chi=0 E=1 R=1   mu = chi+E+R ? True
=== NEGATIVE CONTROL 5: (x, y^2), finite (proper), mu=2, S_F empty,
    but ramified: expect R>0 on P-fibres. ===
-- P-fibre u=5/2
   line: P|_C = 5/2, Q|_C = t**2
      d_C=2 chi=1 punctures=[(oo, 'Q-pole', 2)] E_C=0 R_C=1  [check: True]
   TOTALS: sum d_C=2 (mu=2: True) chi=1 E=0 R=1   mu = chi+E+R ? True
-- Q-fibre v=d (d!=0): 2 lines y=+-zz, zz^2=d (roles swapped)
   line y=zz: P|_C = zz**2, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]
   line y=-zz: P|_C = zz**2, Q|_C = t
      d_C=1 chi=1 punctures=[(oo, 'Q-pole', 1)] E_C=0 R_C=0  [check: True]
   TOTALS: sum d_C=2 (mu=2: True) chi=2 E=0 R=0   mu = chi+E+R ? True
```

**Control verdicts.**

* *Positive 1,2* (automorphisms): `mu=1`, `S_F` empty, `E=0`, all identities
  hold trivially. Mutation value: they would detect a sign error in L2/L3.
* *Control 3* `G_3 = (xy, y^3)`: `mu = 3`, `S_F = {v=0}`, parametrised by
  `xi -> (xi, 0)`, so `deg_P(h) = 1`, `deg_Q(h) = 0`; the single missing
  divisor has `e = 3, f = 1`, so `m_1 = 3` and all sheets are missing
  (`d_1 = 0`). The general form of L7, `E(c) = sum_i m_i deg_P(h_i)` and
  `E'(d) = sum_i m_i deg_Q(h_i)`, predicts `E(c) = 3*1 = 3` and `E'(d) = 0`.
  **Computed: `E = 3` and `E' = 0`.** The puncture dichotomy L1 is visible
  explicitly: the hyperbola `xy=c` has one Q-pole (`y -> infinity`) and one
  escaping puncture (`y -> 0`, `x -> infinity`, `Q -> 0 in S_F`).
  This is a *non-Keller* map, so it also shows that the `r : s` ratio in L7 is
  really `deg_P(h) : deg_Q(h)`, and that Chau's theorem is what converts this
  into `r : s`.
* *Negative control 4* `F_2 = (x, xy^2+y)`: `J = 2xy+1` is non-constant, and
  `R_C = 1 > 0`, so the framework's (FIB) as stated **fails** — exactly as L2's
  proof predicts, since the proof of `R_C = 0` is the only place the Keller
  hypothesis is used. The corrected identity `d_C = chi + E + R` holds.
  Additionally the line `u=0` lies in `S_F` and there `sum_C d_C = 1 < mu = 2`,
  which is the negative control for the hypothesis of L3.
  Its passport: `deg_P(h)=0`, `deg_Q(h)=1`, `m_1 = 1`, predicting `E(c)=0`,
  `E'(d)=1`; **computed: `E = 0`, `E' = 1`.**
* *Negative control 5* `(x, y^2)`: proper, `S_F` empty, yet `R > 0`. Shows that
  `R=0` is *not* implied by properness — it is implied by étaleness only.

---

## 7. (c) Local structure at infinity of the generic fibres

### 7.1 L13 — a new passport constraint (PROVED-HERE modulo (I1),(I4))

**L13.** *Let `(P,Q)` be a Keller counterexample (`mu >= 2`). With
`Sigma_ram := sum_i m'_i sum_{j over i} f_j (e_j - 1) >= 0` and `g_P, g_Q` the
genera of the (irreducible, by primitivity) generic fibres of `P` and `Q`,*

        r * Sigma_ram  >=  mu - 1 + 2 g_P ,
        s * Sigma_ram  >=  mu - 1 + 2 g_Q .

*In particular `Sigma_ram > 0`: **at least one missing divisor `E_j` is
ramified over its image**, `e_j >= 2`.*

**Proof.** `P` is primitive (§5.3), so the generic fibre `F_gen` is irreducible:
`k_P = 1` and `chi(F_gen) = 2 - 2 g_P - n_inf`. By L8,
`chi(F_gen) = mu - rW`, and by L10 `n_esc = r Phi`, so by L1
`n_Q(F_gen) = n_inf - n_esc = 2 - 2 g_P - mu + r(W - Phi)
            = 2 - 2 g_P - mu + r Sigma_ram`.
By L2/L3 the pole orders of `Q` on `F_gen` sum to `sum_C d_C = mu >= 1`, so
`F_gen` carries at least one Q-pole: `n_Q(F_gen) >= 1`. Hence
`r Sigma_ram >= mu - 1 + 2 g_P`. The `Q` statement is symmetric. Since
`mu >= 2`, the right-hand side is `>= 1 > 0`, so `Sigma_ram > 0`. ∎

**Upper companion (L11 restated).** `n_Q(F_gen) <= mu` gives
`r Sigma_ram <= 2 mu - 2 + 2 g_P`. Together:

        mu - 1 + 2 g_P  <=  r * Sigma_ram  <=  2 mu - 2 + 2 g_P .

**Sharpening (CONDITIONAL on CHAU99-THMA, registry, "verify at theorem
level").** CHAU99-THMA says a counterexample forces at least two branches at
infinity of `{P=0}` along which `Q -> infinity`. `P - c` is Keller with the same
`Q` for every `c`, so `n_Q(F_c) >= 2` for every `c`, giving
`r Sigma_ram >= mu + 2 g_P`.

**Controls for L13** (from §6.3; both are non-Keller, so the identity used is
the corrected `chi = mu - E - R`, and the inequality becomes
`deg_P(h) * Sigma_ram + R >= mu - 1 + 2 g_P`):

* `G_3 = (xy, y^3)`: `mu = 3`, one missing divisor with `e = 3, f = 1`,
  `deg_P(h) = 1`, `Sigma_ram = 1*1*(3-1) = 2`, `R = 0`, `g_P = 0`.
  Bound: `1*2 + 0 = 2 >= 3 - 1 = 2`. **Equality — positive control, tight.**
* `F_2 = (x, x y^2 + y)` on the Q-side: `mu = 2`, one missing divisor with
  `e = 1, f = 1`, `deg_Q(h) = 1`, `Sigma_ram = 0`, `R = 1`, `g_Q = 0`.
  Bound: `1*0 + 1 = 1 >= 2 - 1 = 1`. **Equality, and it is the term `R` that
  saves it — negative control showing the Keller hypothesis (`R = 0`) is
  exactly what turns the bound into a statement about `e_j`.**

### 7.2 What is proved about the local structure at infinity

* **(c1) PROVED-HERE (given Chau).** The unique place of `hbar_i` at `O` is
  `U = (A/B) t^{m'_i(s-r)}(1+O(t))`, `W = B^{-1} t^{m'_i s}(1+O(t))` in the
  chart `(U,W) = (u/v, w/v)`. Its multiplicity is `m'_i(s-r)`, its tangent is
  `L_inf`, its contact with `L_inf` is `m'_i s`, and `gcd(m'_i(s-r), m'_i s)
  = m'_i` (using `gcd(r,s)=1`), so for `m'_i = 1` the branch has the single
  characteristic pair `(s-r, s)` in the transversal coordinate, and is smooth
  exactly when `s = r+1`.
* **(c2) PROVED-HERE.** In the coordinates `(P, 1/Q)` valid near the section
  `E` of the resolved P-pencil (§4), `S_F` is asymptotically
  `1/Q = const * P^{-s/r}` (this is CHAU04-C2 restated), it reaches `E` only at
  `P = infinity`, and the Q-pole punctures of the fibre `{P=c}` map to the
  point `epsilon_c = (c, 0) in E`, which for finite `c` is **not** on
  `Sbar_F'`. Their pole orders satisfy `sum_p e_p = mu` exactly (L3), and their
  number is `n_Q(F_gen) = 2 - 2g_P - mu + r Sigma_ram` (L13's proof).
* **(c3) PROVED-HERE (structural dichotomy on a source compactification).**
  Let `Xbar` be a smooth compactification of `A^2` on which `F` extends to a
  morphism `Fbar: Xbar -> Z`, and let `H` be a boundary component of `Xbar`
  that is horizontal for `P` (i.e. `P|_H` non-constant). Then exactly one of:
  (i) `Fbar(H) = E`, and since `E` is a *section* of `p` the induced map
  `H -> E` has degree `deg(P|_H)`; the punctures of the generic fibre on `H`
  are Q-poles; or (ii) `Fbar(H)` is the strict transform of some `h_i`, and the
  punctures of the generic fibre on `H` are escaping. There is no third case,
  because the boundary of `Z` is `E union Ltilde_inf` and `p` is constant on
  `Ltilde_inf`, so a horizontal `H` cannot map into `Ltilde_inf`.
  Consequently `n_Q(F_gen) = sum over type-(i) H of deg(P|_H)` and
  `n_esc(F_gen) = sum over type-(ii) H of deg(P|_H) = r Phi`.

### 7.3 The open part, and the exact first unsupported step

The task asks for "a relation between the Puiseux data of `h_i` at infinity
(from Chau's parametrisation) and the branches at infinity of the P-fibres
through `[0:1:0]`". **This is not established, and the attempt failed at a
step that can be named exactly.**

*Attempted bridge.* Work on `Z` (or on `P^2`) and compute the local
intersection of the closure of the fibre `{P=c}` with `Sbar_F` at `O`,
expecting the Puiseux exponents `(m'_i(s-r), m'_i s)` to constrain the orders
`e_p` of the Q-poles, which are the orders of contact of the *source* fibre
branches with the boundary.

*First unsupported step.* **"The local data of `Sbar_F` at `O` constrains the
pole orders `e_p` of `Q` at the punctures of `{P=c}`."** It is unsupported, and
in fact L6 shows *why*: after the single blowup that resolves the base point of
the P-pencil, the Q-pole punctures of `{P=c}` map to `epsilon_c in E` while
`Sbar_F'` meets `E` only at `omega` over `P = infinity`. For every finite `c`
the two loci are **disjoint**, so there is no local intersection product,
no shared branch and no common valuation to compare. The apparent coincidence
"the P-lines and `Sbar_F` meet `L_inf` at the same point `O`" is a base-point
artefact of the pencil and carries no information beyond the numbers already
extracted in L4. *This is a negative result about the idea S09 itself, and it
is the honest deliverable of item (c).*

*What survives.* Three things, all already listed: the global relation
`sum_{Q-poles} e_p = mu` (L3), the count `n_Q(F_gen)` (L13), and the
structural dichotomy (c3). What actually governs the individual `e_p` is the
structure at infinity of the pair `(P,Q)` itself — the dicritical components
of `P` and the order of `Q` along them, i.e. the RNS / Newton–Puiseux data of
the framework's R17 line — and **not** the geometry of `S_F` at `O`. Building
a bridge from `S_F` at `O` to those dicriticals would be a new mechanism; it is
not produced here.

*A finite decisive test for a future attempt.* Any proposed relation of the
form "`e_p` at every Q-pole is determined by `(m'_i, r, s)`" must survive the
two controls of §6.3 read in the general (`deg_P(h) : deg_Q(h)`) form, where
`G_3` has a single Q-pole of order `mu = 3` with `S_F` a Q-line and `F_2` has a
single Q-pole of order `mu = 2` with `S_F` a P-line — i.e. the same `e_p = mu`
in two geometrically opposite situations. That is already weak evidence
against any such determination.

---

## 8. Literature comparison, admissibility, and limitations

### 8.1 Which classical theorem each item is, or refines

| item | classical status |
|---|---|
| L1 | folklore; it is the definition of Jelonek's non-properness set applied fibrewise. Not new. |
| L2 | the framework's (FIB); a standard Riemann–Hurwitz computation. New only as a *written proof with the Keller hypothesis located exactly* (the `R_C = 0` step), together with the negative controls showing it fails otherwise. |
| L3 | immediate from étaleness; standard. |
| L4, L5 | plain Bezout plus CHAU04-C2 and CHAU04-T1. The intersection formula itself is degree bookkeeping (mutation M1 shows it does not need Chau); Chau supplies the one point at infinity and the degrees. **L5 corrects the "tangency" reading of the idea.** |
| L6 | elementary blowup bookkeeping; presented because it is the exact statement of the "asymmetry", and because it is what kills item (c). |
| L7, L8 | equivalent, for generic values, to **CHAU99-THMC** (`deg P (chi_Q - mu) = deg Q (chi_P - mu)`) which is published. The refinement here is the identification `t = -W = -sum_i m_i m'_i`, i.e. Chau's integer is the missing-sheet weight. I have **not** read Chau 1999 at theorem level in this round: CHAU99-THMC is registry-QUOTED-CHECKED by a parallel reader and is marked "verify at theorem level". The identification of `t` should be checked against Chau's own proof, which may already contain it. **Novelty unresolved.** |
| L9 | the framework's (ESC) corollaries, now with the generic case proved. Imports Suzuki–Hà–Lê and CHAU99-T46, both registry-level. |
| L10, L11, L13 | not located in the registry. `L13` ("a counterexample has a ramified missing divisor") is the item most likely to be either new or a known Jelonek-style remark; **priority unverified**, so novelty is left open. It should be checked against Jelonek's papers on the geometry of the non-properness set before any novelty claim. |

### 8.2 Admissibility (framework §4)

* (a) No conclusion here is equivalent to JC2 for the pair: every statement is a
  numerical constraint on the passport of a hypothetical counterexample.
* (b) The Keller hypothesis is used in named places: *étaleness* (L3, and the
  local structure (I4)), *`dP ^ dQ` nowhere zero* (L2's `R_C=0`, and the
  smoothness/reducedness of all fibres of `P`), *non-contraction* (L2's
  `d_C < infinity`), *primitivity of `P`* (L13). The exactness of `Q dP + x dy`
  is not used.
* (c) Finite decisive tests were run: §6, three scripts, five maps, four
  mutations.
* (d) Route ledger and `blocked_inferences` were grepped for `chau`,
  `point at infinity`, `[0:1:0]`, `tangen`, `escape`, `puncture`, `chi(F`.
  Nothing in `blocked_inferences` covers this mechanism; the ledger's
  "Target-only extra-component exclusion — REFUTED" entry (line 218) concerns
  the *opposite* direction (target data failing to forbid extra components)
  and is consistent with §7.3's negative finding.

### 8.3 Limitations, restated bluntly

1. Only the **generic** case of (ESC) is proved. The singular-point
   corrections — non-transverse P-lines, singular points of `S_F`, points where
   two components meet, points where the Q-line is tangent to `h_i` — are
   untouched. The framework's "corr" term is still open.
2. (I1) and (I4) are imported classical facts, used without proof.
3. Everything conditional on Chau's theorems is conditional on a *registry*
   reading of those theorems. CHAU04-T1/C2 are `read: primary-text` by the
   controller; CHAU99-THMA/THMC/T46 are `reader: parallel-reader` and
   explicitly flagged in the registry as needing a spot-check. I did **not**
   read any primary text in this round.
4. No script here touches a Keller pair, because none is known other than
   automorphisms; the controls are automorphisms, non-Keller quasi-finite maps,
   and abstract plane curves with Chau's degree shape. **No computation in this
   packet constitutes evidence about a genuine counterexample**, only about the
   bookkeeping identities that a counterexample would have to satisfy.
5. Item (c) of the task is answered negatively: the hoped-for Puiseux relation
   does not exist at the level the idea proposed, for the reason in §7.3.

### 8.4 Files

* `P-S09-infinity-asymmetry.md` (this packet)
* `P-S09-infinity-asymmetry-bezout.py`  — §6.1
* `P-S09-infinity-asymmetry-example.py` — §6.2
* `P-S09-infinity-asymmetry-fibres.py`  — §6.3

All under
`/tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/`.
The repository was not modified.
