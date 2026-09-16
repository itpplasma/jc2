# R11-14: complete strategy to a final proof, with every fallback

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
**This file is a PLAN, not a proof.** Nothing here is claimed as established;
every route below is stated with exactly what is already proved, exactly what is
missing, and exactly what would kill it. Read `12-constraint-sheet.md` first for
the proved inputs; this file only tells you how to use them.

## 0. The single terminal statement

Everything reduces to one sentence (`03` Cor 2.2, `07` Thm 2.4, `08` Thm 2.1):

> **(TERM)** For a polynomial Keller pair, no divisor `E` at infinity has
> `ord_E(P)>=0` and `ord_E(Q)>=0`.

(TERM) is equivalent to unrestricted JC2. All routes below are ways to prove it,
directly or through the corner machine. By `08` Theorem 2.1 one may additionally
assume the offending `E` is DICRITICAL, so
`ord_E(P)=ord_E(Q)=0`, `Gamma=Phi(E)` is a rational curve in `S_Phi`, and
`d_E=deg(Rt|_E)>=1`.

## 1. ROUTE A (primary): kill the escape divisor by Newton descent

**What it produces.** (TERM) directly, hence JC2, with no use of the corner
machine, H9 or H10.

**Proved inputs.** `05` Thm 2.1 (no MONOMIAL escape valuation; the proof runs
through `J(P,Q)(x,b_0)=0`). `08` Thm 5.1 (`kap(E)=ord_E(F_Gamma(P,Q))-1=H-R-1`),
Cor 5.2 (`1<=H-R<=mu-1`). `09` Thm 2.1 (first Newton step: `r'|j`,
`d_{r'k}=d_0+h'k`, and `sum_k c_k (a_*^{h'})^k=0`). `07` Cor 2.3 (the row system)
and Prop 4.1 (it is locally solvable, so the argument must be global).

**Exact missing lemma.**
> **(A-DESC)** Let `nu_1 <= ... <= nu_s = ord_E` be the key-polynomial tower of
> an escape valuation, `nu_1` monomial. Produce an integer invariant `I(nu_i)`
> that is (i) computable from the finite support of `P,Q`, (ii) forced to
> strictly decrease (or increase with an a-priori bound) along the tower, and
> (iii) already contradictory at `nu_1` by `05` Thm 2.1.

**Why the obvious version fails.** `09` Cor 2.3 (corrected) proves the monomial
exclusion does NOT propagate: `nu >= nu_1` only, and `nu(P)>=0` permits the
cancellation that `nu_1(P)>=0` forbids. So `I` must be something other than
"`nu_i(P)>=0`".

**Now sharpened by `15`.** Theorem 3.1 shows the enemy divisor may be taken with
`e_E = H-R >= 2` and `W_1 == 0`, so the first row of the escape system vanishes
identically. Any descent may assume this. It also gives `mu>=2` unconditionally
and `mu>=3` when a sheet survives, so the window `2 <= e_E <= mu-1` is nonempty
only for `mu>=3`: **if one can also prove `mu<=2`, JC2 follows immediately.**
That is a new, self-contained sub-target (route E of section 5).

**Concrete candidates for `I`.** (a) `deg_x` of the last key polynomial;
(b) the conductor/semigroup defect of the value semigroup `nu_i(C[x,y])`;
(c) `H_i - R_i`, which `08` Cor 5.2 pins to `[1, mu-1]` at the top of the tower
— a FINITE window the contact side does not have; (d) the number of terms of the
approximate root `A`.

**Cheap test that would kill it.** Exhibit a non-Keller pair with `J` a
non-constant polynomial and a two-key-polynomial escape valuation for which
every candidate `I` fails to decrease. That would show `I` cannot be built from
support data alone.

## 2. ROUTE B (primary fallback): kill the H9 mark `H`

**What it produces.** H9. Then H10 is still needed; but see 2c.

**Proved inputs.** `13` Thm 2.1: the contact condition is AUTOMATIC at every
`D_E>=1` dicritical, so it selects nothing and the entire content of the H9
terminal state is the mark `ord_E(y)=H>=1`. `11` Thm 3.1: the exact budget
```
sum_{ord_E(y)>0} ord_E(y) d_E = Delta_y
   := max(m deg_x Q, n deg_x P) - max(m deg_x Q(x,0), n deg_x P(x,0)),
```
so `1 <= H <= H d_{E_0} <= Delta_y`; and `11` Cor 5.2 bounds `R, R*, D` by the
corner data. `03` Thm 3.3 and `04` Thm 1.1 give the angular Davenport-Zannier
structure, which by `13` is universal and therefore excludes nothing.

**Exact missing lemma, in decreasing order of attractiveness.**

**(B1) — REFUTED IN THIS LANE, do not retry.** The attractive version was:
show `Delta_y=0` for a B-minimal counterexample, i.e.
`max(m deg_x Q(x,0), n deg_x P(x,0)) = mnU`, which by `11` Cor 3.3 would give
H9 outright. **It is false.** The GGV starting-weight mark bounds the `y`-free
row: the support obeys `rho i - j <= W` at the starting corner, so at `j=0`,
```
deg_x P(x,0) <= W/rho,      deg_x Q(x,0) <= W'/rho,
```
which is in general far below `mU` and `nU`. Concretely, on the R9-02 descended
control (`r=3,4`, marks `4i-j<=4r`, top monomials `x^{12}y^{36}` and
`x^{16}y^{48}`, so `m=3, n=4, U=4, V=12`) one gets
`deg_x P(x,0)<=3`, `deg_x Q(x,0)<=4`, hence
`Delta_y = mnU - max(m*4, n*3) = 48 - 12 = 36 > 0`.
So `Delta_y` is generically large and (B1) cannot hold. What survives is the
BOUND `1 <= H <= Delta_y` of `11` Cor 3.2 together with the explicit upper
estimate
```
Delta_y >= mnU - max(m W'/rho, n W/rho),
```
i.e. the mark is bounded but not excluded. Record: *the `y`-free row of a
standardised pair is SHORT, not full; any argument assuming it is full is
refuted by the starting-weight mark.*

**(B2)** If `Delta_y>0`, use `1<=H<=Delta_y` together with the bounded box of
`11` Cor 5.2 and the sourced row `W_{-(m+n)D}=kappa H` of `07` Cor 2.2 to run a
finite descent on `(H,R,D,E)` inside the box.

**(B3)** Use `13` Cor 2.2, `B_fin = sum_{escape}(e_E-1)d_E`, to convert H9 into a
statement about escape divisors, i.e. merge Route B into Route A.

**What kills Route B.** An example of a Keller pair (necessarily an
automorphism, since no counterexample is known) with `Delta_y>0` and a dicritical
carrying `ord_E(y)>0` would show the mark is not restrictive. `11` section 3
checks `Delta_y=0` for the automorphism fixtures tried; a systematic search over
automorphisms is a cheap falsifier.

## 3. ROUTE C (structural fallback): local finiteness of the Euler lift

**What it produces.** JC2 directly, via `02` Thm 2.2.

**Proved inputs.** `02`: `C[x,y]^{V-lf}=C[P,Q]`; `V` locally finite iff the four
inverse identities; the weight expansion `f = sum_lambda f_lambda` with
`f_lambda in C[P,Q]` honest polynomials, `deg f_lambda <= w lambda`, and every
monomial of `f_lambda` sharing the top form `x^{lambda U} y^{lambda V}`.

**Exact missing lemma.**
> **(C-FIN)** Bound the number of nonzero `y_lambda` in the weight expansion of
> the coordinate `y` at a point of `Phi^{-1}(a,b)`.

**Handle.** The expansion is a genuine Taylor expansion in the local coordinates
`(P-a,Q-b)`; its radius of convergence is governed by the branch of `Phi^{-1}`,
which fails exactly at `S_Phi`. So (C-FIN) is a quantitative form of (TERM). The
usable part is the degree/top-form constraint: all of `f_lambda`'s monomials
share one top monomial, so the top-degree parts must cancel across `lambda`, and
`sum_lambda (top coefficient of f_lambda) = 0` in a precise sense. Extracting a
finiteness statement from that cancellation is the missing step.

**What kills it.** `02` Thm 5.1 already shows the FORMAL variant at the contact
cannot terminate; any attempt that runs the expansion at the contact rather than
at a base point is dead on arrival.

## 4. ROUTE D (invariant fallback): the different and the stable lattice

**What it produces.** JC2 via R10-05 note 14 (`Diff(P,Q)=0` iff the four
identities) or note 12 (a finite full-rank `delta`-stable `C(P)[Q]`-lattice).

**Proved inputs.** `04` Thm 4.1: `Diff(P,Q)` is supported EXACTLY on the escape
divisors, and contacts carry none. `13` Cor 2.2 gives the fibre-side analogue
`B_fin = sum_{escape}(e_E-1)d_E` in closed form.

**Exact missing lemma.**
> **(D-VAN)** Prove the `P`-fibre analogue of `13` Cor 2.2, i.e. express
> `B_fin(Q|_{P=p})` as a nonnegative sum over escape divisors, then show the sum
> is empty.

**Why this is not circular.** The identity is an accounting statement, proved by
adjunction plus Riemann-Hurwitz exactly as in `13`; the vanishing is the open
part, and it is the same open part as Route A. Route D is therefore a
re-packaging, useful only if the fibre-side sum admits a positivity or
integrality obstruction that the orbit-side sum does not.

**Concrete sub-target.** `R10-05` note 12's criterion needs a finite full-rank
`delta`-stable lattice. The weight expansion of `02` Thm 6.1 produces canonical
candidate generators `y_lambda in C[P,Q]`; ask whether the span of finitely many
of them is `delta`-stable modulo the escape data.

## 5. ROUTE E (arithmetic fallback): bound `mu`

**What it produces.** JC2 if it reaches `mu=1` (`04` Thm 5.1.4).

**Proved inputs.** `03` (5): `mu = sum_{D_E>=1} D_E d_E`. `08` Cor 5.2:
`e_E<=mu-1` and `deg(Phi|_E)<=mu-1` at every escape divisor. `13` Cor 2.2:
`B_fin = sum_{escape}(e_E-1)d_E`. `11` Cor 5.2 bounds the contact integers by
the corner data.

**Exact missing lemma.**
> **(E-BND)** An upper bound for `mu` in terms of the corner data that is
> incompatible with `mu = sum D_E d_E >= 1 + (something growing)`.

**Sharpened by `15`.** `15` Cor 3.2 gives `mu>=3` (when a sheet survives), and
Lemma 1.1 gives `mu = B_fin - 2g + 2 - r_infty`, so `mu <= B_fin + 1`. Any upper
bound on the different `B_fin` of the generic `P`-fibre therefore bounds `mu`,
and `mu<=2` would finish. This is the most concrete form of Route E.

**Handle.** Every quantity in `12` section D is bounded by `(m,n,U,V)`. If `d_E`
could also be bounded below in terms of the same data at a divisor that must
exist, the identity `mu = sum D_E d_E` would pin `mu` from both sides.

**What kills it.** `mu` is not bounded by the degree in general for non-proper
maps; any bound must use the Keller condition essentially. If a candidate bound
also holds for a non-Keller map, it is wrong.

## 6. B16 (independent checkpoint)

**Proved inputs (`10`).** `P2` and `P3` of the cover system are identities; only
`u=A` and `cpoly=q` are unknowns; the sector is the single plane equation
`3(ell^2-1-4y)=8u(u-1+y u_y)` with `ell=y^3 cpoly^2/2-2u+1`; its top coefficient
is automatically `theta^2=d/3`; and the triangular elimination with pivots
`-(1/b)[6+lambda(32d-8k-24)]`, provably nonzero for every `d>=2` and both
branches, removes `u` entirely, leaving `2d+1` explicit equations in the `d-2`
free coefficients of `q`, overdetermined by `d+3`.

**Exact missing lemma.**
> **(B16-EMPTY)** Show the eliminated system in `q` alone has no solution for
> every `d>=7` and both branches.

**Fallbacks, in order.**
 (i) Use the `kappa` form: `(z^2-1)Psi=[(z^2-1)Q+2]^2-(2z)^2` with
     `Q=kappa^2` and the never-degenerate Wronskian `W(A,B)=2[zG'-(1+G)]`
     (`10` sec 4). This is the extremal-abc shape of `04` Thm 1.1 again;
     the Mason-Stothers machinery applies without a degeneracy case.
 (ii) Expression swell makes the elimination impractical for large `d` (degrees
     roughly double per step). So do not attempt it symbolically beyond small
     `d`; instead find a closed form for the eliminated system, or an invariant
     of it, from the pivot formula.
 (iii) Remember B16 is itself CONDITIONAL on `(Res_j)` for all `j>=2`, of which
     `j>=6` is unsupported. Closing the `m0=0` sector does not close B16.

## 6b. ROUTE F (new, from `17` and `18`): the Euler characteristic

**What it produces.** JC2 directly, by `18` Theorem 1.1:
`JC2 <=> chi(generic fibre of Q^m/P^n) = 0`.

**Proved inputs.** `18` Thm 1.1 (`chi = -Sigma`, `Sigma` the escape weight) and
`18` (4) (`mu = 1 + 2 Sigma - C`). `17` Thm 2.1 (the escape normal form, so the
escape divisors that make up `Sigma` are described by four rational functions on
`P^1` with one constant-bracket identity).

**Exact missing lemma.**
> **(F-SIGN)** Determine the sign of `C = sum_{atypical c}(chi(X_c)-chi_gen)`
> for the fibration `R=Q^m/P^n` on `C^2 \ Phi^{-1}(0,0)`.

**Handle and caution.** For a PROPER family the vanishing-cycle picture gives
`chi(special) >= chi(generic)`, i.e. `C>=0`, whence `mu <= 1+2 Sigma`. Our
family is NOT proper: cycles can also escape to infinity, and the standard
argument does not transfer. So `C>=0` must be proved, not assumed; a published
statement for non-proper families of affine curves is the exact external input
to look for. If `C>=0` is established, the route needs in addition
`C >= 2 Sigma` to close, which is a genuinely stronger statement.

**Why it is worth doing anyway.** `18` Thm 1.1 is the first criterion in this
lane that is a single TOPOLOGICAL invariant of one curve, computable from any
resolution, and zero exactly for automorphisms. It also explains why every
divisorial budget here has come out consistent: the different and `chi` are two
bookkeepings of the same escape weight.

## 6c. ROUTE G (NEW, and now the most promising): the pencil of submersions

**What it produces.** JC2 directly, by `18` Theorem 2d.2:
```
JC2  <=>  mu + 2g + r = 2  <=>  the generic member C_c of the pencil {Q - cP = 0}
          is isomorphic to A^1 and the pencil has a single base point.
```

**Proved inputs (all in `18`).** Every member of the pencil is SMOOTH (2d.1);
for every `c`, `f_c = Q - cP` is a polynomial SUBMERSION `C^2 -> C` and EVERY
fibre of EVERY `f_c` is smooth (2e.1); `chi(C_c) = mu - Sigma` (2d.2);
`Sigma = mu + 2g + r - 2` for irreducible `C_c`; and
`chi(generic level set of Q/P) = - sum_Gamma (deg Gamma) lambda_Gamma` (2c.2).

**Why this is the best route available.** Every earlier formulation in the
programme (corner charts, radial adapters, marked Laurent systems, residual
rows, adjoints) is internal to this repository. Route G states the terminal
target in the standard language of affine algebraic geometry: a pencil of smooth
affine plane curves, a family of polynomial submersions, and the question of
whether the generic member is the affine line. That is precisely the setting of
Abhyankar-Moh-Suzuki, of the theory of curves with one place at infinity, and of
the literature on polynomials without critical points. External theorems become
usable, and external counterexamples become falsifiers.

**Exact missing lemmas, any one of which closes it.**
> **(G1)** Some `f_c` has connected fibres and no atypical value. Then `f_c` is a
> trivial fibration, hence a variable, and `18` Corollary 2e.2 applies.
> **(G2)** A polynomial submersion `C^2 -> C` with connected fibres is a
> variable. (Literature question; if TRUE and applicable, combine with
> non-compositeness of the pencil.)
> **(G3)** The generic fibre of a polynomial submersion of `C^2` cannot have
> strictly negative Euler characteristic. By (11) this forces `Sigma <= mu - 1`
> and, with `15`, pins the pair.
> **(G4)** A pencil ALL of whose affine members are smooth has generic member
> `A^1`.

**What kills it.** A published polynomial submersion of `C^2` with connected
fibres that is NOT a variable kills (G2) and weakens (G1). A submersion whose
generic fibre has negative Euler characteristic kills (G3). Both are exactly the
kind of object the literature would record, so this route is cheaply falsifiable
— which is itself a reason to run it first.

**Caution.** Non-compositeness of the pencil `Q/P` is NOT proved in this lane.
Bertini gives irreducibility of the generic member only for a non-composite
pencil. If the pencil is composite, replace it by its primitive part and redo
the bookkeeping; `18` (12) then acquires the degree of the composition factor.

## 6d. ROUTE H (NEWEST, and the shortest): one missing line

**What it produces.** JC2 directly, by `21` Theorem 1.1 and Corollary 2.1:
```
JC2  <=>  for every Keller pair, some affine line through some point of W
          misses the non-properness set S_Phi entirely.
```

**Proved inputs.** `21` Theorem 1.1 in full (its proof is three paragraphs and
uses only: properness over the line, triviality of a covering of `C`,
Abhyankar-Moh-Suzuki once, and the submersion property twice). `08` Theorem 2.1
(every component of `S_Phi` is rational). `18` Corollary 2b.3 (the components
carrying the deficit have one place at infinity).

**Exact missing lemma.**
> **(LINE)** The non-properness set of a plane Keller map admits an affine line
> meeting it only at infinity, through a point of `W`. Equivalently: some
> component has one place at infinity whose tangent there is an AFFINE line,
> and the remaining components do not block that line.

**Why this is now the shortest route.** It is one sentence about one plane
curve, it needs no chart and no resolution, and its falsifier is explicit: the
parabola `q=p^2+1` is met by every affine line, so (LINE) is FALSE for arbitrary
curves and must use that `S_Phi` comes from a Keller map. That makes it a real
question rather than a restatement.

**How to attack (LINE).** `08` gives rationality of the components and `18`
2b.3 gives one place at infinity for the deficit-carrying ones. What is missing
is that the tangent at that place is affine rather than `L_infinity`. Since
`S_Phi` is swept by the images of the boundary divisors on which `P,Q` are
regular (`08` Lemma 1.1), the tangent direction at infinity of `Gamma` is
computable from `ord_E(x)` and `ord_E(y)` at the corresponding escape divisor
`E`, both of which this lane controls (`05`, `08`, `11`).

## 7. Order of attack, and the decision rule

0. **ROUTE H** first: one sentence about one curve, with an explicit falsifier.
0b. **ROUTE G** next: it is the only route stated in standard language, and its
   missing lemmas are literature questions that can be settled cheaply and are
   cheaply falsifiable.
1. ~~(B1)~~ REFUTED above; skip.
2. **(A-DESC)** with `I = H-R` inside the finite window `[1, mu-1]`.
3. **(B2)** inside the bounded box of `11` Cor 5.2, now that `13` has removed
   the contact condition as a selector and (B1) has removed the cheap shortcut.
4. **(C-FIN)** via the top-form cancellation across weights.
5. **(D-VAN)**, then **(E-BND)**.
6. **(F-SIGN)** the sign of `C`, and the external input for non-proper families.
7. B16 via the `kappa`/Mason-Stothers form.

**Decision rule at every step.** State the predicted outcome before computing.
If a route's missing lemma is shown to be equivalent to JC2 rather than weaker,
record that and move to the next route: an equivalence is not progress. If a
route is refuted, record the exact defeated inference in the `12` section G
style, not the subject area.

## 8. What would make any of this a final proof

A final proof must end with, and this lane must not claim without:
```
g1(P,Q)=x,  g2(P,Q)=y,  P(g1,g2)=r,  Q(g1,g2)=s,
```
each verified separately. `02` Thm 2.2 supplies exactly this from
`C[x,y]=C[P,Q]`, and `04` Thm 5.1.4 supplies it from `mu=1`. So any route above
that reaches either of those two statements is complete; no further assembly is
needed, and in particular the corner machine is not needed by Routes A, C, D, E.

## Non-claims

This file proves nothing. Every route is open. The proved inputs it cites are
AUTHOR PROOF at this lane's scope with exact checkers, and the external inputs
(R10-05, R10-06, R10-07, R9-05) retain their own recorded evidence classes.
