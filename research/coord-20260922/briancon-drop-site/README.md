# Briançon polynomial: exact drop-site computation

22 September 2026. Base revision: `40603d4d` (origin/main). Author: Sonnet
worker, coord-20260922 assignment. Scripts and outputs in this directory
only; nothing outside `research/coord-20260922/briancon-drop-site/` was
written or committed.

Evidence status varies by claim; each block below is labeled individually.
No claim here is AUTHOR-PROOF of a JC2 exclusion result. This is a control
computation on a single fixed polynomial, requested as a Briançon-source
exact CAS control for the genus-drop attack.

## 0. Object and reproducibility

`u = p^2*(s^2+y) - (5/3)*p*s - s/3`, `s = xy+1`, `p = xs+1`, exactly as
defined in the reviewed (unreviewed-by-others, EXACT-COMPUTATION-SCOPED)
checkpoint `research/autonomous-20260922/briancon-volume-low/checkpoint.md`.
All results below were recomputed **from this definition alone**, not
imported from that checkpoint's `results.json`, except where explicitly
marked "reused". Replay:

```
python3 step1_setup.py       # degree, leading form
python3 step2_submersion.py  # resultant elimination
python3 step3_x0.py          # x=0 slice check
Singular -q step4b_singular.sing   # Groebner cross-check, unit ideal
Singular -q step5_genus.sing       # genus() at c=1,0,-16/9
Singular -q step6_spotcheck.sing   # genus() spot checks away from 0,-16/9
python3 <inline, see step "Newton-Puiseux at infinity">  # not saved as a
    standalone script; the two ad hoc sympy commands are reproduced verbatim
    in section 4 below (chart substitutions), rerun them directly.
```

`results_summary.json` collects the numeric outputs.

## 1. Degree and leading form — EXACT-COMPUTATION-SCOPED

`u` has total degree 10 (13 terms), confirmed by `sympy.Poly.total_degree`.
The degree-10 homogeneous part is exactly

    u_10(x,y) = x^6 * y^4

(`step1_setup.py`). Consequently the projective closure of every fibre
`u=c` meets the line at infinity `Z=0` at exactly two points, independent
of `c`: `[1:0:0]` with local intersection multiplicity 4, and `[0:1:0]`
with local intersection multiplicity 6. This is an exact, elementary fact
(u_10 does not involve `c`), not an approximation.

## 2. Global submersion — EXACT-COMPUTATION-SCOPED, two independent methods

Claim: `u_x` and `u_y` have no common zero anywhere on `C^2`, i.e. `u` is
literally everywhere a local submersion (not merely "reportedly": this
matches the framing in the assignment brief, verified here).

- Method A (elimination): `Res_y(u_x,u_y) = 6 x^17` exactly (`step2_submersion.py`).
  The only candidate finite critical `x` is 0. Substituting, `u_x(0,y) =
  2y+1/3` and `u_y(0,y) = 1` identically — a nonzero constant — so no
  common root exists even at `x=0` (`step3_x0.py`).
- Method B (Gröbner basis, sympy, lex order): `groebner([u_x,u_y]) = [1]`.
- Method C (Gröbner basis, Singular, independent CAS/engine): `std(ideal(u_x,u_y))`
  returns the unit ideal, `G[1]=1` (`step4b_singular.sing`).

All three agree: `V(u_x,u_y) = empty` in `C^2`. Consequence used below:
every affine fibre `u^{-1}(c)` is smooth (no affine singular points, for
any `c`); any degeneration of the fibre must be reducibility or bad
behaviour at infinity, never an affine node/cusp.

## 3. Finite atypical values — EXACT-COMPUTATION-SCOPED, two independent methods

**Method 1 (direct, on the original `(x,y)` curve).** Singular's
`normal.lib genus()` computes the geometric genus of the plane curve `f=0`
via delta-invariants of its projective normalization (`step5_genus.sing`,
`step6_spotcheck.sing`):

| c | irreducible factors | genus |
|---|---|---|
| 1 (generic) | 1 | 1 |
| 0 | 1 | **0** |
| -16/9 | 1 | **0** |
| 2, -1, -7/9, 1e-6 (spot checks) | 1 | 1 |

Both `c=0` and `c=-16/9` are irreducible curves of genus 0: a genuine
genus drop from the generic value 1, confirmed directly on `u`, not on an
auxiliary model. The four spot-checked generic values (including one very
close to 0) stay at genus 1, consistent with isolation of the two special
values.

**Method 2 (reused, cross-check, not recomputed here).** The reviewed
checkpoint's birational `(p,s)`-model of the fibre (`x=(p-1)/s`,
`y=s(s-1)/(p-1)`) gives a quartic `D(p;U) = B^2+36Up^3(p-1)`,
`B=8p^2-4p-1`, whose `p`-discriminant is `disc = -559872 U^2 (9U+16)^2`
(`briancon-volume-low/check.py`, an EXACT-COMPUTATION-SCOPED, unreviewed
result reused here, not independently re-derived by me symbol-for-symbol).
Its roots, `U=0` and `U=-16/9`, agree exactly with Method 1's two direct
findings. Direct substitution here (`step6 inline check` reported in
`results_summary.json`) further shows the *character* of each degeneration
in the `(p,s)` model: at `U=0`, `D` becomes the perfect square `B^2`
(the quartic model splits into two rational branches `w=±B(p)`); at
`U=-16/9`, both the `p^4` and `p^3` coefficients of `D` vanish
simultaneously (`36U+64` and its negative both proportional to `9U+16`),
collapsing `D` to the linear polynomial `8p+1`.

**Important caveat, honestly flagged:** the `(p,s)`-model's reducibility
at `U=0` is a statement about that *auxiliary birational model*, not about
the true `(x,y)` curve — Method 1 shows the actual affine curve `u=0` stays
**irreducible** (one factor) at genus 0. A birational map between the
generic members of a pencil need not restrict to an isomorphism, or even
a well-defined map, on special members; this is exactly such a case. Method
1 (direct) is authoritative for the true fibre; the model is retained only
because it independently reproduces the *same two locations* `{0,-16/9}`,
which is the useful cross-check, not its reducibility narrative.

**No claim of exhaustiveness beyond these two values.** The discriminant
above is a degree-4 polynomial in `U` with exactly two roots (each double);
if that polynomial genuinely controls all atypical behaviour of this
specific pencil, `{0,-16/9}` is complete. I have not independently proved
this discriminant is the *full* Jelonek/bifurcation set of `u` (e.g. by an
independent global argument bounding all atypical values); this remains
CONDITIONAL on the reused, unreviewed checkpoint's derivation of `D`.

## 4. No-slack budget (Theorem B) — consistency check, not new proof

`research/coord-20260922/no-slack-genus-drop/proof.md` Theorem B: `T_c=I`
iff `G_c=g`, and `sum_c (g-g_c) <= g` is not claimed there — the assignment
brief states total drop `>= g` is *required* for a genus-drop exclusion.
Here `g=1` (generic genus), and **each** of the two atypical values already
supplies `g-g_c = 1-0 = 1` on its own (both are irreducible fibres, so
`G_c=g_c` directly, no dual-graph `b_1` contribution to disentangle). The
budget is met, with room to spare (two independent sites each meeting it),
so nothing here contradicts the drop-site framework; it is not, by itself,
a proof that `T_c != I` at these values (that needs the monodromy
computation of Theorem A/B's machinery, not attempted here).

## 5. Resolution at infinity — partial, EXACT-COMPUTATION-SCOPED at [1:0:0], OPEN at [0:1:0]

Chart near `[1:0:0]`: `x=1/t`, `y=Y/t`. `F1 := t^10(u(1/t,Y/t)-c)`
(`step1`–adjacent inline computation, reproduced in `results_summary.json`):

    F1 = Y^4 + 4Y^3t^2 + 3Y^3t^3 + 6Y^2t^4 + 19Y^2t^5/3 + 3Y^2t^6
         + 4Yt^6 + 11Yt^7/3 + 2Yt^8 + Yt^9 + t^8 + t^9/3 - (c+1)t^10.

Its Newton polygon (weights `wt(Y)=2,wt(t)=1`) is a single edge of weighted
degree 8, whose leading form is exactly `(Y+t^2)^4` (binomial coefficients
1,4,6,4,1 match the printed terms termwise). Substituting the degenerate
direction `Y=-t^2+z*t^3` (`z` a free correction parameter) and expanding:
all terms cancel through order `t^9`, and the order-`t^10` term is exactly
`-c*t^10`, independent of `z`. So this tangential direction (multiplicity-4
contact with the line at infinity) is compatible with the curve **only
when `c=0`** — an exact local mechanism placing the `c=0` drop at `[1:0:0]`.
This is a single-parameter unfolding, not a full branch count (it does not
by itself tell us whether the point splits into 4, 2+2, or fewer smooth
branches for `c!=0` vs `c=0`); a second-order unfolding would be needed for
that, not completed here.

Chart near `[0:1:0]`: `x=X/t`, `y=1/t`. `F2 := t^10(u(X/t,1/t)-c)`. Its
Newton polygon (weights `wt(X)=3,wt(t)=2`) is again a single edge, leading
form exactly `(X^2+t^3)^3` — a cusp-type (A_2) direction, tripled. I set
the standard cusp parametrization `t=-tau^2`, `X=tau^3+tau^4*z2` and
expanded: all terms cancel through `tau^18` as expected, but the first
surviving term is at `tau^19` with coefficient `-1/3`, **independent of
both `z2` and `c`**. That is a genuine obstruction to this particular
one-parameter ansatz (an odd-order term under a parametrization where `t`
is even in `tau` signals that `t` itself needs a correction, e.g.
`t=-tau^2+tau^3*w`, before `c` can enter). **I did not complete this
second unfolding within the output budget; the exact identification of
the `[0:1:0]` mechanism with `c=-16/9` is OPEN**, flagged rather than
asserted. Do not read section 3's agreement of `{0,-16/9}` as proof that
`-16/9` "belongs" to `[0:1:0]` and `0` to `[1:0:0]` — that pairing is
plausible from the multiplicities (4 vs 6) but is NOT established here.

## 6. Does `u` admit a polynomial mate `v` with `Jac(u,v)` a nonzero constant?

**No — CONDITIONAL, built on the reused briancon-volume-low differential
result, not independently re-proved from scratch here.**

Argument. Suppose `v` polynomial, `Jac(u,v)=k` constant, `k!=0`. The
reviewed checkpoint establishes (for this specific `u`) a global algebraic
identity `du ∧ alpha = dx ∧ dy` for an explicit rational 1-form `alpha` on
the generic fibre's smooth completion `E`, and proves `alpha` has **empty
divisor** — holomorphic and nonvanishing everywhere on `E`, including at
all three punctures (not just on the affine part). Then

    du ∧ dv = k dx ∧ dy = k du ∧ alpha  ⟹  du ∧ (dv - k·alpha) = 0.

Since `u` is a submersion everywhere (Section 2, du never zero as a
covector), this forces `dv = k·alpha + f·du` for some function `f`.
Restricting to a smooth generic fibre `u=c` (`c` avoiding the two atypical
values of Section 3), pullback of `du` vanishes identically along the
fibre, giving `dv|_{fibre} = k·alpha|_{fibre}`. But `v` restricted to the
affine fibre curve is a nonconstant (since `k!=0`) regular function; on
its smooth projective completion `E_c` it must have a pole at some
removed point (a nonconstant regular function on an affine curve always
has poles exactly at the points removed to compactify). A pole of `v` of
order `n>=1` forces `dv` to have a pole of order `n+1>=2` there. But
`dv=k·alpha` is holomorphic everywhere on `E_c`, including at that point —
contradiction. Hence no such `v` exists.

This is the same known obstruction already stated qualitatively in
`briancon-volume-low/checkpoint.md` ("no rational Hamiltonian slice
exists... does not challenge Keller inversion; this polynomial is not a
Keller component"); the derivation above makes the `dv=k·alpha+f·du`
reduction explicit and confirms it needs nothing beyond `alpha`'s
divisor-zero property plus the Section 2 submersion fact (which I did
independently verify here). It is CONDITIONAL on that reused checkpoint's
`alpha`-regularity computation, which I have not independently re-derived
from `u`'s definition in this session.

## 7. Where a mate-based exclusion of the drop site would have to enter

Section 6 already shows `u` itself admits no polynomial mate at all — so
`u` is **not a counterexample candidate** and is not itself a genus-drop
Keller component; it is a control object, exactly as billed. A drop-site
exclusion mechanism aimed at an actual (hypothetical) Keller pair `(u',v')`
with a genus drop at some finite `c` would need to rule out precisely the
kind of local infinity structure found in Section 5: a fibre-independent
tangential/cuspidal contact at a fixed point at infinity whose *unfolding*
becomes compatible only at isolated special values of the first
coordinate. For an actual Jacobian pair, `Jac(u',v')=1` would replace the
free obstruction term (here `-c` and the unresolved `tau^19` term) with a
term forced by the mate `v'` — the natural place to look for a universal
exclusion is whether `Jac=1` forces that obstruction term to be
non-vanishing identically in `c` (no drop possible) versus this control,
where it is allowed to vanish because there is no mate constraint at all.
This connects directly to the no-slack budget of Section 4: any such
exclusion must show the local unfolding obstruction and the global
`sum_c(g-g_c)>=g` requirement cannot be met simultaneously under
`Jac(u',v')=1`, which is not established by this control and is the
natural next step for `genus-drop-attack`/`genus-drop-controls`.

## 8. Non-blocking adjacent work (reported, not done here)

- Complete the second-order unfolding at `[0:1:0]` to pin the exact
  obstruction value (Section 5, OPEN).
- Independently re-derive `alpha`'s divisor-zero property from `u`'s
  definition (Section 6 currently reuses the unreviewed checkpoint).
- A rigorous argument (or citation) that the `(p,s)`-model discriminant's
  zero set is the *complete* Jelonek/bifurcation set of `u`, not just a
  sufficient source of atypical values (Section 3 caveat).
