# P-S02: the fibrewise Riemann-Hurwitz identity (FIB) and the escape identity (ESC)

Author route: Opus executor for idea S02-escape-identity, 20 September 2026.
Framework: `00-framework.md` (coordinator, same date). Repository
`/home/ert/proj/jc2` read only; nothing was written or committed there.

**Status: PROVED-HERE for (FIB), (ESC) and the localisation (LOC); PARTIAL for
the singular-point corrections (cases (iii)/(iv)); EXACT-COMPUTATION for all
controls; CONJECTURE for the sharpened cusp bound.**

## 0. What is new / what is NOT claimed

New here, relative to what I could find in the repository:

1. (FIB) and (ESC) are proved, in the corrected form that carries the affine
   ramification term `R_C` (the framework's version drops it and is therefore
   only correct under the Keller hypothesis; the (x,y^2) control refutes the
   uncorrected version, see section 8). The need for `R_C` was already
   flagged by a repository reviewer on the same date (see section 9);
   what is supplied here is the proof and the controls, not the
   observation.
2. A **pointwise** localisation (LOC): for a Keller map and every point
   `q=(c,b)` of the line `l_c={P=c}`, the escape multiplicity of the fibre at
   `q` equals `mu - n_q`, where `n_q=#F^{-1}(q)`. This is c-independent, so it
   settles cases (i)-(iv) of the task at one stroke: the intersection
   multiplicity `I` of the line with `S_F` never enters.
3. `E_q = sum_i b_(i,q) m_i + eps_q` with the SAME `eps` as the reviewed node
   `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` (note06), proved from (LOC).
4. An **independent second proof of (E2)** `mu-1 = sum_i m_i + sum_q eps_q`,
   from (FIB)+(ESC)+Suzuki/Ha-Le, i.e. by fibrewise Riemann-Hurwitz on the
   SOURCE plane rather than by Euler stratification on `Y`. The two proofs use
   disjoint inputs and agree exactly. This is a genuine cross-check of a node
   that currently rests on one author proof plus reviews of that proof.
5. Exact formulas `mu = chi(F_gen) + rW`, `mu = chi(F'_gen) + sW`,
   `lambda_P = rW - sum_i m_i - eps_tot`, `lambda_Q - lambda_P = (s-r)W`,
   `s(mu-chi(F_gen)) = r(mu-chi(F'_gen))`, `mu = chi(F_gen) mod r`.
6. A strict positivity result at singular points of `S_F`: if a branch of `h_i`
   at `q` has multiplicity `nu > e_j` for some missing divisor `E_j` over it,
   then `eps_q > 0`. Nodes (all branches smooth) give `eps = 0` as note06 says,
   but a **cusp forces a strictly positive excess** whenever `e_j = 1`. This
   sharpens `sum_i m_i <= mu - 1` on any record whose nonproper curve has a
   singular branch.

NOT claimed. No progress on JC2 itself. (ESC) and (LOC) are exact bookkeeping
identities: they hold for automorphisms (`mu=1`, both sides `1 = 1 + 0`) and
are therefore **not** obstructions and not even detectors. Nothing here
excludes any Keller record. The corollaries in section 6 are conditional on an
imported Suzuki/Ha-Le statement that I did not read at theorem level. The
"clean" local formula in section 5 is conditional on the classical transverse
cyclic normal form along a missing divisor and on `Y` being smooth there.
No claim is made that `eps > 0` at a cusp in a KELLER record: the explicit
computation exhibiting `eps=1` at a cusp is a non-Keller control.

## 1. Setting and standing hypotheses

`B=C[x,y]`, `P,Q in B`, `J(P,Q)=1`. `F=(P,Q): X=A^2 -> T=A^2`,
`A=C[P,Q]`, `K=Frac A`, `L=Frac B`, `mu=[L:K]`. `Cbar` = integral closure of
`A` in `L`, `Y=Spec Cbar`, `pi:Y->T` finite of degree `mu`.
`l_c := {P=c} subset T` (a line in the TARGET, coordinatised by `Q`), and
`F_c := P^{-1}(c) subset X` (the fibre in the SOURCE). Note `F_c = F^{-1}(l_c)`.

Classical inputs used, with the place where each is used:

* (C1) Zariski / ZMT: `X -> Y` is an open immersion, `E := Y \ X` is a curve,
  `pi(E) = S_F`. [Used in 4.2.]
* (C2) Jelonek: `F` is a finite etale covering of degree `mu` over `T \ S_F`.
  [Used in 3.2, 4.1.]
* (C3) miracle flatness: `Y` normal surface (hence CM) finite and dominant over
  the regular surface `T`, so `pi` is finite flat of rank `mu`.
  [Used in 4.2 only.]
* (C4) Abhyankar/purity: at a GENERIC point of a missing divisor `E_j`, `pi` has
  the transverse cyclic form `(z,w) |-> (w, z^(e_j))`. [Used in 5.2 only.]
* (C5) Chau 2004 [CHAU04-T1]: every component `h_i` of `S_F` is parametrised by
  `xi |-> (a xi^(m'_i r)+..., b xi^(m'_i s)+...)`, so `P` is NONCONSTANT on
  every `h_i` and `deg(P|_(h_i^nu)) = m'_i r`. [Used to guarantee `l_c` is not a
  component of `S_F`, and for the value `nu_i(c)=m'_i r`.]
  *Verify at theorem level: the registry records this at `read: primary-text,
  status: QUOTED-CHECKED`, in a frame with `deg = deg_y`; the coordinate-free
  transport is asserted by Chau but must be carried explicitly.*
* (C6) Suzuki 1974 / Ha-Le 1984, IMPORTED HYPOTHESIS, registry `HALE84-FIB`
  (`read: secondary`, `status: SECONDARY`; Suzuki 1974 in `docs/literature.md`
  is a bibliographic record only, no theorem text read in the repository).
  Statement used: a polynomial `P:C^2->C` is a locally trivial fibration over
  the complement of the finite set of values `c` with
  `chi(F_c) != chi(F_gen)`. [Used in section 6 only.]

Keller is used in exactly four named places:
(K1) `dP` is nowhere zero, so every fibre `F_c` is a smooth affine curve and its
components are pairwise disjoint;
(K2) `dP ^ dQ = J dx^dy != 0`, so `Q|_C` is UNRAMIFIED at every point of every
fibre component `C` (this is what kills the term `R_C`);
(K3) no curve is contracted: if `g` is irreducible and `P,Q` are both constant
on `{g=0}` then `g | J` (product rule), impossible;
(K4) `F` is etale everywhere, so every point of `X` has local degree 1 over `T`.

## 2. (FIB): fibrewise Riemann-Hurwitz. PROVED-HERE

**Theorem 2.1 (FIB-gen).** Let `P,Q in C[x,y]`, `c in C`, and let `C` be an
irreducible component of `P^{-1}(c)` on which `Q` is not constant. Let
`nu: C^nu -> C` be the normalisation, `Cbar` the smooth projective model,
`g` its genus, `n_inf = #(Cbar \ C^nu)` the number of punctures,
`phi = Q|_C extended : Cbar -> P^1`, and `d_C := deg phi = deg(Q|_C)`. Put

    E_C := sum over p in Cbar\C^nu with phi(p) != infinity  of  e_p,
    R_C := sum over p in C^nu of (e_p - 1)   (affine ramification),
    chi(C^nu) = 2 - 2g - n_inf.

Then `d_C = chi(C^nu) + E_C + R_C`.

*Proof.* `Q` is regular on `C`, hence on `C^nu`, so every pole of `phi` lies in
`Cbar \ C^nu`. `phi` is nonconstant, so it is surjective and
`phi^{-1}(infinity)` is a nonempty subset of the punctures; write
`n_pol = #phi^{-1}(infinity)` and `n_fin = n_inf - n_pol`. By definition of the
degree, `sum_(p: phi(p)=infinity) e_p = d_C`, and by definition of `E_C`,
`sum_(p punct., phi(p) finite) e_p = E_C`. Riemann-Hurwitz for
`phi: Cbar -> P^1` (char 0, so tame) gives

    2g - 2 = -2 d_C + sum_(p in Cbar) (e_p - 1)
           = -2 d_C + R_C + (d_C - n_pol) + (E_C - n_fin)
           = -d_C + R_C + E_C - n_inf.

Hence `2 - 2g - n_inf = d_C - R_C - E_C`, i.e. `chi(C^nu) = d_C - E_C - R_C`. QED

**Corollary 2.2 (FIB), Keller case.** If `J(P,Q)=1` then for every `c` and every
component `C` of `F_c`: `C` is smooth (K1), so `C^nu = C`; `Q|_C` is nonconstant
(K3); `Q|_C` is unramified (K2), so `R_C = 0`. Therefore

    d_C = chi(C) + E_C,    chi(C) = 2 - 2g - n_inf.

*Proof of (K2) in detail.* Let `z in C`. `T_z C = ker dP_z`. If `d(Q|_C)_z = 0`
then `dQ_z` kills `ker dP_z`, so `dQ_z` is a multiple of `dP_z` and
`dP_z ^ dQ_z = 0`; but `dP ^ dQ = J dx ^ dy = dx ^ dy != 0`. QED

This is the framework's (FIB) **with the extra term `R_C`**. The framework's
version, without `R_C`, is false for general polynomial pairs; the control
`(x,y^2)` at `c=1` refutes it (`d_C=2`, `chi=1`, `E_C=0`, `R_C=1`; see 8.1).

## 3. The degree sum and (ESC). PROVED-HERE

**Lemma 3.1.** For every `c` with `l_c` not contained in `S_F`,
`sum_C d_C = mu`, the sum over the components of `F_c`.

*Proof.* By (C2) `F` is a finite etale cover of degree `mu` over `T \ S_F`, so
`#F^{-1}(c,b) = mu` for every `(c,b)` outside `S_F`. Since `l_c` is not a
component of `S_F`, `l_c cap S_F` is finite. By (K1) `F_c` is a disjoint union
of finitely many smooth affine curves `C`, and `F^{-1}(c,b) = disjoint union of
(Q|_C)^{-1}(b)`. For all but finitely many `b`, `#(Q|_C)^{-1}(b) = d_C` for
every `C` simultaneously. Choose `b` avoiding both finite sets. QED

**Lemma 3.2.** `l_c` is a component of `S_F` for no `c` (given (C5)); in any
case for at most finitely many `c`, unconditionally.

*Proof.* `P` restricted to `h_i` has degree `m'_i r >= 1` on `h_i^nu` by (C5),
hence is nonconstant, so `h_i != l_c`. Unconditionally, `S_F` has finitely many
components, so at most finitely many can be lines `l_c`. QED

**Theorem 3.3 (ESC).** Let `J(P,Q)=1` and let `c` be such that `l_c` is not a
component of `S_F`. Then

    mu = chi(F_c) + E(c),        E(c) := sum over components C of F_c of E_C.

*Proof.* By (K1) the components of `F_c` are disjoint, so
`chi(F_c) = sum_C chi(C)`. Sum Corollary 2.2 over the components and use
Lemma 3.1. QED

**Theorem 3.3' (ESC-gen), general polynomial pair.** If `P - c` is reduced, no
component of `F_c` is contracted by `Q`, and `#F^{-1}(c,b) = mu` for generic
`b`, then `mu = chi(F_c^nu) + E(c) + R(c)`, with `R(c) = sum_C R_C` and
`chi(F_c^nu) = sum_C chi(C^nu)`. Same proof.

**Theorem 3.3'' (degenerate line).** If `l_(c_0)` IS a component `h_i` of `S_F`,
then `pi^*(P - c_0)` vanishes to order `e_j` along each missing divisor `E_j`
over `h_i`, so the divisorial part of `pi^{-1}(l_(c_0))` supported on `E`
accounts for `m_i = sum_j e_j f_j` of the degree, and the identities hold with
`mu` replaced by `mu_c := mu - m_i`. Verified on the control `C5'` in 8.1.

## 4. (LOC): pointwise localisation of the escape multiplicity. PROVED-HERE

This is the technical core and it replaces the case analysis (i)-(iv) of the
task by a single statement. Fix `c` with `l_c` not a component of `S_F`.

**4.1 Where the escaping punctures sit.** Let `C` be a component of `F_c` and
`C'` its closure in `Y`.

**Lemma 4.1.** `C' \ C` is finite, `C'^nu = C  disjoint-union  (points over
C' cap E)`, and the punctures `p` of `C` with `Q(p)` FINITE are exactly the
points of `C'^nu` lying over `C' cap E`. Moreover, for such a `p`, the
ramification index `e_p` of `Q|_C` at `p` equals the ramification index of
`C'^nu -> l_c` at `p`.

*Proof.* `pi(C') subset l_c` and `pi` is finite, so `C' -> l_c` is finite and
`C'` is an affine curve. `C' cap X = C` because `C` is closed in `X` and
irreducible; `C' \ C subset E`, and `pi(E) = S_F` meets `l_c` in a finite set,
so `C' \ C` is finite. `C` is smooth, so the normalisation `C'^nu -> C'` is an
isomorphism over `C`; hence `C'^nu = C cup (finitely many points over C'\C)`.
The smooth completion of the affine curve `C'^nu` is `Cbar`, and the points of
`Cbar \ C'^nu` are the points at infinity of `C'^nu`; since `C'^nu -> l_c = A^1`
is finite, those points map to `infinity in P^1`, i.e. `Q = infinity` there.
The remaining punctures are exactly the points of `C'^nu \ C`, and they map to
finite points of `l_c`. The coordinate on `l_c` is `Q`, so the two ramification
indices coincide. QED

So an escaping puncture is literally a point of the missing boundary `E`, seen
from the fibre curve, and `E_C` is a ramification count over the line `l_c`.

**4.2 The pointwise identity.**

**Theorem 4.2 (LOC).** Let `J(P,Q)=1`, `c` as above. Write
`Z_c := pi^{-1}(l_c) subset Y` and `Z_c^nu` its normalisation. Then for EVERY
point `q=(c,b)` of `l_c`,

    mu  =  n_q  +  E_q,       n_q := #F^{-1}(q),
    E_q := sum over the escaping punctures of F_c lying over q of e_p.

Consequently `E(c) = sum over q in l_c cap S_F of (mu - n_q)`, and each summand
depends only on `q`, not on `c` and not on the intersection multiplicity of
`l_c` with `S_F` at `q`.

*Proof.* (a) `Z_c` is reduced: `pi` is finite flat of rank `mu` (C3), so
`Z_c -> l_c` is finite flat of rank `mu` and `Z_c` is Cohen-Macaulay of
dimension 1, hence has no embedded points; every irreducible component of `Z_c`
meets `X` (the part of `Z_c` inside `E` is finite because `pi(E) cap l_c` is
finite), and `Z_c cap X = F_c` is smooth, hence reduced; a CM curve which is
generically reduced is reduced.
(b) Therefore the components of `Z_c` are exactly the closures `C'` of the
components `C` of `F_c`, and `Z_c^nu = disjoint union of C'^nu`.
(c) `Z_c^nu -> l_c = A^1` is a finite map of smooth curves of degree
`sum_C d_C = mu` (Lemma 3.1), so for EVERY `b in l_c`,
`sum over y in Z_c^nu above b of e_y = mu`.
(d) Split that sum using Lemma 4.1: the points of `Z_c^nu` over `b` lying in
`F_c` are exactly the `n_q` points of `F^{-1}(q)`, and each has `e_y = 1` by
(K2); the remaining points are the escaping punctures over `q`, contributing
`E_q`. Hence `mu = n_q + E_q`. QED

**Theorem 4.3 (boundary form).** With the same hypotheses, for every
`q in l_c`,

    E_q = sum over y in E cap pi^{-1}(q) of d_y,

where `d_y` is the length of the local factor of the finite flat fibre of `pi`
at `y`.

*Proof.* `pi` is finite flat of rank `mu` (C3), so
`sum over y in pi^{-1}(q) of d_y = mu`. By (K4) every `y in X` has `d_y = 1`,
and there are `n_q` of them. Subtract and use Theorem 4.2. QED

Two remarks. First, Theorem 4.2 is proved on the SOURCE side (fibre curves and
their punctures) and Theorem 4.3 on the `Y` side; their agreement is the
identity `mu - n_q = sum_(y in E) d_y`. Second, both are trivially true for an
automorphism (`mu=1`, `E` empty, `n_q=1`): (ESC) is bookkeeping, not an
obstruction.

## 5. The local computation at `q`: cases (i)-(iv)

Notation as in the framework: `h_i` the components of `S_F`, `nu_i: h_i^nu=A^1
-> h_i`, `E_j` the missing divisors, `i(j)` the index with `pi(E_j)=h_(i(j))`,
`a_j: E_j -> h_(i(j))^nu` the induced finite map of degree `f_j`, `e_j` the
generic transverse ramification index of `pi` along `E_j`,
`m_i = sum_(j: i(j)=i) e_j f_j`, `b_(i,q)` the number of branches of `h_i` at
`q` (= number of points of `h_i^nu` over `q`), `l_y` the local ramification
index of `a_j` at `y`, and `eps_y := d_y - e_(j(y)) l_y`.

**Theorem 5.1 (clean local weight).** Assume (C4) holds at every `y` over `q`
in the strong form `d_y = e_j l_y` (i.e. `eps_y = 0`). Then

    E_q = sum_i b_(i,q) m_i.

*Proof.* By Theorem 4.3, `E_q = sum_(y in E over q) d_y = sum_j e_j
sum_(y in E_j over q) l_y`. For a fixed point `t in h_i^nu` over `q`,
`sum_(y in a_j^{-1}(t)) l_y = deg a_j = f_j`. There are `b_(i,q)` such `t`, so
`sum_(y in E_j over q) l_y = b_(i,q) f_j`, giving
`E_q = sum_i b_(i,q) sum_(j: i(j)=i) e_j f_j = sum_i b_(i,q) m_i`. QED

In general, exactly:

    E_q = sum_i b_(i,q) m_i + eps_q,      eps_q := sum_(y in E over q) eps_y.

This `eps_q` is literally the `eps_q` of note06
(`06-global-euler-missing-sheet-identity.md`, eq. (2)).

**Lemma 5.2 (`eps_y >= 0`).** Conditional on (C4). Take `q'` on `h_i` near `q`,
generic. The points of `E_j` near `y` over `q'` are `l_y` in number (local
degree of `a_j`), each with `d = e_j` by (C4). Conservation of the local degree
of the finite flat map `pi` gives `d_y = sum_(y' near y over q') d_(y') >=
e_j l_y`. QED  (Same statement as note04 §2; proved here independently.)

The four cases requested by the task now follow from Theorems 4.2/4.3/5.1. In
each case I record the number of escaping punctures on `Y` and their
`Q`-ramification.

**(i) Transverse point.** `q` a smooth point of `S_F` on one component `h_i`,
`a_j` unramified over `q`, (C4) in force. Then `b_(i,q)=1`, `l_y=1`,
`eps_y=0`. Over `q` there are `sum_(j: i(j)=i) f_j` boundary points `y`, and
for each the local model `pi(z,w)=(w, z^(e_j))`, `E_j={z=0}`, gives
`Z_c = {z^(e_j) = psi(w)}` with `ord psi = I`. Hence `gcd(e_j, I)` escaping
punctures over `y`, each with `Q`-ramification `e_j/gcd(e_j,I)`.
**Contribution `E_q = m_i`.**

**(ii) Tangency of order `I` at a smooth point of `h_i`.** Same local model with
`ord psi = I >= 2`: `Z_c = {z^(e_j) = w^I x unit}`, which by Puiseux has exactly
`g := gcd(e_j, I)` branches, each parametrised by `tau |-> (z,w) =
(tau^(I/g) u_1, tau^(e_j/g) u_2)`, and the coordinate on `l_c` is `u = w`, so
each branch has `Q`-ramification `e_j/g` and the total is `g (e_j/g) = e_j`.
**Contribution `E_q = m_i` again, INDEPENDENT of `I`.** The number of escaping
punctures does depend on `I` (it is `gcd(e_j,I)` per `y`), their ramification
does, but the weighted total does not. Theorem 4.2 explains why: `E_q = mu -
n_q` cannot see the line at all.

**(iii) Node of `h_i`, or an intersection of two components.** Two branches at
`q`. `b_(i,q)=2` for a node of one component and `b_(i,q)=b_(i',q)=1` for a
crossing of two. Local model at `y` over the first branch `B_1={v=0}`:
`pi(z,w)=(w,z^(e_j))` with `E_j={z=0}`, and `pi^{-1}(B_2) = {w=0}` is a curve
through `y` which is NOT in `E` (missing divisors are disjoint at the note02
scope), so it lies in `X` off `y`. `d_y = dim C{z,w}/(w, z^(e_j)) = e_j`, so
`eps_y=0`, in agreement with note06 §6. **Contribution `E_q = 2 m_i`
(node), resp. `m_i + m_(i')` (crossing).** Escaping punctures: one per `y` when
the line is transverse to both branches, with ramification `e_j`.

*Side lemma 5.3.* In the model of (i)-(iii), if `a_j` ramifies at `y`
(`l_y > 1`), the Jacobian of `pi(z,w) = (w^(l_y), z^(e_j))` is
`l_y e_j w^(l_y-1) z^(e_j-1)`, whose component `{w=0}` maps ONTO a curve germ
through `q` transverse to `h_i`; since `pi` is etale off `S_F`, that germ lies
in `S_F`. **So `a_j` can ramify only over a point where `S_F` has a second
branch.** (Conditional on the model.) Consistency check: with `l_y>1` and
`l_c = {u=0}`, `Z_c` would be `{w^(l_y)=0}`, non-reduced, contradicting
Theorem 4.2(a); so that configuration is excluded, as it must be.

**(iv) Cusp of `h_i`.** One branch `B` at `q`, of multiplicity `nu_q >= 2`, so
`b_(i,q) = 1` and the clean value would be `m_i`. This is the case where the
clean formula FAILS.

**Proposition 5.4 (strict excess at a singular branch). PROVED-HERE** (assuming
`Y` smooth at `y` and `E_j` smooth at `y`). Let `y in E_j` lie over `q`, let
`B = pi(E_j)`-branch at `q` have multiplicity `nu`, and let `l_y` be as above.
Then `d_y >= nu l_y`, hence

    eps_y >= (nu - e_j) l_y,   and in particular eps_y > 0 whenever nu > e_j.

*Proof.* `O_(Y,y) -> O_(E_j,y) = C{w}` is surjective, so
`d_y = dim_C O_(Y,y)/(pi^*u, pi^*v) >= dim_C C{w}/(u(gamma(w)), v(gamma(w)))`
where `gamma` is `pi|_(E_j)` near `y`. For generic linear coordinates `u,v`
centred at `q`, `min(ord_w u(gamma), ord_w v(gamma)) = nu l_y` by definition of
the multiplicity of the branch, so the right side is `nu l_y`. QED

For an ordinary cusp `nu = 2`, so any missing divisor with `e_j = 1` over a
cuspidal branch contributes `eps_y >= l_y >= 1`.

**Conjecture 5.5 (product form).** `d_y >= nu_q e_j l_y`, i.e.
`eps_y >= (nu_q - 1) e_j l_y`. EXACT-COMPUTATION in one local model: take
`pi(z,w) = (w^2 + z^2, w^3 + c z^2)`, `c != 0`, `E_j = {z=0}`, which maps onto
the cusp `(w^2,w^3)` with transverse index `e_j = 2` and `l_y=1`. Since
`w^3 + c z^2 - w^2(w-c) = c(z^2+w^2)`, the local ideal is
`(w^2+z^2, w^2(w-c)) = (w^2+z^2, w^2) = (w^2, z^2)`, so `d_y = 4 = nu e_j l_y`,
while Prop. 5.4 only gives `>= 2` and Lemma 5.2 only `>= 2`. Not proved in
general.

**Corollary 5.6 (sharpened budget). CONDITIONAL** on (E2) and on 5.4:

    sum_i m_i  <=  mu - 1 - sum_(q, y) max(0, (nu_(q,y) - e_(j(y))) l_y).

So a record whose nonproper curve has a singular branch pays for it twice: once
in `sum_i m_i <= mu-1` and once in the local excess. Nodes are free.

## 6. Corollaries

Write `W := sum_i m_i m'_i`, `nu_i(c) := #(l_c cap h_i)`.

**Theorem 6.1 (generic escape budget). PROVED-HERE, conditional on (C4)/(C5)
and on `eps_q = 0` away from a finite set.** For generic `c`, `l_c` meets each
`h_i` in `m'_i r` distinct smooth points, each on one component only, with
`a_j` unramified above and `eps = 0`. So `E(c) = sum_i m_i m'_i r = rW`, and

    mu = chi(F_gen) + r W,     and symmetrically    mu = chi(F'_gen) + s W,

`F'_gen` the generic fibre of `Q`, since `deg(Q|_(h_i^nu)) = m'_i s` by (C5).
(The symmetric statement uses that `(Q,P)` is again Keller with the same `Y`,
the same `E_j`, `e_j`, `f_j`, hence the same `m_i`, and the same `W`.)

**Corollary 6.2.** `s (mu - chi(F_gen)) = r (mu - chi(F'_gen)) = rsW`;
`mu = chi(F_gen) mod r` and `mu = chi(F'_gen) mod s`; and since `chi(F_gen) <=
1` (see 6.4), `rW >= mu - 1` and `sW >= mu - 1`.

**Theorem 6.3 (atypical values). PROVED-HERE given (C6).** `c` is an atypical
value of `P` (i.e. `chi(F_c) != chi(F_gen)`) iff `E(c) != rW`, and

    chi(F_c) - chi(F_gen) = rW - E(c)
                          = sum_i m_i rho_i(c)  -  eps(c),

where `rho_i(c) := sum over t in (P nu_i)^{-1}(c) of (mult_t - 1) >= 0` is the
affine ramification of the degree-`m'_i r` polynomial `P nu_i : A^1 -> A^1` over
`c`, and `eps(c) := sum over q in l_c of eps_q`.

*Proof.* `sum over q in l_c cap h_i of b_(i,q) = #(P nu_i)^{-1}(c) = m'_i r -
rho_i(c)`. Insert into `E(c) = sum_q E_q = sum_i m_i sum_q b_(i,q) + eps(c)`
and subtract from `rW`. The first display is Theorem 3.3 applied to `c` and to a
generic value. QED

So the atypical values of `P` are contained in
`{P(q) : q a critical point of P|_(h_i^nu)} union {P(q) : eps_q != 0}`; the
second set is contained in the `P`-values of the singular points of `S_F`
together with the critical values of the curve maps `a_j` (note06 §4 list `S0`).
The jump at an atypical value is `sum_i m_i rho_i(c) - eps(c)`, so the framework
guess `sum_i m_i sum_q (I_q - 1)` is WRONG as written: the intersection
multiplicity `I_q` of the line with `h_i` does not appear at all; what appears
is the ramification of `P` on the NORMALISATION `h_i^nu`. (These agree at a
smooth unibranch point but not in general; a node of `h_i` at which `P` is
unramified on both branches gives `I_q = 2` and `rho = 0`.)

**Corollary 6.4 (`lambda_P`). Conditional on (C6).** With
`lambda_P := sum over c of (chi(F_c) - chi(F_gen))`, the Euler decomposition of
`C^2` over the base `C` (additivity plus local triviality over the complement of
the finitely many atypical values, which is (C6)) gives `1 = chi(F_gen) +
lambda_P`. Therefore `chi(F_gen) = 1 - lambda_P <= 1` provided `lambda_P >= 0`,
and with 6.1,

    mu - 1 = r W - lambda_P = s W - lambda_Q,   so  lambda_Q - lambda_P = (s-r)W.

Summing Theorem 6.3 over all `c`, using
`sum_c rho_i(c) = m'_i r - 1` (total affine ramification of a degree-`m'_i r`
polynomial `A^1 -> A^1`) and `sum_c eps(c) = eps_tot := sum_(y in E) eps_y`:

    lambda_P = sum_i m_i (m'_i r - 1) - eps_tot = r W - sum_i m_i - eps_tot,
    lambda_Q = s W - sum_i m_i - eps_tot.

**Corollary 6.5 (independent re-derivation of (E2)).** Substituting into
`mu - 1 = rW - lambda_P`:

    mu - 1 = sum_i m_i + eps_tot.

This is EXACTLY the reviewed identity (3) of
`06-global-euler-missing-sheet-identity.md`
(`R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY`, INDEPENDENT-PASS), with the same
`eps`. The two derivations share the finite-flatness input and the boundary
classification but are otherwise disjoint: note06 uses `chi_c(Y) = 1 + r`,
Euler stratification of `T` and the affine Riemann-Hurwitz count `sum_q
(l_q - 1) = f_j - 1` on each `E_j`; the present derivation uses fibrewise
Riemann-Hurwitz on the source fibres, Chau's degrees `m'_i r`, and Suzuki/Ha-Le.
In particular the term `sum_j (f_j - 1)` of note06 appears here as the
ramification `sum_c rho_i(c) = m'_i r - 1` of `P` on `h_i^nu`, and the two
bookkeepings match only after the substitution `sum_i m_i m'_i r - sum_i m_i =
lambda_P + eps_tot`. **This is the strongest single item in this packet: it is
an independent confirmation of a node that previously rested on one author
proof plus reviews of that same proof.**

**Corollary 6.6 (Kaliman-type form).** For any `c`, since each component of
`F_c` is a smooth affine curve, `chi(C) <= 1`, so `E(c) >= mu - k_c` where `k_c`
is the number of components of `F_c`. If all fibres of `P` are irreducible then
`E(c) >= mu - 1` for EVERY `c`; combined with Theorem 4.2,
`sum over q in l_c cap S_F of (mu - n_q) >= mu - 1`, i.e. **for every `c` the
fibre-cardinality defect along the line `l_c` is at least `mu-1`.**
If `mu >= 2` this forces `l_c cap S_F != empty` for every `c`, i.e.
`P|_(S_F)` is surjective onto `C` (not, by itself, on each individual
component); and since `E_q <= mu` (Theorem 4.3 with `n_q >= 0`), at a
value `c` whose line meets `S_F` in a single point `q` this forces
`sum_i b_(i,q) m_i + eps_q >= mu - 1`, to be compared with note04's
`sum_i b_(i,p) M_i <= N`.

## 7. Comparison with (E2) and with note04

* note06 (E2), `mu - 1 = sum_j e_j f_j + sum_q eps_q`: **re-derived here**,
  Corollary 6.5, from an independent route. Agreement is exact, including the
  definition of `eps_q`.
* note04's local budget `sum_i b_(i,p) M_i <= N` for every finite `p`: this is
  exactly `sum_i b_(i,q) m_i <= mu`, which follows from Theorem 4.3 plus
  `eps_y >= 0` plus `n_q >= 0`. My Theorem 4.2 refines it to the EQUALITY
  `sum_i b_(i,q) m_i + eps_q = mu - n_q`, i.e. the slack in note04's inequality
  is exactly `n_q + eps_q`. That is new and is what makes it usable: the
  inequality alone is satisfied by the cyclic semilocal model (see the
  blocked inference `local_finite_flat_fiber_length_plus_companion` in
  `docs/proof-graph.yaml`), but the equality ties the slack to the number of
  RETAINED points over `q`, which is also what `chi(F_c)` sees.
* note06 §6 asserts `eps = 0` at ordinary target nodes and says cuspidal points
  "must be evaluated rather than presumed". Proposition 5.4 evaluates them
  partially: `eps_y >= (nu - e_j) l_y`, strictly positive whenever the branch
  multiplicity exceeds the transverse index. Control C8 (section 8.3) realises
  `eps = 1` at a cusp in an explicit non-Keller map.

## 8. Controls

Environment: `python3` with `sympy 1.14.0` (`python3 -c "import sympy;
print(sympy.__version__)"` -> `1.14.0`). Scripts live next to this packet.

Control maps used (`J = P_x Q_y - P_y Q_x`):

| id | `F=(P,Q)` | `J` | Keller | `mu` | `S_F` | `m` |
|---|---|---|---|---|---|---|
| C1 | `(x, y^2)` | `2y` | no | 2 | empty (finite) | - |
| C2 | `(x+y^2, y)` | `1` | YES (automorphism) | 1 | empty | - |
| C3 | `(x+y^2, y+(x+y^2)^2)` | `1` | YES (automorphism) | 1 | empty | - |
| C4 | `(x, y^3+xy)` | `3y^2+x` | no | 3 | empty (finite) | - |
| C5 | `F_2=(x, xy^2+y)` | `2xy+1` | no | 2 | line `{u=0}` | 1 |
| C6 | `(y^2(1+x^2), xy)` | non-const | no | 2 | parabola `{u=v^2}` | 2 |
| C7 | `(x+x^2y^2, x+x^3y^3)` | non-const | no | 3 | cusp `{b^2=a^3}` | 1 |
| C8 | `(x+v^2, x+v^3)`, `v=xy^2+y` | non-const | no | 6 | cusp `{b^2=a^3}` | 1 |

C6 is `A o (y^2, xy)` with `A(u,v)=(u+v^2,v)`; C7 is `tau o (x,xy)` and C8 is
`tau o F_2` with `tau(u,w)=(u+w^2, u+w^3)`, a FINITE map of degree 3, so
`S_(tau o G) = tau(S_G)`, which turns the line `{u=0}` into a cuspidal cubic.
C8 has no contracted curve (C7 does: `{x=0}`), which is why the cusp test is
run on C8.

**Note on the task's phrasing.** `(x+y^2, y)` is *not* a non-Keller control:
`J = 1`, it is the triangular automorphism `(x,y) |-> (x+y^2, y)`. Likewise
`(x+y^2, y+(x+y^2)^2)` is Keller. `(x, y^2)` is genuinely non-Keller. All three
are run below; the first two are the `R_C = 0` positive controls, the third is
the `R_C != 0` control that refutes the uncorrected (FIB).

### 8.1 (FIB) on explicitly parametrised fibre components

Script `P-S02-escape-identity-fib.py`. Independent oracles: the fibre
parametrisation is checked to satisfy `P = c` identically; `d_C` is recomputed
by a lex Groebner elimination count of `{g=0, Q=7/3}`; `R_C` is computed from
the Wronskian `N'D-ND'`, never from Riemann-Hurwitz.

Command:
```
cd <scratchpad>/unblock && python3 P-S02-escape-identity-fib.py
```
Full output (95 lines, not truncated):
```
========================================================================
C1  F=(x, y^2)   [non-Keller]    c = 0
 comp x=0        Q(t)=t**2
   punctures (p, Q(p), e_p): [(oo, oo, 2)]
   d_C=2  chi=1  E_C=0  R_C=1   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 2  matches: True
 SUM over components: d=2 chi=1 E=0 R=1
========================================================================
C1  F=(x, y^2)   [non-Keller]    c = 1
 comp x=1        Q(t)=t**2
   punctures (p, Q(p), e_p): [(oo, oo, 2)]
   d_C=2  chi=1  E_C=0  R_C=1   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 2  matches: True
 SUM over components: d=2 chi=1 E=0 R=1
========================================================================
C2  F=(x+y^2, y)   [Keller, automorphism]    c = 1
 comp P=1        Q(t)=t
   punctures (p, Q(p), e_p): [(oo, oo, 1)]
   d_C=1  chi=1  E_C=0  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 1  matches: True
 SUM over components: d=1 chi=1 E=0 R=0
========================================================================
C2  F=(x+y^2, y)   [Keller, automorphism]    c = 0
 comp P=0        Q(t)=t
   punctures (p, Q(p), e_p): [(oo, oo, 1)]
   d_C=1  chi=1  E_C=0  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 1  matches: True
 SUM over components: d=1 chi=1 E=0 R=0
========================================================================
C3  F=(x+y^2, y+(x+y^2)^2)   [Keller, automorphism]    c = 1
 comp P=1        Q(t)=t + 1
   punctures (p, Q(p), e_p): [(oo, oo, 1)]
   d_C=1  chi=1  E_C=0  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 1  matches: True
 SUM over components: d=1 chi=1 E=0 R=0
========================================================================
C3  F=(x+y^2, y+(x+y^2)^2)   [Keller, automorphism]    c = 2
 comp P=2        Q(t)=t + 4
   punctures (p, Q(p), e_p): [(oo, oo, 1)]
   d_C=1  chi=1  E_C=0  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 1  matches: True
 SUM over components: d=1 chi=1 E=0 R=0
========================================================================
C4  F=(x, y^3+xy)   [non-Keller, proper]    c = 1
 comp x=1        Q(t)=t**3 + t
   punctures (p, Q(p), e_p): [(oo, oo, 3)]
   d_C=3  chi=1  E_C=0  R_C=2   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 3  matches: True
 SUM over components: d=3 chi=1 E=0 R=2
========================================================================
C4  F=(x, y^3+xy)   [non-Keller, proper]    c = 0
 comp x=0        Q(t)=t**3
   punctures (p, Q(p), e_p): [(oo, oo, 3)]
   d_C=3  chi=1  E_C=0  R_C=2   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 3  matches: True
 SUM over components: d=3 chi=1 E=0 R=2
========================================================================
C5  F=(x, xy^2+y)   [non-Keller, S_F={u=0}, m=1]    c = 1
 comp x=1        Q(t)=t**2 + t
   punctures (p, Q(p), e_p): [(oo, oo, 2)]
   d_C=2  chi=1  E_C=0  R_C=1   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 2  matches: True
 SUM over components: d=2 chi=1 E=0 R=1
========================================================================
C5' same map, c=0: the line l_0 IS the nonproper set (degenerate case, mu_c = mu - m = 1)    c = 0
 comp x=0        Q(t)=t
   punctures (p, Q(p), e_p): [(oo, oo, 1)]
   d_C=1  chi=1  E_C=0  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 1  matches: True
 SUM over components: d=1 chi=1 E=0 R=0
========================================================================
C6  F=(y^2(1+x^2), xy)   [non-Keller, S_F={u=v^2}, mu=2, m=2]    c = 1
 comp P=1        Q(t)=(t**2 - 1)/(t**2 + 1)
   punctures (p, Q(p), e_p): [(0, -1, 2), (oo, 1, 2), (I, oo, 1), (-I, oo, 1)]
   d_C=2  chi=-2  E_C=4  R_C=0   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 2  matches: True
 SUM over components: d=2 chi=-2 E=4 R=0
========================================================================
C7  F=(x+x^2y^2, x+x^3y^3)  [non-Keller, S_F = cusp, mu=3, m=1]    c = 1
 comp P=1        Q(t)=t**3 - t**2 + 1
   punctures (p, Q(p), e_p): [(1, 1, 1), (-1, -1, 1), (oo, oo, 3)]
   d_C=3  chi=-1  E_C=2  R_C=2   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 3  matches: True
 SUM over components: d=3 chi=-1 E=2 R=2
========================================================================
C7  F=(x+x^2y^2, x+x^3y^3)  [line through the CUSP, c=0]    c = 0
 comp 1+xy^2=0   Q(t)=t**3 - t**2
   punctures (p, Q(p), e_p): [(0, 0, 2), (oo, oo, 3)]
   d_C=3  chi=0  E_C=2  R_C=1   d==chi+E+R : True
   oracle deg(Q|_C) via Groebner at b=7/3 : 3  matches: True
 SUM over components: d=3 chi=0 E=2 R=1
========================================================================
MUTATION CONTROLS
 M1 C6 with the two poles removed from S: d=2 chi=0 E=4 R=0  ->  identity holds? False  (must be False)
 M2 (x,y^2) with R dropped: d=2 vs chi+E = 1  ->  False (must be False)
 M3 (x,y^2), fibre param (1,t^2) [degree-2 cover, NOT birational]: d=4 chi=1 E=0 R=3 -> identity True, but the Groebner oracle returns deg=2, exposing the bad parametrisation
 M4 contracted component {x=0} of P7=0: rejected - constant map
  M5 (x,y^2) S=[oo]: d=2 chi=1 E=0 R=1 sum=2
  M5 (x,y^2) S=[oo, 0]: d=2 chi=0 E=2 R=0 sum=2
  M5 (x,y^2) S=[oo, 1]: d=2 chi=0 E=1 R=1 sum=2
```

Reading of 8.1. Every positive control passes `d_C = chi + E_C + R_C` and every
independent `d_C` oracle agrees. The two Keller controls C2, C3 have
`R_C = 0` on every fibre tested, as (K2) demands, and `E_C = 0` with `mu = 1`:
(ESC) reads `1 = 1 + 0`. The non-Keller controls C1, C4, C5 have `R_C > 0`,
which is exactly the term the framework's (FIB) omits (**mutation M2**: with
`R` dropped, `d_C = 2` versus `chi + E = 1` on `(x,y^2)`). C6 exhibits a fibre
of negative Euler characteristic (`chi = -2`, four punctures) with `E_C = 4`,
the first control where escape dominates. C7 at `c=1` has one escaping puncture
over each of the two cusp points. `C5'` is the degenerate line `l_0 = S_F` of
Theorem 3.3'': there `sum_C d_C = 1 = mu - m`, not `mu`.

Mutation controls. **M1** (remove the two genuine poles of `Q` from the
puncture set of the C6 fibre) breaks the identity, as it must. **M3** (a
non-birational parametrisation `t |-> (1, t^2)` of the C1 fibre) does NOT break
`d = chi+E+R` -- the identity is stable under composing with a covering -- but
the Groebner oracle returns `deg = 2` against the parametrisation's `4` and so
detects it. **M4** rejects a contracted component. **M5** records an honest
limitation: puncturing an ordinary affine point of `C` moves `e_p - 1` from
`R_C` to `E_C` and drops `chi` by one, leaving the sum unchanged. So (FIB) does
NOT certify the puncture set; what it certifies is that all poles of `Q` lie at
punctures, plus the degree.

### 8.2 (LOC) and the escape/ramification split

Script `P-S02-escape-identity-loc.py` computes `n_q = #F^{-1}(q)` by exact
polynomial system solving and checks
`sum over q of (mu - n_q) = E(c) + R(c)` against the values of 8.1.

Command and full output (49 lines):
```
========================================================================
C1 F=(x,y^2)   c = 1
  mu (generic point (5/2, 7/3)) = 2
   q=(1,0): n_q=1   defect mu-n_q = 1
  SUM of defects over the listed q = 1
========================================================================
C2 F=(x+y^2,y)   c = 1
  mu (generic point (5/2, 7/3)) = 1
   q=(1,0): n_q=1   defect mu-n_q = 0
   q=(1,1): n_q=1   defect mu-n_q = 0
   q=(1,7/3): n_q=1   defect mu-n_q = 0
  SUM of defects over the listed q = 0
========================================================================
C3 F=(x+y^2,y+(x+y^2)^2)   c = 1
  mu (generic point (5/2, 7/3)) = 1
   q=(1,0): n_q=1   defect mu-n_q = 0
   q=(1,1): n_q=1   defect mu-n_q = 0
   q=(1,7/3): n_q=1   defect mu-n_q = 0
  SUM of defects over the listed q = 0
========================================================================
C4 F=(x,y^3+xy)   c = 1
  mu (generic point (5/2, 7/3)) = 3
   q=(1,2*sqrt(3)*I/9): n_q=2   defect mu-n_q = 1
   q=(1,-2*sqrt(3)*I/9): n_q=2   defect mu-n_q = 1
  SUM of defects over the listed q = 2
========================================================================
C5 F=(x,xy^2+y)   c = 1
  mu (generic point (5/2, 7/3)) = 2
   q=(1,-1/4): n_q=1   defect mu-n_q = 1
  SUM of defects over the listed q = 1
========================================================================
C6 F=(y^2(1+x^2),xy)   c = 1
  mu (generic point (5/2, 7/3)) = 2
   q=(1,1): n_q=0   defect mu-n_q = 2
   q=(1,-1): n_q=0   defect mu-n_q = 2
  SUM of defects over the listed q = 4
========================================================================
C7 F=(x+x^2y^2,x+x^3y^3)   c = 1
  mu (generic point (5/2, 7/3)) = 3
   q=(1,1): n_q=1   defect mu-n_q = 2
   q=(1,-1): n_q=2   defect mu-n_q = 1
   q=(1,23/27): n_q=2   defect mu-n_q = 1
  SUM of defects over the listed q = 4
========================================================================
C7 line through the cusp   c = 0
  mu (generic point (5/2, 7/3)) = 3
   q=(0,0): fibre is POSITIVE-DIMENSIONAL (contracted component) -- n_q infinite, identity not applicable
  SUM of defects over the listed q = None
```

Reading of 8.2. `sum_q (mu - n_q)` equals `E(c) + R(c)` from 8.1 in every case:
C1 `1 = 0+1`; C2 `0 = 0+0`; C3 `0 = 0+0`; C4 `2 = 0+2`; C5 `1 = 0+1`;
C6 `4 = 4+0`; C7 `4 = 2+2`. The two automorphisms are the positive controls
with all defects zero. C7 at `c=0` is the NEGATIVE control: the line through the
cusp meets the contracted line `{x=0}`, the fibre of `F` over `(0,0)` is
positive-dimensional, `n_q` is infinite and the identity is correctly reported
as inapplicable. This is the failure mode that (K3) rules out for Keller maps.

### 8.3 Splitting the defect into escape and affine ramification; the cusp

Script `P-S02-escape-identity-split.py`. For a fibre `{P=c}` that is smooth,
`dim_C C[x,y]/(P-c, Q-b) = sum over z in F^{-1}(q) of e_z`, so

    escape_q = mu - dim_C C[x,y]/(P-c,Q-b),
    affine ramification defect_q = dim_C C[x,y]/(P-c,Q-b) - n_q.

`dim` is computed from a grevlex Groebner basis (standard monomials) and `n_q`
from the squarefree part of the characteristic polynomial of multiplication by
a separating linear form -- neither uses the parametrisations of 8.1.

Command and full output (40 lines):
```
========================================================================
C1 (x,y^2)  c = 1  mu = 2 
   q=(1,0): n_q=1  dim C[x,y]/(P-c,Q-b)=2  escape=0  affine-ram-defect=1
   TOTAL over listed q:  E(c)=0   R(c)=1
========================================================================
C4 (x,y^3+xy)  c = 1  mu = 3 
   q=(1,2*sqrt(3)*I/9): n_q=2  dim C[x,y]/(P-c,Q-b)=3  escape=0  affine-ram-defect=1
   q=(1,-2*sqrt(3)*I/9): n_q=2  dim C[x,y]/(P-c,Q-b)=3  escape=0  affine-ram-defect=1
   TOTAL over listed q:  E(c)=0   R(c)=2
========================================================================
C5 (x,xy^2+y)  c = 1  mu = 2 
   q=(1,-1/4): n_q=1  dim C[x,y]/(P-c,Q-b)=2  escape=0  affine-ram-defect=1
   TOTAL over listed q:  E(c)=0   R(c)=1
========================================================================
C6 (y^2(1+x^2),xy)  c = 1  mu = 2 
   q=(1,1): n_q=0  dim C[x,y]/(P-c,Q-b)=0  escape=2  affine-ram-defect=0
   q=(1,-1): n_q=0  dim C[x,y]/(P-c,Q-b)=0  escape=2  affine-ram-defect=0
   TOTAL over listed q:  E(c)=4   R(c)=0
========================================================================
C7 (x+x^2y^2, x+x^3y^3), generic line  c = 1  mu = 3 
   q=(1,1): n_q=1  dim C[x,y]/(P-c,Q-b)=2  escape=1  affine-ram-defect=1
   q=(1,-1): n_q=2  dim C[x,y]/(P-c,Q-b)=2  escape=1  affine-ram-defect=0
   q=(1,23/27): n_q=2  dim C[x,y]/(P-c,Q-b)=3  escape=0  affine-ram-defect=1
   TOTAL over listed q:  E(c)=2   R(c)=2

C8  F = tau o F_2,  tau(u,w)=(u+w^2, u+w^3),  F_2=(x, xy^2+y)
    P = x**2*y**4 + 2*x*y**3 + x + y**2
    Q = x**3*y**6 + 3*x**2*y**5 + 3*x*y**4 + x + y**3
    mu = 6
========================================================================
C8 generic line c=4: both cusp points q=(4,+-8)  c = 4  mu = 6 
   q=(4,8): n_q=5  dim C[x,y]/(P-c,Q-b)=5  escape=1  affine-ram-defect=0
   q=(4,-8): n_q=5  dim C[x,y]/(P-c,Q-b)=5  escape=1  affine-ram-defect=0
   TOTAL over listed q:  E(c)=2   R(c)=0
========================================================================
C8 the CUSP POINT itself, q=(0,0)  c = 0  mu = 6 
   q=(0,0): n_q=3  dim C[x,y]/(P-c,Q-b)=4  escape=2  affine-ram-defect=1
   TOTAL over listed q:  E(c)=2   R(c)=1
```

Reading of 8.3. The split reproduces `E(c)` and `R(c)` of 8.1 exactly on
C1, C4, C5, C6, C7. The new content is C8:

* At a GENERIC point of the cusp, `q=(4, +-8)`: `escape = 1 = m` with
  `b_(i,q) = 1`, confirming the missing weight `m=1` by a route independent of
  the definition of `m` (two independent points, same answer).
* At the CUSP POINT `q=(0,0)`: `escape = 2`, while the clean local formula of
  Theorem 5.1 predicts `sum_i b_(i,q) m_i = 1 x 1 = 1`.
  **Hence `eps_q = 1 > 0` at a cusp of the nonproper curve. EXACT-COMPUTATION.**
  This settles case (iv) negatively for the clean formula and confirms note06's
  warning that cuspidal points must be evaluated, not presumed to have zero
  excess. Independent hand check of the same number: `tau^{-1}(0,0) = {(0,0)
  doubled, (-1,1)}`, `F_2^{-1}(0,0)` is one point, `F_2^{-1}(-1,1)` is two
  points, so `n_q = 3`; the Jacobian `J(F) = J(tau)(F_2) x J(F_2)` vanishes
  only at the first preimage with local degree 2, giving
  `dim = 2+1+1 = 4` and `escape = 6-4 = 2`. The script agrees.
* Consistency with Prop. 5.4: here `nu_q = 2`, `e_j = f_j = l_y = 1`, so
  5.4 predicts `eps_y >= (2-1) x 1 = 1`, attained.

C8 is not Keller, so this does not prove that a Keller record with a cuspidal
`S_F` has `eps > 0`; Prop. 5.4 does, but only under its smoothness hypotheses
on `Y` and `E_j` at `y`.

## 9. Literature and repository comparison; novelty

**Inside the repository.**

* `docs/reviews/critical-review-response-20260920.md`, row "130-138: fibrewise
  Riemann-Hurwitz": *"Checked for smooth Keller fibres. Add R_aff on non-Keller
  controls; normalize singular control fibres first."* So the `R_C` correction
  of Theorem 2.1 was **already identified by a repository reviewer on the same
  date**; my novelty claim (0.1) must be reduced to *supplying the proof and the
  explicit controls* for a correction that was already demanded. I found no
  written proof of (FIB) or (ESC) in the repository; the reviewer row records a
  check, not a packet.
* `R30_RETAINED_COMPANION_HURWITZ_RECORD` (ledger, 20 Sep 2026, packet 188) is a
  Riemann-Hurwitz record for the RETAINED COMPANION over the nonproper curve
  `D_i` and its normalisation. That is a different object from (FIB): here the
  base is the pencil of target lines `{P=c}`, there the base is `D_i^nu`.
  The two should be compatible and neither implies the other; I did not check
  compatibility.
* `R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY` (E2) and
  `R30_Y2_SIMULTANEOUS_MISSING_SHEET_BUDGET` (note04): compared in section 7.
  Corollary 6.5 re-derives E2; Theorem 4.2 upgrades note04's inequality to an
  equality with an identified slack.
* `E1` (framework) is the global Euler identity
  `sum_p (mu - n_p) = (mu-1) + sum_i m_i (beta_i - 1)`. Theorem 4.2 is its
  pointwise refinement restricted to one line; summing Theorem 4.2 over all `q`
  in `S_F` and comparing with Corollary 6.5 is presumably how E1 and E2 relate,
  but I did not carry that out.
* Blocked inferences checked (`docs/proof-graph.yaml`): the only nearby entry is
  `local_finite_flat_fiber_length_plus_companion` ("local finite-flat fiber
  length plus companion intersection is not a contradiction; the cyclic
  semilocal model realizes it"). Nothing in this packet contradicts it: I claim
  an identity and a positivity refinement, not a contradiction. Route ledger
  grepped for `escape`, `Hurwitz`, `Riemann`, `Euler`, `Suzuki`, `atypical`,
  `lambda_P`; no retired mechanism matches.

**Against the literature (as recorded in `docs/literature.md` /
`docs/literature-statements.yaml`; I did not read any primary paper today).**

* *Suzuki 1974* (`docs/literature.md` line 220): bibliographic record only, no
  theorem text read anywhere in the repository. *Ha-Le 1984* is registry entry
  `HALE84-FIB`, `read: secondary`, `status: SECONDARY`, via Parusinski 1995 and
  a zbMATH review. Corollary 6.4 is therefore **conditional on an imported
  hypothesis that the repository itself marks as unread at theorem level**.
  What is imported is only: the set of values where `chi(F_c) != chi(F_gen)` is
  finite and `P` is a locally trivial fibration off that set. Mark
  "verify at theorem level".
* *Chau 2004* (`CHAU04-T1`, `read: primary-text`, `QUOTED-CHECKED`): used for
  `deg(P|_(h_i^nu)) = m'_i r`, `deg(Q|_(h_i^nu)) = m'_i s`, and hence for
  Lemma 3.2 and `nu_i(c) = m'_i r`. The registry caveat about the `deg = deg_y`
  frame applies verbatim to Theorem 6.1.
* *Le-Weber 1994* (`LEWEBER94-HYP`) and *Friedland 1999* (`FRIEDLAND99-C52`):
  genus restrictions on a hypothetical counterexample. The registry explicitly
  warns that the unqualified "genus at least two" wording fails on the
  automorphism control and that the exact primary wording is still pending.
  Nothing in this packet uses a genus bound; conversely (FIB) supplies
  `2 - 2g_C - n_inf,C = d_C - E_C` for each fibre component, which is the kind
  of relation those results constrain. **I did not check whether Le-Weber's
  genus inequality is a consequence of (FIB); that is an obvious next task and I
  am not claiming priority over it.** Given that (FIB) is elementary
  Riemann-Hurwitz plus (K2), the honest position is: **items 0.1, 0.2 and the
  case analysis of section 5 are very likely classical or folklore** (they are
  the natural first computation anyone makes with Jelonek's + Chau's structure
  theorems), and novelty is **UNRESOLVED**. Items 0.4 (the independent proof of
  E2) and 0.6 (strict cusp excess) are new *relative to this repository*;
  priority against the literature is unverified.
* *Chau 2012* (all irreducible fibres of one constant genus => coordinate):
  Corollary 6.6 gives, in the all-irreducible case, `E(c) >= mu - 1` for every
  `c`. That is weaker than Chau 2012 and does not reprove it.

## 10. First unsupported step, and what survives

Nothing in sections 2-4 has an unsupported step, granted (C1)-(C5).

The **first unsupported step** is in section 5, case (iv), and in
Conjecture 5.5: I cannot compute `d_y` at a point of a missing divisor lying
over a SINGULAR branch of `S_F` without assuming a local normal form for `pi`
at `y`. Proposition 5.4 gives `d_y >= nu l_y` unconditionally (given `Y`, `E_j`
smooth at `y`); the product bound `d_y >= nu e_j l_y` is verified in exactly one
local model and is otherwise a conjecture. Concretely, the missing input is a
classification of the finite germs `pi: (Y,y) -> (C^2,q)` with `Y` smooth,
`E_j = {z=0}` smooth, `pi(E_j)` a branch of multiplicity `nu`, and
`div(Jac pi) >= (e_j - 1) E_j`.

Second unsupported step, of a different kind: Corollary 6.4/6.5 need
`lambda_P >= 0` termwise (`chi(F_c) >= chi(F_gen)`) only for the inequality
`chi(F_gen) <= 1`; the identity `1 = chi(F_gen) + lambda_P` needs only
finiteness of the atypical set and local triviality off it, i.e. (C6). I did not
read (C6) at theorem level.

Lemmas that survive independently of both:

* Theorem 2.1 / Corollary 2.2 (FIB, FIB-gen): unconditional.
* Lemma 3.1, Theorem 3.3 (ESC), Theorem 3.3'' (degenerate line): unconditional
  modulo (C2) and (C5).
* Lemma 4.1, Theorem 4.2 (LOC), Theorem 4.3: unconditional modulo (C1)-(C3).
  These are the reusable items: `mu - n_q` is a c-independent local invariant of
  a point of `S_F`, equal both to an escape count on the source fibre and to a
  boundary length on `Y`.
* Theorem 5.1 and Lemma 5.2: conditional on (C4) only.
* Proposition 5.4: conditional on smoothness of `Y` and `E_j` at `y`.
* Corollaries 6.1-6.6: additionally conditional on (C5) and (C6).

## 11. Reproduction

```
cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
python3 -c "import sympy; print(sympy.__version__)"     # 1.14.0
python3 P-S02-escape-identity-fib.py                    # section 8.1
python3 P-S02-escape-identity-loc.py                    # section 8.2
python3 P-S02-escape-identity-split.py                  # section 8.3
```
No file in `/home/ert/proj/jc2` was read-modified, created or committed.
