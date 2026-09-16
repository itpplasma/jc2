# R11-06: terminal status of the Gordian-knot lane, and controller handoff

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`,
based on `main` at `a193e0c5d630d84994d939c7e5daba4eb4915003`.
**No project status is promoted.** Every result below is AUTHOR PROOF at this
lane's scope, with an exact checker; `main`, `max` and the other two
`r11-gordian-knot-universal-20260916*` worker branches were not touched.

## 1. Honest verdict

Unrestricted JC2 is **NOT proved** by this lane. H9 and H10 remain OPEN. B16 is
**NOT proved**; `10` reformulates its `m0=0` sector and excludes no stratum. What
this lane delivers is: one new universal structure theorem with several
corollaries, two rigorously REFUTED routes (one of them the current R10-07
frontier route), one exact H9-H10 identification, and one new universal
constraint on the side of the boundary where the obstruction actually lives.

## 2. What is new and proved here

| # | Statement | File |
|---|---|---|
| 1 | `partial_P,partial_Q` are a free commuting frame; `V=mP partial_P+nQ partial_Q=B partial_x-A partial_y` satisfies `V(P)=mP`, `V(Q)=nQ`, `[V,partial_P]=-m partial_P`, `[V,partial_Q]=-n partial_Q`, `div V=m+n`; `g=<V,partial_P,partial_Q>` is a 3-dim solvable Lie algebra | `01` |
| 2 | `Zero(V)=Phi^{-1}(0,0)`, finite; every zero nondegenerate, `V` EXACTLY linear there with spectrum `(m,n)`; free target translation keeps all terminal-contact marks | `01`,`02` |
| 3 | **Darboux rigidity:** `V(f)=lambda f`, `f!=0` `=>` `lambda in S(m,n)=<m,n> subset Z_{>=0}` and `f in C[P,Q]`; no negative or gap cofactor exists | `02` |
| 4 | `C[x,y]^{V-lf}=C[P,Q]`; `V` locally finite `<=>` `C^*`-action `<=>` the four inverse identities; self-contained graded linearization (no Bialynicki-Birula needed) | `02` |
| 5 | Weight expansion `f=sum f_lambda` with `f_lambda in C[P,Q]` honest polynomials; exact decoder `K=-sum(1+lambda/c)y_lambda` | `02` |
| 6 | Terminal contact `=` dicritical divisor; exact identities `mu=sum_E D_E d_E` and `d_y+sum_zeta w_zeta(y)+sum_E ord_E(y)d_E=0` | `03` |
| 7 | **Angular rigidity:** at a contact, `h,k` are coprime and squarefree; `phi=k^m/h^n` is Belyi of degree `mnE` with passport `(m^{nE}; n^{mE}; ((m+n)E-1),1^{EK+1})` | `03` |
| 8 | **Davenport-Zannier characterisation:** the contact condition `n h'k-m h k' in C^*` `<=>` `deg(k^m-c h^n)=EK+1` `<=>` Mason-Stothers equality | `04` |
| 9 | **H9-H10 bridge:** the H9 contact Wronskian is minus the R9-05/`22` equality-order Wronskian; the H9 terminal contact IS the `d=0`, `ell=m-1` extremal DZ stratum of H10 | `04` |
| 10 | **Place separation:** contacts (`D_E>=1`) are poles of `Q` on the generic `P`-fibre and carry no different; `Diff(P,Q)` is supported exactly on the `D_E=0` escape divisors; single criterion `min(ord_E P,ord_E Q)<0` for all `E` | `04` |
| 11 | **Basin theorem:** `Phi` is injective on each basin `B_zeta` of the backward Euler flow; `C^2 \ G` is Lebesgue-null; `G=C^2 <=> mu=1 <=>` JC2 | `04` |
| 12 | Canonical class: `kap(E_zeta)=m+n-1`; `kap(E)>=-((m+n)D_E+1)` with equality `<=>` contact; `kap(E)>=0` at an escape divisor; adjunction `mu(m+n-1)+sum kap(E)d_E=2g_F-2` | `05` |
| 13 | **Monomial escape divisors are impossible** for a Keller pair; every escape divisor needs a nontrivial polynomial centre / key polynomial | `05` |
| 14 | **Unified source row:** in the radial chart at ANY boundary divisor, `J(P,Q)=kappa` is EXACTLY `W_nu(P,Q)=kappa H delta_{nu,kap(E)+1}`, one sourced row and all others homogeneous. H9 is this row at a contact (where it sits at the leading row and reproduces (T) exactly); H10/`Diff(P,Q)` is the same row at an escape divisor, sitting `kap(E)` rows above the leading row | `07` |
| 15 | `automorphism <=> kap(E)<0 for every boundary divisor <=>` the sourced row never sits above the leading row | `07` |
| 16 | **Purity, self-contained (no Jelonek citation):** a Keller nonautomorphism has a DICRITICAL escape divisor, i.e. `E` at infinity with `ord_E(P)=ord_E(Q)=0` and `Rt|_E` nonconstant, so `Phi(E)` is a rational curve | `08` |
| 17 | Weighted-degree lemma `deg(pi|_Gamma)=w_max(F_Gamma)`; sheet-loss identity `sum_E ord_E(F_Gamma(P,Q)) deg(Phi|_E)=lambda_Gamma` | `08` |
| 18 | `kap(E)=ord_E(F_Gamma(P,Q))-1=H-R-1` at an escape divisor, hence the two-sided bounds `1<=H-R<=mu-1`, `0<=kap(E)<=mu-2`, `deg(Phi|_E)<=mu-1` | `08` |
| 19 | Closed-form y-budget `d_y+sum ord_E(y) d_E=0`, `d_y=max(m deg_x Q(x,0), n deg_x P(x,0))>=m>=1` | `08` |
| 20 | **Escape-side first Newton step:** index arithmetic `r' \| j`, `d_{r'k}=d_0+h'k`, and the leading equation `sum_k c_k (a_*^{h'})^k=0` | `09` |
| 21 | `nu(f)>=nu_1(f)` for the monomial truncation `nu_1`; the monomial exclusion does NOT propagate up the key-polynomial tower (exact fixture) | `09` |
| 22 | **B16, `m0=0` sector:** `P2` and `P3` of R10-06's cover system are IDENTITIES; `L` and `V` are determined by `U` and `Cbar`; the whole sector is the single plane equation `3(ell^2-1-4y)=8u(u-1+y u_y)` in `u` and `cpoly` alone, overdetermined by `d+4` | `10` |
| 23 | The top coefficient of that single equation is exactly `theta^2=d/3`, so it is automatically satisfied and `lc(ell)` is forced, not assumed; effective overdetermination `d+3` | `10` |
| 24 | R10-06's three LEADING marks satisfy the reduction's own identity `2lc(U)=-lc(N)+lc(Cbar)^2/128` identically in `d` and on both `theta` branches: an exact cross-check between R10-06's constants and this lane's lift bookkeeping | `10` |
| 25 | **Triangular elimination for B16 `m0=0`:** the pivots are `-(1/b)[6+lambda(32d-8k-24)]`, provably nonzero for every `d>=2`, both branches and every admissible `k`; so `A` (i.e. `u`) is eliminated entirely and the sector becomes an explicit system of `2d+1` equations in the `d-2` free coefficients of `q` alone, overdetermined by `d+3` | `10` |
| 26 | **Explicit bound on the H9 mark `H`:** `sum_{ord_E(y)>0} ord_E(y) d_E = max(m deg_x Q, n deg_x P) - max(m deg_x Q(x,0), n deg_x P(x,0)) =: Delta_y >= 0`, hence `1 <= H <= H d_{E_0} <= Delta_y`; if `Delta_y=0` there is NO terminal positive contact in the coordinate `y` | `11` |
| 27 | A terminal positive contact forces the leading `x`-coefficient of `P` or `Q` (whichever realises the maximum) to VANISH at `y=0`; for all but finitely many `b_0` the line `y=b_0` carries no contact | `11` |
| 28 | **Bounded box for the whole H9 terminal state:** in the GGV standardisation, `1<=H<=mnU-m`, `R*<=mnV`, `R<=mnV`, `1<=D<=(mnV-1)/(m+n)`; every integer of the terminal interface is bounded by the corner data `(m,n,U,V)` | `11` |
| 29 | Exact `kappa`-form identities for the cover objects, including `(z^2-1)Psi=[(z^2-1)Q+2]^2-(2z)^2` and the never-degenerate Wronskian `W(A,B)=2[zG'-(1+G)]` | `10` |

| 30 | **The contact CONDITION is automatic** at every `D_E>=1` dicritical (adjunction + Riemann-Hurwitz), so it selects nothing and the whole content of the H9 terminal state is the mark `H>=1` | `13` |
| 31 | **Some escape divisor is DEEP:** `e_E = kap(E)+1 = H-R >= 2` and `W_1 == 0` there; the ramification index at a finite-value place is exactly `e_E`, so `B_fin = sum a_E(e_E-1)` | `15` |
| 32 | `mu >= 2` always, `mu >= 3` when a sheet survives; `mu <= 1 + B_fin`; and `mu <= 2 m n U V` from the Newton rectangle plus the two budgets. **`mu<=2` would close JC2** | `15`,`16` |
| 33 | Cross-lane: a sibling lane proves "no global negative Euler eigenfunction" by a different route (closed rational functions), independently confirming `02` Thm 1.1 and hence the `015` NO-GO | `16` |

| 34 | Keller `<=>` every nonzero `alpha P+beta Q` is a SUBMERSION; every member of the pencil and every one of its fibres is smooth | `18`,`19` |
| 35 | **If ANY member of the pencil `Q-cP` is a variable, the pair is an automorphism**; quoting Abhyankar-Moh-Suzuki, JC2 `<=>` some member is isomorphic to `A^1` | `19` |
| 36 | `chi(C_c)=mu-Sigma` and `Sigma=mu+2g+r-2`; `JC2 <=> mu+2g+r=2`; and at weight `(1,1)`, `JC2 <=> chi(generic level set of Q/P)=0` | `18` |
| 37 | External inputs audited with evidence classes; Brunella needs completeness (unavailable, would be circular); Bialynicki-Birula and Jelonek are proved internally instead; a recorded dimension warning endorses the `A^1`/AMS route | `20` |

## 3. What is REFUTED (do not retry)

**R1. The R10-07 `015` termination route is dead.** `015` proposed to close H9
by proving that the unique formal negative-weight correction
`Yhat=y+H_1+H_2+...` of `(V+c)Yhat=0` terminates. `02` Theorem 5.1 proves it
NEVER terminates: a terminating correction would be a nonzero polynomial with
`V`-cofactor `-c<0`, which Darboux rigidity forbids. Add to the dead-route list:
*"prove polynomial descent/termination of the terminal Euler correction"*.

**R2. Angular/passport exclusion is dead.** No proof of H9 (nor of the H10
equality branch) can proceed by showing the terminal angular data `(h,k)` does
not exist. Explicit constant-Wronskian witnesses are exhibited at `(2,3,1)`,
`(2,5,1)`, `(3,4,1)`, `(2,7,1)`, `(2,3,2)` and, with coefficients in
`Q(3^{1/3})`, at `(3,5,1)`. This independently confirms R9-05/`22` section
`144`. Add to the dead-route list: *"exclude the terminal Belyi passport"* and
*"search for angular data over Q only"* (the `(3,5,1)` witness is irrational;
a rational grid search returns a false negative, as recorded in `03` section 5).

**R5. The contact condition is not a selector.** `13` Theorem 2.1: it holds at
every `D_E>=1` dicritical of every Keller pair, automorphisms included. Do not
look for an exclusion there.

**R6. `Delta_y = 0` is false.** `14` section 2: the GGV starting-weight mark
makes the `y`-free row short (`deg_x P(x,0) <= W/rho`, far below `mU`), so the
cheap route to H9 through `11` Corollary 3.3 is closed.

**R-2. Derived objects are not unknowns (this lane's own error, twice).** Two
drafts of `10` treated `ell`, `v` (hence `L`, `V`, `M`, `N`) as independent
unknowns because R10-06's cover presentation lists them so. They are DEFINED
from `u` and `cpoly`. Consequences: `P2` and `P3` are identities, `P1` is the
only equation, and the counts published in those drafts (overdetermined by 3,
then by 5, then a positive expected dimension in a sub-case) were all wrong. The
correct count is overdetermined by `d+4`. Full record in `10` section 6.

**R-1. An incomplete premise in this lane's own B16 note, corrected.** The first
draft of `10` claimed equivalence with "the system and all its marks" while
using only R10-06's section-2 marks. R10-06 section 1 warns explicitly that the
three LEADING marks are not implied by degree, parity and endpoints. They are
now restored in `10` section 6; they change the overdetermination count from 3
to 5 and satisfy an exact consistency identity with this lane's reduction.

**R0. Peeling the polynomial centre is NOT a descent.** `09` Corollary 2.3
(corrected) withdraws an inference made in this lane's own first draft:
removing the top term of `A` does not produce another escape divisor, and the
monomial truncation `nu_1` satisfies only `nu>=nu_1`, so the monomial exclusion
of `05` Theorem 2.1 does not propagate to `nu`. Verified by an exact fixture
(`xy` versus `xy-a`). Any future descent on the escape side must run along the
key-polynomial tower, not by peeling.

**R3a. The divisorial budget on the escape side is CONSISTENT.** `08` section 4
records an attempted contradiction that fails: the affine term of the
intersection identity for `F_Gamma(P,Q)` carries the sheet-loss defect
`lambda_Gamma>=1`, and the resulting identity holds for every `mu>=2`. The
whole family of weighted Euler fields collapses to ONE scalar identity per
component of `S_Phi`, not an infinite family. Do not retry a contradiction from
that budget alone.

**R3. A purely LOCAL exclusion on the escape side is dead.** `07` Proposition
4.1 exhibits, for every `kap(E)>=0`, an explicit local solution
`P=z, Q=(kappa H/(kap+1))u^{kap+1}` of the whole escape row system. So (ESC)
cannot be closed by the local rows alone; it needs the global marks, exactly as
R9-02 showed on the contact side.

**R4. Existence of a positive contact is not by itself contradictory.** By `03`
(5), a dicritical with `D_E>=1` exists for EVERY Keller pair, automorphisms
included. Any H9 argument must use the extra marks, above all `ord_E(y)=H>=1`.

## 4. Where the obstruction actually is

`04` Theorem 4.1 and `05` Corollary 2.2 give a clean separation on the same
chart data `x=A(t)+z t^R`, `y=t^{-H}`:
```
escape divisor (carries Diff(P,Q), causes non-properness):  R <= H-1;
terminal positive contact (H9's object):        R-H=(m+n)D >= m+n.
```
The two ranges are disjoint with a gap of width `m+n`. The R10-03/R10-08 radial
routing descends into the contact range and therefore never meets an escape
divisor. **The programme is missing a second descent, on the escape side.**

## 5. Exact next executable targets, in priority order

**(ESC) — highest value, now sharpened three times.** By `08` Theorem 2.1 the
escape divisor may be taken DICRITICAL: `ord_E(P)=ord_E(Q)=0`, `Rt|_E`
nonconstant, `d_E>=1` (so the intersection identities of `03` see it). By `07`
Corollary 2.3 its constraint is an explicit finite row system. By `08`
Corollary 5.2 its chart data obeys `1<=H-R<=mu-1`. So: let `E` be a dicritical
escape divisor, `x=A(t)+z t^R`, `y=t^{-H}`, `A` nonconstant (by `05` Theorem
2.1), `1<=H-R<=mu-1`, `ord_E(P)=ord_E(Q)=0`, `J(P,Q)=kappa in C^*`. Derive a
contradiction, or a strict descent in a well-founded measure. `05` Theorem 2.1
settles the monomial case (`A` constant). The general case is the Abhyankar-Moh/key-polynomial descent on
the Newton polygon for the weight `(R*,-H)`, `R*=deg A`: the leading form of
`P` (and of `Q`) must vanish at the branch direction, forcing a next corner.
This is the exact mirror of H9 and, unlike H9, it is where `Diff(P,Q)` lives.

**(ROUTE G) — now the primary target.** By `19` Corollary 2.3, JC2 for a pair is
equivalent to: SOME member of the pencil `{Q-cP=0}` is isomorphic to `A^1`. The
ambient object is a `P^1`-family of polynomial submersions with a common base
locus. This is the only formulation in the lane stated in standard affine
geometry, it is genuinely two-dimensional (AMS fails in higher dimensions), and
its missing lemmas are literature questions that are cheaply falsifiable. See
`14` section 6c and `20` section 6.

**(MU<=2) — shortest sufficient condition.** By `16` Corollary 2.3,
`3 <= mu <= min(2mnUV, 1+B_fin)`; any proof of `mu<=2` closes JC2 outright.

**(ESC-DESC) — the concrete continuation of (ESC), now assuming `e_E>=2`.** `09` Theorem 2.1 gives the
first Newton step on the escape side. Supply a well-founded measure on escape
charts that strictly decreases at each peeling of the polynomial centre `A`
while `H>=R+1` is preserved (or fails, which also closes the case), so that the
descent terminates at `A` constant, where `05` Theorem 2.1 applies. The finite
window `1<=H-R<=mu-1` of `08` Corollary 5.2 is the handle that the contact side
does not have.

**(H-WINDOW).** All boundary regimes are now numerically confined: contact
`R-H=(m+n)D>=m+n` (`05`), escape `1<=H-R<=mu-1` (`08`), and by `11` Corollary
5.2 the explicit box `1<=H<=mnU-m`, `R<=R*<=mnV`, `1<=D<=(mnV-1)/(m+n)`. For
each corner the terminal interface is a FINITE set of integer tuples. Look for
an incompatibility among the windows together with the sourced row of `07` and
the Davenport-Zannier constraint of `04` (which ties `E` to `deg h=mE`,
`deg k=nE` and `R-H=(m+n)D`).

**(BUDGET).** Exploit the two exact budgets of `03` (5),(6) and the adjunction
identity of `05` (6) simultaneously. The unknowns are `mu`, `g_F`, the
`(D_E,d_E,kap(E),ord_E(y))` of the finitely many dicriticals, and
`sum_zeta w_zeta(y)`. All are non-negative-constrained on one side. A
contradiction from this finite linear system, if one exists, is elementary.

**(WEIGHT-EXPANSION).** Use `02` Theorem 6.1: `y=sum_lambda y_lambda` with
`y_lambda in C[P,Q]`, `deg y_lambda <= w lambda`, all monomials of `y_lambda`
sharing the top form `x^{lambda U}y^{lambda V}`. The pair is an automorphism iff
this expansion is finite. Its initial weight is exactly `ord_{E_zeta}(y)` in
identity (6). A growth or vanishing theorem for the `y_lambda` is a direct
route; note that `02` Theorem 5.1 forbids the *formal* variant of this at the
contact, so the argument must be run at the base point, where the expansion is
genuinely polynomial.

**(B16, `m0=0`).** By `10` Theorem 1.1 the whole sector is: no `N in C[s]` of
degree `2d-2` with `N(1)=5/2` and `Cbar in C[z]` of degree `2d-4` have
`U=(1/2)[1+s+(1-s)N+((s-1)^3/128)Cbar^2]` of degree `4d-2` dividing
`(1-s)N^2+2sN-s`, for any `d>=5`. Overdetermined by exactly 3. Because the
defect is only 3, no counting or degree argument can close it; the proof must
use the structure of the divisibility. The `m0 != 0` sector is untouched here.

**(B16, `m0=0`).** By `10` Corollary 2.3 the sector is the single plane equation
`3(ell^2-1-4y)=8u(u-1+y u_y)` with `ell=y^3 cpoly^2/2-2u+1`, in the two unknowns
`u` (degree `2d-1`) and `cpoly` (degree `d-2`), with four scalar marks. It is
overdetermined by `d+3` effectively (the top coefficient is automatic, and is
exactly `theta^2=d/3`). The quadratic cover adds nothing. By `10` Corollary 7.3
the whole sector eliminates down to `2d+1` explicit equations in the `d-2` free
coefficients of `q` ALONE, by a triangular solve whose pivots are given in
closed form and proved nonzero for every `d>=2` on both branches. For any fixed
`d` that elimination is a finite, Groebner-free computation; the open content is
its uniform-in-`d` emptiness. The
`kappa` identities of `10` section 4 put the pair `(A,B)=(1+z+G, 1-z+G)` into
the extremal-abc shape with a never-degenerate Wronskian, which is the concrete
continuation.

**(H10).** By `04` Theorem 4.1 the H10 residual source must be supported on the
escape divisors. Any H10 adjoint/separator built only from contact data
(`h,k`, the passport, the DZ bracket) cannot see it. R10-09's remaining
`I_1` equality-order condition is, by `04` Theorem 2.1, the same object as the
H9 contact; it should be re-derived at an escape place.

## 6. Handoff

Files, all in this directory, with per-file evidence labels:
`00-working-packet.md`, `01-global-euler-frame.md`,
`02-darboux-rigidity-and-termination-nogo.md`, `03-dicritical-identities.md`,
`04-h9-h10-bridge-davenport-zannier.md`,
`05-canonical-class-and-escape-divisor-exclusion.md`, `07-unified-source-row.md`,
`08-dicritical-escape-and-sheet-loss.md`,
`09-escape-side-first-descent-step.md`,
`10-b16-m0-zero-single-divisibility.md`,
`11-explicit-bound-on-the-h9-mark-H.md`, `12-constraint-sheet.md`,
`13-contact-condition-is-automatic.md`, `14-strategy-and-fallbacks.md`,
`15-escape-divisors-are-deep.md`, `16-cross-lane-and-degree-bound.md`, `17-escape-normal-form.md`,
`18-euler-characteristic-criterion.md`, `19-one-variable-suffices.md`,
`20-external-inputs-and-a-dimension-warning.md`, this file. **Read `14` for the route plan and `12` for the proved inputs.**
Checkers: `check_r11_euler_frame.py`, `check_r11_darboux_rigidity.py`,
`check_r11_dicritical.py`, `check_r11_dz_bridge.py`,
`check_r11_canonical_class.py`, `check_r11_unified_row.py`,
`check_r11_sheet_loss.py`, `check_r11_escape_descent.py`,
`check_r11_b16_reduction.py`, `check_r11_H_bound.py`. All PASS, all under a minute, no Groebner basis
over Q, no run over 60 seconds.

Controller actions suggested (NOT taken here, per the worker protocol):
add the refuted routes R0, R1, R2, R3 and R3a to the PLAN section 7 stop list; record
(ESC) as a live item; do not promote anything in this lane without an
independent review, in particular not Theorem 3 of `02`, on which R1 depends.

## 7. Non-claims

This lane does NOT claim: H9; H10; unrestricted JC2; B16 or any of its strata;
that the `m0=0` source fibre is empty OR nonempty; that escape divisors do
not exist; that the near-DZ passport is realizable for every `(m,n,E)` (only
for the six tuples exhibited); any statement about `d_{E_0}` beyond
`d_{E_0}>=1` (the chart covering degree is left OPEN in `03` section 4); any
promotion of R10-03/R10-08, R10-07, R10-04, R10-09 or R10-05 beyond their
recorded evidence classes.
