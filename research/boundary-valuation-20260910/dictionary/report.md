# The two-line chart / normalization-boundary dictionary, and its verdict

10 September 2026. Executes the SETUP question of
`research/boundary-valuation-20260910/SETUP.md`. Author work, independent
review pending. **The route is REFUTED, cleanly and for all admissible
parameters.** No progress on unrestricted JC2 is claimed. Nothing here is a
counterexample and nothing here proves JC2.

Status marks used on every numbered statement: **PROVED HERE** (complete
argument given in this file), **COMPUTED** (verified by the scripts in
`scripts/`, over the exact ranges recorded in `evidence.json`), **QUOTED**
(taken from a repository document or the literature, with its own status),
**CONJECTURAL** (not established).

## 0. Data and conventions

`P,Q in C[x,y]`, `[P,Q]=P_x Q_y-P_y Q_x=c in C*`. Two-line sector normal form:

    0<alpha<beta, gcd(alpha,beta)=1 (so beta>=2), p,q>=1, p does not divide q
    and q does not divide p ("nondividing"); ell := beta-alpha >= 1;
    n := beta p, m := beta q.

    Supp(P) = {(alpha p, beta p)}  u  S_P,  S_P subset [0,alpha p-1] x [0,beta p-1]
    Supp(Q) = {(alpha q, beta q)}  u  S_Q,  S_Q subset [0,alpha q-1] x [0,beta q-1]

with corner coefficient 1 (rectangle theorem + aligned leading rows
`[y^(beta p)]P=x^(alpha p)`, `[x^(alpha p)]P=y^(beta p)`, and likewise for Q).
QUOTED: `research/two-line-compatibility-20260910/zero-weight-boundary.md`
Section 1; `research/pole-local-resonance-20260910/boundary-and-ramification.md`
Section 1. Both are author-proof, review pending.

Chart (QUOTED, same document Section 2):

    x = z^beta,  h = z^alpha,  k(z) = [y^(n-1)]P(z^beta,y)/(n h^(n-1)),
    t = h y + k,  A(z,t) = P(x,y),  B(z,t) = Q(x,y).
    (4)  [A,B]_(z,t) = c*beta*z^(beta-alpha-1).
    (5)  A(zeta z, zeta^alpha t) = A(z,t) = same for B,  zeta^beta = 1;
         k(zeta z) = zeta^alpha k(z).

`X = Spec A` is the full normalization of `C[P,Q]` in `C(x,y)`, `pi:X->Y=A^2`,
`mu=[C(x,y):C(P,Q)]`, `U=A^2` the open source, `Z=X\U` with components `Z_j`,
data `e_j,f_j,k_j(t),ell_j(t),b_j(t)` as in `docs/normalization-boundary-budget.md`.

**Centre criterion (QUOTED, `research/residual-escape-globalization-20260910/bridge.md`
Section 4; re-proved in one line here).** A rank-one valuation `v` of `C(x,y)`
trivial on `C` has a centre on `X` iff `v(P)>=0` and `v(Q)>=0` (valuation rings
are integrally closed, so they then contain the whole integral closure `A`);
the centre lies on the removed boundary `Z` iff in addition `v(x)<0` or
`v(y)<0`. Call such a `v` *dicritical* below.

---

## 1. Part 1 — the dicritical places at infinity

**Lemma D0 (PROVED HERE).** For a divisorial `v` at infinity that is dicritical
with image curve `D_j`, one has

        ord_v(dx ^ dy) = e_j - 1 >= 0,       i.e.  e_j = 1 + ord_v(dx ^ dy).

*Proof.* `dP ^ dQ = c dx ^ dy`. Realise `v = ord_E` on a smooth model `W` with
local coordinates `(u,w)`, `E={u=0}`, at a generic point of `E`. Since `v` is
dicritical, `P,Q` are regular there and `E` dominates the curve `D_j`. Pick
target local coordinates `(g,h)` at the generic point of `D_j` with `g` a local
equation of `D_j`; `(g,h)` is an analytic coordinate change of `(P,Q)` there, so
`ord_E(dP^dQ)=ord_E(dg^dh)` after multiplying by a unit. By definition of the
divisorial index and of `E->Z_j` being birational (QUOTED, BUDGET Section 3),
`g(P,Q)=u^(e_j) * unit`, while `h(P,Q)=h_0(w)+u(...)` with `h_0'(w)!=0` for
generic `w` (this is `k_j=1` generically). Then
`d(u^(e_j) eps) ^ dh(P,Q)` has `u`-order exactly `e_j-1`. QED

For the monomial valuation with `v(x)=a, v(y)=b` one has `ord_v(dx^dy)=a+b-1`
(PROVED HERE, standard toric computation; the case `(1,1)` is the ordinary
blowup). So a monomial dicritical needs `a+b>=1`.

**Lemma D1 (PROVED HERE; uses the ALIGNED ROWS).** Every dicritical `v`
satisfies `v(x)*v(y) < 0`.

*Proof.* `v` is at infinity, so `min(v(x),v(y))<0`. Write
`P=sum_j d_j(x) y^j` with `d_(beta p)=x^(alpha p)` and `deg d_j<=alpha p-1` for
`j<beta p` (first aligned row), and `P=sum_i c_i(y)x^i` with
`c_(alpha p)=y^(beta p)` and `deg c_i<=beta p-1` for `i<alpha p` (second row).
Three cases.
(i) `v(x)=-r<0, v(y)=0`: `v(d_j y^j) >= -r(alpha p-1) > -r*alpha p =
v(x^(alpha p) y^(beta p))`, so the corner term is the *unique* minimiser and
`v(P) = -r*alpha p < 0`.
(ii) `v(x)=0, v(y)=-s<0`: symmetric with the second row, `v(P)=-s*beta p<0`.
(iii) `v(x)=-r<0, v(y)=-s<0`: over the whole rectangle `-ri-sj` is uniquely
minimised at `(alpha p,beta p)`, so `v(P)=-(r*alpha p+s*beta p)<0`.
In all three cases `v(P)<0`, so `v` is not dicritical. QED
COMPUTED corroboration: `scripts/monomial_exclusion.py`, exhaustive over 1344
weights on 8 parameter tuples, zero failures.

**Theorem A (PROVED HERE; uses KELLER).** No monomial valuation of `C(x,y)` in
the coordinates `(x,y)` is dicritical.

*Proof.* By D1 only `a*b<0` survives. Say `v=v_(a,b)` with `a<0<b`. A monomial
valuation takes the exact minimum over the support, so `v(P)>=0` forces
`ai+bj>=0` for every `(i,j) in Supp(P)`; taking `j=0` forces `i=0`, i.e.
`P(x,0)` is constant; likewise `Q(x,0)`. Then `P_x(x,0)=Q_x(x,0)=0`, so
`[P,Q](x,0)=0!=c`. Contradiction. The case `b<0<a` gives `P(0,y),Q(0,y)`
constant and `[P,Q](0,y)=0`. QED
COMPUTED corroboration: `scripts/monomial_exclusion.py`, 77350 exhaustive
weight/support pairs, zero failures.

**Consequence (PROVED HERE).** *Every* dicritical place of this sector is a
NON-monomial (infinitely near) place with `v(x)*v(y)<0` and
`ord_v(dx^dy)>=0`. In particular the whole toric boundary of every toric
compactification of the source lies in `D_infty` (`P` or `Q` has a pole there).

**Non-claim.** A *complete list* of dicritical places is **not** determined by
the normal form (CONJECTURAL that one exists at this level of data): the
conditions above are necessary, and the set of non-monomial places satisfying
them is infinite, cut down only by the actual interior coefficients `p_ij,q_ij`,
which the normal form leaves free. What the normal form *does* decide
completely is the two chart ends, Part 2. Since `p,q` are nondividing the map
is not an automorphism (Jung--van der Kulk applied to
`deg P=(alpha+beta)p`, `deg Q=(alpha+beta)q`), so `mu>=2` and at least one
dicritical place exists (QUOTED, BUDGET item 5); it is simply not one of the
two the chart supplies.

---

## 2. Part 2 — exactly which valuations the two chart ends are

**Lemma C (PROVED HERE, COMPUTED in `scripts/chart_forms.py` check C3).**
Put `kappa(x) := ([y^(beta p -1)]P)(x) / (beta p * x^(alpha p))`. Then
`kappa in C[x,x^(-1)]`, every exponent of `kappa` is `<= -1`, and in the chart

        y + kappa(x) = t * z^(-alpha),        x = z^beta.

Consequently `k(z)` has NO regular part at `z=0`: its `z`-exponents are
`beta i - alpha(beta p-1)` for `i<=alpha p-1`, all negative, with maximum
`alpha-beta = -ell`. So either `k=0` identically, or `k` has a pole at `z=0`
and a zero of order `>= ell` at `z=infinity`.

**Proposition E (PROVED HERE).** Set `Y := y + kappa(x)`, so `C(x,y)=C(x,Y)`.
Both chart ends are *monomial* valuations in the coordinates `(x,Y)`:

    z -> infinity :  v_inf = monomial valuation with  v(x) = -beta, v(Y) = +alpha;
    z -> 0        :  v_0   = monomial valuation with  v(x) = +beta, v(Y) = -alpha.

Both are normalized divisorial valuations of `C(x,y)` (value group `Z`: they
take the values `beta` and `-alpha` with `gcd(alpha,beta)=1`). Moreover

* `v_inf` is *also* the monomial valuation `(-beta,+alpha)` in the original
  coordinates `(x,y)`, because `v_inf(kappa) >= beta > alpha = v_inf(Y)` makes
  the substitution `y=Y-kappa(x)` a value-preserving unipotent change;
* `v_0` is monomial in `(x,y)` **iff** `k=0`; otherwise `v_0(y) = -(nu+alpha)`
  where `nu>0` is the pole order of `k` at `z=0`, and `v_0` is the divisorial
  valuation of the branch at infinity `y = -kappa(x) + t x^(-alpha/beta)`.

*Proof.* Substitute `x=z^beta, Y=t z^(-alpha)`: a monomial `x^i Y^j` becomes
`z^(beta i - alpha j) t^j`, and two distinct monomials give distinct
`(z-exponent, t-exponent)` pairs, so for transcendental (= generic) `t` no
cancellation occurs and the order in `z` is exactly `min(beta i - alpha j)`
resp. its negative at `z=infinity`. Lemma C identifies `Y` with `t z^(-alpha)`.
QED

**Corollary (PROVED HERE).** *The two ends are two DIFFERENT valuations*
(`v_inf(x)=-beta<0<beta=v_0(x)`). The "same component" failure mode of
SETUP Section 3 is **not** what happens.

**The `beta:1` warning of the task is real (PROVED HERE).** The deck group
`mu_beta` acts on the chart by `(z,t) -> (zeta z, zeta^alpha t)`; on the
divisor `{z=0}` this is `t -> zeta^alpha t`, *faithful* because
`gcd(alpha,beta)=1`. Hence a chart end is a `beta`-fold cover of the
corresponding divisor of the source model, whose coordinate is
`tau = t^beta`. Any degree read off in `t` is `beta` times too large. (This is
consistent with `A(0,t),B(0,t) in C[t^beta]`, which follows from (5).)

**Theorem N (PROVED HERE; COMPUTED in `scripts/end_obstruction.py`).**
*Neither* chart end is dicritical. For both `v_0` and `v_inf`,
`min(v(P),v(Q)) < 0`. Equivalently, neither end has a centre on `X`; both lie
in `D_infty`.

*Proof.* By (5) every monomial `z^r t^s` of `A` or of `B` satisfies
`r + alpha s = 0 (mod beta)`. Dicriticality of the end `z->0` is exactly
`v_0(P)>=0` and `v_0(Q)>=0`, i.e. `ord_(z=0)A >= 0` and `ord_(z=0)B >= 0` for
transcendental `t`, i.e. every such `r` is `>= 0`. Now read off the coefficient
of `z^(beta-alpha-1) t^0` in `A_z B_t - A_t B_z`. A contributing pair is either
`(r,s)` from `A` and `(r',s')` from `B` with `r>=1, s'>=1, r+r'=beta-alpha,
s+s'=1`, forcing `s=0, s'=1`; then `beta | r` and `r>=1` give `r>=beta`, while
`r' = -alpha (mod beta)` and `r'>=0` give `r'>=beta-alpha`, so
`r+r' >= 2beta-alpha > beta-alpha`. Or it is the mirrored pair with `s>=1`,
`r'>=1`, which gives the same bound. So that coefficient is `0`. But (4) says
it equals `c*beta != 0`. Contradiction.
For `z->infinity` set `zhat=1/z`; regularity means every `zhat`-exponent
`R=-r>=0`, (4) becomes `c*beta*zhat^(alpha-beta+1)`, and the same enumeration
with `R+R' = alpha-beta+2 <= 1`, `R>=1` or `R'>=1`, has no solution. QED

COMPUTED: `scripts/end_obstruction.py` enumerates all contributing
`(r,s,r',s')` for all 32 coprime pairs `1<=alpha<beta<=11`; the set is empty
under either sign restriction at every pair, and non-empty with no sign
restriction (so the obstruction is regularity, not a character parity
accident). Zero failures.

**Second, independent proof for `z->infinity` (PROVED HERE, COMPUTED check C1/C4).**
In the chart, `dx ^ dy = beta z^(beta-alpha-1) dz ^ dt` for *any* `k`. Hence
`ord_(z=0)(dx^dy) = ell-1 >= 0` and `ord_(z=inf)(dx^dy) = alpha-beta-1 < 0`.
By Lemma D0 a dicritical `z->infinity` end would have
`e = 1 + (alpha-beta-1) = -(beta-alpha) < 0`, impossible.

**Second proof for `z->0` (PROVED HERE, modulo QUOTED Theorem QS).** Suppose
`z->0` were dicritical. Then `A,B` are regular at `z=0`, the chart map extends
over `(0,0)`, is `mu_beta`-invariant, quasi-finite and of degree `beta` onto
`X` near the image point; by normality of `X` and Zariski's main theorem the
germ of `X` there is exactly the cyclic quotient `(1/beta)(1,alpha)` — singular,
since `beta>=2` and the action is free off the origin. So the local
uniformizing group order is `n=beta`, the boundary curve is `E'={z=0}` (i.e.
`u=z, v=t`), the character is `q=alpha`, and Lemma D0 gives `e=beta-alpha`.
Theorem QS then demands `1<n<e`, i.e. `beta<beta-alpha`, which is false for
every admissible parameter, while its two companion conditions `gcd(n,e)=1` and
`q = -e (mod n)` hold identically. COMPUTED: `scripts/qs_crosscheck.py`,
131 admissible `(alpha,beta)`, character and coprimality hold in 131/131, the
bound fails in 131/131. (This second proof is the same Jacobian-coefficient
mechanism as the first, specialised through QS; it is a consistency check on QS,
not a logically independent route.)

### The dictionary, in one table

| chart object | valuation of `C(x,y)` | `ord(dx^dy)` | would-be `e` | on the boundary of `X`? |
|---|---|---|---|---|
| `z -> infinity`, generic `t` | monomial `(-beta,+alpha)` in `(x,y)` | `alpha-beta-1 < 0` | `-(beta-alpha) < 0` | **NO**, ever (Thm N; Lemma D0) |
| `z -> 0`, generic `t`, `k=0` | monomial `(+beta,-alpha)` in `(x,y)` | `beta-alpha-1` | `beta-alpha` | **NO**, ever (Thm N; also Thm A) |
| `z -> 0`, generic `t`, `k!=0` | monomial `(+beta,-alpha)` in `(x, y+kappa(x))` | `beta-alpha-1` | `beta-alpha` | **NO**, ever (Thm N) |
| the divisor itself | `beta`-fold quotient of `{z=0}`, coordinate `tau=t^beta` | -- | -- | -- |

---

## 3. Part 3 — the BUDGET contribution, and `mu`

**Actual contribution (PROVED HERE).** By Theorem N the two chart ends
contribute **exactly `0`** to `mu = 1 + sum_j e_j f_j + sum_(j,t) b_j(t)`. They
are not among the `Z_j`.

**The counterfactual contribution, recorded because it is what the route
wanted (PROVED HERE conditionally on the — false — hypothesis that `z->0` is
dicritical).** In that case
`e_0 = 1 + ord(dx^dy) = beta - alpha = ell` (Lemma D0 + the chart 2-form);
`Z_0 = A^1` with coordinate `tau=t^beta`; `pi|Z_0 : tau -> (Atilde(tau),Btilde(tau))`
with `deg_tau Atilde = p`, `deg_tau Btilde = q` (because `A(0,t)` is monic of
`t`-degree `beta p` and lies in `C[t^beta]`); and by Luroth
`f_0 = [C(tau):C(Atilde,Btilde)]` divides `gcd(p,q)`, so `f_0 = 1` whenever
`gcd(p,q)=1`. The contribution would have been `ell*f_0 + sum_t b_0(t)`, with
`ell*f_0 <= (beta-alpha)*gcd(p,q)`. `k_0(t), ell_0(t), b_0(t)` are **not**
determined by the normal form.

**Bounds on `mu` (PROVED HERE for the lower bound and the axis correction;
COMPUTED for the sharpened upper bound).**

* Generic fibres avoid the coordinate axes: `P(0,y)=a, Q(0,y)=b` is two
  equations in one unknown, so for generic `(a,b)` there is no solution with
  `x=0`, and symmetrically for `y=0`. Hence `mu = #{(x,y) in (C*)^2 : P=a,Q=b}`
  for generic `(a,b)`, and Bernstein/BKK applies with no correction term.
* `MV([0,alpha p]x[0,beta p], [0,alpha q]x[0,beta q]) = 2 alpha beta p q`
  (COMPUTED, `scripts/mixed_volume.py`, 80 admissible tuples, matches the value
  stated in the task), so `mu <= 2 alpha beta p q`.
* The aligned rows shrink the polytope to
  `T_p = conv{(0,0),(alpha p-1,0),(alpha p,beta p),(0,beta p-1)}` (the constant
  term is present after subtracting a generic `a`). COMPUTED over the same 80
  tuples:

        MV(T_p, T_q) = 2 alpha beta p q - (alpha+beta) * min(p,q),

  hence `mu <= 2 alpha beta p q - (alpha+beta) min(p,q)`. This is COMPUTED on
  the stated range, **not** proved in general.
* Lower bound: `p,q` nondividing excludes automorphisms (Jung--van der Kulk), so
  `mu>=2`; BUDGET item 5 forces some `e_j>=2`, so `mu >= 3`.

**`mu` is obtained only as bounds `3 <= mu <= 2 alpha beta p q - (alpha+beta)min(p,q)`,
never exactly.** The field-degree route does not close either: the chart gives
`[C(z,t):C(x,y)] = beta` and `[C(z,t):C(z,A)] = beta p`, but `C(A,B)` is not
comparable to `C(z)` inside `C(z,t)` without extra input, and the bridge's
Section 1 explicitly warns that the coefficient cover, the source root cover and
the Keller extension are three different covers with different bases.

---

## 4. Part 4 — the contradiction tests

Because the chart contributes nothing to the boundary, every test below is
applied to the *counterfactual* data of Section 3, and is reported as such.

| control | prediction on the counterfactual `Z_0` | outcome |
|---|---|---|
| **BUDGET** `mu = 1 + sum e_j f_j + sum b` | `mu >= 1 + (beta-alpha) f_0` | **satisfied**: `1+(beta-alpha) <= 1+beta < 2 alpha beta p q - (alpha+beta)min(p,q)` for every admissible tuple (COMPUTED over the 80 tuples). No contradiction. |
| **QS** (`A^1` components, `<=1` cyclic quotient point, `1<n<e`, `gcd(n,e)=1`, `q=-e mod n`) | `Z_0=A^1` (`tau`-line) OK; the germ at `tau=0` is `(1/beta)(1,alpha)`, so `n=beta`, `e=beta-alpha`, `q=alpha` | **VIOLATED**: `n=beta > e-1`. This is exactly Theorem N's obstruction. It refutes the hypothesis that `z->0` is dicritical; it does **not** refute the Keller pair. |
| **SR** (`e=2 => f=1,k=1,ell=m+1,b=m-1`) | applies iff `beta=alpha+2` | vacuous once Theorem N holds; no contradiction was available from it |
| **ZC** (`b=0` iff selected image branch smooth) | would relate `b_0(t)` to the singularities of `tau -> (Atilde,Btilde)` | not decidable from the normal form; no contradiction |
| **UR** (`e=1 => f=1, b=0`, etale) | applies iff `beta=alpha+1`; then `f_0=1` and the whole contribution is `1` | no contradiction; note it *would* force a second, chart-invisible component with `e>=2` |
| **HS** (some generic inertia with `2 <= supp <= mu/2`) | inertia at `D_0` has support `e_0 f_0 = (beta-alpha) f_0` | HS asks for *some* component; the chart supplies at most one, so HS is untestable here. No contradiction. |
| **Mordell-Weil** `rank Pic^0 = N + n_inf - nu_P - 1 >= 0` | needs `N, n_inf, nu_P` for the generic fibre | none of the three is supplied by the chart data; not tested |

**No contradiction with the existence of a plane Keller counterexample is
obtained, for any admissible `(alpha,beta,p,q)`.** The only contradiction found
is internal to the route: the assumption that a chart end is a boundary place.

---

## 5. Verdict

The route of SETUP is **refuted**, in a way SETUP did not list among its three
honest failure modes. SETUP Section 1 is correct that both chart ends are
places at infinity of the original source `A^2`; it is *not* correct that they
are therefore boundary places of the finite normalization `X`. Being at
infinity of the source is `v(x)<0` or `v(y)<0`; being on `Z` additionally needs
`v(P)>=0` and `v(Q)>=0`, which the leading form `x^alpha y^beta` staying finite
does not give, because `P` is not its leading form. Theorem N shows the extra
condition FAILS at both ends, always. So there is no dictionary entry to
compare with BUDGET.

Positively, three reusable facts came out:

1. `e_j = 1 + ord_(Z_j)(dx ^ dy)` for every boundary component — a cheap
   screen: any candidate place with `ord(dx^dy)<0` is in `D_infty`.
2. In this sector no monomial place at infinity is dicritical, and every
   dicritical place has `v(x)v(y)<0`. Every boundary component of `X` is an
   infinitely-near place invisible to the toric picture.
3. The chart end is a `beta`-fold cover of its divisor; the honest divisor
   coordinate is `tau=t^beta`, and the boundary parametrisation degrees are
   `(p,q)`, not `(beta p, beta q)`.

## 6. First gap

The first gap is the one that kills the route: **the repository has no producer
that exhibits any dicritical place of the two-line sector.** The normal form
localises `P` and `Q` at the corner direction `(alpha,beta)`; the boundary of
`X` lives at non-monomial places whose Puiseux data is carried entirely by the
interior coefficients `p_ij,q_ij`, which the rectangle and aligned-row theorems
deliberately leave free. Until some producer pins down at least one such place —
its first Puiseux exponent and `ord(dx^dy)` — BUDGET/QS/SR/ZC/UR/HS cannot be
fed anything from this chart.

## 7. Explicit non-claims

* No proof or disproof of JC2, and no new excluded JC2 sector.
* No complete list of dicritical places; only necessary conditions.
* `mu` is not computed exactly; the sharpened bound
  `2 alpha beta p q-(alpha+beta)min(p,q)` is COMPUTED on the recorded range only.
* Theorem N assumes the chart of `boundary-and-ramification.md` Section 2, i.e.
  equations (3),(4),(5), which are QUOTED author-proof and unreviewed. It uses
  only the *one-sided* aligned row `[y^(beta p)]P = x^(alpha p)`; Lemma D1 uses
  both rows, which the sector supplies only when `alpha,beta>1`, or when
  `gcd(p,q)=1`.
* The QS cross-check inherits QS's author-proof, review-pending status, and its
  quoted Orevkov / Mumford / Grauert-Remmert adapters. The primary proof of
  Theorem N does not depend on QS.
* No historical novelty, no formal verification, no independent review.
* Nothing was committed to git; no file outside
  `research/boundary-valuation-20260910/dictionary/` was written.
