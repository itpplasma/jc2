# Genus-drop calibration controls

Evidence status: **EXACT-COMPUTATION-SCOPED**. Base revision: `300393d4`
(origin/main, 22 Sep 2026). Worker directory:
`research/coord-20260922/genus-drop-controls/`. Not integrated into
`docs/proof-graph.yaml` / `PLAN.md` (coordinator's job). Scripts in this
directory (`check_case*.sage`) reproduce every number below; run with
`sage <script>.sage`. All claims marked "standard fact" are elementary
algebra checked inline in the scripts (parity of `deg_x f` for `y^2=f(x)`
irreducibility, discriminant of a depressed cubic), not literature imports.

Two independent methods used throughout: (A) hand Newton-Puiseux /
explicit-parametrization analysis of branches (finite or at infinity), and
(B) Singular's `genus()` on the projective closure plus `primdecGTZ`
component counts and `jacob`-based singular-locus computation, run via
Sage's Singular interface. All Euler characteristics use
`chi(C)=1, chi(C*)=0, chi(pt)=1, chi(P^1)=2`, i.e. topological (real) chi,
so that the fibration formula `chi(C^2)=1 = chi(F_gen)*(1-|Atyp|) +
sum_{Atyp} chi(F_c)` is the Suzuki-type check.

## Summary table

| # | u (mate v) | generic (g, punctures) | atypical c | mechanism | fibre at c: components / (g,p) | genus drop? |
|---|---|---|---|---|---|---|
| 1 | Broughton `x+x^2 y` | (0, 2) — fibre ≅ C* | c=0 only | infinity only (no finite crit pt) | `{x=0}` (g0,1p) ⊔ `{xy=-1}` (g0,2p), disjoint | No (only reducibility/puncture jump) |
| 2 | `x^3y^2-2x^2y+2x` | (0, 3), irreducible quintic closure | c=0 only | infinity only (no finite crit pt); infinity sing. present for EVERY c | `{x=0}` (g0,1p) ⊔ `{xy=1+i}` (g0,2p) ⊔ `{xy=1-i}` (g0,2p) | No (reducibility jump only; genus stays 0) |
| 3 | `y^2-x^3` on `y≠0` (v=x) | (1, 4) elliptic minus 3 finite pts minus ∞ | c=0 only | **finite** cusp of `y²=x³` sitting exactly on excised locus y=0 | irreducible, (g,p)=(0,2): cusp-preimage + ∞ | **Yes, 1→0**, via finite (not-at-∞) singularity |
| 5 | `y^2-x^3-x`, all fibres irreducible | (1,1) elliptic | c=±2i/(3√3) (roots of `27c²+4=0`) | **finite** node (double root of `x³+x+c`); NOT a submersion | irreducible, (g,p)=(0,1): node, one place at ∞ unchanged | **Yes, 1→0**, via node, no puncture-count or reducibility change |
| 6 | (8,12) control | n/a — not a map C²→C | — | curve, not a pencil | see note below | n/a |
| 4 | Pinchuk component P | not computed | — | — | **skipped, see below** | — |

Full derivations follow.

## 1. Broughton `u = x + x^2 y`

`u_x=2xy+1, u_y=x^2`: critical ideal `(2xy+1,x^2)` has dimension −1
(empty) — genuine submersion, no finite critical value.

For every `c`: `x≠0 ⟺ y=(c-x)/x^2` is a bijective regular map
`A^1\{0} → {u=c}` with inverse the projection to `x` (valid for all `c`,
including `c=0` restricted to the branch `x≠0`, but at `c=0` the point
`x=0` is *also* on the fibre, unlike `c≠0`). Hence for `c≠0` the affine
fibre is isomorphic to `C^*`: compact genus 0, 2 punctures
(`x→0`, `x→∞`), `chi=0`.

At `c=0`: `x(1+xy)=0` splits into `{x=0}` (full line `A^1_y`, disjoint
from `{1+xy=0}` since the two loci don't meet) and `{xy=-1}≅C^*`.
`chi(F_0) = chi(A^1)+chi(C^*) = 1+0 = 1`.

Suzuki check: `1 = 0*(1-1) + 1 = 1`. ✓.  No genus drop (both pieces stay
genus 0); this is a pure **puncture/reducibility** jump, the textbook
minimal example, used here as the calibration baseline.

## 2. Submersion `u = x*(xy-1)^2+x = x^3y^2-2x^2y+2x`

`u_x=3x^2y^2-4xy+2, u_y=2x^3y-2x^2`: critical ideal has dimension −1 —
again a genuine submersion (verified by `check_case2_submersion.sage`).

Projective closure `X^3Y^2-2X^2YZ^2+2XZ^4-cZ^5=0`. Line-at-infinity
intersection `Z=0 ⟹ X^3Y^2=0`, i.e. `[0:1:0]` (mult 3) and `[1:0:0]`
(mult 2), **independent of c**. Jacobian radical of the projective ideal
is exactly `(z, xy)` for both `c=1` and `c=0` — the same two points are
singular for *every* value of `c`, so infinity contributes no atypical
value by itself.

Method A (Puiseux at `[1:0:0]`, chart `X=1`): `F=Y^2-2YZ^2+2Z^4-cZ^5`.
Ansatz `Y=aZ^2+…` gives leading balance `a^2-2a+2=0 ⟹ a=1±i`: two
distinct unibranch solutions ⇒ **ordinary node**, ⇒ 2 punctures,
independent of `c` (the `c`-term is one order too high to affect the
leading balance).
At `[0:1:0]` (chart `Y=1`): `F=X^3-2X^2Z^2+2XZ^4-cZ^5`; leading balance
`X^3∼cZ^5` (Puiseux pair (3,5), gcd=1) ⇒ **unibranch** singularity ⇒ 1
puncture, for any `c≠0`.

Method B (Singular): `genus(I)=0` for `c=1,-3` on the projective ideal
(`check_case2c_genus.sage`); `primdecGTZ` confirms `f-c` irreducible over
`Q` for `c=1` (`check_case2d_irred.sage`).

So for `c≠0`: irreducible quintic, geometric genus 0, punctures
`2+1=3`, `chi=2-0-3=-1`.

At `c=0`: `x(x^2y^2-2xy+2)=0`; the quadratic-in-`xy` factor splits over
`C` as `(xy-(1+i))(xy-(1-i))` — **three** disjoint components: `{x=0}`
(g0,1p), `{xy=1+i}` (g0,2p), `{xy=1-i}` (g0,2p). `chi(F_0)=1+0+0=1`.

Suzuki check: `1 = (-1)*(1-1) + 1 = 1`. ✓ — self-consistent, confirming
genus 0/3 punctures for the generic fibre without needing to trust
Singular's `genus()` on the extension-free ideal alone.

Note the qualitative contrast with case 1: here the infinity
singularities (`node` + `(3,5)`-cusp) are **present at every fibre**, not
created at `c=0`; the atypical value comes entirely from the affine
polynomial `x^2y^2-2xy+2` **factoring** at `c=0` (its two roots in `xy`
collide only in the sense of the fibre splitting, not the genus of any
piece changing) — again a **reducibility**, not a genus, drop.

## 3. Punctured elliptic control `u=y^2-x^3`, `v=x` on `C[x,y,y^-1]`

(From `research/autonomous-20260922/connection-kaliman-restart/compact-intermediate-extension/proof.md`
section 6.3.) Surface `S = C_x × C_y^*` (`y≠0`).

`grad u=(-3x^2,2y)`: the only zero is `(0,0)`, which has `y=0` and so is
**excluded from S**. `u|_S` is a genuine submersion; all atypical
behaviour is forced through the ambient (already-excised) point.

`c≠0`: `F_c: y^2=x^3+c` is smooth (disc of `x^3+c` in `x` is nonzero for
`c≠0`), projective genus 1 (`Singular genus(I)=1`, `check_case3_ellcontrol.sage`).
`y=0` meets `F_c` at the 3 distinct roots of `x^3+c=0`; plus the usual 1
point at infinity of the Weierstrass model. Punctures on `S`: `1+3=4`,
`chi = 2-2-4 = -4`.

`c=0`: `F_0: y^2=x^3` is the cuspidal cubic, singular only at `(0,0)`;
`Singular genus(I)=0` for the projective closure (normalizes to `P^1` via
`t↦(t^2,t^3)`). The cusp is **unibranch** (`t=0` alone), so removing
`y=0` removes exactly that one point, plus the point at infinity
(`t=∞`): 2 punctures, `chi = 2-0-2 = 0`.

**Genus drop 1→0 at c=0** — but the mechanism is a *finite* singularity
of the total (unpunctured) family that happens to sit exactly on the
excised divisor `y=0`, not a phenomenon at infinity: the first control in
this table where genus itself, not just reducibility, changes.

Mate `v=x` restricted to `F_c` is the classical Weierstrass degree-2 map
to the `x`-line, branched exactly where `y=0` (the 3 finite points) and
at infinity — i.e. **exactly the locus excised to build S**. Consequence:
`v|_{F_c∩S}` is unramified (étale, though degree 2) onto
`C\{3 roots of x^3+c}` for every `c`, generic or not: `C^*→C\{3pts}` for
`c≠0`, and the degree-2 cover `t↦t^2: C^*_t→C^*_x` for `c=0` (since
`x=t^2` near the excised cusp). The genus drop is invisible to the mate's
ramification — v stays étale on the punctured fibre through the drop.

## 5. All-fibres-irreducible submersion candidate: `u = y^2-x^3-x`

Constructed (not found pre-existing in a bounded repo/literature search)
using the standard fact that `y^2-f(x)` is irreducible in `C[x,y]`
whenever `deg_x f` is odd (odd degree can never be a perfect square in
`C[x]`, by comparing degrees/multiplicity parities of any would-be
factorization `f=h^2`). With `f(x)=x^3+x+c`, `deg_x=3` is odd for every
`c`, so **every fibre of u is irreducible**, verified additionally by
`primdecGTZ` returning 1 component at `c=0,1` and at the critical value
(`check_case5_allirred.sage`, `check_case5b_critval.sage`).

Critical locus: `u_x=-3x^2-1, u_y=2y`; zero exactly at `y=0,
x=±i/√3`, giving critical values `c=±2i/(3√3)` (roots of `27c^2+4=0`,
matching the classical depressed-cubic discriminant `-4·1^3-27c^2=0`).
**This is NOT a submersion** — it has 2 finite critical points, unlike
items 1–3.

Generic fibre: smooth Weierstrass cubic, genus 1, 1 puncture (∞),
`(g,p)=(1,1)`. At each critical value: `x^3+x+c` acquires a *double* (not
triple, since `p=1≠0` in Weierstrass form) root ⇒ nodal cubic, confirmed
irreducible by Singular and singular-locus computation
(`jacob`-radical = single point `(y=0, 3x+bz=0)` over `Q(√-3)`); genus
drops `1→0` via the node (`delta=1`), punctures stay `1` (still one
smooth point at infinity), **no reducibility change at all** — a third,
distinct drop mechanism: pure node formation with the component count
and puncture count both unchanged.

Strict item-5 request (a genuine **submersion**, all fibres irreducible,
generic genus ≥1) was **not found or constructed within bounded effort**;
`y^2-x^3-x` only satisfies the irreducibility + genus-1 parts. Recorded
precisely per the task's fallback instruction.

## 6. The repo's (8,12) control

`research/general-pq-carry-20260911/boundary-curve-genus-budget.md`
defines `h=r^4-3r^2+3, f=h^2, g=h^3+r^3`, degrees `(8,12)`,
`C(f,g)=C(r)` — this is a **parametrized plane curve** `r ↦ (f(r),g(r))`
with one cusp and (predicted) 24 nodes, `delta=55`, infinity Puiseux pair
`(4,21)`, `delta_infinity=30` (all figures as stated in that note; not
independently recomputed here, out of this task's scope). It does **not**
define a plane polynomial `u:C^2→C` with a pencil of fibres — it is a
single embedded curve `Γ(x,y)=0` (the implicit equation of the
parametrization), so it does not fit the genus-drop-in-a-pencil framework
used in items 1–5. No computation performed beyond this identification,
as instructed ("if it defines a plane polynomial u").

## 4. Pinchuk component P — skipped

No primary source giving the exact polynomial formula for Pinchuk's real
counterexample was found in Zotero (`sqlite3` query on `zotero.sqlite`
for "Pinchuk" returned no rows) or in the repo within bounded effort.
`docs/literature.md` carries only the bibliographic citation (Math. Z.
217 (1994) 1-4) and two **full-text but not-yet-mined** secondary
expositions (Campbell arXiv:math/9812032, arXiv:1202.2949) that the repo
itself flags as using asymptotic-variety/function-field methods, not
Newton polygons — extracting the exact formula from either would be a
separate, nontrivial literature task, not an "exact computation" from a
formula already in hand. Skipped per the task's explicit fallback.

## Calibration takeaways (for the "how genus drop happens at infinity" goal)

1. Three *qualitatively different* atypical mechanisms were isolated and
   exactly verified: (a) pure reducibility/puncture jump with no genus
   change (cases 1, 2 — both purely at infinity, case 2 with a
   c-independent singular pair at infinity that never itself triggers
   drop), (b) genus drop from a *finite* singularity coinciding with an
   externally excised divisor (case 3), (c) genus drop from an ordinary
   *node* with reducibility and puncture count both unchanged (case 5).
2. In cases 1–2 the Suzuki identity `1=chi(F_gen)(1-|Atyp|)+Σchi(F_c)`
   was verified exactly and used as an independent cross-check on the
   Puiseux/Singular genus outputs.
3. Dicritical-type behaviour (points at infinity whose local branch
   structure is fixed across the whole pencil, as in case 2) does not by
   itself force or forbid an atypical value; the deciding factor was
   affine factorization (case 2) rather than the infinity data.
4. Where an étale-on-fibres mate existed (case 3, `v=x`), it remained
   étale through the genus drop — the drop was invisible to the mate's
   ramification locus, only to the compact model's own singularity.
