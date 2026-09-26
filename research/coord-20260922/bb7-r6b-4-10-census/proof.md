# Census: delta_inf and finite cusp budget for (4,10), I=1, j != 3

Claim: for each odd j (the special-infinity family's first surviving odd
Puiseux exponent of p, following the j=3 setup) and for generic infinity,
compute delta_inf and the resulting finite cusp/multibranch budget, so a
uniform (4,6)-style algebraic N-ceiling is replaced by a per-j e-budget.
Evidence status: EXACT-COMPUTATION-SCOPED (a census, not a new exclusion).
Base commit: `68f612279c4bf1f2d3d88b394b55695a2fae2da5` (main).
Cell: FA/14 sec.3, R6(b), "special (4,10), I=1, first odd exponent j!=3";
also "generic-infinity (4,10), I=1". Attack 5 of FA/14 sec.5.
Mechanism: generalize the characteristic-exponent/conductor computation of
`research/connector-20260923/r6-c25-a17-e5/extension.md` sec.6 (j=3 only,
delta_inf=24) to every odd j, cross-checked by numerical-semigroup gap
count and (at j=1,3) by an independent resultant/Jacobian multiplicity.
Depends on: the j=3 extension's characteristic-exponent derivation
(beta_0=6 fixed by deg(q)-deg(p)=10-4), and arithmetic genus 36 for a
degree-10 plane curve (Stacks Tag 0BYA), both unchanged here.
Controls: punctured-plane C*xC — vacuous, this is a pure Puiseux/genus
computation, no Keller-map hypothesis used yet; Danielewski étale maps —
not invoked; fold cusp (z^3+wz,w) — not invoked, delta_inf here comes from
a genuinely different (6,10,beta_2) characteristic pair, not a fold;
Briancon no-mate control — not invoked; 3D control
(docs/control-normalization.md) — not invoked, this is degree-(4,10)
plane-curve combinatorics, dimension-independent; RK maps — not invoked.
First gap: whether j=5,7,...,23 are *realized* by an actual polynomial
special-infinity (4,10) parametrization is NOT established here (see
sec.3); the table gives necessary budgets conditional on well-posedness
of each j, not existence or source-application.

## 1. Setup (reusing the j=3 derivation, generalized)

Fix D birational of degrees (4,10), I=1, with the reviewed
mu=2e / smooth Y / one missing residue-one M=A1 source entrance used
throughout FA/14 R6(b). As in extension.md sec.6, write the branch at the
marked point of infinity in a reparametrized uniformizer u with
X = s^6 (s a unit reparametrization of u, forced since deg(q)-deg(p)=6),
Y = b10 s^10 + ... . The j=3 computation found no s^11 term and identified
b_{13} as the first surviving odd-index coefficient, controlled by the
p-side coefficient a3 (p3=0 "special", p1 != 0 first survivor, j=3).

**Generalizing:** if instead a1,...,a_{j-2} vanish (odd indices) and a_j
is the first nonzero odd-index survivor, the same triangular argument that
produced b_13 = (nonzero multiple of a3) for j=3 gives, by the identical
mechanism one degree at a time, b_{10+j} as the first odd-index survivor
for general odd j, i.e. beta_2 = 10+j. j=1 (a1 != 0 immediately) is the
generic-infinity case: this is exactly the worked family in
`research/unblock-round-20260920/torsion/workers-20260921/SI-crossed-corridor/`
(`p=t^4+4t, q=t^10+t^9+t^3+2t`, i.e. a nonzero *linear* t-coefficient in
p), so generic infinity = j=1 in this table, not a separate structure.

The characteristic sequence is (beta_0,beta_1,beta_2) = (6,10,10+j),
e_0=6, e_1=gcd(6,10)=2, e_2=gcd(2,10+j)=1 (odd j). Zariski's conductor
formula gives 2*delta_inf = (e_0-e_1)*beta_1 + (e_1-e_2)*beta_2 + e_2-beta_0,
i.e. **delta_inf(j) = (45+j)/2**. At j=3 this reproduces the reviewed
value 24 exactly (`extension.md` sec.6, independently checked there by a
finite-jet local-ring rank calculation).

Arithmetic genus of a degree-10 plane curve is 36 (Stacks Tag 0BYA, as
used in extension.md). Normalization is rational (genus 0), so the total
finite delta is **budget(j) = 36 - delta_inf(j) = (27-j)/2**. As in the
j=3 case, the I=1 entrance needs a (2,2e-1) cusp (delta=e-1) *and* a
distinct multibranch point (delta>=1), so budget(j) >= (e-1)+1, giving
**e_max(j) = budget(j)**, N_max(j) = 2*e_max(j)-1.

## 2. Census table (`census_410.py`, `timeout 120`, two methods + one spot check)

| j (odd) | type | beta_2 | delta_inf | finite budget | e_max | N_max=2e-1 |
|---|---|---|---|---|---|---|
| 1 | generic infinity | 11 | 23 | 13 | 13 | 25 |
| 3 | special (CLOSED, ref.) | 13 | 24 | 12 | 12 | 23 |
| 5 | special | 15 | 25 | 11 | 11 | 21 |
| 7 | special | 17 | 26 | 10 | 10 | 19 |
| 9 | special | 19 | 27 | 9 | 9 | 17 |
| 11 | special | 21 | 28 | 8 | 8 | 15 |
| 13 | special | 23 | 29 | 7 | 7 | 13 |
| 15 | special | 25 | 30 | 6 | 6 | 11 |
| 17 | special | 27 | 31 | 5 | 5 | 9 |
| 19 | special | 29 | 32 | 4 | 4 | 7 |
| 21 | special | 31 | 33 | 3 | 3 | 5 |
| 23 | special | 33 | 34 | 2 | 2 | 3 |
| 25 | special | 35 | 35 | 1 | -- | entrance impossible (budget<2) |
| 27 | special | 37 | 36 | 0 | -- | entrance impossible (budget=0) |

Method A (Zariski conductor formula) and Method B (direct numerical
semigroup `<6,10,30+j>` gap count) agree at every row. Method C
(resultant elimination + Jacobian-ideal multiplicity on the explicit pair
`(s^6, s^10+s^{10+j})`) independently reproduces delta=23 (j=1) and
delta=24 (j=3), matching the already-reviewed j=3 value. e_max(j) and
budget(j) are monotone decreasing in j, as expected (deeper infinity
degeneration leaves less room for finite singularities).

## 3. What this is and is not

This is *not* a (4,6)-style uniform algebraic ceiling: FA/14 explicitly
records that (2,9), (2,11), (2,13) cusps are realized on actual special
(4,10) curves, so no Puiseux-order argument excludes all large N outright
the way the F7 lemma does for (4,6) (`research/connector-20260923/
r6-46-uniform-cusp-ceiling/proof.md`); the census instead replaces the
missing ceiling with a per-j delta-budget cap on e, as PLAN.md attack 5
asks. It is a genus/conductor bookkeeping computation, reusing the
already-reviewed j=3 characteristic-exponent mechanism, not a new
Puiseux-order exclusion lemma of the F7 type: no analogue of section 1 of
`r6-46-uniform-cusp-ceiling/proof.md` (the coefficient-matching argument
bounding N directly from deg p=4, deg q=6) was attempted here for degree
(4,10); FA/14's own note that real (2,9)/(2,11)/(2,13) curves exist is
exactly why that direct route looks unpromising and was not pursued.

**First gap (stop point).** Two things remain unestablished and are the
natural next step, not done here under the 30-minute budget:
(i) *well-posedness of j=5,...,23 as genuine special-infinity (4,10)
types* — i.e., producing (or refuting) an actual polynomial p of degree 4
and q of degree 10 realizing each first-odd-survivor index j, analogous
to the explicit sharp (4,6) model `p=t^2+t^3+t^4, q=t^4+2t^5+(7/3)t^6` in
`r6-46-uniform-cusp-ceiling/proof.md`. The reparametrization u = u(t) used
to reach X=s^6 exactly is itself a nontrivial fractional power series (not
u=1/t), so p's finite 5-coefficient data does not obviously bound how many
odd j are achievable; this needs an explicit construction or exclusion
per j, not assumed here;
(ii) closing e<=e_max(j) into a full exclusion (as done for j=3 in
extension.md sec.3-5, via the uniform companion-degree bound D_i<=5L_i/3
and the S3 cable/companion assembly) for each j separately — this table
only supplies the delta budget input to that argument, it does not run it.

No graph status is claimed or changed. This packet is unreviewed; a fresh
reviewer should check the beta_2=10+j generalization step in sec.1 (the
triangular coefficient argument extending b_13 to b_{10+j}) most
closely, since that is the one step not already covered by an existing
review.
