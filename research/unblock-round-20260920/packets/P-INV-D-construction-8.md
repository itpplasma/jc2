# P-INV-D-construction-8 — Frobenius decomposition `x = sum d_ij^p P^i Q^j`

**Author route.** Executor slot (Opus), 20 September 2026, for idea `INV-D-construction-8`
(`ideas-INV-D-construction.md`, lines 186-213). Repository `/home/ert/proj/jc2` read only; all
writing in `scratchpad/unblock/`. Notation of `00-framework.md`.

**Status: REFUTED (as a research route) + PROVED-HERE (two theorems) + EXACT-COMPUTATION (controls).**
Precisely:

| item | verdict |
|---|---|
| The `iff` of the idea (p-basis criterion) | **classical**: Nousiainen 1981. Correctly stated, correctly provable, *not new*. Proof written out in full in §2 (PROVED-HERE, but not original). |
| The idea's identity `det = J^{p^2}` | **REFUTED** for every `p >= 5` by an explicit control (§3.4, §6). It is an accident of `p = 3`. |
| Replacement identity `det = J^{p^n (p-1)/2}` | **PROVED-HERE** (§3.2-§3.3) and verified on 23 instances at `p = 2,3,5,7` (EXACT-COMPUTATION, §6). |
| Idea's steps 5 and 6 (`d_ij` degree table; apply `v_j`) | **NOT EXECUTED**, by the task's own rule 4 ("if classical: record the reference, stop"). §5 records what they would and would not have produced. |

**What is new here.** (a) The exact determinant of the Frobenius transition matrix, `J^{p^n(p-1)/2}`,
replacing the idea's `J^{p^2}`; this both *proves* Nousiainen's `iff` in one line and *quantifies* it.
(b) The identification of the idea's core claim as Nousiainen's 1981 theorem, verified at
theorem-and-hypothesis level against a survey that states it verbatim (§4). (c) A clean control
(`P = x + x^p`, `Q = y`) showing the identity holds for a char-`p` Keller pair that is *not* an
automorphism, i.e. the route is structurally incapable of detecting `mu = 1`.

**What this packet does NOT claim.** No characteristic-zero consequence of any kind (§8). No
progress on JC2. No novelty for the `iff`. No claim that the `d_ij` carry usable passport data —
§5 explains why the intended consumer (`v_j(P) = v_j(Q) = 0` from `INV-D-construction-1`) cannot
be reached through this identity. No statement about `n >= 3`. `mu = [L:K]` never appears below;
the only degrees used are polynomial degrees and the module rank `p^n`.

---

## 1. Statements, with quantifiers

Throughout `p` is a prime, `k` a **perfect** field of characteristic `p` (so `k^p = k`; `k = F_p`
and `k = Fbar_p` are the cases used), `n >= 1`, `B = k[x_1,...,x_n]`, `B^p = k[x_1^p,...,x_n^p]`
(the image of the Frobenius `b |-> b^p`; perfectness of `k` is what makes `B^p` this ring and not
`k^p[x^p]`). `B` is `B^p`-free of rank `p^n` with basis `{x^b : 0 <= b_i < p}`.

For `u = (u_1,...,u_n) in B^n` let `Jac(u) = det(du_i/dx_j) in B` and let `M(u)` be the `p^n x p^n`
matrix over `B^p` defined by

    u^a = sum_{0 <= b_i < p} M(u)_{a,b} x^b ,   0 <= a_i < p ,

which exists and is unique because `{x^b}` is a `B^p`-basis. Write `A = k[u_1,...,u_n] subset B`.

**Theorem 1 (p-basis criterion; CLASSICAL = Nousiainen 1981; proof in §2).**
*For all `p`, all perfect `k` of characteristic `p`, all `n >= 1` and all `u in B^n`:*
`{u^a : 0 <= a_i < p}` *is a `B^p`-basis of `B`* **iff** `Jac(u) in k^*` *(i.e. `Jac(u)` is a
nonzero constant). Equivalently `B = B^p[u_1,...,u_n]` iff `Jac(u) in k^*`.*

**Theorem 2 (exact transition determinant; PROVED-HERE, novelty unresolved — §4.4).**
*For all `p`, all perfect `k` of characteristic `p`, all `n >= 1` and all `u in B^n`:*

    det M(u) = Jac(u)^(p^n (p-1)/2)    in B^p,

*as an identity in `B^p` (both sides lie in `B^p`; `p^n (p-1)/2` is an integer for every prime `p`,
including `p = 2`, because `p^n` is then even). In particular `det M(u) = 0` iff `Jac(u) = 0`, and
`det M(u) in k^*` iff `Jac(u) in k^*`, which is Theorem 1.*

**Corollary 3 (REFUTED sub-claim).** *The identity `det M(u) = Jac(u)^(p^2)` asserted in
`INV-D-construction-8` holds for `n = 2` iff `p = 3` or `Jac(u) in {0} ∪ k^*`. For `n = 2` and every
`p >= 5` there are explicit `u` with `det M(u) != Jac(u)^(p^2)`; §6 control `NEG (x, y^2)` at
`p = 5` gives `det M = 4 Y^10` while `J^25 = 2 Y^5` (`Y = y^5`). For `p = 2`, `n = 2` the exponent
is `2`, not `4`.* Reason: `p^n (p-1)/2 = p^2` for `n = 2` forces `(p-1)/2 = 1`, i.e. `p = 3`; the
idea's instances were all computed at `p = 3`.

**Non-detector (PROVED-HERE, instance-checked §6).** Theorem 1 is an equivalence with `Jac in k^*`,
not with invertibility of the map. `P = x + x^p`, `Q = y` has `Jac = 1`, satisfies the conclusion
(`det M = 1`, verified for `p = 2,3,5`), and `(P,Q)` is **not** an automorphism of `B` : `k[x + x^p]` is a proper
subring of `k[x]`, since `[k(x) : k(x + x^p)] = p > 1`, so `x` is not a polynomial in `x + x^p`;
geometrically `x |-> x + x^p` is the separable degree-`p` Artin-Schreier-type isogeny of `G_a`,
surjective on `Fbar_p`-points but `p`-to-one). So no instance of Theorem 1
or 2 can distinguish automorphisms from non-automorphisms, in any characteristic.

---

## 2. Proof of Theorem 1 (the idea's argument, completed)

This is the proof sketched in `INV-D-construction-8`, written out with the gaps filled. It is
**not original** (§4); it is written in full because the task asked for it and because the gaps
(Step 0 below, and Step 5) are where the sketch was incomplete.

Throughout `u = (u_1,...,u_n)`, `A = k[u_1,...,u_n]`, `J = Jac(u)`.

### Step 0 — where constancy of `J` enters: `Omega_{B/A} = 0`

`Omega_{B/A}` is the `B`-module generated by `dx_1,...,dx_n` modulo the relations
`du_i = sum_j (du_i/dx_j) dx_j = 0`, `i = 1..n`. So `Omega_{B/A} = B^n / (Jacobian matrix) B^n =
coker(Jacmat(u) : B^n -> B^n)`. Hence

    Omega_{B/A} = 0   <=>   Jacmat(u) is invertible over B   <=>   J = det Jacmat(u) in B^* = k^*.

**This is the exact and only place where the Keller hypothesis is used.** It is used in the strong
form "`J` is a *unit of `B`*", not merely "`J` is nonzero": over `B = k[x,y]` the units are `k^*`,
so unit = nonzero constant, and it is exactly this that makes `Jacmat(u)^{-1}` have entries in `B`
rather than in a localisation. (Framework filter (b), "constancy of the Jacobian": satisfied, in a
named place.) If `J` is merely nonzero, everything below survives only after inverting `J`, i.e.
over `B[1/J]` or over `L = Frac(B)` — a *localized* source, not a polynomial one. That distinction
is load-bearing in §3.

By `Hom_B(Omega_{B/A}, B) = Der_A(B)` we get, for `J in k^*`:

    (D0)   Der_A(B) = 0 :  the only derivation of B killing u_1,...,u_n is 0.

### Step 1 — the dual derivations

Let `(d_1,...,d_n)` be the rows of `Jacmat(u)^{-1}` read as derivations, i.e.

    d_i := sum_j (Jacmat(u)^{-1})_{j i} d/dx_j ,

which have coefficients in `B` because `J in k^*`. By construction `d_i(u_l) = delta_{il}`. For
`n = 2`, `u = (P,Q)`: `d_P = J^{-1}(Q_y d/dx - Q_x d/dy)`, `d_Q = J^{-1}(-P_y d/dx + P_x d/dy)`,
and `d_P(P) = 1, d_P(Q) = 0, d_Q(P) = 0, d_Q(Q) = 1`.

### Step 2 — they commute and are `p`-nilpotent

`[d_i, d_l]` is a derivation of `B` (commutator of derivations) and `[d_i,d_l](u_m) =
d_i(delta_{lm}) - d_l(delta_{im}) = 0`, so `[d_i,d_l] in Der_A(B) = 0` by (D0): **the `d_i`
commute.**

In characteristic `p`, the `p`-th power `d^p` of a derivation `d` is again a derivation (Jacobson's
formula / Hochschild: the Leibniz expansion of `d^p(ab)` has binomial coefficients `C(p,m)`
divisible by `p` for `0 < m < p`). And `d_i^p(u_m) = d_i^{p-1}(delta_{im}) = 0` since `p >= 2`. So
`d_i^p in Der_A(B) = 0` by (D0): **`d_i^p = 0`.**

So `(d_1,...,d_n)` is a family of `n` pairwise commuting derivations of `B` with `d_i^p = 0` and
with a dual system `u_1,...,u_n` (`d_i(u_l) = delta_{il}`). This is exactly the input of Jacobson's
theorem on commuting `p`-nilpotent derivations (Jacobson, *Lectures in Abstract Algebra III*,
Ch. IV, "Galois theory of purely inseparable extensions of exponent one"; the restricted/derivation
version of Jacobson-Bourbaki). For a commutative ring rather than a field the needed statement is
Step 3, which is elementary and proved here in full so that nothing is imported.

### Step 3 — one derivation: `B` is free of rank `p` over `ker d`, with basis `1, t, ..., t^{p-1}`

**Lemma.** *Let `R` be a commutative ring of characteristic `p`, `d` a derivation of `R` with
`d^p = 0`, and `t in R` with `d(t) = 1`. Put `C = ker d`. Then `R = C[t]` and `1, t, ..., t^{p-1}`
is a `C`-basis of `R`.*

*Proof.* `C` is a subring (Leibniz) and `d` is `C`-linear. Note `d^m(t^i) = (i!/(i-m)!) t^{i-m}`
for `m <= i` and `= 0` for `m > i` (induction on `m`, using `d(t) = 1` and Leibniz).

*Independence.* Suppose `sum_{i=0}^{p-1} c_i t^i = 0` with `c_i in C`, not all `0`; let `m` be
largest with `c_m != 0`. Apply `d^m`, which is `C`-linear: all terms `i < m` die, the term `i = m`
gives `c_m m!`, terms `i > m` have `c_i = 0`. So `c_m m! = 0`; `m < p` makes `m!` invertible in
`F_p subset R`, so `c_m = 0`, a contradiction.

*Generation.* Let `r in R`. Since `d^p = 0` there is a least `m >= 0` with `d^m(r) = 0`, and
`m <= p`. Induct on `m`. If `m <= 1` then `r in C`. If `m >= 2`, note `d^{m-1}(r) in ker d = C`
and set `r' := r - (1/(m-1)!) d^{m-1}(r) · t^{m-1}` (legal: `m - 1 <= p - 1`, so `(m-1)!` is
invertible). Then `d^{m-1}(r') = d^{m-1}(r) - (1/(m-1)!) d^{m-1}(r) · (m-1)! = 0` (using
`d^{m-1}(r) in C` and `d^{m-1}(t^{m-1}) = (m-1)!`), so `r'` has a strictly smaller `m`; by
induction `r' in sum_i C t^i`, hence so does `r`. `[]`

### Step 4 — `n` derivations: `B` is free of rank `p^n` over `C := ∩_i ker d_i`, basis `{u^a}`

Induction on `n`. Apply Step 3 with `d = d_1`, `t = u_1`: `B` is free over `C_1 = ker d_1` with
basis `1, u_1, ..., u_1^{p-1}`. For `i >= 2`, `d_i` commutes with `d_1`, hence maps `C_1` into
`C_1`, and `u_i in C_1` because `d_1(u_i) = 0`. So `d_2|_{C_1}, ..., d_n|_{C_1}` are `n-1`
commuting `p`-nilpotent derivations of `C_1` with dual system `u_2,...,u_n in C_1`. By induction
`C_1` is free over `C = ∩_{i>=2} ker(d_i|_{C_1}) ∩ ... = ∩_{i=1}^n ker d_i` with basis
`{u_2^{a_2}...u_n^{a_n}}`. Composing, `B` is `C`-free with basis `{u^a : 0 <= a_i < p}`, of rank
`p^n`.

### Step 5 — `C = B^p` (the step the sketch asserted without proof)

`B^p subset C` since `d_i(b^p) = p b^{p-1} d_i(b) = 0`. Conversely: `B` is integral over `B^p`
(`b` is a root of `T^p - b^p`), so `L := Frac(B)` is algebraic over `F := Frac(B^p)`, and
`[L:F] = p^n` because `L = F(x_1,...,x_n)` with `x_i^p in F` and `x_1,...,x_n` are `p`-independent
over `F` (`L = k(x)`, `F = k(x^p) = L^p` as `k` is perfect, and `[L:L^p] = p^n` for a rational
function field in `n` variables). Let `M := Frac(C) subset L`. Since `B` is `C`-free of rank `p^n`,
`B ⊗_C M` is an `M`-algebra of dimension `p^n`; it is a subring of `L` (localisation of the domain
`B` at `C \ {0}`) and a finite-dimensional `M`-algebra that is a domain, hence a field, hence equal
to `L` (it contains `B`). So `[L : M] = p^n`, and `F subset M` forces `[M : F] = p^n / p^n = 1`,
i.e. `M = F`. Therefore `C subset F ∩ B`. Finally `F ∩ B subset B^p`: an element of `F ∩ B` is
integral over `B^p` and lies in `F = Frac(B^p)`, and `B^p = k[x_1^p,...,x_n^p]` is a polynomial
ring, hence integrally closed. So `C = B^p`. `[]`

Steps 0-5 prove the "`=>`" of Theorem 1. The converse (`{u^a}` a `B^p`-basis `=>` `J in k^*`) is
*not* proved by this argument; the sketch in the idea sheet does not prove it either. It is proved
in §3.3 as a corollary of Theorem 2.

---

## 3. Theorem 2: the transition determinant is `J^(p^n (p-1)/2)`

### 3.1 Reduction to `J != 0`, and to `k = Fbar_p`

Fix `n` and a degree bound `D >= 1`, and let `V = A^N` be the affine space of coefficient vectors of
`n`-tuples `u` with `deg u_i <= D`, over `k`. For `u in V`, every entry of `M(u)` and every
coefficient of `Jac(u)^m` is a polynomial with `F_p`-coefficients in the coordinates of `u`, of
bounded degree, so `det M(u) - Jac(u)^m` is a `V`-family of elements of a fixed finite-dimensional
`F_p`-space of polynomials, each coordinate a polynomial function on `V` defined over `F_p`.
Over `k = Fbar_p`, `V` is irreducible and `{u : Jac(u) != 0}` is open and nonempty (it contains
`u = (x_1,...,x_n)`, `D >= 1`), hence dense; a polynomial function vanishing there vanishes on `V`.
Since everything is defined over `F_p`, the identity for `k = Fbar_p` gives it for every perfect
`k` (the coefficient identity is one between polynomials with `F_p`-coefficients in the `u`-
coefficients, so it holds after any base change). **So it suffices to prove Theorem 2 for
`k = Fbar_p` and `Jac(u) != 0`, and the case `Jac(u) = 0` (where the asserted value is `0`) follows
by density.**

### 3.2 Proof for `J := Jac(u) != 0`

Work in `L = Frac(B) = k(x_1,...,x_n)` and `F = L^p = k(x_1^p,...,x_n^p)` (`k` perfect), with
`[L : F] = p^n` and `F`-basis `{x^b : 0 <= b_i < p}`. The defining relations of `M = M(u)` hold in
`L`, and `M` has entries in `B^p subset F`.

**(a) Base change to the Frobenius neighbourhood.** Put `R := L ⊗_F L`, an `L`-algebra through the
**right** factor, free of rank `p^n`. Tensoring `u^a = sum_b M_{a,b} x^b` by `- ⊗ 1` and using
`M_{a,b} in F` (so `M_{a,b} ⊗ 1 = 1 ⊗ M_{a,b}` acts as the scalar `M_{a,b}`):

    (u ⊗ 1)^a = sum_b M_{a,b} · (x ⊗ 1)^b   in R,

i.e. **`M` is the transition matrix between the two `L`-families `{(u⊗1)^a}` and `{(x⊗1)^b}` of `R`.**

Writing the left factor as `L = F[T_1..T_n]/(T_i^p - x_i^p)` gives
`R = L[T_1..T_n]/(T_i^p - x_i^p)`. Put `s_i := T_i - x_i`; then `T_i^p - x_i^p = (T_i - x_i)^p = s_i^p`
(characteristic `p`), so

    R = L[s_1,...,s_n]/(s_1^p, ..., s_n^p),   dim_L R = p^n,   L-basis {s^gamma : 0 <= gamma_i < p},

with `x_i ⊗ 1 = X_i := x_i + s_i` and `u_i ⊗ 1 = U_i := u_i(x + s)` (the polynomial `u_i` evaluated
at `x + s`; terms with an exponent `>= p` in some `s_i` vanish). Let `m = (s_1,...,s_n)`, a nilpotent
ideal, and grade `R = ⊕_{d>=0} R_d` by total `s`-degree; note `#{a : 0 <= a_i < p, |a| = d} =
dim_L R_d`, the *same* index set on both sides.

**(b) Two unitriangular reductions.**
*(i)* `X^b = prod_i (x_i + s_i)^{b_i} = s^b + (terms s^gamma with gamma < b componentwise)`, so the
matrix `T(X -> s)` expressing `{X^b}` in `{s^gamma}` is unitriangular for the componentwise partial
order; `det T(X -> s) = 1`.
*(ii)* Put `w_i := U_i - u_i in m` and `W^a := prod_i w_i^{a_i}`. Since `u_i in L` are scalars,
`U^a = prod_i (w_i + u_i)^{a_i} = sum_{c <= a} (prod_i C(a_i,c_i) u_i^{a_i - c_i}) W^c`, again
unitriangular for `<=` with diagonal `1`; `det T(U -> W) = 1`.
Hence `det M = det T(U -> X) = det T(U -> s) · det T(s -> X) = det T(U -> s) = det T(W -> s)`.

**(c) The graded map.** By Taylor expansion, `w_i = u_i(x+s) - u_i(x) = sum_j J_{ij} s_j + (m^2)`
with `J_{ij} = du_i/dx_j`. So `W^a in m^{|a|}` and `W^a = prod_i (sum_j J_{ij} s_j)^{a_i}` modulo
`m^{|a|+1}`. Ordering rows by `|a|` and columns by `|gamma|`, `T(W -> s)` is block triangular, and

    det M = det T(W -> s) = prod_{d >= 0} det(Theta_d),

where `Theta_d` is the `L`-endomorphism of `R_d` sending `s^a` to the class of
`prod_i (sum_j J_{ij} s_j)^{a_i}`.

**(d) `Theta := ⊕_d Theta_d` is the substitution automorphism.** The linear substitution
`s_i |-> l_i := sum_j J_{ij} s_j` maps `s_i^p` to `l_i^p = sum_j J_{ij}^p s_j^p` (characteristic `p`),
which lies in the ideal `(s_1^p,...,s_n^p)`; so it induces a graded `L`-algebra endomorphism
`Theta_J` of `Rbar := L[s]/(s_1^p,...,s_n^p)`, invertible when `J in GL_n(L)`, and by (c)

    det M = det_L(Theta_J).

**(e) The exponent.** `J |-> det_L(Theta_J)` is a polynomial function of the entries `J_{ij}` with
`F_p`-coefficients (the matrix entries of `Theta_J` in the basis `{s^gamma}` are), it is
multiplicative (`Theta_{J} Theta_{J'} = Theta_{J' J}`), and it is invertible on `GL_n`. Hence it is
a unit of `F_p[GL_n] = F_p[J_{ij}][1/det]`, whose units are `c · det^m` with `c in F_p^*`, `m in Z`
(standard: `O(GL_n)^* = k^* x det^Z`). Evaluating at `J = I` (where `Theta_I = id`) gives `c = 1`.
Evaluating at `J = lambda I` (where `Theta` scales `s^gamma` by `lambda^{|gamma|}`) gives

    lambda^{n m} = det(lambda I)^m = det Theta_{lambda I} = lambda^{sum_gamma |gamma|}
                 = lambda^{ n · p^{n-1} · (0+1+...+(p-1)) } = lambda^{ n p^n (p-1)/2 },

so `m = p^n (p-1)/2`. Therefore `det M(u) = (det J)^{p^n(p-1)/2} = Jac(u)^{p^n (p-1)/2}`. `[]`

*(Integrality and membership.* `p^n(p-1)/2 in Z` for every prime `p`, `n >= 1`. For `n >= 2`, or for
`p` odd, `p | p^n(p-1)/2`, so `Jac(u)^m in B^p` as required. The only edge case is `n = 1, p = 2`,
where `m = 1` and `Jac(u) = u'` is automatically in `k[x^2] = B^2` in characteristic `2`.)*

### 3.3 Theorem 1 as a corollary, both directions

`{u^a}` is a `B^p`-basis of `B` iff `M(u) in GL_{p^n}(B^p)` iff `det M(u) in (B^p)^* = k^*` iff
`Jac(u)^{p^n(p-1)/2} in k^*` iff `Jac(u) in k^*` (`B` is a domain, so a nonzero constant power of
`Jac(u)` forces `deg Jac(u) = 0`, and `Jac(u) = 0` gives `det M = 0`). This gives **both**
directions of Theorem 1 in one line, including the converse that §2 did not reach.

### 3.4 Corollary 3: `det = J^{p^2}` is REFUTED

For `n = 2` the true exponent is `p^2(p-1)/2`, which equals `p^2` iff `p = 3`. The idea sheet's
instances (`(x,y^2) -> -y^9`, `(x,xy^2+y) -> 1-x^9y^9`) were all computed at `p = 3`, where
`(p-1)/2 = 1`; the Keller instances have `J = 1` and cannot distinguish any exponent. At `p = 5`,
`u = (x, y^2)`: `J = 2y`, `det M = J^50 = 2^50 y^50 = 4 y^50`, whereas `J^25 = 2 y^25`. These are
different elements of `B^p` — see the pasted output in §6, and the independent hand computation:
`P^iQ^j = x^i y^{2j}`, so `M` is monomial, `det M = sgn(j |-> 2j mod 5)^5 · (y^5)^{sum_j floor(2j/5)·5}
= (-1)^5 y^{50} = 4 y^{50}` (the permutation `j |-> 2j` on `Z/5` is the 4-cycle `(1 2 4 3)`, odd,
and it is repeated once for each of the 5 values of `i`).

---

## 4. Literature at theorem-and-hypothesis level (task step 3) — the family closes

### 4.1 What was actually read

The idea's `iff` is **Nousiainen's theorem (1981)**. It is stated verbatim in the survey
J. Lang, *Characteristic p approaches to the Jacobian Conjecture*, arXiv:2310.15199 (J. Pure Appl.
Algebra, 2024), section "Many-element p-bases", fetched 20 September 2026:

> "Nousiainen in [15] (see [13] or [14]) proved that, given polynomials `f_1, ..., f_n in
> k[x_1,...,x_n]`, where `k` is a field of characteristic `p > 0`, then the jacobian condition
> `det[df_i/dx_j] in k \ {0}` holds if and only if `f_1,...,f_n` form a `p`-basis of
> `k[x_1,...,x_n]` over `k[x_1^p,...,x_n^p]`, that is, `k[x_1,...,x_n] = k[x_1^p,...,x_n^p,
> f_1,...,f_n]`."

with `[15] = P. Nousiainen, "On the Jacobian Problem in positive characteristic" (preprint),
Pennsylvania State University, 1981`.

This is *exactly* the statement of `INV-D-construction-8`, with the same hypotheses (`k` any field
of characteristic `p`; note the survey does not require `k` perfect, because `p`-basis over
`k[x^p]` is the right formulation in that generality) and the same conclusion. Confirmed
independently by P. Jedrzejewicz, *A characterization of p-bases of rings of constants*,
arXiv:1206.3546 (abstract, fetched 20 September 2026): "*In the case of `m = n` this extends the
known theorem of Nousiainen, and we obtain a new formulation of the jacobian conjecture in positive
characteristic.*"

So the `iff` is **45 years old, and is already a standard reformulation of the Jacobian conjecture
in positive characteristic.** Per task rule 4, the family closes.

### 4.2 The three names the task asked about

- **Nousiainen 1981** (and the exposition in Nousiainen–Sweedler, *Automorphisms of polynomial and
  power series rings*, J. Pure Appl. Algebra **29** (1983) 93–97): owns the statement. **Verdict:
  the idea is this theorem.**
- **Tsuchimoto 2005** (Osaka J. Math. **42**, 435–452; repository registry row for `Tsuchimoto 2005`
  in `docs/literature.md` line 292, "`JC_2n => DC_n` via p-curvature"): works one level up, with the
  Weyl algebra `A_n` mod `p`, whose centre is `k[x^p, y^p]`-like; the freeness of the ring over its
  `p`-th powers is the *ambient* fact his `p`-curvature construction sits on. Not the same theorem,
  but the same circle; it is not a source for novelty either. **Read status: bibliographic only
  (repository row says the same). Verify at theorem level before any use.**
- **Adjamagbo–van den Essen 2007** (Acta Math. Vietnam. **32**, 205–214; repository row line 291):
  equivalence of Dixmier/Jacobian/Poisson in any characteristic. Again the same circle, not the same
  theorem. **Read status: bibliographic only.**
- Additionally located: **Jedrzejewicz**, arXiv:1206.3546, extends Nousiainen to `m != n` and to
  `p`-bases of rings of constants of derivations — the natural further reading if anyone reopens
  this.

### 4.3 Entries in `docs/literature-statements.yaml` format (NOT written to the repository)

```yaml
- id: NOUS81-PBASIS
  paper: nousiainen-1981-jacobian-positive-characteristic
  cite: "P. Nousiainen, 'On the Jacobian Problem in positive characteristic', preprint, Pennsylvania State University, 1981; statement quoted verbatim in J. Lang, arXiv:2310.15199, section 'Many-element p-bases'"
  read: secondary
  status: SECONDARY
  hypotheses: "k a field of characteristic p>0; f_1,...,f_n in k[x_1,...,x_n]"
  statement: "det[df_i/dx_j] in k\\{0} if and only if f_1,...,f_n is a p-basis of k[x_1,...,x_n] over k[x_1^p,...,x_n^p], i.e. k[x_1,...,x_n] = k[x_1^p,...,x_n^p, f_1,...,f_n]."
  our_notation: "For n=2 and a pair (P,Q) over a perfect field of characteristic p: J(P,Q) in k^* iff the p^2 elements P^i Q^j (0<=i,j<p) form a basis of B=k[x,y] as a free module over B^p=k[x^p,y^p]. Holds for Keller pairs that are NOT automorphisms (e.g. P=x+x^p, Q=y), so it is not a detector of mu=1."
  uses: []
  caveat: "Statement read in a citing survey, not in the 1981 preprint. Verify at theorem level before any priority or applicability claim. NO characteristic-zero content."

- id: LANG23-CHARP-SURVEY
  paper: lang-2023-characteristic-p-approaches
  cite: "J. Lang, 'Characteristic p approaches to the Jacobian Conjecture', arXiv:2310.15199; J. Pure Appl. Algebra (2024)"
  read: primary-text
  status: QUOTED-CHECKED
  hypotheses: "survey; several characteristic-p formulations of JC"
  statement: "Several versions of the Jacobian Conjecture in positive characteristic are presented, each of which if true would imply the Jacobian conjecture in characteristic 0; they are tested against families of Jacobian pairs."
  our_notation: "The characteristic-p reformulations are an established programme with its own literature; a fresh mod-p identity is inside it, not outside it."
  uses: []
  caveat: "Only the abstract and the quoted 'Many-element p-bases' passage were read. The claimed implications char p => char 0 were NOT checked and are NOT used anywhere in this packet."

- id: JEDR12-PBASIS
  paper: jedrzejewicz-2012-characterization-p-bases
  cite: "P. Jedrzejewicz, 'A characterization of p-bases of rings of constants', arXiv:1206.3546"
  read: secondary
  status: SECONDARY
  hypotheses: "K a UFD of characteristic p>0; m polynomials in n variables"
  statement: "Two equivalent conditions for m polynomials in n variables to form a p-basis of the ring of constants of some polynomial K-derivation; one condition involves jacobians. For m=n this extends Nousiainen's theorem and gives a reformulation of the jacobian conjecture in positive characteristic."
  our_notation: "The m != n extension of NOUS81-PBASIS; the natural place to look if the p-basis route is ever reopened."
  uses: []
  caveat: "Abstract only."
```

### 4.4 Novelty status of Theorem 2 (the determinant)

**Unresolved, and it does not matter for the verdict.** Searches for a statement
`det M(u) = Jac(u)^{p^n(p-1)/2}` returned nothing directly. It is very likely folklore: it is the
affine avatar of the standard computation of `det(F_* O_X)` for the absolute Frobenius on a smooth
`n`-fold, whose answer also carries the factor `(p-1)/2` (the `omega_X^{(p-1)/2}` in the
Frobenius-pushforward determinant formulas). **No priority is claimed for Theorem 2.** It is
recorded here only because it *refutes* the idea's `J^{p^2}` and gives the converse of Theorem 1 for
free. Marked: *verify at theorem level before any priority claim.*

---

## 5. Verdict on the route; why steps 5 and 6 were not executed

**Task rule 4 applies: the core statement is classical, the reference is recorded (§4), the family
closes.** Steps 5 (`deg d_ij` table for a large-degree shear) and 6 (feed `v_j(P) = v_j(Q) = 0` into
the identity) are conditional on "if not classical" and were therefore **not executed**. Three
further reasons, recorded so the route is not reopened on terminology:

1. **The identity is characteristic-`p` only and the route has no bridge.** `v_j` from
   `INV-D-construction-1` is a divisorial valuation of `C(x,y)` attached to a missing divisor of the
   Zariski completion of a *complex* Keller pair, produced from Chau's structure theorem for `S_F`,
   which is a statement about complex curves. There is no `E_j` over `F_p`: the objects
   `m_i, f_j, e_j, m'_i, mu` are attached to the characteristic-zero pair. To apply `v_j` to
   `x = sum d_ij^p P^i Q^j` one would first need a reduction-mod-`p` theory carrying `E_j` and
   `v_j`, i.e. the whole char-`p` JC programme of arXiv:2310.15199. Step 6 as written conflates two
   different sources. **No such bridge is claimed, produced, or believed here.**
2. **Even granting a bridge, the intended conclusion does not follow.** The intended step was: the
   minimal-`v_j` terms of `sum d_ij^p P^i Q^j` must cancel, forcing `sum c_ij Pbar^i Qbar^j = 0`
   among residues on `E_j`. But `v_j(P) = v_j(Q) = 0` means `P, Q` are *units for `v_j`*, so
   `v_j(d_ij^p P^i Q^j) = p · v_j(d_ij)`, with **no dependence on `(i,j)` at all**. The minimum is
   attained on `{(i,j) : v_j(d_ij) minimal}` and the residue relation obtained is
   `sum_{(i,j) in argmin} dbar_ij^p Pbar^i Qbar^j = 0` (or `= xbar` when the minimum is
   `v_j(x)`), a relation in which the *unknown* residues `dbar_ij` appear, one new unknown per term.
   It is a relation **among the `dbar_ij`**, not a relation among `Pbar, Qbar` alone, so it
   constrains `(r,s,f_j,m'_i)` only if one already knows the `dbar_ij`. The quantifier the idea
   needed — "for every `j` there is a nontrivial `(c_ij)` in `k` with `sum c_ij Pbar^i Qbar^j = 0`"
   — **is not implied**; what is implied is "for every `j`, `sum_{argmin} dbar_ij^p Pbar^i Qbar^j`
   has strictly positive `v_j`-order", which is vacuous without control of `d_ij`.
3. **Structurally not a detector, hence not a mechanism** (framework filter (a) and the task's
   honesty rule). The control `P = x + x^p, Q = y` has `J = 1`, satisfies the identity with
   `det M = 1` and admits an explicit decomposition (§6(D)), and is **not** an automorphism. The
   identity is insensitive to `mu`. Per the task's own definition, this is a detector-free but also
   mechanism-free identity: it holds for counterexamples and automorphisms alike.

**Surviving lemmas.** Theorem 2 (§3) survives as a proved statement, with novelty unresolved; the
corrected exponent `p^n(p-1)/2` survives as a correction to the idea sheet; the control
`P = x + x^p` survives as the standard reason no char-`p` Keller statement can be a JC2 mechanism
without an extra reduction-theoretic input.

---

## 6. Controls run (positive / negative / mutation), with exact commands and output

Environment: `python3` + `sympy 1.14.0` (`python3 -c "import sympy; print(sympy.__version__)"`
-> `1.14.0`). Scripts sit next to this packet.

### Script 1 — `P-INV-D-construction-8-det.py`

Builds `M(u)` over `B^p = F_p[X,Y]` (`X = x^p, Y = y^p`) by expanding `P^i Q^j` in the `B^p`-basis
`{x^a y^b}`, computes `det M` by fraction-free (Bareiss) elimination over `F_p[X,Y]`, and compares
with `J^{p^2(p-1)/2}` and with the idea's `J^{p^2}`.

Command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/
python3 P-INV-D-construction-8-det.py > P-INV-D-construction-8-det.out 2>&1   # exit 0, 207 lines
```

Control set (task step 7), each run at `p = 2, 3, 5` (and `p = 7` for the two cheap ones):
POSITIVE `(x,y)`; POSITIVE shears `(x, y+x^3)` and `(x, y+x^7)`; POSITIVE char-`p` Keller
NON-automorphism `(x+x^p, y)`; NEGATIVE `(x, y^2)`; NEGATIVE `(x, xy^2+y)`; MUTATION `J = 0`
common-power pair `(H^3, H^5)`, `H = x + y^2`.

Full output is 207 lines (23 cases). **All 23 satisfy `det == J^(p^2(p-1)/2)`.** Verbatim
excerpt of 8 of the 23 blocks, copied unedited from `P-INV-D-construction-8-det.out`
(the remaining 15 blocks are in that file; note that `J` is printed unreduced, e.g. `5*x**4 + 1`
is `1` in `F_5`, while every power of `J` shown is computed in `F_p[x,y]`):

```
[POS identity (x,y)]  p=3  P=x  Q=y
   J = 1
   det M                 = 1
   J^(p^2(p-1)/2)=J^9    = 1
   J^(p^2)      =J^9    = 1
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : True
   det is a unit (in F_p*): True

[POS shear (x, y+x^7)]  p=5  P=x  Q=x**7 + y
   J = 1
   det M                 = 1
   J^(p^2(p-1)/2)=J^50   = 1
   J^(p^2)      =J^25   = 1
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : True
   det is a unit (in F_p*): True

[POS char-p Keller NON-automorphism (x+x^p, y)]  p=5  P=x**5 + x  Q=y
   J = 5*x**4 + 1
   det M                 = 1
   J^(p^2(p-1)/2)=J^50   = 1
   J^(p^2)      =J^25   = 1
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : True
   det is a unit (in F_p*): True

[NEG (x, y^2)  J=2y]  p=3  P=x  Q=y**2
   J = 2*y
   det M                 = 2*Y**3
   J^(p^2(p-1)/2)=J^9    = 2*Y**3
   J^(p^2)      =J^9    = 2*Y**3
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : True
   det is a unit (in F_p*): False

[NEG (x, y^2)  J=2y]  p=5  P=x  Q=y**2
   J = 2*y
   det M                 = 4*Y**10
   J^(p^2(p-1)/2)=J^50   = 4*Y**10
   J^(p^2)      =J^25   = 2*Y**5
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : False
   det is a unit (in F_p*): False

[NEG (x, x*y^2+y)  J=2xy+1]  p=5  P=x  Q=x*y**2 + y
   J = 2*x*y + 1
   det M                 = 4*X**10*Y**10 + 4*X**5*Y**5 + 1
   J^(p^2(p-1)/2)=J^50   = 4*X**10*Y**10 + 4*X**5*Y**5 + 1
   J^(p^2)      =J^25   = 2*X**5*Y**5 + 1
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : False
   det is a unit (in F_p*): False

[NEG (x, y^2)  J=2y]  p=7  P=x  Q=y**2
   J = 2*y
   det M                 = Y**21
   J^(p^2(p-1)/2)=J^147  = Y**21
   J^(p^2)      =J^49   = 2*Y**7
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : False
   det is a unit (in F_p*): False

[MUT J=0 common power (H^3,H^5), H=x+y^2]  p=5  P=x**3 + 3*x**2*y**2 + 3*x*y**4 + y**6  Q=x**5 + 5*x**4*y**2 + 10*x**3*y**4 + 10*x**2*y**6 + 5*x*y**8 + y**10
   J = 0
   det M                 = 0
   J^(p^2(p-1)/2)=J^50   = 0
   J^(p^2)      =J^25   = 0
   det == J^(p^2(p-1)/2) : True
   det == J^(p^2)        : True
   det is a unit (in F_p*): False
```

Mutation controls actually exercised: (i) the `J = 0` pair — `det M` must be `0` and is, at all
three primes, so the identity degenerates in the predicted way and the `p`-basis fails; (ii) the
wrong-exponent mutation `J^{p^2}` — agrees at `p = 3` (by the accident `(p-1)/2 = 1`) and fails at
`p = 5, 7` whenever `J` is nonconstant, which is exactly Corollary 3; (iii) the
Keller-but-not-automorphism mutation `(x+x^p, y)` — the conclusion still holds, refuting any reading
of Theorem 1 as a detector.

### Script 2 — `P-INV-D-construction-8-checks.py`

Four independent checks: **(A)** that `d_P, d_Q` really are commuting `p`-nilpotent derivations of
`B` (§2 Steps 1–2) on instances; **(B)** a *second, independently written* determinant routine
(sympy's own `Matrix.det` on symbolic `X,Y`, reduced mod `p`) cross-checked against script 1's
Bareiss routine — this is the "second verifier" required rather than re-running the same code;
**(C)** the exponent formula on four non-Keller pairs with genuinely two-variable Jacobians, at
`p = 2,3,5`; **(D)** an explicit `x = sum d_ij^p P^i Q^j` for the Keller non-automorphism
`(x+x^3, y)` at `p = 3`, solved by Gaussian elimination over `F_3` and verified by substitution.

Command:

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock/
python3 P-INV-D-construction-8-checks.py > P-INV-D-construction-8-checks.out 2>&1   # exit 0
```

Full output (23 lines, pasted in full, unedited):

```
== (A) derivation facts ==
(A) [identity] p=3: ALL TRUE
(A) [shear (x,y+x^4)] p=3: ALL TRUE
(A) [char-p Keller non-aut (x+x^3,y)] p=3: ALL TRUE
(A) [triangular (x+y^2, y)] p=5: ALL TRUE

== (B/C) independent det cross-check and exponent formula ==
(B/C) [(x^2+y, y^2)] p=2  impl1==impl2: True   det==J^2: True   det=0
(B/C) [(x^2+y, y^2)] p=3  impl1==impl2: True   det==J^9: True   det=X**3*Y**3
(B/C) [(x+y^2, x*y)] p=2  impl1==impl2: True   det==J^2: True   det=X
(B/C) [(x+y^2, x*y)] p=3  impl1==impl2: True   det==J^9: True   det=X**3 + Y**6
(B/C) [(x^2+x*y, y^3)] p=2  impl1==impl2: True   det==J^2: True   det=Y**3
(B/C) [(x^2+x*y, y^3)] p=3  impl1==impl2: True   det==J^9: True   det=0
(B/C) [(x*y+x, y+x^2)] p=2  impl1==impl2: True   det==J^2: True   det=Y + 1
(B/C) [(x*y+x, y+x^2)] p=3  impl1==impl2: True   det==J^9: True   det=X**6 + Y**3 + 1
(B/C) [(x^2+y, y^2)] p=5  impl1==impl2: True   det==J^50: True   det=X**10*Y**10
(B/C) [(x+y^2, x*y)] p=5  impl1==impl2: True   det==J^50: True   det=X**10 + X**5*Y**10 - Y**20

== (D) explicit d_ij: char-p Keller NON-automorphism ==
(D) p=3  P=x**3 + x  Q=y   target=x
    c_00 = 2*x**3*y**0      d_00 = (2*x**1*y**0)   [c=d^p]
    c_10 = 1*x**0*y**0      d_10 = (1*x**0*y**0)   [c=d^p]
    verification sum == target : True
```

Reading of (D): `x = (2x)^3 · 1 + 1^3 · P` with `P = x^3 + x`, i.e. `2x^3 + x^3 + x = 3x^3 + x = x`
in `F_3[x]`. So the "explicit mod-`p` inverse" of the idea sheet exists and is completely
uninformative here: it exists equally for this non-automorphism.

Reading of (B): `impl1 == impl2` is `True` in all 10 cases, so the two independent determinant
implementations agree; `det == J^m` with `m = p^2(p-1)/2` is `True` in all 10, including
`(x+y^2, x*y)` at `p = 5` where `det = X**10 + X**5*Y**10 - Y**20` is a genuinely two-variable
polynomial — the formula is not being confirmed only on monomial accidents.

Reading of (A): `ALL TRUE` for `(x,y)`, the shear `(x, y+x^4)` at `p = 3`, the char-`p` Keller
non-automorphism `(x+x^3, y)` at `p = 3`, and the triangular pair `(x+y^2, y)` at `p = 5`: in each
case `d_P(P)=1, d_P(Q)=0, d_Q(P)=0, d_Q(Q)=1`, `[d_P,d_Q] = 0` on `x` and `y`, and
`d_P^p = d_Q^p = 0` on `x` and `y`.

**What the controls do NOT establish.** They are instances. Theorems 1 and 2 are proved in §2–§3,
not by these runs; the runs are mutation and sanity controls on the *statement* and on the
arithmetic, plus the refutation of `J^{p^2}` (for which a single explicit instance suffices, and the
`p = 5, (x,y^2)` instance is also confirmed by the hand computation in §3.4).

---

## 7. First unsupported step, and what is conditional

- **§2 Step 5** uses that `B^p = k[x_1^p,...,x_n^p]`, i.e. **`k` perfect**. For non-perfect `k`
  the correct statement is the one in Nousiainen's formulation (`p`-basis of `k[x]` over `k[x^p]`,
  which is not `B^p`), and §2 Step 5 as written is false. Theorems 1 and 2 above are stated for
  perfect `k` only. This is a genuine restriction, not a formality.
- **§3.1** uses that `k = Fbar_p` is infinite and `V` irreducible; both hold. The descent to
  arbitrary perfect `k` is by "the identity is between polynomials with `F_p`-coefficients", which
  is correct because `M(u)` and `Jac(u)^m` are given by universal `F_p`-formulas in the coefficients
  of `u`.
- **§3.2(e)** uses the standard fact `O(GL_n)^* = k^* x det^Z`. Imported, not proved here. An
  independent check of the resulting exponent is the scalar evaluation itself plus the 23 + 10
  instances of §6, which pin `m` uniquely in each case.
- **§4** rests on a *secondary* reading: Nousiainen's 1981 preprint was not read; the statement was
  read verbatim in Lang's survey and corroborated by Jedrzejewicz's abstract. Marked SECONDARY in
  the yaml. The verdict "classical" does not depend on the fine print: two independent sources call
  it "the known theorem of Nousiainen".
- **No first unsupported step in §2 or §3**: the proofs are complete as written, under the stated
  perfectness hypothesis and the one imported fact above.

---

## 8. No characteristic-zero consequence (explicit)

Nothing in this packet says anything about `C[x,y]`. Theorems 1 and 2 are identities in
characteristic `p`; they hold for every `u` with `Jac(u) in k^*`, including maps that are not
automorphisms (`x + x^p`), so they cannot by themselves separate the Keller condition from
invertibility in any characteristic. **A mod-`p` identity is not a characteristic-zero proof.** No
reduction-mod-`p` statement, no lifting statement, no statement about `mu`, `S_F`, `E_j`, `m_i`,
`f_j`, `e_j`, `m'_i`, `r`, `s`, `lambda_P`, `chi(F_gen)`, or any object of the passport (§2 of the
framework) is claimed or used. The framework's `(F)` identities `(E1)`, `(FIB)`, `(ESC)`, `(TOP)`
are untouched. The repository was read only; nothing was written to it.

---

## 9. Ledger / blocked-inference check (repository, read-only)

`grep -rin` over `docs/` for `Nousiainen`, `Sweedler`, `p-basis`: **0 hits**, so the theorem is not
yet in the repository's literature records; the two yaml blocks in §4.3 are offered for the owner to
paste into `docs/literature-statements.yaml` if wanted. `Tsuchimoto`, `Adjamagbo`, `Dixmier`,
`p-curvature` are present in `docs/literature.md` (lines 291–292, both marked *bibliographic*),
consistent with the idea sheet's own ledger check. The three `p basis` hits
(`docs/route-ledger.md` line 2986; `docs/proof-graph.yaml` line 5999 and its rendering in
`docs/proof-map/proof-map.tex` line 9740) are all "source subgroup basis" / "retained-relation
... subgroup basis", i.e. unrelated word collisions, confirming the idea sheet's claim that
the mechanism is unworked in the repository. **It is unworked in the repository because it is
finished in the literature, not because it is open.**
