# CX / family lane: the factorization family, its plane obstruction, and the candidate universal ingredients

10 September 2026. Worker lane `research/cx-20260910/family/`. Packet:
`prompts/final-attack-cx.md`, lane list in `research/cx-20260910/README.md`.

Every displayed statement below carries one of the labels **PROVED HERE**,
**COMPUTED**, **QUOTED**, **CONJECTURAL**. Nothing here is a claim of novelty
and nothing here is a claim about the Jacobian conjecture in dimension two. The
three-variable map is not mine; its source is recorded in
`docs/control-normalization.md` (Gao, arXiv:2608.00222, Section 3.4 and
Appendix A.1) and the mechanism reading follows Tao's 21 July 2026 exposition.
Both were read for the intended mechanism and then re-derived from scratch
here; no prose or code was copied from either.

Scripts: `family_identify.py` (55 exact checks), `family_escape.py` (20),
`family_boundary.py` (22), `family_disc_sections.py`. Hashes in
`evidence.json`.

---

## 0. Notation

`V_d` is the `(d+1)`-dimensional space of binary forms of degree `d` in `X, Y`
over `C`. For `a, b >= 1`,

    M = M_{a,b} : V_a x V_b -> V_{a+b},   (L, Q) |-> L Q,
    Res = Res_{a,b} : V_a x V_b -> C

is the Sylvester resultant of the two coefficient sequences taken with formal
degrees `a` and `b`. Write `s = a+b` and `d = b-a`. "Roots" always means roots
in `P^1`, counted with multiplicity: a nonzero form of degree `d` has exactly
`d` of them.

The scaling action of `G_m` is

    sigma_lambda(L, Q) = (lambda L, lambda^{-1} Q).

`chi_c` is the compactly supported Euler characteristic; it is additive on
algebraic constructible decompositions and satisfies `chi_c(A^n) = 1`,
`chi_c(C^*) = 0`.

---

## 1. The factorization family

### 1.1 Scaling and the resultant

**Lemma 1.1 (PROVED HERE; the bidegree statement is classical and was
re-verified).** `Res` is bihomogeneous of bidegree `(b, a)`:
`Res(mu L, nu Q) = mu^b nu^a Res(L, Q)`. Consequently

    M o sigma_lambda = M,    Res o sigma_lambda = lambda^{b-a} Res.     (1.1)

*Proof.* The Sylvester matrix has `b` rows built from the coefficients of `L`
and `a` rows built from those of `Q`; multiplying `L` by `mu` multiplies `b`
rows by `mu`, and similarly for `Q`. `M o sigma_lambda = M` is immediate. QED.

Verified symbolically for `(a,b)` in `{(1,1),(1,2),(2,1),(1,3),(2,3),(2,2),
(3,1)}` (`family_identify.py`).

**Proposition 1.2 (slice; PROVED HERE).** Let `U = {Res != 0}`.

(a) `G_m` acts *freely* on the complement of `{L = 0}`, hence on `U`.

(b) If `a = b`, then `Res` is `sigma`-invariant, so `{Res = 1}` is a union of
    entire `G_m`-orbits. It is **not** a slice, and no normalization of the
    scaling exists inside a level set of `Res`.

(c) If `a != b`, the subgroup of `G_m` preserving `{Res = 1}` is exactly
    `mu_{|d|}`, and every `G_m`-orbit in `U` meets `{Res = 1}` in exactly one
    `mu_{|d|}`-orbit, i.e. in exactly `|d|` points. Thus
    `{Res = 1} -> U/G_m` is a finite etale `mu_{|d|}`-Galois covering, and
    `{Res = 1}` is a slice in the strict sense (one point per orbit) **iff**
    `|b - a| = 1`.

*Proof.* (a) `lambda L = L` with `L != 0` forces `lambda = 1`. (b), (c) By
(1.1), `Res(sigma_lambda(L,Q)) = lambda^d Res(L,Q)`; this equals `Res(L,Q)`
for all `lambda` iff `d = 0`, and the equation `lambda^d = 1/Res(L,Q)` has
exactly `|d|` solutions when `d != 0`. QED.

**Remark 1.3 (correction to the packet phrasing).** The README sentence
"`Res = 1` is a slice of the scaling action iff `a != b`" is exactly right if
"slice" means *finite* slice: each orbit met in a finite nonempty set, so that
no positive-dimensional part of the group survives. It is a slice in the strict
one-point-per-orbit sense only when `|b - a| = 1`. This matters for the degree
count in 1.5.

### 1.2 Etaleness, and what `a = b` destroys

**Theorem 1.4 (PROVED HERE).** Let `a, b >= 1`.

(a) `{Res = 1}` is smooth of pure dimension `a + b + 1`.

(b) If `a != b`, then `M|_{Res=1} : {Res = 1} -> V_{a+b} = C^{a+b+1}` is
    **etale everywhere**.

(c) If `a = b`, then `d M` restricted to the tangent space of `{Res=1}` has a
    nonzero kernel at *every* point; `M|_{Res=1}` is nowhere etale and its
    nonempty fibers all have dimension `>= 1`.

*Proof.* Write `S : V_a x V_b -> V_{a+b}`, `S(l, q) = l Q + L q`, for the
differential of `M` at `(L, Q)`.

(a) Bihomogeneity and Euler's relation give
`sum_i l_i (dRes/dl_i) = b Res`, which equals `b != 0` on `{Res = 1}`. Hence
`dRes != 0` there and `{Res = 1}` is smooth of codimension one.

(b) On `{Res = 1}` we have `Res(L, Q) != 0`, so `L` and `Q` have no common root
in `P^1`, i.e. `gcd(L, Q) = 1` in the graded UFD `C[X,Y]`. The classical
resultant theorem then says `S` is surjective (equivalently
`C[X,Y]_{a+b} = L C[X,Y]_b + Q C[X,Y]_a`). Its kernel: `l Q = -L q` with
`gcd(L,Q) = 1` forces `L | l`, and `deg l = a = deg L`, so `l = c L` and
`q = -c Q`. Hence

    ker S = C . (L, -Q),                                                (1.2)

the tangent line to the `G_m`-orbit. Differentiating (1.1) along that line,

    dRes(L, -Q) = sum_i l_i dRes/dl_i - sum_j q_j dRes/dq_j
                = (b - a) Res = d.                                      (1.3)

If `d != 0`, then `(L,-Q)` is not in `T{Res=1} = ker dRes`, so
`ker S cap ker dRes = 0`. Thus `S` restricted to the `(a+b+1)`-dimensional
space `ker dRes` is injective into the `(a+b+1)`-dimensional `V_{a+b}`, hence
an isomorphism, and `M|_{Res=1}` is etale.

(c) If `d = 0`, then (1.3) gives `dRes(L,-Q) = 0`, so `(L,-Q)` lies in
`ker S cap ker dRes`. QED.

(1.2)-(1.3) verified symbolically for `(a,b)` in `{(1,2),(1,3),(2,3),(2,2)}`.

**This is the sharp form of "the plane analog fails".** For `a = b` the failure
is not merely that "no normalization exists": the resultant slice is everywhere
tangent to the orbit direction, so the sliced multiplication map is nowhere
etale. The Keller condition is destroyed at the level of the differential, not
only at the level of the group quotient.

### 1.3 Fibers, generic degree, and which preimages escape

**Theorem 1.5 (PROVED HERE).** Let `C` in `V_s`, `C != 0`, with distinct roots
`p_1, ..., p_k` in `P^1` of multiplicities `m_1, ..., m_k`, `sum m_i = s`.

(a) `M^{-1}(C)` is the disjoint union, over integer vectors `(s_i)` with
    `0 <= s_i <= m_i` and `sum s_i = a`, of the single free `G_m`-orbits

        O_s = G_m . ( prod_i p_i^{s_i} , prod_i p_i^{m_i - s_i} ).

(b) `Res` vanishes identically on `O_s` iff `0 < s_i < m_i` for some `i`;
    otherwise `Res` is nowhere zero on `O_s`.

(c) Hence, writing

        nu_a(C) = # { S subset {1..k} : sum_{i in S} m_i = a },

    the fiber of `M|_{Res=1}` over `C` has exactly `|d| . nu_a(C)` points.

(d) In particular the **generic degree** of `M|_{Res=1}` is

        |b - a| . binomial(a+b, a).                                     (1.4)

    It equals `binomial(a+b,a)` -- the raw "choice of which roots go to `L`" --
    exactly when `|b - a| = 1`; the extra factor `|b-a|` is the `mu_{|d|}`
    covering of Proposition 1.2(c).

*Proof.* `C[X,Y]` is a graded UFD whose degree-one irreducibles are the linear
forms; a factorization `C = L Q` with `deg L = a` is exactly a choice of a
multiplicity `s_i <= m_i` for each root plus a scalar, and the scalar is the
free `G_m`. `Res(L,Q) = 0` iff `L` and `Q` share a root in `P^1`, i.e. iff some
`p_i` occurs in both, i.e. `0 < s_i < m_i`; the condition is `G_m`-invariant.
Then apply Proposition 1.2(c) to each surviving orbit. QED.

COMPUTED confirmation of (1.4) by Groebner fiber counts over a form with
distinct roots: `(1,2) -> 3`, `(2,1) -> 3`, `(1,3) -> 8`, `(2,3) -> 10`
(`family_escape.py`).

Call `s` **clean** if `s_i` is in `{0, m_i}` for every `i`.

**Corollary 1.6 (escape; PROVED HERE).** Fix `C_0` and a holomorphic arc
`C_tau -> C_0` with `C_tau` having `s` distinct roots for `tau != 0`. Label the
`binomial(s,a)` orbits over `C_tau` by `a`-subsets of the roots. If the subset
separates two roots that collide at `tau = 0`, then along that branch

    Res(L_tau, Q_tau) -> 0 for any continuous choice of leading coefficients,

so the normalizing factor `lambda_tau`, defined by
`lambda_tau^{d} = 1/Res(L_tau, Q_tau)`, satisfies `|lambda_tau| -> infinity`,
and the point `sigma_{lambda_tau}(L_tau,Q_tau)` of `{Res = 1}` leaves every
compact set. These sheets **escape**. If the subset separates no colliding
pair, `Res` stays away from `0` and the sheet converges to a point of
`{Res = 1}` over `C_0`.

*Proof.* `Res(L,Q) = (lead L)^b (lead Q)^a prod_{i,j}(alpha_i - beta_j)` over
the roots `alpha_i` of `L` and `beta_j` of `Q` in any chart where no root is at
infinity (and the analogous product formula in another chart otherwise); a
separated colliding pair makes one factor tend to zero, and all other factors
stay bounded. The `L`-component of `sigma_{lambda}(L,Q)` is `lambda L` with
`L -> L_0 != 0`, so its coefficient vector blows up. The converse case is the
statement `Res(L_0,Q_0) != 0` of Theorem 1.5(b). QED.

Over the discriminant (one double root, all others simple) the number of
escaped sheets is

    |d| . ( binomial(s,a) - nu_a ) = |d| . 2 binomial(s-2, a-1),        (1.5)

which is exactly the support of the transposition of the two colliding roots
acting on `a`-subsets (COMPUTED for `(a,b)` in
`{(1,2),(1,3),(1,4),(2,3),(2,5),(3,4),(2,4),(3,5)}`). Over deeper coincidence
loci one substitutes the multiplicity type into `nu_a`. Two extreme cases:

* type `(3, 1^{s-3})`: `nu_a = binomial(s-3,a) + binomial(s-3,a-3)`;
* type `(s)` -- a single root of multiplicity `s` -- gives `nu_a = 0`, because
  `0 < a < s`. **Every totally degenerate form is an omitted value of
  `M|_{Res=1}`.**

For `(a,b) = (1,2)` these read: three sheets over a cubic with distinct roots,
one sheet over a cubic with a double root (the surviving one being `L` = the
simple root), and zero sheets over a cubic with a triple root. All three
COMPUTED by Groebner elimination (`family_escape.py`).

### 1.4 The dimension count and the no-plane-instance theorem

**Theorem 1.7 (PROVED HERE).** Let `a, b >= 1`, `a != b`, `s = a+b`.

(a) `s >= 3`, so the unsliced instance is a map between spaces of dimension
    `s + 1 >= 4`. The minimum is `(a,b) = (1,2)`: dimension four, degree three.
    (`a = 0` is excluded because then `L` is a scalar, `Res = L^b`, and
    `M|_{Res=1}` is a disjoint union of `b` isomorphisms -- degree one, no
    non-injectivity.)

(b) For every affine subspace `Pi` of `V_s` of dimension `n`, the base change
    `W = (M|_{Res=1})^{-1}(Pi) -> Pi` is etale (etale morphisms are stable
    under arbitrary base change), and `W` is smooth of pure dimension `n` or
    empty. If `Pi` meets the distinct-root locus, the degree of `W -> Pi` there
    is `|b-a| binomial(s,a) >= 3`.

(c) Every `n` with `1 <= n <= s+1` is therefore reachable *as an etale map of
    degree at least three*. Nothing in the construction obstructs `n = 2`. What
    is obstructed is that the *source* `W` be affine space.

*Proof.* (a) `a != b` and `a,b >= 1` force `a+b >= 3`. (b) Theorem 1.4 and base
change. (c) Immediate. QED.

**Theorem 1.8 (no plane instance, `(a,b) = (1,2)`; PROVED HERE).** Let `Pi` be
a *generic* affine plane in `V_3 = C^4` and `W = (M|_{Res=1})^{-1}(Pi)`. Then

    chi_c(W) = 4 != 1 = chi(C^2),

so `W` is not isomorphic to `A^2`, and the two-dimensional slice of the `(1,2)`
family is never a plane Keller map.

*Proof.* Stratify `V_3` by root multiplicity type. The strata are: `{0}`
(dimension 0); type `(1,1,1)`, open dense; type `(2,1)`, whose closure is the
discriminant hypersurface `Disc` of degree `4`; type `(3)`, whose closure
`Sigma_3` is the affine cone over the twisted cubic in `P^3`, a surface of
degree `3`. A generic affine plane `Pi` misses `{0}`, meets `Sigma_3` in
`deg Sigma_3 = 3` points (call this set `T`; COMPUTED independently in
`family_disc_sections.py`), and meets `Disc` in a curve `D` containing `T`.

Fiber counts, by Theorem 1.5 with `|d| = 1`: three points over `Pi \ D`, one
point over `D \ T`, none over `T`.

*Euler characteristic of `D`.* Let `Pi-bar = P^2` be the closure of `Pi` in
`P^4` and `l = Pi-bar \ Pi` its line at infinity. `Pi` is generic, so `Pi-bar`
misses the origin `O` of the affine chart, and projection from `O` carries
`Pi-bar` isomorphically onto a plane `Pi'` in `P^3 = P(V_3)` containing `l`,
carrying the closure `D-bar` of `D` isomorphically onto `Pi' cap Disc_P`, where
`Disc_P` is the projective discriminant surface. Both `Pi'` and `l` are
generic. QUOTED (classical): `Disc_P` is the tangent developable of the twisted
cubic, a quartic surface whose singular locus is the twisted cubic, along which
it has a cuspidal edge; hence a generic plane section is a quartic with exactly
three ordinary cusps and no other singularity. COMPUTED confirmation:
`#(Pi cap Sigma_3) = 3` and the plane section has degree `4`. A plane quartic
has arithmetic genus `3`; each cusp has delta-invariant `1`; so the geometric
genus is `0`, the normalization is `P^1`, and since cusps are unibranch the
normalization map is a homeomorphism. Hence `chi(D-bar) = chi(P^1) = 2`.
Genericity makes `l` transverse to `D-bar` at `4` smooth points, so
`chi_c(D) = 2 - 4 = -2`.

*Assembly.* By additivity of `chi_c` on the constructible decomposition,

    chi_c(W) = 3 . chi_c(Pi \ D) + 1 . chi_c(D \ T) + 0 . #T
             = 3 (1 - (-2)) + ((-2) - 3)
             = 9 - 5 = 4.                                                QED.

**Independent cross-check.** `docs/all-affine-target-sections.md` computes, by
a completely different decomposition (a graph over `D(A)` plus `N` copies of
`A^1` supported over the curves `C_lambda`), that every source fiber `V` of a
linear form on the target of `F` has `chi(V) = 1 + N`, with `N = 3` for a
generic such linear form -- again `4`. The two families of planes are not the
same (mine is a generic plane of `V_3`; theirs is a plane contained in the
fixed Tao hyperplane), so the agreement is a genuine independent check of the
machinery, not a restatement.

**Theorem 1.9 (general `(a,b)`, generic plane; COMPUTED).** For a generic
affine plane `Pi` in `V_s`, with

    m = 2(s-1)               (degree of the discriminant hypersurface)
    kappa = 3(s-2)           (degree of the triple-root locus X_3)
    delta = 2(s-2)(s-3)      (degree of the two-double-root locus X_{2,2})
    chi_c(D) = 2 - delta - m

and `nu_0 = binomial(s,a)`, `nu_1, nu_2, nu_3` the values of `nu_a` on the
types `(2,1^{s-2})`, `(2,2,1^{s-4})`, `(3,1^{s-3})`, one has

    chi_c(W) = |d| . [ nu_0 (1 - chi_c(D)) + nu_1 (chi_c(D) - delta - kappa)
                       + nu_2 . delta + nu_3 . kappa ].                 (1.6)

Evaluated for every `1 <= a < b` with `a + b <= 11`, this never equals `1`
(table in `family_chi_table.json`; the values begin `4, 12, 24, 67, 40, 254,
...`). Hence for those `(a,b)` no generic two-dimensional slice of the family
is `A^2`.

The degrees `kappa` and `delta` were derived here -- push-forward of
`O(k) box O(1)` under `P^1 x P^{s-k} -> P^s` giving `deg X_k = k(s-k+1)`, and
of `O(2) box O(1)` under `P^2 x P^{s-4} -> P^s` giving
`deg X_{2,2} = 4 binomial(s-2,2)`, both maps birational onto their images --
and then COMPUTED independently by counting the corresponding zero-dimensional
intersections with a random affine plane: `kappa` for `s = 3,4,5,6` and `delta`
for `s = 3,4` (for `s = 5,6` the five-variable saturated Groebner computation
did not terminate in reasonable time and the derived value was used; this is
recorded as a `SKIP` line in `family_disc_sections_out.txt`). The consistency
check `p_a - delta - kappa = 0` -- the generic plane section of the
discriminant is rational -- holds in every case, and is an independent check
only where `delta` was itself independently counted.

**What (1.6) is not.** It is a genericity statement.
`docs/all-affine-target-sections.md` proves the corresponding statement for
`(a,b) = (1,2)` for *every* plane inside the Tao hyperplane, including
exceptional levels and individual components of reducible fibers. I did not
extend that exhaustive treatment to general `(a,b)`, and (1.6) alone does not
exclude special planes.

**Statement of "what fails for target dimension 2".** In this family:

* The *dimension arithmetic* does not fail. Slicing to `n = 2` is legitimate
  and the resulting map is etale of degree `>= 3` (Theorem 1.7).
* The *normalization* does not fail. `a != b` is used only once, in (1.3), and
  the conclusion is inherited by every slice.
* What fails is the **isomorphism type of the source**. The escaping sheets
  over the discriminant curve inside the plane force
  `chi_c(W) = |d| . [ nu_0 - (nu_0 - nu_1) chi_c(D) - (nu_1-nu_2) delta -
  (nu_1-nu_3) kappa ]`, the rearrangement of (1.6), which is `4` for `(1,2)`
  and never `1` in the computed range, while `chi(A^2) = 1`.
* Equivalently, and this is the form that matters for Part 4: when `n = 2` the
  boundary of the normalization is a *curve* and the deepest coincidence locus
  (the triple-root locus, of codimension two in the target) is a *finite set of
  points*, whereas the mechanism of `F` needs that locus to be a `C^*`. See
  Section 3.4 and ingredient `I_2`.

---

## 2. Explicit identification: verification status **COMPLETE**

All of Part 2 is **PROVED HERE** and machine-verified (`family_identify.py`,
55 exact SymPy checks, all passing).

### 2.1 The slice and its coordinates

Take `(a,b) = (1,2)`, `L = A X + B Y`, `Q = C X^2 + D X Y + E Y^2`, so

    L Q = (AC) X^3 + (AD + BC) X^2 Y + (AE + BD) X Y^2 + (BE) Y^3,
    Res(L, Q) = A^2 E - A B D + B^2 C.

Slice the target by the affine hyperplane `{AD + BC = 1}` (a hyperplane missing
the origin of `V_3`) and set

    S = { (A,B,C,D,E) in C^5 : A^2 E - ABD + B^2 C = 1, AD + BC = 1 }.

**Theorem 2.1 (PROVED HERE).** `S` is smooth, and the morphism

    phi : C^3 -> S,   (A, y, z) |->
      B = 1 + A y,
      C = 1 - (3/2) A y + A^2 z,
      D = (1/2) y - A z + (3/2) A y^2 - A^2 y z,
      E = -2 z + 4 y^2 - 4 A y z + 3 A y^3 - 2 A^2 y^2 z,

is an isomorphism, with **polynomial** inverse

    y = 2 B D - A E,
    z = A^2 C E^2 - 4 A B C D E - 2 A D E + 4 B^2 C D^2 + 4 B D^2 - E/2.  (2.1)

*Proof.* `phi` lands in `S` (two exact identities). Smoothness: the defining
equations have differentials `df_1 = (2AE-BD, -AD+2BC, B^2, -AB, A^2)` and
`df_2 = (D, C, B, A, 0)`. If `A != 0` the `E`-entries are `A^2` and `0`, so
independence can fail only if `df_2 = 0`, i.e. `A = B = C = D = 0`, excluded.
If `A = 0`, the two equations become `B^2 C = 1` and `BC = 1`, whence
`B = C = 1` (Groebner-certified), and the `(B,C)`-minor of the two rows is `1`.
So `S` is smooth of pure dimension `3`. The two formulas (2.1) are exact
polynomial identities after substituting `phi`, and substituting (2.1) back
into `phi` returns `B, C, D, E` modulo the ideal `I(S)` (all four reductions
verified to be zero). Hence `phi` is an isomorphism with polynomial inverse; in
particular `S` is isomorphic to `C^3`. QED.

No Zariski Main Theorem, normality argument, or genericity is used: the inverse
is written down.

### 2.2 The map, and the target reduced form

On the slice put `G = (G_1, G_2, G_3) = (AC, AE+BD, BE)`, the three remaining
coefficients of the cubic. In the coordinates `(A, y, z)`:

    G_1 = A - (3/2) A^2 y + A^3 z,
    G_2 = (1/2) y - 3 A z + 6 A y^2 - 6 A^2 y z
          + (9/2) A^2 y^3 - 3 A^3 y^2 z,
    G_3 = -2 z + 4 y^2 - 6 A y z + 7 A y^3 - 6 A^2 y^2 z
          + 3 A^2 y^4 - 2 A^3 y^3 z,
    det J G = -1.                                                        (2.2)

**PROVED HERE**: these are exactly the three printed polynomials of the target
reduced form quoted in the packet, with the printed determinant `-1`.

### 2.3 Identification with the printed `F` of `docs/control-normalization.md`

**Theorem 2.2 (PROVED HERE).** With `h = 1 + xy` and

    F_1 = h^3 z_F + y^2 h (4 + 3xy),
    F_2 = y + 3 x h^2 z_F + 3 x y^2 (4 + 3xy),
    F_3 = 2x - 3 x^2 y - x^3 z_F,     det J F = -2,

the substitution

    A = x,   y = y,   z = -z_F / 2                                       (2.3)

gives, identically,

    G_1 = F_3 / 2,   G_2 = F_2 / 2,   G_3 = F_1.                         (2.4)

Consequently `det J G = (-1/4)(-2)(-2) = -1`, consistent with (2.2). The three
factors are: the linear target relabelling `(F_1,F_2,F_3) |-> (F_3/2,F_2/2,F_1)`
of determinant `-1/4`, the determinant `-2` of `F`, and the source shear
`z_F = -2 z` of determinant `-2`.

So the printed three-variable control **is** the `(1,2)` multiplication map on
the resultant slice, up to one source shear and one linear target relabelling.
In the factorization dictionary:

    F_3 / 2 = leading coefficient of the cubic L Q,
    1       = the sliced (second) coefficient,
    F_2 / 2 = third coefficient,
    F_1     = constant coefficient.

### 2.4 The field certificate is the root of the linear factor

Dehomogenize with `u = X/Y`. The root of `L = A u + B` is `u_L = -B/A`.

**Theorem 2.3 (PROVED HERE).** Under (2.3), and with `B = 1 + Ay = 1 + xy = h`,

    u_L = -(y + 1/x) = -t,                                               (2.5)

where `t` is the field element of `docs/control-normalization.md`. Moreover:

(a) `Res(L,Q) = A^2 Q(u_L)`, so `Res = 1` is exactly `Q(u_L) = 1/A^2`; since
    `C'(u_L) = L'(u_L) Q(u_L) = A Q(u_L)` for the cubic `C = LQ`,

        A = 1 / C'(u_L),  i.e.  x = 1 / C'(u_L).                         (2.6)

(b) Writing `C(u) = G_1 u^3 + u^2 + G_2 u + G_3` for the sliced cubic and
    `g(T) = c T^3 - 2 T^2 + b T - 2a` for the polynomial of (C3) in the target
    coordinates `(a,b,c) = (F_1,F_2,F_3)`, one has the identity

        g(T) = -2 . C(-T).                                               (2.7)

    Hence `g(t) = 0` is exactly "`u_L` is a root of the cubic", and
    `g'(t) = 2 C'(u_L) = 2/x`, which is (C3).

**Reading.** The generic field degree `3` of `F` is the number of roots of the
target cubic; the three sheets are the three roots; the certificate
`x = 2/g'(t)` is (2.6) up to the factor `2` introduced by (2.7). All of
Section 1 of `docs/control-normalization.md` is the factorization structure
written in one chart.

### 2.5 A byproduct

**Theorem 2.4 (PROVED HERE).** The trace discriminant (C2) of the finite
normalization `A = R_3[W,V]/(...)` of `docs/control-normalization.md` is
*equal*, on the nose, to the discriminant of the target cubic:

    4b^2 - 4cb^3 - 64a + 72abc - 108 a^2 c^2 = Disc_T( c T^3 - 2T^2 + bT - 2a ).

Moreover this polynomial is irreducible, so the branch locus of the finite
normalization is a single irreducible hypersurface: the discriminant of the
target cubic. (In the plane vocabulary of `docs/uniform-small-support-
monodromy.md` this says the branch locus `Delta` has exactly one irreducible
component.)

---

## 3. Escaping-sheet structure and the boundary in the factorization picture

Throughout this section `(a,b) = (1,2)`, `mu = 3`.

### 3.1 The finite etale cover over the discriminant complement

**Theorem 3.1 (PROVED HERE).** Over `V_3 \ Disc` (cubics with three distinct
roots in `P^1`), the map `M|_{Res=1}` *is* the **universal root cover**

    { (C, p) : p in P^1, C(p) = 0 } -> V_3 \ Disc,

via `p =` the root of `L`, with inverse assignment
`p |-> L = (1/C'(p)) . (X - p Y)`, `Q = C/L`, in the chart where `p` is finite.

*Proof.* Theorem 1.5 identifies the three sheets over `C` with the three roots.
Given the root `p`, formula (2.6) determines the leading coefficient of `L`
uniquely from the normalization `Res = 1`. Both directions are algebraic and
mutually inverse, and `C'(p) != 0` off `Disc`. In particular the map is finite
etale of degree three there. QED.

**Corollary 3.2 (monodromy; PROVED HERE).** The monodromy group of the
three-sheeted cover over `V_3 \ Disc` is the monodromy group of the roots of
the universal binary cubic, that is, the full symmetric group `S_3` acting
naturally on the three roots -- equivalently on the three factorizations. A
generic meridian around `Disc` acts by the **transposition of the two colliding
roots, fixing the third**.

*Proof.* Local model: near a form with one double root choose a versal
coordinate `eps` transverse to `Disc` so that the two colliding roots are
`p +- sqrt(eps)` and the third is a holomorphic function of `eps`. Continuing
along `eps |-> e^{2 pi i theta} eps` interchanges `+sqrt(eps)` and `-sqrt(eps)`
and returns the third root to itself. Fullness: the roots of the universal
binary cubic already realize `S_3` on the subfamily `u^3 + alpha u + beta`. QED.

COMPUTED regression: explicit numerical continuation along a full loop in `eps`
for the family `(u^2 - eps)(u-1)` returns the permutation `(1 2)`; and
`|A| -> infinity` on precisely the two colliding sheets while `|A| -> 1` on the
third (`family_escape.py`).

### 3.2 Which sheets escape

**Theorem 3.3 (PROVED HERE).** Let `C_0` be a cubic.

(a) *`C_0` has a double root `p` and a simple root `q`.* The sheet `u_L = q`
    stays finite (`Res != 0`, `L = (1/C'(q))(X - qY)`), and the two sheets
    `u_L = p` (the two merging copies of `p`) **escape**: their common limiting
    factorization is `(p, p q)`, which has `Res = 0`, so by Corollary 1.6 the
    normalized points leave every compact set. Escaping sheet count `2`,
    surviving `1`. This matches (1.5): `2 binomial(1,0) = 2`.

(b) *`C_0` has a triple root.* Every factorization is `(p, p^2)`, with
    `Res = 0`. **All three sheets escape**, and `C_0` is an omitted value.

(c) The escaping sheets are exactly the sheets whose label `u_L` is a
    *multiple* root of `C_0`. Equivalently, in the field certificate: by (2.6)
    `x = 1/C'(u_L)`, so `x -> infinity` exactly when `C'(u_L) = 0`, i.e.
    exactly at the **multiple roots of `g`**. This is the requested statement
    "the escaping sheets are exactly the double roots of `g`".

*Proof.* Theorem 1.5(b),(c) gives the counts; (2.6) gives the criterion. In (a)
the two sheets escape *together*: they are exchanged by the local monodromy of
Corollary 3.2, so they form a single point of the boundary of the finite
normalization, of local multiplicity two. QED.

COMPUTED: Groebner elimination gives exactly `3`, `1`, `0` points of
`{LQ = C_0, Res = 1}` for `C_0` of type `(1,1,1)`, `(2,1)`, `(3)`; the surviving
sheet in the `(2,1)` case has `L` rooted at the simple root; and
`F(x,y,z) = (4/27, 4/3, 1)` (a triple-root value) has empty fiber.

### 3.3 Boundary data of the finite normalization: `e`, `f`, escaping count

Work in the chart `c != 0` of `docs/control-normalization.md`, where the
normalization is `A[c^{-1}] = C[b,c,c^{-1},t]` with `2a = c t^3 - 2 t^2 + b t`.
Then `x = 2/g'(t)` with `g'(t) = 3ct^2 - 4t + b`.

**Theorem 3.4 (PROVED HERE).**

(a) *Factorization of the discriminant on the normalization.* On this chart,

        g(T) = (T - t) . q(T),   q(T) = c T^2 + (ct-2) T + (c t^2 - 2t + b),
        q(t) = g'(t),
        Disc_T(g) = g'(t)^2 . disc(q).                                   (3.1)

(b) *The boundary.* `Z = X \ U` meets this chart in `{g'(t) = 0}`. Since
    `d g'(t)/db = 1`, `g'(t)` is a reduced local equation of `Z`, and `Z` is
    the graph `b = 4t - 3ct^2`, so

        Z cap {c != 0} = { (c,t) : c != 0 } = C^* x C,     chi_c = 0.

(c) *Divisorial index.* By (3.1), the pullback of the reduced branch equation
    `Disc_T(g)` (reduced and irreducible by Theorem 2.4) vanishes to order `2`
    along `Z`, away from `{disc(q) = 0}`. Hence `e = 2`.

(d) *Residue degree.* The map `Z -> Disc`,
    `(c,t) |-> (t^2(1-ct), 4t-3ct^2, c)`, is injective on `c != 0`
    (Groebner-certified: the ideal saturated by `t - t'` and `c` is the unit
    ideal). Hence `Z -> Disc` is birational and `f = 1`.

(e) *Escaping sheet count.* `2`, by Theorem 3.3(a). Consistently `e . f = 2 =`
    the support of the generic inertia transposition, matching the local form
    used in `docs/uniform-small-support-monodromy.md`, (HS6).

(f) *The remaining sheet.* The third sheet stays in the source; over a generic
    point of `Disc` the fiber of `F` itself has exactly one point (COMPUTED at
    `(a,b,c) = (-4,-4,1)`, where `g = (T-2)^2(T+2)`: the unique preimage is
    `(x,y,z) = (1/8, -10, -144)` and its `t = y + 1/x = -2` is the **simple**
    root, as Theorem 3.3(a) demands).

**Boundary data over the discriminant, in the plane repository's vocabulary:**

| datum | value for `F` |
|---|---|
| number of boundary components over `Disc` (chart `c != 0`) | 1 |
| divisorial ramification index `e` | 2 |
| residue degree `f` | 1 |
| escaping sheet count `e . f` | 2 |
| retained source sheets over a generic point of `Disc` | 1 |
| generic inertia `sigma_Disc` | a transposition, `#supp = 2` |
| `mu` | 3 |
| would-be plane budget `mu = 1 + sum e_j f_j + B` | `3 = 1 + 2 + 0` |

**Scope caveat (explicit).** All of Theorem 3.4 is proved on the chart
`c != 0` of the normalization, which is the chart used in
`docs/control-normalization.md` Section 5 and in
`docs/uniform-small-support-monodromy.md` Section 8. `c = 0` is exactly the
locus where the target cubic acquires a root at `u = infinity`; the sheet
labelled by that root is a perfectly finite source point (`x = A = 0`), but the
coordinate `t = -u_L` degenerates there, so the chart above does not see it.
I did **not** verify that `Z` has no further component over `{c = 0}`, and the
values `e = 2`, `f = 1` are asserted for the component described, not for a
complete list of boundary components.

The last line of the table is the point emphasised in Part 4: the *numbers* of `F`'s
boundary satisfy the plane budget identity (B1)/(HS2) exactly. Numerics alone
do not separate `n = 2` from `n = 3`.

### 3.4 The deeper stratum, and the exact place the plane argument breaks

**Theorem 3.5 (PROVED HERE).** On `Z cap {c != 0}`, substituting
`b = 4t - 3ct^2` into `disc(q)` gives

    disc(q)|_Z = (3ct - 2)^2.

Hence the locus where all three sheets coalesce is

    T = Z cap {3ct = 2} = { (c, 2/(3c)) : c != 0 } = C^*,   chi_c(T) = 0,

and its image in the target is the omitted-value curve

    { (a,b,c) = (4/(27 c^2), 4/(3c), c) : c != 0 } = C^*,   chi_c = 0,

on which `g` is a perfect cube. At `c = 1` this is the point `(4/27, 4/3, 1)`
of `docs/uniform-small-support-monodromy.md` Section 8; `F` omits it (COMPUTED:
the corresponding ideal is the unit ideal).

**Interpretation, stated so that it makes sense in the plane.** In the language
of `docs/normalization-boundary-budget.md`, `T` is where the local fiber length
`ell` exceeds the divisorial prediction `e . k`: here `ell = 3` while
`e . k = 2 . 1 = 2`, so the correction term is `b_j = 1` on the whole of `T`.
In the plane those corrections are supported on a *finite* set of points of the
boundary curves (BUDGET (3)), and `B = sum b_j(t)` is a finite sum of positive
integers. For `F` the correction is supported on a curve `C^*` whose compactly
supported Euler characteristic is `0`, so it cannot be counted as a positive
finite point budget. That is the precise dimension gate, and it is the
factorization meaning of the "`C^*`-stratum of Euler characteristic 0" recorded
in `docs/control-normalization.md` and `docs/uniform-small-support-monodromy.md`
Section 8: **it is the locus of triple roots of the target cubic**, the deepest
coincidence stratum of the discriminant, of codimension two in the target.

### 3.5 The sheet `V(1 + xy)`

**PROVED HERE.** In the factorization coordinates `B = 1 + Ay = 1 + xy = h`,
i.e. `h` is the *constant coefficient of the linear factor `L`*. So

* `V(1+xy) = {B = 0}` is the sheet "`u_L = 0`";
* `F_1 = BE` is the constant coefficient of the cubic, so `{F_1 = 0}` is the
  target hypersurface "the cubic has a root at `u = 0`";
* the three sheets over `{F_1 = 0}` are the three roots of such a cubic; the
  distinguished one (`u_L = 0`) is `V(1+xy)`, and the other two are the roots of
  the residual quadratic, cut out in the source by
  `z w^2 + y^2(1+3w) = 0`, `w = 1+xy`.

Re-verified: `F_1 = (1+xy)(z(1+xy)^2 + y^2(4+3xy))`, and with `x = -1/y`,
`F|_{V(1+xy)} = (0, -2y, -5/y + z/y^3)`, bijective in `z` for fixed `y != 0`,
hence an open immersion of `V(1+xy) = C^* x C` onto `{F_1 = 0, F_2 != 0}`.

The point `u = 0` in `P^1` is distinguished only by the *target hyperplane
slice* `{AD + BC = 1}`, which breaks the `SL_2`-equivariance of the family.
`V(1+xy)` is therefore an artifact of the slice, not an intrinsic feature of
the mechanism. This is used adversarially in Part 4.

---

## 4. Candidate universal ingredients

Format: each `I_j` is stated for a polynomial map `F : C^n -> C^n` with
`det J F` in `C^*` (a Keller map), `pi : X -> C^n` the finite normalization of
the target polynomial ring in the source function field, `mu` the generic field
degree, `U` the retained source open (`proof.md`), `Z = X \ U` the boundary.
Every statement makes sense verbatim for `n = 2`.

### I_1 -- Large generic inertia

**Statement.** `mu > 1`, and for every irreducible component `D` of the branch
locus of `pi` the generic inertia permutation `sigma_D` of the `mu` sheets has
`#supp(sigma_D) > mu/2`.

**`F` satisfies it (PROVED HERE + COMPUTED).** `mu = 3`; the branch locus is
the single irreducible hypersurface `{Disc_T g = 0}` (Theorem 2.4); `sigma_D`
is a transposition, `#supp = 2 > 3/2`.

**(i) Universally necessary?** *No argument, and I do not believe it.* Control:
a hypothetical counterexample with `mu = 4` and two branch components each
carrying a transposition would fail `I_1`. Worse, at `mu = 3` the property is
*automatic*: every nonidentity permutation of three letters has support `2` or
`3`, both `> 3/2`. So the content of `I_1` for `F` is exactly `mu = 3`, and it
is nontrivial only in that weak sense. **Verdict: not plausibly necessary.**

**(ii) Plane?** **IMPOSSIBLE.** `I_1` is verbatim the negation of the
conclusion of Theorem HS, `docs/uniform-small-support-monodromy.md` (HS1):
every original plane Keller map with `mu > 1` has some component with
`2 <= #supp(sigma_D) <= floor(mu/2)`.

**Adversarial falsifiers.** (a) An automorphism has `mu = 1`, so the `mu > 1`
clause fails: the control passes. (b) A plane **non-Keller** finite map with
`I_1`: `(x,y) |-> (x^2, y)`. Here `mu = 2`, the branch locus is the line
`{first coordinate = 0}`, the inertia is a transposition, `#supp = 2 > 1`. So
`I_1` is not plane-impossible on its own; the Keller hypothesis (through the
boundary budget used inside HS) is doing all the work. That is a real
limitation on how far `I_1` can be re-used.

### I_2 -- A positive-dimensional coalescence stratum with vanishing Euler characteristic

**Statement.** Let `Z_deep` be the subset of the boundary `Z` where the local
fiber length `ell(z) = dim_C O_{X,z}/m_{pi(z)} O_{X,z}` strictly exceeds the
divisorial prediction `e_j . k_j(z)` for the boundary component through `z` (in
the notation of `docs/normalization-boundary-budget.md`,
`Z_deep = {b_j(t) > 0}`). Then `Z_deep` is nonempty and `chi_c(Z_deep) = 0`.

**`F` satisfies it (PROVED HERE).** Theorem 3.5: `Z_deep = {3ct = 2} = C^*`,
`chi_c = 0`, with `ell = 3 > 2 = e . k`.

**(i) Universally necessary?** No argument. A higher-dimensional counterexample
could in principle have `Z_deep` of nonzero Euler characteristic, or `Z_deep`
empty. **Verdict: universality unknown, not argued.**

**(ii) Plane?** **IMPOSSIBLE.** QUOTED
`docs/normalization-boundary-budget.md` Theorem BUDGET (1)-(3) and
`docs/ramification-controls-normalization-singularities.md` Theorem QS(a): for
an original plane Keller map the boundary components are curves with `A^1`
normalizations, and `b_j(t) != 0` for only finitely many `t`. Hence `Z_deep` is
a *finite* set, so `chi_c(Z_deep) = #Z_deep`, which is `0` only if `Z_deep` is
empty -- excluded by the nonemptiness clause.

**Adversarial falsifiers.** (a) An automorphism has `Z` empty, so `Z_deep` is
empty and the nonemptiness clause fails: the control passes. (b) A plane object
with `I_2`: the impossibility above is at bottom a *dimension* statement (the
boundary is one-dimensional, so a proper closed correction locus is finite),
but it is delivered here through BUDGET/QS, which use the Keller hypothesis.
I could not produce a non-Keller plane finite map with a nonempty `chi_c = 0`
correction locus, and dimension makes it implausible, but I did not prove that
case.

**Comment.** This is, in my judgement, the most honest identification of "the
place where `n = 3` differs" that this lane produced. It is not new: it is
exactly the observation in `docs/uniform-small-support-monodromy.md` Section 8,
now supplied with its factorization meaning (`Z_deep` = triple-root locus of
the target cubic) and with the general reason why it has dimension `n - 2` and
so is positive-dimensional exactly when `n >= 3`.

### I_3 -- Divisorial open immersion of a unit-carrying hypersurface

**Statement.** There is an irreducible hypersurface `V` in `C^n` with
`chi_c(V) = 0` and a nonconstant unit in `O(V)`, such that `F|_V` is injective
with locally closed image.

**`F` satisfies it (QUOTED, re-verified here).** `V = V(1+xy) = C^* x C`,
`chi_c = 0`, unit `x`, `F|_V = (0, -2y, -5/y + z/y^3)`, an open immersion onto
`{F_1 = 0, F_2 != 0}`.

**(i) Universally necessary?** **No.** Section 3.5: `V(1+xy)` is the sheet
`u_L = 0`, and the point `0` in `P^1` is distinguished only by the target
hyperplane slice, which breaks the `SL_2`-equivariance. The property is not
even canonical for `F`.

**(ii) Plane?** **POSSIBLE, and realized by an automorphism.** Take
`F = id : C^2 -> C^2` and `V = {xy = 1} = C^*`: `chi_c(V) = 0`, `x` is a
nonconstant unit on `V`, `F|_V` is injective with locally closed image.
**The control fails; `I_3` is REJECTED as an ingredient** (programme falsifier
(c)).

**Sharpened `I_3'` (what survives).** *Some irreducible component of
`F^{-1}(H)`, for some affine hyperplane `H` of the target, is not isomorphic to
`A^{n-1}`.* An automorphism fails this (all such preimages are `A^{n-1}`), so
the control passes. `F` satisfies it: QUOTED `docs/all-affine-target-sections.md`
Theorem AS, which proves that for `F` an `A^2` component occurs only in the
single degenerate case `alpha = beta = d = 0`, and there the restriction has
degree one. (i) Necessity: a partial argument -- if *every* hyperplane preimage
were `A^{n-1}` and the restricted Keller maps were still non-injective, one
would descend a counterexample to dimension `n-1` and, inductively, to `n = 2`;
but the restricted maps can be injective, so the argument is incomplete.
**Plausible, not proved.** (ii) Plane: the `n = 2` instance is "some component
of `F^{-1}(line)` is not `A^1`", which I know of no plane theorem excluding.
**Not known plane-impossible.**

### I_4 -- Monodromy generated by generic inertia, on a set of splittings

**Statement (weak form).** The monodromy group `G <= S_mu` of the finite etale
cover `pi^{-1}(C^n \ Delta) -> C^n \ Delta` is generated by the conjugates of
the generic inertia elements `sigma_D`, `D` running over the irreducible
components of the branch locus `Delta`.

**Statement (strong form).** In addition, `G` is the full symmetric group of a
combinatorial set of *splittings* of a `k`-element set, acting naturally, and
the generic inertia elements are the transpositions of that `k`-element set.

**`F` satisfies both (PROVED HERE).** Corollary 3.2: `G = S_3` acting on the
three roots of the target cubic, equivalently on the three factorizations;
generic inertia = a transposition of roots. (`S_3` is also `AGL_1(F_3)`, as
recorded in `docs/uniform-small-support-monodromy.md` Section 8.)

**(i) Universally necessary?** The **weak form is UNIVERSAL, PROVED HERE, for
every `n`.** `C^n` is simply connected, so for any hypersurface `Delta` the
natural surjection `pi_1(C^n \ Delta) -> pi_1(C^n) = 1` has kernel normally
generated by the meridians of the components of `Delta`; hence
`pi_1(C^n \ Delta)` is normally generated by meridians, and the image `G` of
the monodromy representation is generated by the conjugates of the `sigma_D`.
The **strong form is not universal**: already inside the family `M_{a,b}` the
generic inertia is a product of `binomial(s-2,a-1)` disjoint transpositions on
`binomial(s,a)` sheets, a single transposition only when `a = 1` or `b = 1`.

**(ii) Plane?** The weak form holds identically in the plane, so `I_4` alone
separates nothing; by programme falsifier (a), any argument resting on it alone
must be rejected. **Its value is as the engine**: it is precisely what
Theorem HS Section 5 uses, and it is why the separation must come from the
*sizes* of the inertia supports (`I_1`), not from the generation statement.

**Adversarial falsifiers.** An automorphism has `mu = 1`, `Delta` empty, `G`
trivial -- consistent with the weak form vacuously, which also shows how weak
it is.

### I_5 -- Generic field degree exactly three

**Statement.** `mu = 3`.

**`F` satisfies it (QUOTED, re-verified).** The target cubic has three roots.

**(i) Universally necessary?** **No.** QUOTED, arXiv:2608.00222 abstract:
counterexamples are announced in dimension 3 of degree 4, dimension 4 of
degrees 5 and 10, dimension 5 of degrees 6 and 12. Within the present family,
(1.4) gives degree `|b-a| binomial(a+b,a)`, which takes many values.

**(ii) Plane?** **IMPOSSIBLE**, QUOTED
`docs/uniform-small-support-monodromy.md` Section 6: HS directly excludes
`mu = 3` (it would need a nonidentity permutation of support at most
`floor(3/2) = 1`).

**Adversarial falsifiers.** `(x,y) |-> (x^3, y)` is a plane finite map with
`mu = 3` and a `3`-cycle inertia; it is not Keller. So again the exclusion is
Keller-specific, and `I_5` is a pure filter with no universality content.

### I_6 -- Coincidence filtration of the target with an omitted deepest stratum

**Statement.** There is a finite filtration by closed algebraic sets
`C^n = S_0 > S_1 > ... > S_r`, with `S_1` a hypersurface, `dim S_i = n - i`,
`#F^{-1}(v)` constant on each `S_i \ S_{i+1}` and strictly decreasing in `i`,
and `#F^{-1}(v) = 0` on `S_r`.

**`F` satisfies it (PROVED HERE).** `S_1 = Disc` (dimension 2), `S_2 =` the
triple-root curve (dimension 1), fiber counts `3, 1, 0` (Theorems 3.3, 3.5).

**(i) Universally necessary?** *Partially.* QUOTED Jelonek: the non-properness
set `S_F` is empty or a pure hypersurface with `C`-uniruled components, and
fibers over it have fewer than `mu` points. A filtration by fiber cardinality
always exists by constructibility. The nontrivial content -- expected
codimensions, and *existence of omitted values* -- is **not** universal:
nothing forces a Keller counterexample to omit a value.

**(ii) Plane?** **POSSIBLE.** The `n = 2` shape is: a branch curve, plus a
finite set of omitted values. That is precisely the residual configuration
(HS7) that `docs/uniform-small-support-monodromy.md` Section 7 shows is *not*
excluded (there, every normalization collision of the sole branch curve is an
omitted value). So this ingredient is realized inside the surviving plane
residual, and separates nothing.

### I_7 -- The numerical boundary budget is saturated but not violated

**Statement.** The boundary data satisfy `mu = 1 + sum_j e_j f_j + B` with the
generic-point values `mu = 3`, `sum e_j f_j = 2`, `B = 0`.

**`F` satisfies it (PROVED HERE, Theorem 3.4).**

**(i) and (ii).** This row is a *negative* ingredient and is recorded as such:
`F`'s boundary numbers satisfy the plane identity (B1)/(HS2) exactly, so **no
purely numerical budget argument can separate `n = 2` from `n = 3`**. The
separation inside HS comes from geometry: `w_D = 2 > mu/2` forces the branch
curve's normalization to be injective by PF(b), which Theorem IB forbids using
the Lin-Zaidenberg / Abhyankar-Moh-Suzuki classification of contractible plane
curves -- a genuinely two-dimensional input with no analogue for `F`, whose
boundary is a *surface*. **Verdict: counting is not the separator; this row
exists to block a class of proposed arguments.**

### I_8 -- Smooth, finite, free normalization with a pole in the lifted derivation

**Statement.** `X` is smooth, the normalization algebra is free of rank `mu`
over the target polynomial ring, and yet the lift of some
`d/d(target coordinate)` to the fraction field does not preserve it.

**`F` satisfies it (QUOTED, `docs/control-normalization.md` Theorem C and
(C8)).** Factorization reading (PROVED HERE): the pole of `D_a` sits at
`3ct^2 - 4t + b = g'(t) = 0`, i.e. exactly on the escaping boundary `Z`, and
`x = 2/g'(t)` is the source coordinate that blows up there. So "pole of the
lifted derivation" and "sheets escape to infinity" are the same locus, and both
are "the target cubic acquires a multiple root".

**(i) and (ii).** This is **not an ingredient**: it is a *control*. It refutes
the implication "smooth + finite free normalization ==> regular lifted
derivations", which is what one would like to prove in the plane. Its value
here is that the factorization picture explains *why*. **Verdict: control, not
ingredient.**

### 4.1 The ingredient table

| # | ingredient | `F` has it | universally necessary? | plane? | verdict |
|---|---|---|---|---|---|
| `I_1` | every branch inertia has support `> mu/2` | yes (transposition, `2 > 3/2`) -- PROVED HERE | **no**; at `mu = 3` it is automatic, so its content is only `mu = 3` | **impossible** (HS, (HS1)) | filter only; falsified as universal |
| `I_2` | nonempty deep coalescence stratum with `chi_c = 0` | yes (`{3ct=2} = C^*`) -- PROVED HERE | unknown, not argued | **impossible** (BUDGET (1)-(3) + QS(a): corrections sit at finitely many points) | best separator found; universality open |
| `I_3` | divisorial open immersion of a `chi_c = 0` hypersurface | yes (`V(1+xy)`) -- re-verified | **no** (artifact of the target slice) | **possible**; realized by the identity automorphism with `V = {xy=1}` | **REJECTED** (control fails) |
| `I_3'` | some hyperplane preimage component is not `A^{n-1}` | yes -- QUOTED (Theorem AS) | plausible, argument incomplete | not known impossible | open |
| `I_4` weak | monodromy generated by generic inertia | yes -- PROVED HERE | **yes, all `n`** -- PROVED HERE | also true in the plane | universal but not a separator |
| `I_4` strong | `G = S_mu` on splittings, inertia = transpositions | yes (`S_3` on the three roots) -- PROVED HERE | **no** (fails inside the family already for `a, b >= 2`) | -- | not universal |
| `I_5` | `mu = 3` | yes -- QUOTED | **no** (many degrees are realized) | **impossible** (HS Section 6) | filter only |
| `I_6` | coincidence filtration with omitted deepest stratum | yes (`3, 1, 0`) -- PROVED HERE | partial (Jelonek); omission not universal | **possible** (this is the HS7 residual shape) | separates nothing |
| `I_7` | numeric budget `3 = 1 + 2 + 0` | yes -- PROVED HERE | -- | **satisfiable in the plane** | blocks all purely numerical arguments |
| `I_8` | smooth free normalization with a pole in the lift | yes -- QUOTED (Theorem C) | -- | -- | control, not ingredient |

### 4.2 Honest overall verdict for this lane

Applying the programme's own falsifiers (`prompts/final-attack-cx.md`):

* Falsifier (c) -- *a proposed universal ingredient absent from `F`, or present
  in some plane automorphism* -- kills `I_3` outright: the identity
  automorphism has it.
* Falsifier (c) also kills the *universality* of `I_1`, `I_5`, `I_4` strong,
  and the nontrivial half of `I_6`: none is argued necessary, and each has a
  concrete alternative configuration.
* The one ingredient proved universal in all dimensions, `I_4` weak, is also
  true in the plane, so it falls to falsifier (a): an argument based on it
  alone works unchanged for `F`.
* The one ingredient both nontrivially satisfied by `F` and proved
  plane-impossible by a repository theorem that uses the Keller hypothesis is
  `I_2`. Its universality is open and I have no argument for it.

So this lane's contribution to the FIRST GAP (a property `T(n)` provable for
all `n`, satisfied by `F`, whose `n = 2` instance contradicts a proved plane
theorem) is: **`I_2` is the only surviving candidate, and its universality is
exactly what would have to be proved next.** I did not prove it and found no
argument for it. In the terms of the stopping rule, this lane produced no new
universal statement. What it did produce is a structural explanation of *why*
the extracted ingredients are what they are -- they are the coincidence
stratification of the discriminant of a binary form -- together with the exact
codimension mechanism: the deepest coincidence stratum in the target has
dimension `n - 2`, which is positive exactly when `n >= 3`.

---

## 5. Non-claims

* No claim of novelty for the map `F`, for the multiplication-map mechanism,
  for the resultant normalization, or for the reduced form `(G_1,G_2,G_3)`.
* No claim about the Jacobian conjecture in dimension two, in either direction.
* No claim that any `I_j` is universal beyond the explicitly proved weak form
  of `I_4`.
* Theorem 1.9 is a *generic-plane* computation for `a+b <= 11`, not an
  all-plane theorem. The all-plane statement for `(1,2)` inside the Tao
  hyperplane is QUOTED from `docs/all-affine-target-sections.md`, not reproved.
* Classical facts used and labelled QUOTED: bihomogeneity and the vanishing
  criterion of the resultant; the Sylvester surjectivity theorem; the
  discriminant of the binary cubic as the tangent developable of the twisted
  cubic and its tricuspidal generic plane section; Jelonek's non-properness
  theorem; Lin-Zaidenberg / Abhyankar-Moh-Suzuki, via HS.
* The monodromy statement in Corollary 3.2 is proved by the local versal model
  and the symmetric monodromy of the universal cubic; the numerical
  continuation in `family_escape.py` is a regression of that proof, not a
  substitute for it.
* No independent mathematical reviewer, agent team, or formal kernel has run on
  this lane.

## 6. Files

* `report.md` -- this file.
* `family_identify.py`, `family_identify_out.txt` -- Part 1 identities and the
  complete Part 2 identification (55 exact checks).
* `family_escape.py`, `family_escape_out.txt`, `family_chi_table.json` --
  generic degrees, escape structure, inertia supports, numerical monodromy
  continuation, Euler-characteristic table (20 checks).
* `family_boundary.py`, `family_boundary_out.txt` -- boundary data `e`, `f`,
  the deep stratum, omitted values, the trace-discriminant identity, `V(1+xy)`
  (22 checks).
* `family_disc_sections.py`, `family_disc_sections_out.txt` -- independent
  degrees of the coincident-root loci and the rationality consistency check.
* `evidence.json` -- SHA256 of every script and output.
