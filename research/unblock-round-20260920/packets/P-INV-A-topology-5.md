# P-INV-A-topology-5 -- Fibre-product descent: the non-proper locus of the residual etale surface

**Author route.** Opus executor for idea INV-A-topology-5 (screen
`screen-INV-A-topology.md` lines 119-149), 20 September 2026. Framework
`00-framework.md`. Repository `/home/ert/proj/jc2` read-only, nothing written
there.

**Status (per statement, not per packet).**

| # | Statement | Status |
|---|---|---|
| T1 | `X x_T X = Delta t Z`, explicit certificate `D`, `Z` smooth affine, `pr_1: Z -> A^2` etale with generic fibre `mu-1` | PROVED-HERE |
| T2 | `S_(pr_1|_Z) = Sigma = F^(-1)(S_F)` for `mu >= 2` | PROVED-HERE |
| L3 | `d_i = mu - m_i >= 1` for every component `h_i` of `S_F`, unconditionally | PROVED-HERE |
| T4 | every component of `Sigma` is a polynomial curve (`Gamma^nu = A^1`), in particular genus 0 | CONJECTURE (conditional on JEL-SMOOTH, see 4) |
| T5 | per-component Riemann-Hurwitz `2g-2 = -2d + R_punctures`; `g=0 => R = 2d-2`; `Gamma^nu = A^1 => d = 1` | PROVED-HERE |
| T6 | `mu != 2`: no Keller counterexample has generic fibre cardinality 2 | PROVED-HERE, priority unverified |
| C7 | Kulikov control: `Sigma_K` is a smooth conic, genus 0, `d = 1` | EXACT-COMPUTATION |
| C8 | `F_m = (x, xy^m+y)` breaks the `Delta`-splitting exactly on the critical locus | EXACT-COMPUTATION |

**What is new.**
1. An *elementary polynomial certificate* for the splitting `X x_T X = Delta t Z`:
   the divided-difference determinant `D` with `D|_Delta = J` and `D = 0` on
   `W \ Delta`. This makes the descent verifiable by exact algebra rather than by
   a scheme-theoretic appeal, and makes the failure locus of the splitting
   visible (it is exactly `{J = 0}`).
2. `S_(pr_1) = Sigma` proved by the fibre-count drop, so the passport slot
   "components of `Sigma`" is now governed by a non-properness theorem with
   *source* `Z` (smooth affine, etale over `A^2`) and *target* `A^2`.
3. **L3 (unconditional `d_i >= 1`).** A three-line unit argument on the source
   `A^2` replaces the `(E2)`-scoped input `d_i >= 1` used elsewhere in the
   programme (`ideas-INV-A-topology.md` A-6 cites `(E2)` for it). It needs only
   `C[x,y]^* = C^*` and `F` dominant, no boundary classification.
4. **T6 (`mu != 2`).** Combining L3 with the framework's `(TOP)` normal-generation
   statement kills `mu = 2` without any scope hypothesis. The fibre-product
   descent independently shows that for `mu = 2` the residual surface `Z` is an
   *open immersion* `Z = A^2 - Sigma` carrying a fixed-point-free involution.
5. T5 (d): once `Gamma^nu = A^1` is known, the unramifiedness of `F` forces
   `deg(Gamma -> h_i) = 1`, hence `#{components of Sigma over h_i} = d_i`. This
   is a sharper passport entry than "genus 0".

**What this packet does NOT claim.**
- It does not prove JC2, does not exclude any `mu >= 3`, and produces no
  counterexample.
- T4 is CONJECTURE: the registry pins only the `C^n`-source form of Jelonek
  (`docs/literature-statements.yaml:19-27`, `JEL93-T15`). The smooth-affine-source
  form was NOT read at theorem level in this round. Everything downstream of T4
  (genus 0, `d = 1`, the component count) inherits CONJECTURE status.
- T6's priority is unverified: a `mu = 2` exclusion is very likely classical.
  No literature search at theorem level was performed for it.
- The Kulikov control is a control, not a source: its `pr_1` maps to `X_K`, not
  to `A^2`, so Jelonek does not apply there and its `Sigma_K` is rational with
  many punctures, NOT a polynomial curve. That is consistent with, and no
  evidence for, T4.
- No claim that `Z` is irreducible for `mu >= 3`, and no claim that `Sigma` is
  connected or that `Sigma -> S_F` is proper. It is not.

## 1. Notation

`P,Q in B = C[x,y]`, `J(P,Q) = c in C^*`, `F = (P,Q): X = A^2 -> T = A^2`,
`A = C[P,Q]`, `K = Frac A`, `L = Frac B`, `mu = [L:K]`. `Cbar` = integral closure
of `A` in `L`, `Y = Spec Cbar`, `pi: Y -> T` finite of degree `mu`,
`Spec B -> Y` an open immersion (Zariski). `S_F` = non-proper set of `F`, with
components `h_1..h_k`; `m_t` = total `pi`-multiplicity of `pi^(-1)(t)` outside
`Spec B`; `m_i = m_t` for generic `t in h_i`; `d_i = mu - m_i`;
`Sigma = F^(-1)(S_F)`. For a morphism `g: Z -> V` of varieties, `S_g` is the set
of `a in V` such that `g` is proper over NO Zariski-open neighbourhood of `a`.

`W := X x_T X = Spec C[x,y,x',y']/(P-P', Q-Q') subset A^4`,
`Delta = W cap V(x-x', y-y')`.

## 2. T1: the splitting, with an elementary certificate. PROVED-HERE

**Definition.** For `G in C[x,y]` set
`G_x := (G(x,y) - G(x',y))/(x-x')` and `G_y := (G(x',y) - G(x',y'))/(y-y')`;
both are polynomials in `C[x,y,x',y']` and
`G(x,y) - G(x',y') = (x-x') G_x + (y-y') G_y`. Put

    M := [[P_x, P_y], [Q_x, Q_y]]  in  M_2(C[x,y,x',y']),
    D := det M = P_x Q_y - P_y Q_x.

**T1.** Let `J(P,Q) = c in C^*`. Then:

(a) `D|_(x'=x, y'=y) = J(P,Q) = c`, and `D` vanishes at every point of
    `W \ Delta`.
(b) Hence `Delta = W cap {D != 0}` is open in `W`, and `Z := W \ Delta =
    W cap {D = 0}` is closed in `W`; `W = Delta t Z` with both parts open and
    closed. `Z` is an affine scheme, closed in `A^4`.
(c) `pr_1: W -> X` is etale (base change of `F` along `F`), so `W` and `Z` are
    smooth of pure dimension 2, and `pr_1|_Z: Z -> X = A^2` is etale.
(d) Every irreducible component of `Z` dominates `A^2`, and the fibre of
    `pr_1|_Z` over a general point of `A^2` has exactly `mu - 1` points.
    `Z = empty` iff `mu = 1`.

*Proof.* (a) Substituting `x'=x, y'=y` gives `P_x -> dP/dx`, `P_y -> dP/dy`,
`Q_x -> dQ/dx`, `Q_y -> dQ/dy`, so `D|_Delta = J = c`. On `W` we have
`P(x,y)-P(x',y') = 0 = Q(x,y)-Q(x',y')`, i.e.

    M . (x-x', y-y')^T = 0.

At a point of `W \ Delta` the vector `(x-x', y-y')` is nonzero, so `M` is
singular there: `D = 0`. Conversely on `Delta`, `D = c != 0`. This is where the
Keller hypothesis enters: it is exactly the statement that the *only* zeros of
`D` on `W` are off the diagonal.
(b) `{D != 0}` is open and `{D = 0}` is closed in `A^4`; by (a) they cut `W`
into `Delta` and `Z`, so each is both open and closed in `W`. `W` is closed in
`A^4`; `Z = W cap V(D)` is closed in `W`, hence closed in `A^4`, hence affine.
(c) `pr_1: X x_T X -> X` is the base change of the etale `F: X -> T` along
`F: X -> T`, hence etale; `X` is smooth of dimension 2, so `W` is smooth of
pure dimension 2, and so is the open subscheme `Z`. `pr_1|_Z` is etale as the
restriction of an etale morphism to an open subscheme.
(d) `Z` smooth implies its irreducible components are its connected components,
hence open in `Z`; an etale map is open, so the image of each component is a
nonempty open subset of the irreducible `A^2`, hence dense: every component
dominates. For `a` in the dense open set where `|F^(-1)(F(a))| = mu`, the fibre
`pr_1^(-1)(a) = {a} x F^(-1)(F(a))` has `mu` points, one of which is the
diagonal point, so the `Z`-fibre has `mu - 1` points. If `mu = 1` this is `0`
for general `a`, and since every component dominates, `Z = empty`. []

**Remark (what fails without Keller).** (a) used `J` nowhere zero only in the
last sentence. If `J` has a zero at `a`, then `D` vanishes at `(a,a) in Delta`,
and the splitting can fail: see control C8, where `closure(W \ Delta)` meets
`Delta` exactly along `{J = 0}`.

## 3. T2: the non-proper locus of `pr_1` is `Sigma`. PROVED-HERE

**T2.** Assume `mu >= 2`. Then `S_(pr_1|_Z) = Sigma = F^(-1)(S_F)`.

*Classical input used.* `pi: Y -> T` is finite of degree `mu` and flat (miracle
flatness: `Y` normal of dimension 2 hence Cohen-Macaulay, `T` regular, fibres
finite -- the same input as `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`); for
`t in T`, `sum_(y in pi^(-1)(t)) mult_y = mu`; `pi` is etale at every point of
`Spec B` because `F` is etale; and `S_F = pi(Y \ Spec B)`.

*Sub-lemma.* For every `t in T`, `|F^(-1)(t)| = mu - m_t`, and `m_t >= 1` iff
`t in S_F`. Indeed the points of `F^(-1)(t)` are exactly the points of
`pi^(-1)(t)` lying in `Spec B`, each of multiplicity 1 (`pi` etale there), and
`m_t` is the multiplicity sum over the remaining points.

*Proof of T2, direction `Sigma^c subset S^c`.* Let `a notin Sigma`, so
`t = F(a) notin S_F`, and choose an open `V ni t` over which `F` is proper.
`F^(-1)(V) -> V` is proper and quasi-finite, hence finite. Put
`U := F^(-1)(V)`, an open neighbourhood of `a`. Then
`pr_1^(-1)(U) = U x_V F^(-1)(V) -> U` is finite (base change of a finite map),
hence proper; `Z cap pr_1^(-1)(U)` is closed in it, hence proper over `U`. So
`a notin S_(pr_1|_Z)`.

*Direction `Sigma subset S`.* Let `a in Sigma`, `t = F(a) in S_F`, and suppose
`pr_1|_Z` were proper over some open `U ni a`. Every nonempty open subset of
`A^2` is irreducible, so we may take `U` irreducible. Then
`Z cap pr_1^(-1)(U) -> U` is proper and etale, hence finite etale, hence of
constant fibre cardinality on the irreducible `U`. `U` is dense, so by T1(d)
that constant is `mu - 1`. But the fibre at `a` is `F^(-1)(t) \ {a}`, of
cardinality `mu - m_t - 1 <= mu - 2` by the sub-lemma and `m_t >= 1`.
Contradiction. []

**Corollary T2'.** `Sigma = empty` iff `pr_1|_Z` is finite etale over `A^2`,
iff (`A^2` simply connected) `Z` is a disjoint union of `mu-1` copies of `A^2`
each mapping isomorphically. By L3 below, `Sigma = empty` forces
`S_F = empty`, i.e. `mu = 1`.

## 4. L3: no component of `S_F` is missed by `F`. PROVED-HERE

**L3.** Let `J(P,Q) in C^*` and let `h` be an irreducible component of `S_F`
(a curve, by `JEL93-T15`). Then `h cap F(A^2) != empty`; it is dense in `h`,
and consequently `d_h := mu - m_h >= 1`.

*Proof.* `F` is etale, hence open, so `F(A^2)` is open in `T` and
`h cap F(A^2)` is open in `h`. Suppose it is empty. Let `f in C[u,v]` be a
defining polynomial of the curve `h`; `f` is nonconstant. Then the polynomial
`f(P,Q) in C[x,y]` has no zero on `A^2`: a zero `a` would satisfy
`f(F(a)) = 0`, i.e. `F(a) in h cap F(A^2)`. A nowhere-vanishing polynomial on
`A^2` is a unit, and `C[x,y]^* = C^*`, so `f(P,Q)` is a nonzero constant. But
`P,Q` are algebraically independent over `C` (`J != 0`), so
`C[P,Q] = C[u,v]` as a polynomial ring and `f(P,Q)` is nonconstant.
Contradiction. Hence `h cap F(A^2)` is a nonempty open subset of the
irreducible curve `h`, hence dense, so a general `t in h` has a preimage, i.e.
`d_h >= 1`. []

*Keller input:* `F` etale (openness of the image) and the source is `A^2`
(only constant units). Nothing about boundary divisors, `E_j`, or Euler
characteristics is used, so L3 is free of the scope hypotheses of `(E2)`
(`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` requires disjoint smooth
affine-line missing divisors and finite `A^1` curve maps). Where the programme
currently cites `(E2)` merely for `d_i >= 1` (e.g. idea INV-A-topology-6), L3
supplies it unconditionally.
*Priority:* the argument is three lines and almost certainly folklore; treat
novelty as unverified.

## 5. T4: what Jelonek would give. CONJECTURE

**JEL-SMOOTH (imported hypothesis, NOT pinned in this round).** Let `Z` be a
smooth affine variety of dimension `n` over `C` and `g: Z -> C^n` a dominant
generically finite morphism. Then `S_g` is either empty or a `C`-uniruled
hypersurface (`C`-uniruled: through every point there is a nonconstant
polynomial map `C -> S_g`).

The registry pins only the source-`C^n` form, `JEL93-T15`
(`docs/literature-statements.yaml:19-27`, `read: primary-text`). The
smooth-affine-source form is the one quoted in the secondary literature as
Jelonek's later work (Math. Ann. 315 (1999) and successors;
`docs/literature.md:229` records only the *testing-set* criterion from that
paper, read secondarily). **It was not read at theorem level here.** Mark
"verify at theorem level" before any use.

**Sub-lemma S (PROVED-HERE).** Let `Gamma` be an irreducible affine curve over
`C` that is `C`-uniruled. Then `Gamma^nu = A^1` (`Gamma` is a polynomial
curve). *Proof.* Pick a general point `x in Gamma`; `C`-uniruledness gives a
nonconstant `phi: A^1 -> S` with `phi(0) = x` and image in `S`; the image is
irreducible and contains `x`, so it lies in `Gamma`. `A^1` is normal and
`phi: A^1 -> Gamma` is dominant, so it lifts to `psi: A^1 -> Gamma^nu`, which
is finite surjective. Its extension `bar psi: P^1 -> bar Gamma` forces
`genus(bar Gamma) = 0` (Luroth / Riemann-Hurwitz), so `bar Gamma = P^1`. Every
point of `A^1` maps into `Gamma^nu`, and `bar psi` is surjective, so every
puncture of `Gamma^nu` is in `bar psi({infinity})`: there is exactly one
puncture. Hence `Gamma^nu = A^1`. []

**T4 (CONJECTURE, = JEL-SMOOTH + T1 + T2 + L3).** Let `J(P,Q) in C^*` and
`mu >= 2`. Then `Sigma != empty`, `Sigma` is pure of codimension 1 in `A^2`,
and every irreducible component `Gamma` of `Sigma` satisfies `Gamma^nu = A^1`;
in particular `genus(Gamma) = 0`.

*Proof, granting JEL-SMOOTH.* By T1, `Z` is a smooth affine surface and
`pr_1|_Z: Z -> A^2` is dominant (T1(d)) and generically finite of degree
`mu-1 >= 1`. By T2 its non-proper locus is `Sigma`. By L3 and `S_F != empty`
(Zariski/Ax: `mu >= 2` implies `F` not proper), `Sigma != empty`. JEL-SMOOTH
then makes `Sigma` a `C`-uniruled hypersurface, and Sub-lemma S applies to each
component. []

*What breaks without `X = A^2`:* nothing in T1/T2, but the TARGET of `pr_1` is
the source `X` of `F`. JEL-SMOOTH needs that target to be `C^n`. This is the
named place where "the source is the affine plane" is used, and it is the only
such place in the whole packet besides L3.

## 6. T5: the per-component Riemann-Hurwitz constraint. PROVED-HERE

Let `Gamma` be an irreducible component of `Sigma` and `h` the component of
`S_F` containing `F(Gamma)` (`F` contracts no curve, so `F(Gamma)` is a curve;
it is irreducible and contained in `S_F`). Let `nu: Gamma^nu -> Gamma` be the
normalization and `phi: Gamma^nu -> h^nu = A^1` the induced morphism
(`h^nu = A^1` by `JEL93-T15` + Sub-lemma S, applied to `F` itself -- this is
the pinned `C^n` form). Let `d := deg phi >= 1`, let `bar Gamma` be the smooth
projective model, `g` its genus, `n_inf = #(bar Gamma \ Gamma^nu)` the number
of punctures, and `bar phi: bar Gamma -> P^1` the extension of `phi`.

**T5.**
(a) `phi` is unramified at every point of `Gamma^nu`.
(b) `2g - 2 = -2d + R`, where `R = sum_(p a puncture) (e_p - 1)`; all
    ramification of `bar phi` sits at punctures.
(c) Splitting `R = R_inf + R_fin` by whether `bar phi(p) = infinity`:
    `R_inf = d - n_inf^(inf)` with `n_inf^(inf) = #bar phi^(-1)(infinity)`, and
    if `g = 0` then `R = 2d-2` and `R_fin = d - 2 + n_inf^(inf) >= d - 1`.
(d) If moreover `Gamma^nu = A^1`, then `d = 1` and `R = 0`; `Gamma -> h` is
    birational, and the number of components of `Sigma` lying over `h` equals
    `d_h = mu - m_h`.

*Proof.* (a) `F` is a local analytic isomorphism (`J != 0`). Let
`p in Gamma^nu`, `a = nu(p)`, `t = F(a) in h`. `F` carries a Euclidean
neighbourhood `N` of `a` isomorphically onto a neighbourhood of `t`, taking
`Gamma cap N` isomorphically onto its image, which is contained in `h`. Hence
each local branch of `Gamma` at `a` maps isomorphically onto a local branch of
`h` at `t`; on normalizations this says `phi` is a local isomorphism at `p`.
(b) Riemann-Hurwitz for `bar phi: bar Gamma -> P^1` of degree `d`:
`2g-2 = d(-2) + sum_(p in bar Gamma)(e_p - 1)`. By (a) `e_p = 1` for every
`p in Gamma^nu`, so only punctures contribute.
(c) `bar phi^(-1)(infinity)` consists of punctures only, because `phi` maps
`Gamma^nu` into `A^1`; `sum_(p over infinity) e_p = d` gives
`R_inf = d - n_inf^(inf)`. With `g = 0`, `R = 2d-2` and
`R_fin = 2d-2-R_inf = d-2+n_inf^(inf)`, and `n_inf^(inf) >= 1`.
(d) If `Gamma^nu = A^1` then `phi: A^1 -> A^1` is a polynomial map, proper of
degree `d`, and by (a) `phi'` has no zero, so `phi'` is a nonzero constant and
`d = 1`. Then `Gamma -> h` is generically injective, so over a general `t in h`
each component of `Sigma` over `h` supplies exactly one of the `d_h` points of
`F^(-1)(t)`. []

**Reading.** (c) is the constraint asked for by the task: `g = 0` forces
`R_punctures = 2d-2`, i.e. for `d >= 2` a component of `Sigma` must carry at
least `d-1` units of ramification at punctures over FINITE points of `h^nu` --
"escape with ramification". (d) says that under the full strength of
`C`-uniruledness this case does not occur at all: `d = 1`, `R = 0`. So the
descent's real output is not a new Euler identity but the rigid entry
`deg(Gamma -> h) = 1`.

**Comparison with `(E2)`.** `(E2)` reads
`mu - 1 = sum_j e_j f_j + sum_q epsilon_q = sum_i m_i + sum_q epsilon_q` with
`epsilon_q = d_q - e_j l_q >= 0` supported on a finite exceptional set
(`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`). The two constraints live on
opposite sides of `F`: `epsilon_q` is a local excess on `Y` over the MISSING
divisors, while `R_fin` is puncture ramification on the RETAINED curve
`Gamma subset A^2`. Under T4+T5(d) the retained side contributes nothing
(`R_fin = 0` for every component), so `(E2)` is untouched -- the two are
consistent and independent, and no contradiction is produced. What does combine
is the count: T5(d) plus `(E2)` give

    #components(Sigma) = sum_i d_i = k mu - sum_i m_i >= k mu - (mu - 1)
                       = (k-1) mu + 1,

so a passport with many components of `S_F` needs correspondingly many
components of `Sigma`, each a polynomial curve mapping birationally to its
`h_i`. This is a filter on `(k, mu, m_i)`, not an exclusion.

## 7. T6: `mu = 2` is impossible. PROVED-HERE (priority unverified)

**T6a (descent form, `mu = 2`).** Let `J(P,Q) in C^*` and `mu = 2`. Then `Z` is
irreducible, `pr_1|_Z: Z -> A^2` is an open immersion with image `A^2 - Sigma`,
and `sigma := pr_2 o (pr_1|_Z)^(-1)` is a fixed-point-free involution of
`A^2 - Sigma` with quotient `T - S_F`. Moreover `Sigma != empty`.

*Proof.* By T1(d) every component of `Z` dominates `A^2` and the general fibre
has `mu-1 = 1` point, so `Z` is irreducible and `pr_1|_Z` is birational;
being etale it is quasi-finite and separated, and `A^2` is normal, so Zariski's
Main Theorem makes it an open immersion. Its image is `A^2 \ S_(pr_1|_Z) =
A^2 - Sigma` by T2 (the non-proper locus of an open immersion `U -> A^2` with
`U` dense is `A^2 \ U`). `Z` is the graph of the deck involution of the degree-2
etale cover `A^2 - Sigma -> T - S_F`, and `Z cap Delta = empty` gives
freeness. If `Sigma` were empty, `sigma` would be a free involution of
`A^2 = R^4`; the quotient would be an aspherical 4-manifold with fundamental
group `Z/2`, i.e. a 4-dimensional `K(Z/2,1)`, contradicting
`H^n(Z/2; Z/2) != 0` for all `n`. So `Sigma != empty`. []

**T6b (the kill).** No Keller pair has `mu = 2`. Hence a counterexample has
`mu >= 3`.

*Proof.* Assume `mu = 2`. `S_F != empty` (else `mu = 1`). Let `h_i` be any
component. By L3, `d_i >= 1`, and `m_i >= 1` by definition of `S_F`, so
`m_i = d_i = 1` and the single missing point of `pi^(-1)(t)` over a general
`t in h_i` has `e_j = f_j = 1`. The local monodromy of the `mu`-sheeted cover
`F: A^2 - Sigma -> T - S_F` around `h_i` therefore has cycle type
`(1^(d_i), e_j^(f_j)) = (1,1)`: it is trivial. This holds for every `i`. Since
`T = C^2` and `S_F` is a curve, `pi_1(C^2 - S_F)` is normally generated by the
meridians of the components of `S_F` (Zariski-van Kampen; framework `(TOP)`),
so the monodromy `rho: pi_1(T - S_F) -> S_2` is trivial. But `A^2 - Sigma` is
connected (complement of a proper closed subset of `A^2`), so `rho` is
transitive, hence nontrivial for `mu = 2`. Contradiction. []

*Honest accounting.* T6b does not use the fibre-product descent at all: its
new input is L3. The descent's own `mu = 2` statement is T6a, which is
structural (an open immersion plus a free involution) and yields
`Sigma != empty` but not the kill. The `mu = 2` case of JC2 is very likely
classical; this packet does not claim priority and no theorem-level literature
check was run for it.

*Cross-check against the framework.* Framework `(TOP)` already kills
`S_F = one line` for all `mu`; T6b kills all of `mu = 2` for any `S_F`.
`(E2)`'s bound `m_i <= mu-1` would give the same conclusion for `mu = 2`, but
only inside `(E2)`'s scope; L3 removes that scope.

## 8. Controls

### C8 (negative + mutation): the `Delta`-splitting certificate

Script `P-INV-A-topology-5-delta.py`, output `P-INV-A-topology-5-delta.out`.

    $ cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    $ python3 P-INV-A-topology-5-delta.py

Full output (52 lines, not truncated):

```
== Keller / mutation controls (splitting must hold) ==
--- identity (x,y)
    divided-difference identities exact : True
    J(P,Q)      = 1
    D|_Delta    = 1   (equals J: True)
    D           = 1
    {D|_Delta = 0} is EMPTY  -> Delta is open and closed in W: SPLITTING HOLDS
--- shear (x, y+x^3)
    divided-difference identities exact : True
    J(P,Q)      = 1
    D|_Delta    = 1   (equals J: True)
    D           = 1
    {D|_Delta = 0} is EMPTY  -> Delta is open and closed in W: SPLITTING HOLDS
--- triangular (x, y + x^5 - 7x^2)
    divided-difference identities exact : True
    J(P,Q)      = 1
    D|_Delta    = 1   (equals J: True)
    D           = 1
    {D|_Delta = 0} is EMPTY  -> Delta is open and closed in W: SPLITTING HOLDS

== negative control F_m = (x, x*y^m + y), J = 1 + m x y^(m-1) ==
--- F_2
    divided-difference identities exact : True
    J(P,Q)      = 2*x*y + 1
    D|_Delta    = 2*x*y + 1   (equals J: True)
    D           = xp*y + xp*yp + 1
    {D|_Delta = 0} is NONEMPTY (e.g. solution set [{x: -1/(2*y)}]) -> SPLITTING FAILS
--- F_3
    divided-difference identities exact : True
    J(P,Q)      = 3*x*y**2 + 1
    D|_Delta    = 3*x*y**2 + 1   (equals J: True)
    D           = xp*y**2 + xp*y*yp + xp*yp**2 + 1
    {D|_Delta = 0} is NONEMPTY (e.g. solution set [{x: -1/(3*y**2)}]) -> SPLITTING FAILS
--- F_4
    divided-difference identities exact : True
    J(P,Q)      = 4*x*y**3 + 1
    D|_Delta    = 4*x*y**3 + 1   (equals J: True)
    D           = xp*y**3 + xp*y**2*yp + xp*y*yp**2 + xp*yp**3 + 1
    {D|_Delta = 0} is NONEMPTY (e.g. solution set [{x: -1/(4*y**3)}]) -> SPLITTING FAILS

== explicit Delta-limit point for F_2 (splitting failure witness) ==
  curve in W\Delta : {x: -1/2, xp: -1/2, y: t + 1, yp: 1 - t}
  P-P' = 0   Q-Q' = 0
  in W for all t : True
  limit t -> 0 is the diagonal point (x,y)=(-1/2,1) with J = 0

== mutation control: proper etale degree 3 on C* x C, (x^3, y) ==
  D        = x**2 + x*xp + xp**2
  D|_Delta = 3*x**2 = J = 3*x**2
  on the non-diagonal component x'=w*x (w primitive cube root): D = 0
  Delta cap {D=0} = {3x^2=0} = {x=0}, EMPTY in C* x C -> splitting holds,
  Z = two graphs x' = w^k x, finite over C* x C, so S_(pr_1) = Sigma = empty.
```

*Reading.* Positive/mutation side: for `(x,y)`, `(x, y+x^3)`,
`(x, y+x^5-7x^2)` the certificate is `D = 1`, so `W = Delta` and `Z = empty`,
matching `mu = 1`. For the proper etale degree-3 mutation `(x^3,y)` on
`C^* x C` (not on `A^2`), `D = x^2 + x x' + x'^2` vanishes identically on each
non-diagonal component `x' = omega x` and `Delta cap {D=0} = {3x^2=0} = {x=0}`
is empty in `C^* x C`: the splitting holds, `Z` is two graphs, `pr_1` is
finite, and `S_(pr_1) = Sigma = empty` -- exactly T2 in the proper case.
Negative side: for `F_m = (x, xy^m+y)`, `J = 1 + m x y^(m-1)` is nonconstant,
`D = x' h_m(y,y') + 1` with `h_m = sum_(i<m) y^i y'^(m-1-i)`,
`D|_Delta = J`, and `{D|_Delta = 0}` is the nonempty critical curve. The
explicit family `(x,y,x',y') = (-1/2, 1+t, -1/2, 1-t)` lies in `W \ Delta` for
all `t` and converges as `t -> 0` to the diagonal point over a critical point.
So `W \ Delta` is NOT closed and `W` does not split: the descent uses the
Keller hypothesis in exactly the place T1(a) names. `F_m` is quasi-finite of
degree `m`, and `S_(F_m) = {x=0} = F_m^(-1)(S)` (over `{x != 0}` the equation
`x y^m + y - v = 0` is monic after dividing by `x`, so `F_m` is finite there;
over `x = 0` the fibre has one point instead of `m`) -- a hand check, not a
script output. So T2's conclusion happens to survive while T1 fails: the two
steps are logically independent.

### C7 (positive): the Kulikov surface, `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`

Setting (from `research/.../07-strong-global-control-and-second-cohomology.md`,
read-only): the quadratic net `Q_i = 3X_i^2 - X1X2 - X1X3 - X2X3` on `P^2` has
the single simple base point `p = (1:1:1)`, so `Bl_p P^2 -> P^2` given by the
net is a FINITE morphism of degree `4 - 1 = 3` (`2H-E` is ample). `r = det(dQ)`
is the ramification cubic, nodal at `p`. Choosing a member `q` of the net as
the target line at infinity and `(U,V) = (Q_1/q, Q_2/q)`, the Kulikov surface
is `X_K = Bl_p P^2 \ (R~ u C~)` and `X_K -> A^2` is etale of degree 3 and not
finite. Its non-proper set is `S = B cap A^2` with `B` the branch curve (the
image of `R~`), and `Sigma_K = F^(-1)(S) cap X_K` is the residual component of
`F^*B = 2 R~ + D`.

Script `P-INV-A-topology-5-kulikov.py`, output
`P-INV-A-topology-5-kulikov.out`.

    $ python3 P-INV-A-topology-5-kulikov.py

Full output (57 lines, not truncated):

```
net: [3*X1**2 - X1*X2 - X1*X3 - X2*X3, -X1*X2 - X1*X3 + 3*X2**2 - X2*X3, -X1*X2 - X1*X3 - X2*X3 + 3*X3**2]
base points in chart X3=1 : [{X1: 1, X2: 1}]
base points on X3=0       : [{X1: 0, X2: 0}]
gradients of Q1,Q2,Q3 at p=(1,1,1):
⎡4   -2  -2⎤
⎢          ⎥
⎢-2  4   -2⎥
⎢          ⎥
⎣-2  -2  4 ⎦
rank = 2 -> p is a simple (transverse) base point, map degree 4-1 = 3
r = det Jacobian = -36*(X1**2*X2 + X1**2*X3 + X1*X2**2 - 6*X1*X2*X3 + X1*X3**2 + X2**2*X3 + X2*X3**2)
deg r = 3  irreducible: True
r(p) = 0  grad r(p) = [0, 0, 0]
Hessian rank at p = 2 -> ordinary node (rank 2 on the affine chart is enough)
q = 3*X1**2 - 8*X1*X2 - 8*X1*X3 + 6*X2**2 - 8*X2*X3 + 15*X3**2   det(matrix of q) = -242 -> smooth conic: True
q(p) = 0
r on the line through p, coefficients in s: [-36*w**2 - 36*w, -72*w**2 + 72*w - 72, 0, 0]
double root at s=0, residual root s0(w) = 2*(-w**2 + w - 1)/(w*(w + 1))
U(w) = (w - 1)**2/(2*w**4 - 4*w**3 + 8*w**2 - 2*w + 1)
V(w) = w**2*(w - 1)**2/(2*w**4 - 4*w**3 + 8*w**2 - 2*w + 1)
resultant factors : (25, [(U**4 + 12*U**3*V - 2*U**3 + 52*U**2*V**2 - 10*U**2*V + U**2 + 16*U*V**3 - 4*U*V**2 - 2*U*V + 4*V**4 - 4*V**3 + V**2, 1)])
B(U,V) = U**4 + 12*U**3*V - 2*U**3 + 52*U**2*V**2 - 10*U**2*V + U**2 + 16*U*V**3 - 4*U*V**2 - 2*U*V + 4*V**4 - 4*V**3 + V**2  total degree 4
B is irreducible and rationally parametrised by w -> genus(B) = 0
B_hom degree : 4
pullback total degree : 8
pullback factorisation:
   constant : 300
   factor of degree 2 multiplicity 1 : X1*X2 + X1*X3 + X2*X3
   factor of degree 3 multiplicity 2 : X1**2*X2 + X1**2*X3 + X1*X2**2 - 6*X1*X2*X3 + X1*X3**2 + X2**2*X3 + X2*X3**2
pullback / r_0^2 = 300*(X1*X2 + X1*X3 + X2*X3)    (r_0 = r/-36)
residual is a polynomial : True
D = X1*X2 + X1*X3 + X2*X3  degree 2
D(p) = 3 -> D avoids the blown-up point, class 2H
det(matrix of D) = 1/4  -> smooth conic (rational, genus 0): True
D == r factor?  False
generic fibre over (U,V)=(1/3,2/5): 4 points, base point p among them: True
   on r=0 : [True, False, False, False]
generic fibre over (U,V)=(-2/7,3/4): 4 points, base point p among them: True
   on r=0 : [True, False, False, False]
branch point (U,V) = (4/121, 36/121)  B(U,V) = 0
fibre over the branch point: 3 distinct points; values of r: [-432, 0, 0]
values of D : [0, -9/4, 3]

--- Sigma_K = D cap X_K ---
(1:0:0) lies on D : True
parametrisation of D : {X1: 1, X2: (-u - 1)/u, X3: -u - 1}  on D : True
U(u) = u**2/(5*u**4 + 10*u**3 + 8*u**2 + 4*u + 2)
V(u) = (u + 1)**2/(5*u**4 + 10*u**3 + 8*u**2 + 4*u + 2)
image of D, implicitised, factors : [(4, 1)]
image / B = 1  -> image of D is exactly B : True
deg of the parametrisation u -> (U,V) : 4  = deg B = 4  -> D -> B is birational, d = 1
  D cap R (ramification): chart count (X1=1, u finite): numerator degree 2, 1 distinct roots
  D cap C (line at infinity): chart count (X1=1, u finite): numerator degree 4, 4 distinct roots
  (chart count undercounts; Bezout on Bl_p: D.R~ = 2H.(3H-2E) = 6 and D.C~ = 2H.(2H-E) = 4)
  => Sigma_K is a smooth rational curve (a conic) with several punctures:
     genus 0, d = 1, Riemann-Hurwitz 2g-2 = -2d + R gives R = 0. CONSISTENT.
     It is NOT A^1 (more than one puncture): the target of pr_1 here is X_K, not A^2.
```

**EXACT-COMPUTATION results.**
- base locus of the net `= {(1:1:1)}` only, and the three gradients at `p` have
  rank 2: `p` is a simple base point, so the net map has degree 3.
- `r = -36 (X1^2X2 + X1^2X3 + X1X2^2 - 6 X1X2X3 + X1X3^2 + X2^2X3 + X2X3^2)`,
  irreducible, `r(p) = 0`, `grad r(p) = 0`, affine Hessian rank 2: nodal cubic.
- with `q = Q1 + 2Q2 + 5Q3` (smooth conic, `det = -242`), the branch curve is
  the irreducible quartic `B(U,V)` printed above, rationally parametrised, so
  `genus(B) = 0`.
- **the decisive factorisation**
  `B_hom(Q1, Q2, q) = 300 * (X1X2 + X1X3 + X2X3) * r_0^2`, `r_0 = r/(-36)`.
  So `F^*B = 2 R~ + D` with `D = {X1X2+X1X3+X2X3 = 0}` a SMOOTH CONIC
  (`det = 1/4`), not passing through `p` (`D(p) = 3`), i.e. of class `2H`,
  exactly as `[D] = 4(2H-E) - 2(3H-2E) = 2H` predicts.
- fibre counts: over two random rational points the affine solve returns the
  base point plus 3 points, all off `r = 0` (etale degree 3); over the branch
  point `(U,V) = (4/121, 36/121)` it returns the base point plus 2 points, one
  on `R~` (the double sheet, `e = 2`) and one with `D = 0` and `r != 0`. So
  `m = 2`, `d = mu - m = 1`, and the retained point is the `Sigma_K` point.
- `Sigma_K = D cap X_K`: the parametrisation of `D` maps to `B` with
  implicitised image exactly `B` and parametrisation degree 4 = `deg B`, so
  `D -> B` is BIRATIONAL: `d = 1`. Genus 0, and T5(b) gives `R = 0`, consistent.

**Verdict of the positive control.** The descent applies verbatim to `X_K`
(T1 and T2 use only etaleness, separatedness and quasi-finiteness, never
`X = A^2`), and the predicted structure is confirmed exactly: `Sigma_K` is
pure of codimension 1, rational, with `d = 1` onto the component of the
non-proper set. This is a POSITIVE control for T5 and for the shape of T4, and
NOT evidence for JEL-SMOOTH: here `pr_1` maps to `X_K`, not to `C^2`, and
indeed `Sigma_K` is `P^1` minus at least 4 points (Bezout: `D.R~ = 6`,
`D.C~ = 4`), so `Sigma_K^nu != A^1`. The stronger conclusion `Gamma^nu = A^1`
is available only over the target `A^2`, i.e. only for a genuine Keller source.

### Mutation controls summary

| Mutation | Expected | Observed |
|---|---|---|
| `F` an automorphism (`mu=1`) | `Z = empty`, `Sigma = empty` | `D = 1`, `W = Delta` for `(x,y)`, `(x,y+x^3)`, `(x,y+x^5-7x^2)` |
| proper etale `(x^3,y)` on `C^* x C` | `Z` finite over the source, `S_(pr_1) = empty` | `Delta cap {D=0} = {x=0}` empty in `C^* x C`; `Z` = 2 graphs |
| `mu = 2` | `pr_1` degree-1 etale = open immersion | T6a: `Z = A^2 - Sigma` with a free involution; `mu=2` then dies by T6b |
| `J` nonconstant (`F_m`) | splitting must fail | `closure(W\Delta) cap Delta = {J=0} != empty` |

## 9. First unsupported step

**The first unsupported step is JEL-SMOOTH (section 5): the non-properness
theorem for a dominant generically finite map from a SMOOTH AFFINE surface to
`C^2`.** Everything before it (T1, T2, L3, T5, T6) is proved here or rests on
inputs pinned in the repository registry; everything after it (T4, and T5(d)
as a statement about actual Keller pairs, hence the passport slot) is
CONJECTURE.

Concretely, what is missing is a primary-text reading of the theorem in the
form: `X` smooth affine of dimension `n`, `f: X -> C^n` dominant generically
finite polynomial map, `S_f` empty or a `C`-uniruled hypersurface. The
repository pins only `JEL93-T15` for `f: C^n -> C^n`
(`docs/literature-statements.yaml:19-27`). Two weaker fallbacks that would
still be useful and should be checked first:
- `S_f` is empty or a hypersurface (purity) for smooth affine source -- this
  alone gives the passport entry "`Sigma` has no isolated points" and
  `Sigma` pure of codimension 1.
- `S_f` `C`-uniruled for `X` a smooth affine surface only.

Secondary risk, to be checked when the theorem is pinned: several of Jelonek's
statements are for `f: X -> C^m` with `X` of dimension `n <= m` and with
`X` normal rather than smooth; the degree bound in `JEL93-T15` is certainly
source-specific and must NOT be transported to `pr_1`. Only the
qualitative uniruledness statement is used here.

**Lemmas that survive if JEL-SMOOTH fails outright:** T1, T2, L3, T5(a)(b)(c),
T6a, T6b, C7, C8. In particular the `mu != 2` exclusion and the unconditional
`d_i >= 1` do not depend on it.

## 10. Literature comparison

- `JEL93-T15` (pinned, primary text): the non-proper set of a dominant
  `f: C^n -> C^n` is empty or a uniruled hypersurface. Used here twice: for
  `S_F` itself (giving `h^nu = A^1` via Sub-lemma S) and as the model for the
  unpinned JEL-SMOOTH.
- Jelonek, Math. Ann. 315 (1999): recorded in `docs/literature.md:229` only as
  a testing-set criterion, read secondarily. The uniruledness statement for
  smooth affine sources is plausibly there or in its successors. **Verify at
  theorem level.**
- `CHAU04-T1/C1/C2`: structure of the components `h_i` of `S_F`. Not used
  beyond `h^nu = A^1`; T4/T5 say nothing about `m'_i`.
- `CHAU99-THMC`: `deg P (chi_Q - mu) = deg Q (chi_P - mu)`. Independent of this
  packet; the framework's `(ESC)` already reproves it. No interaction.
- `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` (`(E2)`): used only for the
  comparison in section 6 and for the flat-fibre-count input in T2. L3
  strengthens the `d_i >= 1` consequence of `(E2)` to an unconditional
  statement.
- `R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL`: the Kulikov control. C7 adds exact
  data to it that the repository does not record (branch quartic `B`, residual
  conic `D`, `Sigma_K` birational onto `B`), all recomputed from the primitive
  construction, and consistent with the node's stated boundary.
- Ledger/blocked-inference check (grep on `docs/route-ledger.md` and the
  `blocked_inferences` block of `docs/proof-graph.yaml`): "fibre product",
  "fiber product", "diagonal", "uniruled", "genus", "nonproper" return no entry
  refuting this mechanism. The relevant nearby blocked inference,
  `audit_20260920_missing_fixed_equals_retained`
  ("missing unramified sheets also have meridian cycle length one; the source
  labels are additional data") is USED here, not contradicted: T6b's meridian
  is trivial precisely because the missing sheet is unramified.
- This packet is a FILTER on the passport. Per
  `target_curve_permutation_control_never_polynomial_keller`, nothing here is a
  Keller counterexample or a proof of JC2.

## 11. Passport slots produced

For a hypothetical counterexample `(P,Q)` with `J = 1`, `mu >= 3` (T6b):

| Slot | Entry | Status |
|---|---|---|
| `d_i = mu - m_i` | `>= 1` for every `i` | PROVED-HERE (L3) |
| `mu` | `>= 3` | PROVED-HERE (T6b) |
| `Sigma` | nonempty, pure codimension 1, no isolated points | CONJECTURE (JEL-SMOOTH) |
| **genus of every component of `Sigma`** | **`0`** | **CONJECTURE (JEL-SMOOTH)** |
| every component of `Sigma` | `Gamma^nu = A^1` (polynomial curve) | CONJECTURE (JEL-SMOOTH) |
| `deg(Gamma -> h_i)` | `= 1` | CONJECTURE (JEL-SMOOTH + T5(d)) |
| `#{components of Sigma over h_i}` | `= d_i`; total `sum_i d_i >= (k-1) mu + 1` | CONJECTURE + `(E2)` |
| puncture ramification of `Gamma^nu -> h_i^nu` | `R = 2 deg - 2`; `R_fin >= deg - 1` | PROVED-HERE (T5(c)), unconditional in `deg` |
| new object | `Z`, a smooth affine surface, etale of generic degree `mu-1` over `A^2`, with `S_(pr_1) = Sigma` | PROVED-HERE (T1, T2) |

The stand-alone passport note is `A5-fibre-product-descent.md`.

## 12. Next decisive step (not run here)

1. Pin JEL-SMOOTH at theorem level (primary text). This alone converts four
   passport rows from CONJECTURE to imported-hypothesis status.
2. Independent of Jelonek: study `Z` directly. `Z` is a smooth affine surface
   etale over `A^2` of degree `mu-1` with non-proper locus `Sigma`, and it
   carries the residual `(mu-1)`-sheeted structure of the SAME Keller pair. The
   descent can be iterated (`Z x_(A^2) Z` etc.), which suggests an induction on
   `mu` if a property of `Z` (units, class group, simple connectivity) can be
   propagated. Note `Z` need not be `A^2`, so the induction is not immediate;
   the Kulikov control shows that "smooth affine, factorial, constant units,
   simply connected, etale over `A^2`" does not force `A^2`.
3. Test T5(c) for `d >= 2` against `(E2)`'s `epsilon_q` on an explicit
   non-Keller quasi-finite family with `d >= 2` components of `Sigma`, to see
   whether `R_fin >= d-1` and `sum_q epsilon_q <= mu-1` can ever be combined
   into a numerical contradiction. Not attempted here.
