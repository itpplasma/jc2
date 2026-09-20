# P-S11-B0-bezout — The B0 equilibrium Bezout interface is the escape function

Author route: executor (Opus 5) for idea S11-B0-bezout, 20 September 2026.
Sources: `research/frontier-parallel-20260920/B0/22-divergence-eigenfield-fibre-structure.md`
(sections 1-4) and `.../23-equilibrium-route-handoff.md`, read at repository
HEAD `3c51e09a`. Framework: `00-framework.md` (this scratchpad).

**Status: PROVED-HERE for the identities and the dictionary; the route verdict
is PROVED-HERE as a reduction statement (no new constraint), NOT as progress on
JC2.**

## 0. Headline

1. **EXACT-COMPUTATION.** Packet 22's identities (1) `I_X = (S_x, S_y+(r+s)x) = (P,Q)`
   and (4) `det Hess(S) - (r+s) S_xy = rs mod (P,Q)` are verified exactly on the
   shear `(x, y+x^M)` for `M = 2,3,5` and on `(x+y^2, y+(x+y^2)^2)` with
   `r=2, s=3`, and on two further eigenvalue choices; they fail on every
   non-Keller control.
2. **EXACT-COMPUTATION.** The fibre-count identity
   `N = deg(S_x) deg(S_y+(r+s)x) - I_inf` is verified on all Keller controls with
   `I_inf` computed independently of `N` (homogenize, chart at infinity,
   `z`-nilpotent part of the chart algebra). It fails on the non-Keller controls,
   as it must.
3. **PROVED-HERE.** For a Keller pair `N(t) = mu - E_0(t)` exactly (not just
   `<=`), where `E_0(t)` is the total escape length over `t`; `E_0(t) = 0` iff
   `t` is not in `S_F`.
4. **PROVED-HERE (the verdict).** Bezout applied to the *raw* pair gives
   `N(t) = deg P deg Q - I_inf(P-a0, Q-b0)`, hence
   `mu = deg P deg Q - I_inf(generic t)` and
   `E_0(t) = I_inf(t) - I_inf(generic)`. Because `I_X = (P,Q)` *as ideals*, the
   eigenfield pair cuts out **the same finite scheme**, so
   `I_inf(S_x, S_y+(r+s)x) = deg(S_x)deg(S_y+(r+s)x) - deg P deg Q + I_inf(P-a0,Q-b0)`
   is a function of the raw infinity number and of degree data only. The
   equilibrium route therefore contains **exactly** the escape data of
   `(ESC)/(E1)` and adds no constraint.
5. **PROVED-HERE.** Packet 22 section 4's stated alternative -- "force a finite
   equilibrium violating (4)" -- is **vacuous**: for every Keller pair, every
   `r,s` with `rs != 0`, the equilibrium set *is* `V(P,Q)` and identity (4) holds
   at all of its points identically. No equilibrium of a Keller eigenfield can
   violate (4).
6. **What this does NOT claim.** No bound on `I_inf`, no new exclusion, no
   progress towards JC2, no refutation of any repository node. Packets 22 and 23
   are not shown to contain an error; their identities are confirmed. What is
   shown is that their remaining gap is a restatement of the escape gap.

## 1. Notation, and a warning about the letter `N`

Framework notation is used: `B = C[x,y]`, `J(P,Q)=1`, `F=(P,Q): X=A^2 -> T=A^2`,
`mu = [L:K]` the geometric degree, `S_F` the non-properness set, `m_i` the
missing weight over the component `h_i`, `d_i = mu - m_i`.

- In B0/22 and in this packet, **`N` = the number of points of the fibre
  `F^{-1}(0,0)`** (B0/22 section 1, "the target-zero fibre has N points").
- In `docs/proof-graph.yaml` (line 664, Chau 1999 Theorem C) **`N` denotes the
  geometric degree**, i.e. this packet's `mu`.

These are different integers; they coincide only when the origin is not a
non-proper value. Any transport of a B0 statement into the Chau/Euler arithmetic
nodes must rename first. This is a real hazard, not a pedantic one: the whole
content of the equilibrium route is the difference `mu - N`.

`I_inf(f,g)` denotes the total intersection multiplicity, on the line at
infinity `z=0`, of the projective closures of the affine curves `f=0`, `g=0`
(homogenized to their literal total degrees), i.e.
`I_inf(f,g) = sum over p in {z=0} of dim_C O_{P^2,p}/(f_h,g_h)`.

## 2. The eigenfield is not a hypothesis (Lemma A)

**Lemma A (PROVED-HERE).** Let `P,Q in C[x,y]` with `J(P,Q) = 1` and let
`r,s in C` be arbitrary. Put

    A := r Q_y P - s P_y Q,    B := s P_x Q - r Q_x P,    X := A d_x + B d_y.

Then `X(P) = r P`, `X(Q) = s Q`, and `div X = r + s`.

*Proof.* `X(P) = A P_x + B P_y = r P (Q_y P_x - Q_x P_y) + s Q (P_x P_y - P_y P_x)
= r P J = r P`, and symmetrically `X(Q) = s Q J = s Q`. For the divergence,
`A_x + B_y = r(Q_{xy}P + Q_y P_x) - s(P_{xy}Q + P_y Q_x)
+ s(P_{xy}Q + P_x Q_y) - r(Q_{xy}P + Q_x P_y) = (r+s) J = r+s`. QED

**Consequence.** B0's "polynomial Keller eigenpair hypotheses" `X(P)=rP, X(Q)=sQ`
are **not a hypothesis on `(P,Q)`**: they are satisfied by *every* Keller pair,
for *every* choice of `(r,s)`, by the canonical field of Lemma A. (Uniqueness:
if `X'` also satisfies both eigen-equations then `X' - X` kills `P` and `Q`, and
since `dP ^ dQ` is nowhere zero, `X' = X`.) So the eigenfield construction is a
bijective re-encoding of `(P,Q)` with two free scalars, not a restriction of the
class. This is worth stating because B0/16-B0/21 read as if an "eigenpair" were
a special sector.

**Lemma B (potential, PROVED-HERE).** With `A,B` as above and `r+s` arbitrary,
the 1-form `omega := -B dx + (A - (r+s)x) dy` is closed
(`d omega = (A_x + B_y - (r+s)) dx ^ dy = 0` by Lemma A), hence exact on `A^2`
with a polynomial primitive `S`, unique up to an additive constant:

    S_x = -B = r Q_x P - s P_x Q,    S_y = A - (r+s)x,
    so  F := S_x = r Q_x P - s P_x Q,   G := S_y + (r+s)x = A = r Q_y P - s P_y Q.

**Lemma C (identity (1), PROVED-HERE).** If `rs != 0` then
`(S_x, S_y + (r+s)x) = (A,B) = (P,Q)` as ideals of `C[x,y]`.
*Proof.* `[A;B]^T = M [P;Q]^T` with `M = [[r Q_y, -s P_y],[-r Q_x, s P_x]]` and
`det M = rs J = rs in C^*`, so `M^{-1}` has polynomial entries. QED
This is packet 20's identity; the only input is `J = 1` (a nonzero constant `J`
also works after rescaling).

**Lemma D (identity (4), PROVED-HERE).** `det Hess(S) - (r+s) S_xy - rs` lies in
`(P,Q)`. *Proof.* Exactly packet 20 section 2: differentiate the eigen-equations,
use `X(f) in (A,B) = (P,Q)` for every `f`, and `det d(P,Q) = 1`, so
`DX = d(P,Q)^{-1} diag(r,s) d(P,Q)` in `M_2(C[x,y]/(P,Q))`; take determinants and
substitute `DX = [[r+s+S_xy, S_yy],[-S_xx, -S_xy]]`. QED

**Corollary D' (PROVED-HERE): packet 22 section 4's second alternative is
vacuous.** By Lemma C the equilibrium set of `X` is exactly `V(P,Q)`, and by
Lemma D identity (4) holds at *every* point of it, as an identity forced by
`J=1` alone. Hence no Keller pair can produce "a finite equilibrium violating
(4)". The only remaining content of the route is the *cardinality* `N`.

## 3. Exact verification of identities (1) and (4)

Script: `P-S11-B0-bezout-identities.py`. Command (exact):

    cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    python3 P-S11-B0-bezout-identities.py > P-S11-B0-bezout-identities.out

sympy 1.14.0, exact arithmetic over `QQ`, ideal membership by lex Groebner
reduction in both directions. Full output is 193 lines in
`P-S11-B0-bezout-identities.out`; the following excerpts are verbatim
(truncated: only the header and verdict lines of each block are reproduced, the
intermediate `A`, `B`, `S` lines are in the `.out` file).

### 3.1 Positive controls (Keller, `J = 1`)

    POS shear (x, y+x^2)   r = 2  s = 3
      J(P,Q) = 1 ;  A = 2*x ;  B = -x**2 + 3*y ;  div X = 5
      S = x**3/3 - 3*x*y
      F = S_x        = x**2 - 3*y
      G = S_y+(r+s)x = 2*x
      IDENTITY (1)  (S_x, S_y+(r+s)x) == (P,Q) ?  True
      det Hess(S)-(r+s)S_xy = 6
      IDENTITY (4)  det Hess - (r+s)S_xy - 6 in (P,Q) ?  True

    POS shear (x, y+x^3):  S = 3*x**4/4 - 3*x*y,  det Hess - 5 S_xy = 6,  (1) True, (4) True
    POS shear (x, y+x^5):  S = 7*x**6/6 - 3*x*y,  det Hess - 5 S_xy = 6,  (1) True, (4) True

    POS automorphism (x+y^2, y+(x+y^2)^2)   r = 2  s = 3
      J(P,Q) = 1
      A = 2*x**2*y + 4*x*y**3 + 2*x + 2*y**5 - 4*y**2
      B = -x**2 - 2*x*y**2 - y**4 + 3*y
      X(P)-rP = 0 ;  X(Q)-sQ = 0 ;  div X = 5
      S = x**3/3 + x**2*y**2 + x*y**4 - 3*x*y + y**6/3 - 4*y**3/3
      F = S_x        = x**2 + 2*x*y**2 + y**4 - 3*y
      G = S_y+(r+s)x = 2*x**2*y + 4*x*y**3 + 2*x + 2*y**5 - 4*y**2
      IDENTITY (1)  (S_x, S_y+(r+s)x) == (P,Q) ?  True
      det Hess(S)-(r+s)S_xy = 4*x**3 + 12*x**2*y**2 + 12*x*y**4 - 12*x*y + 4*y**6 - 12*y**3 + 6
      IDENTITY (4)  det Hess - (r+s)S_xy - 6 in (P,Q) ?  True

By hand, the last polynomial is `4 P^3 - 12 y P + 6`, exhibiting the membership
explicitly (`P = x+y^2`). Two further eigenvalue choices on the same pair:

    POS automorphism, (r,s)=(1,1): S = x**3/3+x**2*y**2+x*y**4-x*y+y**6/3-y**3/3,
      (1) True ; det Hess - 2 S_xy - 1 in (P,Q) ? True
    POS automorphism, (r,s)=(1,2) [resonant, r*deg Q = s*deg P]:
      A = x - 3*y**2, B = 2*y, S = -2*x*y - y**3, F = -2*y, G = x - 3*y**2,
      (1) True ; det Hess - 3 S_xy - 2 in (P,Q) ? True

The `(1,2)` line is the resonant case of Lemma E below: the degrees of `F,G`
collapse from `(4,5)` to `(1,2)`.

### 3.2 Negative controls (`J` not a nonzero constant) -- all fail, as required

    NEG (x, y^2), J=2y:          X(P)-rP = 4*x*y-2*x != 0 ; div X = 10*y ;
                                 NO POLYNOMIAL POTENTIAL S ; (A,B)==(P,Q)? False
    NEG F_2=(x, x y^2+y), J=1+2xy: X(P)-rP = 4*x**2*y != 0 ; div X = 10*x*y+5 ;
                                 NO POLYNOMIAL POTENTIAL S ; (A,B)==(P,Q)? True
    NEG P=H^3,Q=H^5 (H=x+y), J=0: X(P)-rP = -2*(x+y)**3 != 0 ; div X = 0 ;
                                 NO POLYNOMIAL POTENTIAL S ; (A,B)==(P,Q)? False

The middle line is instructive: for `F_2` the ideal equality survives by
accident (both ideals are the maximal ideal at the origin) while the
eigen-equations and the potential both fail. Ideal equality alone is therefore
not a detector of the Keller hypothesis.

### 3.3 Mutation controls

    MUT automorphism, S -> S + x^3 : IDENTITY (1) False  (good)
                                     IDENTITY (4) True   (see remark)
    MUT automorphism, rs -> 5      : IDENTITY (4) False  (good)
    MUT shear M=3, S -> S + y^3    : IDENTITY (1) False  (good)
                                     IDENTITY (4) True   (see remark)

**Remark (honest weakness of the test).** On every control available here
`mu = 1` and `(P,Q) = (x,y)`, so identity (4) degenerates to a *single scalar
equation at one point*. The `S -> S+x^3` and `S -> S+y^3` mutations do not move
that scalar, so (4) survives them. Identity (4) is therefore only weakly tested
by the available controls; only the `rs -> 5` mutation discriminates. This is a
limitation of the control set (no Keller pair with `mu > 1` is known -- that is
JC2), not of the identity, which is proved in Lemma D.

## 4. `N = mu - E_0` exactly (answer to the first question)

**Theorem 1 (PROVED-HERE, modulo the classical inputs listed in the framework
section 1).** Let `(P,Q)` be a Keller pair, `mu = [L:K]`, `t in T = A^2`. Let
`pi: Y = Spec Cbar -> T` be the finite Zariski extension, `X = A^2` open in `Y`.
Define the **escape length over `t`**

    E_0(t) := sum over y in pi^{-1}(t) \ X  of  dim_C O_{Y_t, y}    ( >= 0 ).

Then

    N(t) := |F^{-1}(t)| = mu - E_0(t).                                     (T1)

Moreover `E_0(t) = 0` iff `t` is not in `S_F`; and if `t` is a generic point of a
component `h_i` then `E_0(t) = m_i`, so `N(t) = d_i`.

*Proof.* (i) *`pi` is finite flat of degree `mu`.* `A = C[P,Q]` is a polynomial
ring, hence regular of dimension 2. `Cbar` is the integral closure of `A` in `L`,
hence a finite `A`-module and a normal domain of dimension 2; a normal Noetherian
domain of dimension 2 is Cohen-Macaulay (Serre `S2` plus `dim = 2`). Localizing
at a maximal ideal of `A`, `Cbar` has depth 2 over the regular local ring
`A_m` of dimension 2, so by Auslander-Buchsbaum `pd_{A_m} Cbar_m = 2 - 2 = 0`,
i.e. `Cbar_m` is free. Hence `Cbar` is locally free of rank `mu = [L:K]`.

(ii) *Fibre length.* Flatness gives `dim_C (Cbar ox_A k(t)) = mu` for every
closed point `t`, i.e. the scheme fibre `Y_t` has total length `mu`.

(iii) *Points inside `X` are simple.* `X -> Y` is an open immersion (Zariski) and
`F = pi|_X` is etale because `J(P,Q) = 1`; so for `y in X cap pi^{-1}(t)`,
`O_{Y_t,y} = C`, of length 1. Splitting the length of `Y_t` into the part inside
`X` and the part outside gives `mu = N(t) + E_0(t)`, which is (T1).

(iv) `Y \ X = union E_j` is a union of curves mapping finitely onto the
components `h_j` of `S_F` (framework section 1). If `t` is not in `S_F` then
`pi^{-1}(t)` misses every `E_j`, so `E_0(t) = 0`; if `t` is in `S_F` then at
least one `E_j` lies over it and `E_0(t) >= 1`.

(v) At a generic point `t` of `h_i` the contribution of `E_j` (with `pi(E_j)=h_i`)
to the fibre length is `e_j f_j`: `E_j -> h_i` is finite of degree `f_j`, so there
are `f_j` points of `E_j` over `t`, and at each the transverse ramification index
of `pi` is `e_j`. Summing, `E_0(t) = sum_{j over i} e_j f_j = m_i`. QED

**Consequences (PROVED-HERE).**

- `N(t) = mu` for every `t` outside `S_F`; `N(t) <= mu - 1` for every `t` in
  `S_F`. So the inequality `N <= mu - E_0` asked about in the task is in fact an
  **equality**, and it is the *definition* of the passport's fibre-count entry
  `n_p = mu - E_0(p)`.
- `N(0,0) = 1` iff either `mu = 1` (automorphism, `S_F` empty, one sheet total),
  or the origin lies on `S_F` and `E_0(0,0) = mu - 1`: **all but one sheet
  escapes over the origin**. This is exactly the sentence the task asks to
  isolate, and it is what packet 20's retracted "unique equilibrium" claim
  silently assumed.
- By `(E2)` (framework section 1, `INDEPENDENT-PASS with scope`),
  `sum_i m_i <= mu - 1`, so at a *generic* point of any component
  `E_0 <= mu - 1` and `N >= 1`. At *special* points of `S_F` nothing in this
  packet excludes `E_0 = mu`, i.e. `N(t) = 0` (an isolated point missing from the
  image). I do not claim surjectivity of a Keller map here. What is provable in
  two lines is that the complement of the image contains **no curve**: if `Z` is
  a curve in `T \ F(X)` with equation `g`, then `1/g` pulls back to a regular
  function on `A^2`, so `g(P,Q)` is a unit, i.e. a nonzero constant -- impossible
  for nonconstant `g` and dominant `F`. Hence `T \ F(X)` is finite.

**Relation to `(ESC)`.** `(ESC)` works with the escape along a *line* `P = c`:
`mu = chi(F_c) + E(c)` with `E(c) = sum_i m_i nu_i(c)`. The point-wise escape of
(T1) refines it: for `c` such that the line `P=c` meets `S_F` only in generic
points of components,

    E(c) = sum over q in S_F cap {P=c} of E_0(q),

so `(ESC)` is the sum of (T1) over a pencil. (T1) is therefore *inside*
`(ESC)`'s bookkeeping, not beside it.

## 5. The Bezout dictionary: what `I_inf` must equal

**Theorem 2 (PROVED-HERE; classical in substance, see section 8).** Let `(P,Q)`
be Keller, `a = deg P`, `b = deg Q`, and `t = (a0,b0)` any target point. Then
`P - a0` and `Q - b0` have no common factor (a common factor `h` would divide
`J = 1`), so projective Bezout applies to their closures, and since `F` is etale
every point of `F^{-1}(t)` is a transverse (multiplicity-one) intersection.
Hence

    N(t) = a b - I_inf(P - a0, Q - b0).                                    (T2)

Since `a, b` do not depend on `t`, and `N(t) = mu` for generic `t` by Theorem 1,

    mu = a b - I_inf(generic t),                                           (T2a)
    E_0(t) = I_inf(t) - I_inf(generic t).                                  (T2b)

**Theorem 3 (PROVED-HERE): the eigenfield Bezout count carries no extra
information.** Fix `r,s` with `rs != 0`, let `S^t` be the potential of the
eigenfield of the *shifted* pair `(P-a0, Q-b0)`, and
`F^t = S^t_x`, `G^t = S^t_y + (r+s)x`, `d_F = deg F^t`, `d_G = deg G^t`. By
Lemma C, `(F^t, G^t) = (P-a0, Q-b0)` **as ideals**, so the two pairs cut out the
same finite reduced scheme of `N(t)` points, and Bezout gives

    N(t) = d_F d_G - I_inf(F^t, G^t),                                      (T3)

which is packet 22's equation (5). Combining (T2) and (T3),

    I_inf(F^t, G^t) = d_F d_G - a b + I_inf(P - a0, Q - b0).               (T3a)

So the infinity intersection number of the canonical field's equations is
determined by the raw one plus degree data. In the same notation, what
`I_inf(F^t,G^t)` "must equal in terms of the passport" is

    I_inf(F^0, G^0) = d_F d_G - mu + E_0(0,0)
                    = d_F d_G - N(0,0),
    and at a generic point of the component h_i:  d_F d_G - mu + m_i,
    and at a generic target:                      d_F d_G - mu.

**Corollary (the verdict, PROVED-HERE).** Any upper bound
`I_inf(F^0,G^0) <= d_F d_G - 1` is, by (T3), *equivalent* to `N(0,0) >= 1`, and
the bound `I_inf(F^0,G^0) = d_F d_G - 1` is *equivalent* to `N(0,0) = 1`, i.e. to
`E_0(0,0) = mu - 1`. Translating the target, the statement "`N(t) = 1` for all
`t`" is injectivity of `F`, which by Ax / Bialynicki-Birula-Rosenlicht is
"`F` is an automorphism", i.e. JC2 for the pair. Since `(P-a0, Q-b0)` is again a
Keller pair with the same top forms, proving "`N(0,0) = 1` for every Keller pair"
*is* proving JC2. The equilibrium route's target statement therefore fails the
framework's admissibility filter 4(a): its conclusion is equivalent to JC2 for
the pair, and the identity it supplies (T3) is a reparametrization of (T2),
which is a reparametrization of the escape function `E_0` already carried by
`(ESC)/(E1)`.

**What would not be a restatement:** a bound on `E_0` that is *not* obtained by
first computing `N`. Equivalently, a bound on `I_inf(P-a0,Q-b0)` obtained from
the branch structure of the curves at infinity -- which is exactly the
Newton/Puiseux passport already worked in B0/13-B0/19 -- and *independent of*
the fibre count. Nothing in packets 22-23 supplies such an input; section 4 of
packet 22 correctly says so ("Equation (5) is NOT yet such a constraint; it is a
source-faithful interface"). This packet strengthens that sentence to: equation
(5) *cannot* become such a constraint, because it is an identity equivalent to
the raw Bezout identity for `(P-a0,Q-b0)`, whose deficiency is by definition the
escape count.

## 6. Exact verification of the Bezout identities

Script: `P-S11-B0-bezout-infinity.py`. `I_inf` is computed **independently of
`N`**: a generic affine change of `(x,y)` moves all infinity intersection points
off `[1:0:0]`, the curves are homogenized to their literal degrees and restricted
to the chart `y=1` with coordinates `(u,z)`; the chart algebra
`Aq = QQ[u,z]/(f,g)` is checked finite-dimensional by a grevlex Groebner basis,
the matrix `M_z` of multiplication by `z` is built on the monomial basis, and
`I_inf = dim ker(M_z^{dim Aq})` (the part of `Aq` supported on `{z=0}`).
`N` is computed as `dim_C C[x,y]/(P-a0,Q-b0)` (equal to the number of points
because the fibre is reduced for a Keller pair).

Command (exact):

    cd /tmp/claude-1000/-home-ert-proj-jc2/0466a1d3-54e7-4ee4-9ce9-043f3321fdf2/scratchpad/unblock
    python3 P-S11-B0-bezout-infinity.py > P-S11-B0-bezout-infinity.out

Full output is 115 lines in `P-S11-B0-bezout-infinity.out`; reproduced verbatim
below in full for the Keller cases and abridged for the controls.

    POS shear (x, y+x^3) [automorphism, mu=1]  r,s = 2 3
      t = (0,0):
        dim C[x,y]/(P-a,Q-b) = 1
        eigenfield pair: deg S_x = 3, deg(S_y+(r+s)x) = 1, product = 3
        I_inf(S_x, S_y+(r+s)x) = 2  [chart dim 2]
        CHECK  deg*deg - I_inf = 1   vs  N = 1   -> OK
        raw pair: deg P = 1, deg Q = 3, product = 3 ; I_inf(P-a,Q-b) = 2
        CHECK  degP*degQ - I_inf = 1  vs N = 1  -> OK
      t = (1/2,3):   same numbers, both CHECKs OK

    POS automorphism (x+y^2, y+(x+y^2)^2) [mu=1]  r,s = 2 3
      t = (0,0):
        dim C[x,y]/(P-a,Q-b) = 1
        eigenfield pair: deg S_x = 4, deg(S_y+(r+s)x) = 5, product = 20
        I_inf(S_x, S_y+(r+s)x) = 19  [chart dim 19]
        CHECK  deg*deg - I_inf = 1   vs  N = 1   -> OK
        raw pair: deg P = 2, deg Q = 4, product = 8 ; I_inf(P-a,Q-b) = 7
        CHECK  degP*degQ - I_inf = 1  vs N = 1  -> OK
      t = (2,-1/3):  same numbers, both CHECKs OK

    POS automorphism, resonant (r,s)=(1,2)
      t = (0,0):    deg S_x = 1, deg(S_y+3x) = 2, product = 2, I_inf = 1, CHECK OK
      t = (2,-1/3): deg S_x = 2, deg(S_y+3x) = 3, product = 6, I_inf = 5, CHECK OK
      raw pair at both t: product 8, I_inf = 7, CHECK OK

This confirms the task's third item. For the shear `(x, y+x^M)` at `M = 3` the
eigenfield pair is `S_x = 3x^3-3y`, `S_y+5x = 2x`, with `deg F deg G = 3` and
`I_inf = 2`, so `N = 1`. By hand for general `M >= 2` and
`r=2,s=3`: `S = ((2M-3)/(M+1)) x^{M+1} - 3xy`, `F = S_x = (2M-3)x^M - 3y`,
`G = 2x`; in the chart `y=1` at the only infinity point `[0:1:0]` one gets
`I = dim C[[z]]/(z^{M-1}) = M-1`, and `M*1 - (M-1) = 1 = N`.

**Warning found by the resonant line.** At `(r,s)=(1,2)` the degrees `d_F,d_G`
**change with the target point** (`(1,2)` at `t=0`, `(2,3)` at generic `t`).
So the naive statement "`d_F d_G` is a target-invariant, therefore `I_inf`
tracks `E_0`" is FALSE in the resonant case `r deg Q = s deg P`; only the raw
form (T2) has target-independent degrees. Any use of (T3) must exclude
resonance or recompute degrees per target. This is an exact counter-observation
to a step one would otherwise take for granted.

### 6.1 Escape control: the jump of `I_inf` equals the escape (EXACT-COMPUTATION)

No Keller pair with `mu > 1` exists to test on (that is JC2), so the escape
half of Theorem 1/2 is tested on the framework's non-Keller quasi-finite control
`F_2 = (x, x y^2 + y)`, `J = 1 + 2xy`, `mu = 2`, non-proper exactly over the line
`x = 0` (one of the two `y`-roots runs to infinity as `x -> 0`). All fibres used
below are reduced, so (T2) applies verbatim (it needs reducedness, not
etaleness). Verbatim output:

    CTRL non-Keller quasi-finite F_2=(x, x y^2+y), mu=2, escape over x=0
      t = (0,0):    dim C[x,y]/(P-a,Q-b) = 1 ; raw: product = 3, I_inf = 2, CHECK OK
      t = (0,5):    dim C[x,y]/(P-a,Q-b) = 1 ; raw: product = 3, I_inf = 2, CHECK OK
      t = (1,1):    dim C[x,y]/(P-a,Q-b) = 2 ; raw: product = 3, I_inf = 1, CHECK OK
      t = (3/7,2):  dim C[x,y]/(P-a,Q-b) = 2 ; raw: product = 3, I_inf = 1, CHECK OK

Reading (T2a)/(T2b) off these four lines: `mu = 3 - 1 = 2`; over the non-proper
line, `E_0 = I_inf(t) - I_inf(generic) = 2 - 1 = 1`, and `N = mu - E_0 = 1`.
This is a positive control for (T2a), (T2b) and Theorem 1 in a case where the
escape is real.

The same block also gives the required **negative control for the eigenfield
form (T3)**: `F_2` is not Keller, so Lemma C fails, and the eigenfield Bezout
identity must break. It does:

      t = (0,5):   eigenfield product = 9, I_inf = 7, 9-7 = 2 vs N = 1 -> FAIL
      t = (1,1):   eigenfield product = 9, I_inf = 5, 9-5 = 4 vs N = 2 -> FAIL
      t = (3/7,2): eigenfield product = 9, I_inf = 5, 9-5 = 4 vs N = 2 -> FAIL
      (t = (0,0) passes by the same accident as in 3.2: both ideals are m_0)

while the raw identity (T2) keeps passing. Exactly the expected pattern: (T2) is
insensitive to the Keller hypothesis (it needs only reduced fibres), (T3) is the
one that consumes `J = 1`.

### 6.2 Reducedness control (EXACT-COMPUTATION)

    CTRL non-etale (x, y^2)
      t = (0,0):  dim C[x,y]/(P,Q) = 2 ; raw: product = 2, I_inf = 0, CHECK OK
      t = (1,4):  dim C[x,y]/(P,Q) = 2 ; raw: product = 2, I_inf = 0, CHECK OK

At `t=(0,0)` the fibre is the single point `(0,0)` with multiplicity 2: Bezout
returns the *length* 2, not the *number of points* 1. So (T2) computes `N` only
when the fibre is reduced; for a Keller pair that is automatic (etale), but the
identity may not be transported to ramified situations. (The reported
`I_inf = None [common component in the chart]` line for the eigenfield pair at
`t=(0,0)` is a genuine degeneracy of that non-Keller eigenfield, not a tool
failure; the raw-pair value `I_inf = 0` is correct.)

## 7. Leading forms of the eigenfield pair (Lemma E)

Packet 22 section 4 warns that "the leading forms of `S_x` and `S_y+Cx` inherit a
common monomial factor from the northeast corner `M^ell`". The exact form of
that statement is:

**Lemma E (PROVED-HERE, verified).** Suppose the top forms of `P,Q` are
`p = c1 h^{ka}`, `q = c2 h^{kb}` for a form `h` of degree `d` with
`a = d ka`, `b = d kb` (this is the classical consequence of `J(p,q) = 0`, which
holds for any Keller pair with `a + b > 2`; see section 8). Then the degree
`a+b-1` parts of `F = S_x` and `G = S_y + (r+s)x` are

    F_{a+b-1} = c1 c2 (r kb - s ka) h^{ka+kb-1} h_x,
    G_{a+b-1} = c1 c2 (r kb - s ka) h^{ka+kb-1} h_y.

In particular: (i) both vanish iff `r b = s a` (**resonance**), in which case
`d_F, d_G < a+b-1` and, as section 6 shows, the degrees are no longer
target-invariant; (ii) off resonance, `h^{ka+kb-1}` divides both leading forms,
so the two curves meet the line at infinity only at the zeros of `h` and
`I_inf(F,G)` is forced to be large -- the correct version of packet 22's
warning.

*Proof.* `F = r Q_x P - s P_x Q`, top part
`= r c2 kb h^{kb-1} h_x c1 h^{ka} - s c1 ka h^{ka-1} h_x c2 h^{kb}`; collect.
Same for `G` with `h_y`. QED

Script: `P-S11-B0-bezout-topform.py`, command

    python3 P-S11-B0-bezout-topform.py > P-S11-B0-bezout-topform.out

Verbatim output (23 lines, complete):

    sympy 1.14.0
    T1 h = x^2+x*y+y^2, P ~ h, Q ~ h^2  (a=2,b=4,d=2)
      h = x**2 + x*y + y**2  deg h = 2  a = 2  b = 4  ka = 1  kb = 2
      F_top - predicted = 0
      G_top - predicted = 0
      resonance r*b = s*a  =>  both predicted top parts vanish: True
      gcd(F_top,G_top) divisible by h^(ka+kb-1)?  True
    T2 h = y (so h_x = 0), P ~ h^2, Q ~ h^4  [the automorphism control shape]
      h = y  deg h = 1  a = 2  b = 4  ka = 2  kb = 4
      F_top - predicted = 0
      G_top - predicted = 0
      resonance r*b = s*a  =>  both predicted top parts vanish: True
      gcd(F_top,G_top) divisible by h^(ka+kb-1)?  top parts vanish
    T3 h = x, P ~ h, Q ~ h^3  [the shear control shape]
      h = x  deg h = 1  a = 1  b = 3  ka = 1  kb = 3
      F_top - predicted = 3*c2*r*x**2*y
      G_top - predicted = -c2*s*x**3
      resonance r*b = s*a  =>  both predicted top parts vanish: True
      gcd(F_top,G_top) divisible by h^(ka+kb-1)?  False
    T4 h = x^3 - y^3 + x*y^2, P ~ h^2, Q ~ h^3 (a=6,b=9,d=3)
      h = x**3 + x*y**2 - y**3  deg h = 3  a = 6  b = 9  ka = 2  kb = 3
      F_top - predicted = 0
      G_top - predicted = 0
      resonance r*b = s*a  =>  both predicted top parts vanish: True
      gcd(F_top,G_top) divisible by h^(ka+kb-1)?  True

**T3 is a malformed instance, not a counterexample** (mutation control that did
its job): there I set `P = c1 x + y`, whose top form is `c1 x + y`, *not*
`c1 h^{ka} = c1 x`. The lemma's hypothesis is violated, and the prediction
correctly fails. T1, T2, T4 (including a genuinely two-variable `h` of degree 3)
confirm the lemma. An earlier version of the script used `gcd(a,b)` in place of
`deg h` and produced nonzero residuals in T1/T4; that was a scripting error,
found and fixed, and is recorded here because it is exactly the kind of index
slip the lemma invites.

## 8. Literature comparison and novelty

- **(T2a) `mu = deg P deg Q - I_inf` is classical, not new.** It is the standard
  "geometric degree = Bezout number minus intersection at infinity" statement for
  a dominant plane polynomial map with reduced generic fibre. It is the same
  quantity that `docs/literature-statements.yaml` line 653-654 records as Chau's
  `deg_geo = mu` being estimated via the Newton polytope ("a sharper estimate for
  the geometric degree of a Jacobian pair"). **Verify at theorem level** before
  any citation: I did not open Chau 2021 or Jelonek in this round; my claim is
  only that the identity proved here is elementary and standard-looking, so
  novelty should be treated as unresolved and most likely negative.
- **(T1) `N(t) = mu - E_0(t)`** is the scheme-theoretic form of the framework's
  own passport entry `n_p = mu - (escaping weight)`; the only thing added is the
  flatness argument (normal surface + Auslander-Buchsbaum) that makes the fibre
  length exactly `mu` at *every* point, including special ones. I did not find a
  repository node stating the flatness of `pi` explicitly; if there is none, that
  half-page is the reusable piece.
- **Lemma A** (every Keller pair carries the eigenfield for every `r,s`) is a
  two-line computation. B0/16-B0/23 are phrased as if "polynomial Keller
  eigenpair" were a hypothesis; it is not. This does not invalidate anything in
  those packets but it removes any sense in which the eigenfield sector is
  special.
- **Route ledger / blocked inferences check (grep run).** `docs/route-ledger.md`
  and `docs/proof-graph.yaml` were grepped for `bezout|infinity|equilibrium|
  geometric degree`. Nothing in `blocked_inferences` names this route. The
  closest recorded warnings are entirely consistent with this packet's verdict:
  "any use of infinity must produce a new relation rather than repeat the known
  pole correction"; "A bare Bezout relation ... remains only an immersion
  statement"; and the `R25` retirement "Chau polynomial parametrizations, a
  common point at infinity, projective Bezout, and the target conductor formula
  alone do not exclude another component through the node". The present packet
  is the same phenomenon one level up: projective Bezout alone re-encodes, it
  does not exclude.

## 9. First unsupported step, and what survives

**There is no failed proof attempt to report in sections 2-7**: Lemmas A-E and
Theorems 1-3 are complete. The unsupported step is in the *route*, and I state
it precisely:

> **First unsupported step of the B0 equilibrium route (packet 22 section 4, and
> packet 23 "New first gap").** "Use the complete RNS edge/row equations to
> control the local intersection multiplicities at infinity of `S_x = 0`,
> `S_y + (r+s)x = 0` strongly enough to force either a bad finite equilibrium or
> failure of the determinant class in the finite fibre algebra."
> The second alternative is vacuous by Corollary D'. The first alternative, by
> Theorem 3, is equivalent to bounding `I_inf(P - a0, Q - b0)`, i.e. to bounding
> the escape length `E_0` -- the missing implication of `(ESC)/(E1)` itself. No
> step of the route converts face/edge data into such a bound, and none is
> proposed; the RNS edge equations constrain the *leading forms*, and Lemma E
> shows the leading forms of `F,G` are `c h^{ka+kb-1} (h_x, h_y)` up to a scalar,
> i.e. they determine only the *set* of infinity points (the zeros of `h`), not
> the local intersection multiplicities there, which depend on the full Puiseux
> expansions.

**What survives and is reusable**

1. Lemma A + Lemma B + Lemma C + Lemma D (packet 20/22's identities, now with
   exact verification and with the hypothesis-free statement of Lemma A).
2. Corollary D': the determinant class can never be violated by a Keller
   equilibrium. Anyone continuing B0 should delete that branch of the plan.
3. Theorem 1 (`N = mu - E_0` with flat fibre length `mu`), which is a clean
   passport lemma independent of this route.
4. Theorem 2 / (T2a) / (T2b): `mu = ab - I_inf(generic)` and
   `E_0(t) = I_inf(t) - I_inf(generic)`. This is the *useful* direction of the
   route: it makes the escape count of the passport computable as an infinity
   intersection number of the raw pair, with the raw (target-independent)
   degrees `a, b`, and without the eigenfield. If anyone wants to work at
   infinity, this is the object to work with, not `(S_x, S_y+(r+s)x)`.
5. Lemma E, including the resonance dichotomy `r b = s a` and the exact
   observation (section 6, `(r,s)=(1,2)` line) that in the resonant case the
   eigenfield degrees are not target-invariant.

## 10. Direct answers to the task's questions

- *Are the identities (1) and (4) correct?* Yes. Proved (Lemmas C, D) and
  verified exactly on the shear and on `(x+y^2, y+(x+y^2)^2)` with `r=2,s=3`
  (section 3), with negative and mutation controls.
- *Does `N = deg(S_x) deg(S_y+(r+s)x) - I_inf` hold with `I_inf` computed
  exactly?* Yes on every Keller control, with `I_inf` computed independently by
  homogenization and the `z`-nilpotent part of the chart algebra (section 6); it
  fails on the non-Keller controls, as it must.
- *Is `N` constrained by the passport beyond `N <= mu - E_0`?* The relation is an
  **equality**, `N = mu - E_0`, so there is nothing "beyond" it: `N` is a
  passport entry (`n_p` at the point `t`), fully determined by the escape data.
  The only extra constraints available are the ones the passport already imposes
  on `E_0` (e.g. `(E2)`: `sum_i m_i <= mu - 1`, giving `N >= 1` at generic points
  of `S_F`).
- *For a Keller pair, `N = mu - E_0` if the origin lies on `S_F`, `N = mu`
  otherwise?* Proved (Theorem 1), with `E_0 = 0` exactly when the origin is off
  `S_F`, so the two cases are the single formula `N = mu - E_0(0,0)`.
- *Is the equilibrium route exactly "the origin is a non-proper value with all
  but one sheet escaping"?* Yes: `N = 1` with `mu > 1` is precisely
  `0 in S_F` and `E_0(0,0) = mu - 1`.
- *What must `I_inf` equal in terms of the passport?*
  `I_inf(S_x, S_y+(r+s)x) = d_F d_G - mu + E_0(0,0)`; for the raw pair
  `I_inf(P,Q) = deg P deg Q - mu + E_0(0,0)`; at a generic point of `h_i`,
  replace `E_0` by `m_i`; at a generic target, `E_0 = 0`.
- *Does the route add a constraint not already in `(ESC)/(E1)`?* **No.**
  Theorems 2-3 show the route's only non-vacuous content is the value of
  `E_0(0,0)`, i.e. the point-wise escape count, which `(ESC)` already sums over
  pencils and `(E1)` already sums over special points. The route is a detector
  (an exact re-encoding), not a mechanism, in the framework's sense; and its
  stated target (`N = 1` for all Keller pairs) is equivalent to JC2, so it fails
  filter 4(a).

## 11. Controls run (summary)

| control | kind | result |
|---|---|---|
| shear `(x,y+x^M)`, `M=2,3,5`, `r=2,s=3` | positive | (1) True, (4) True, `N = d_F d_G - I_inf` OK |
| `(x+y^2, y+(x+y^2)^2)`, `r=2,s=3` | positive | (1) True, (4) True, `20 - 19 = 1` OK |
| same, `(r,s)=(1,1)` and `(1,2)` | positive | (1),(4) True; resonant degree collapse found |
| `(x,y^2)`, `J=2y` | negative | eigen-equations fail, no potential, `(A,B) != (P,Q)` |
| `(x, xy^2+y)`, `J=1+2xy` | negative for (T3) | eigenfield Bezout FAILs at 3 of 4 targets |
| `(x, xy^2+y)` | positive for (T1),(T2) | `mu=2`, `E_0 = I_inf(0,b) - I_inf(gen) = 1`, `N=1` |
| `P=H^3,Q=H^5`, `J=0` | negative | eigen-equations fail, `div X = 0` |
| `(x,y^2)` at `t=(0,0)` | reducedness | Bezout returns length 2, not point count 1 |
| `S -> S+x^3`, `S -> S+y^3` | mutation | (1) False; (4) survives (weak test, explained) |
| `rs -> 5` | mutation | (4) False |
| Lemma E with `h = x` and a bad "lower" term | mutation | prediction fails, hypothesis violated |

## 12. Files

- packet: `P-S11-B0-bezout.md` (this file)
- `P-S11-B0-bezout-identities.py` / `.out` (193 lines)
- `P-S11-B0-bezout-infinity.py` / `.out` (115 lines)
- `P-S11-B0-bezout-topform.py` / `.out` (23 lines)

No repository file was read for writing, none was modified, nothing was
committed. sympy 1.14.0, Python 3, exact rational arithmetic throughout.
