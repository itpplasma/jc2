# Family B (fibre topology / Euler / polar / residues) — 7 inventor proposals

Inventor route, Opus 5, 20 September 2026. Repository used READ-ONLY. Status tags are
per statement. Seeds deliberately avoided: (FIB)/(ESC) and their corrections, the
Kaliman escape bound, the trace-residue bridge, the infinity asymmetry. Notation as in
`00-framework.md`, plus `T_i := sum_{j: h_j=h_i} f_j` (residue-degree weight of `h_i`)
and `n = deg P = K r`.

EXACT-COMPUTATION controls for this note (`chk_invB.py`, sympy 1.14.0, output pasted in
`chk_invB.out`): `J(x,y+x^3)=1` with `Q|_{x=c}=y+c^3` (deg 1); `J(x,xy^2+y)=2xy+1` with
`Q|_{x=c}=cy^2+y` (deg 2); `P3=x(1+xy)` has `Px=2xy+1`, `Py=x^2`, `solve([Px,Py])=[]`,
`Px|_{x=0}=1`, `P3=x(xy+1)`; `J(xy,y^2)=2y^2` and `y^2` on `xy=c` parametrised `(t,c/t)`
is `c^2/t^2`.

Free facts used below: (P1, PROVED-HERE) **`P` and `Q` are primitive** — `P=p(H)` with
`deg p>=2` gives `1=p'(H)J(H,Q)`, so `p'` is constant; hence the generic fibre is
irreducible. (P2) fibres are smooth, reduced, with disjoint components (`KAL93-NOMULT`).

## INV-B-fibres-1 — A^1-component rigidity: no escape on a line component

**Claim (PROVED-HERE).** For a Keller pair and *any* fibre `{P=c}` (reducible allowed),
every irreducible component `C` with `C = A^1` satisfies `d_C = deg(Q|_C) = 1` and `E_C
= 0`: one retained sheet, no escaping puncture. Symmetrically for fibres of `Q`.

**Proof.** `C` is closed in `A^2` and isomorphic to `A^1`, so by Abhyankar–Moh–Suzuki
some `phi in Aut(A^2)` takes `C` to `{x=0}`; replacing `(P,Q)` by `(P∘phi,
Q∘phi)/jac(phi)` keeps Keller. `P-c` vanishes on `{x=0}` to order exactly 1 (order `>=2`
kills `dP` there, contradicting submersivity), so `P-c = xG`, giving `P_y|_{x=0}=0`,
`P_x|_{x=0}=G(0,y)`. Then `1 = J|_{x=0} = G(0,y) Q_y(0,y)`: two polynomials in `y` with
constant nonzero product, hence both constant. So `Q(0,y) = lambda y + const`, `d_C=1`,
and `(FIB)` gives `E_C = d_C - chi(C) = 0`. ∎

**Keller input.** Twice, in named places: submersivity (order-1 vanishing) and constancy
of `J` along the rectified line.

**Why not a detector.** Passport exclusion: all escape of every fibre sits on components
with `chi(C)<=0` (`>=2` ends or positive genus). `P|_{h_i^nu}` is a nonconstant
polynomial on `A^1`, so every vertical line meets every `h_i` and `E(c) >= sum_i m_i >
0` for **every** `c`: **no fibre of a counterexample is a disjoint union of lines**.
With (P1), `chi(F_gen)=1` would force `F_gen=A^1`, `mu=1`; so `chi(F_gen)<=0`,
`lambda_P>=1`, obtained *without* Kaliman's irreducible-fibre reduction (blocked inside
fixed RNS sectors).

**Decisive test.** (a) positive: shear `(x,y+x^3)`, fibre `A^1`, `d_C=1` (computed); (b)
mutation: `F_2=(x,xy^2+y)`, `J=2xy+1`, fibre still `A^1` but `d_C=2` (computed) — the
conclusion fails exactly when `J` is nonconstant, so the Keller input is load-bearing;
(c) enumerate reducible fibres of critical-point-free non-coordinates (`x(1+xy)`: `P=0`
splits into `{x=0}`, `{xy=-1}`) and check no Keller mate puts escape on the `A^1` part.
Cost low.

**Ledger check.** grep `Abhyankar|rectif|AMS|affine-line` in the ledger: only 3907,
where AMS rectification turns a whole `A^1` **fibre** into a coordinate under `all
closed fibres irreducible` + a conditional generic lift (E-SPECIAL).
`blocked_inferences` (from line 7538 of `docs/proof-graph.yaml`): no `Abhyankar` entry,
`affine-line` only in that node. Component version absent, unblocked.

## INV-B-fibres-2 — Riemann–Hurwitz on Sigma: genus/ends/deficiency identity

**Claim (PROVED-HERE modulo the standard normalization lemma).** For each component
`Sigma_a` of `Sigma=F^{-1}(S_F)` over `h_i`, with degree `delta_a`, genus `g_a`, number
`n_a` of places at infinity, and total deficiency `Delta_a := sum_{xi in h_i^nu}(delta_a
- #affine preimages in Sigma_a^nu)`:

        2 g_a - 2 + delta_a + n_a = Delta_a ,
        and over one `h_i`:  2 G_i - 2 c_i + d_i + N_i = Delta_i .

**Proof sketch.** `F` etale ⇒ `Sigma_a -> h_i` unramified ⇒ `Sigma_a^nu -> h_i^nu = A^1`
unramified of degree `delta_a` (Jelonek gives `h_i^nu=A^1`). Ramification of the
completed map sits only over infinity and over deficient affine values, and every
missing preimage is a place at infinity of the plane curve `Sigma_a` (`Sigma_a` closed
in `A^2` ⇒ `Sigma_a^nu -> Sigma_a` proper). Riemann–Hurwitz: `2g_a-2 = -2delta_a +
(delta_a + Delta_a) - n_a`. ∎

**Keller input.** `Sigma -> S_F` is a local isomorphism (etaleness), plus Jelonek's
rational one-place components.

**Why not a detector.** It couples three passport columns recorded independently so far:
(i) `g_a>0` forces `Delta_a>=2g_a`, so positive genus in `Sigma` **requires** special
points with large sheet drop; (ii) one component over `h_i` with `delta=d_i>=2` forces
`Delta>=d_i-1>=1`, i.e. a non-generic fibre-count point is *forced*; (iii) `Delta_i <=
sum_{p}(d_i-n_p)` ties it to (E1).

**Decisive test.** Build quasi-finite non-proper maps, compute `S_F` by elimination,
factor `Sigma=F^{-1}(S_F)`, check the identity componentwise. Positive `delta=1`
control: `F_m=(x,xy^m+y)`, `S_F=Sigma={x=0}`, `(g,delta,n,Delta)=(0,1,1,0)`, `-2+1+1=0`.
Mutation: a ramified `Sigma -> S_F` must fail the identity by exactly the affine
ramification. Honest gap: a `delta>=2` control still has to be found. Cost medium.

**Ledger check.** grep `normalization|deficien|Riemann`: `normalization` hits are RNS
frames, target normalizations and branch normalization at infinity; the
"normalization/Riemann–Hurwitz identity" at 1666 is a local plane-germ `2delta=J-m+b`;
no `deficien` hit. `blocked_inferences`: nothing on `Sigma`-genus. Unblocked.

## INV-B-fibres-3 — The polar `{P_y=0}` carries a unit: forced gradient decay

**Claim (PROVED-HERE).** For every component `Gamma_0` of `Gamma={P_y=0}` (nonempty for
a counterexample: `P_y` constant makes `P` a variable), `P_x|_{Gamma_0}` and
`Q_y|_{Gamma_0}=1/P_x|_{Gamma_0}` are units of `O(Gamma_0)`, so `div(P_x)` on the
completion is supported at infinity with degree 0. Hence exactly one of: (i) all
infinite orders vanish (in particular whenever `Gamma_0` has one place at infinity):
`P_x|_{Gamma_0}=lambda in C^*`, so `Gamma_0` is a common component of `{P_y=0}` and
`{P_x=lambda}`, `dP|_{Gamma_0}=lambda dx`, `Q_y|_{Gamma_0}=1/lambda`; (ii) `Gamma_0` has
`>=2` places at infinity and along at least one of them `P_x -> 0` while `Q_y ->
infinity`.

**Keller input.** `{P_x=P_y=0}=empty` (no affine zero) and `P_x Q_y = 1` on `Gamma_0`
(constancy of `J`) — the latter is what makes (ii) a statement about the pair and not a
`P`-only statement.

**Why not a detector.** (i) is a coincidence of two explicit curves of degree `<= deg
P-1`; (ii) forces a zero of `P_x` at infinity on every polar component
(Fedoryuk/Malgrange-type degenerate branch) with a matching pole of `Q_y` — a constraint
on the Newton polygons of `P` and `Q` in the polar directions, in the same branches that
produce `lambda_P>=1` (forced by INV-B-fibres-1).

**Decisive test.** Factor `P_y` for critical-point-free `P` (incl. Briançon's
`x^4y^6`-top-form polynomial, coefficients to be read from the literature record),
compute the places at infinity of each component by Puiseux/Newton polygon and
`ord(P_x)` there, verify degree 0, classify (i)/(ii). Positive control already run:
`P=x(1+xy)`, `P_y=x^2`, `{x=0}` has one place at infinity and `P_x|_{x=0}=1` — case (i),
as predicted. Mutation: `P=x^2+y^2` (critical point) makes `div(P_x)` acquire an affine
zero on the polar. Cost low–medium.

**Ledger check.** grep `polar` returns the whole R28–R30 programme, but all of it is
branch-local polar contact, polar/delta budgets and projective gradient-polar degree
counts in the fixed `q=3 (2,3;2)` sector; no global divisor-degree statement on a polar
component. The three polar `blocked_inferences` (`weighted_chart_alone...`,
`independent_local_polar_maxima_add_globally`, `both_polar_highest_layer_zero...`) all
constrain *local* polar accounting and none is used here. Unblocked, but overlap with
the R30 gradient-polar budget must be re-checked before any novelty claim.

## INV-B-fibres-4 — Puncture budget at infinity: residue-degree refinement of Jelonek

**Claim (PROVED-HERE given the (ESC) local model).** For generic `c`, `{P=c}` is reduced
of degree `Kr` and its places at infinity satisfy `sum_p max(a_p,b_p)=Kr` (`(a_p,b_p)` =
pole orders of `(x,y)`). The `Q`-infinite places carry the whole pole divisor of `Q|`,
of degree `mu`, with `ord_p(Q) <= (deg Q) max(a_p,b_p)`, so `sum_{Q-inf} max(a_p,b_p) >=
mu/(Ks)`; the escaping places number exactly `r sum_i m'_i T_i` (framework local model
at `I=1`, `f_j` points of `E_j` over a generic point of `h_i`). Hence

        sum_i m'_i T_i <= K - mu/(K r s),   mu <= K r s (K - sum_i m'_i T_i),
        k <= K-1,   mu <= (1 - 1/K) deg P deg Q .

**Keller input.** Non-contraction and the etale local model `z^{e_j}=s^I` on `Y`; `mu =
sum_C d_C` on every fibre.

**Why not a detector.** Numerical passport exclusion that **recovers Jelonek's
`JEL93-T15` bound as the case `T_i=1`** and refines it by the residue degrees. With
`chi(F_gen)<=0` (INV-B-fibres-1) and (ESC), all `e_j=1` gives `W=sum_i m'_i T_i <=
K-mu/(Krs)` while `rW>=mu`, forcing `mu < Kr = deg P`: the class of unramified-escape
passports with `mu >= deg P` is excluded.

**Decisive test.** (a) Cross-check against Jelonek on controls; the saturating case
`G_2=(xy,y^2)` is computed above (two places, `max(a,b)=1` each, sum `=2=deg P`,
`Q=c^2/t^2` escaping at one, blowing up at the other — exactly tight). (b) Recompute
`T_i` from Puiseux expansions of a fibre at infinity against `sum_j f_j` from the
integral closure. (c) Mutation: break etaleness, watch `gcd(e_j,I)` degenerate. Cost
low–medium.

**Ledger check.** grep `places at infinity|branches at infinity|puncture`: no hit for
the first two, `puncture` only at 2735/3905. `blocked_inferences`:
`finite_punctures_imply_brieskorn_coherence`, `aggregate_residue_replaces_individual_punctures` concern pole ladders/residues, not place counts. Unblocked.

## INV-B-fibres-5 — Periods, not residues: `x dy` is exact on every fibre component

**Claim (PROVED-HERE).** `Q dP + x dy` is closed on `A^2`, hence `=dR`. On any component
`C` of any fibre of `P`, `dP|_C=0`, so `x dy|_C=dR|_C` is **exact**: its class in
`H^1_dR(C)` (dimension `2g_C+n_C-1`) vanishes. The `n_C-1` residue coordinates are
`R17_LIOUVILLE_RESIDUE_INVARIANT`; the `2g_C` **period coordinates** are a separate,
unused set of conditions. Cramer with `J=1` gives `dx=-P_y dQ`, `dy=P_x dQ` on `C`, so:
the class of `x P_x dQ` vanishes in `H^1_dR(C)` for every fibre component of `P` (and `y
Q_y dP` for `Q`).

**Keller input.** `J=1` for closedness of `Q dP + x dy` and for the Cramer identities.

**Why not a detector.** For a counterexample `chi(F_gen)<=0` (INV-B-fibres-1), and
`FRIEDLAND99-C52` puts the irreducible-fibre case at genus `>=2`, so the `2g` conditions
are not vacuous; they exclude every passport whose fibre components carry a nonzero
period class of `x dy`.

**Decisive test.** For explicit genus-1 and genus-2 affine plane fibres
(`P=y^2-x^3-ax`), reduce `x dy = x(3x^2+a)dx/(2y)` in the standard de Rham basis with
sympy and measure whether the period part can vanish. Positive control `P=x` (`g=0`,
condition empty); mutation: a non-Keller pair, where `Q dP + x dy` is not closed. Cost
medium.

**Ledger check.** grep `period|de Rham`: 2373, 2442–2445, 2612, 2958 are target-tube or
all-branch periods in the *target* complement; de Rham hits are target-complement `H^2`
and twisted de Rham. `blocked_inferences`:
`higher_principal_parts_give_new_local_cokernel` (REFUTED) is local-cokernel only.
Unblocked; confirm `R17` is residue-only before claiming novelty.

## INV-B-fibres-6 — Finite enumeration of the admissible numeric passport region

**Claim (EXACT-COMPUTATION, to be run).** The constraints `mu=chi(F_gen)+rW`,
`chi(F_gen)<=0` (INV-B-fibres-1), `sum_i m_i<=mu-1` (E2), `sum_i m'_i T_i <= K-mu/(Krs)`
(INV-B-fibres-4), `m_i=sum_j e_j f_j`, Jelonek's degree bound, `gcd(r,s)=1`, `K>=16`
(Heitmann) and `g(F_gen)<=(Kr-1)(Kr-2)/2` cut out a region in
`(K,r,s,mu,k,{m'_i,e_j,f_j})`; enumerate it for `K=16..20, r<=3, s<=5` and report the
empty sub-regions. Keller input is inherited from those inputs; the enumeration adds
none.

**Why not a detector / ledger check.** It produces only class exclusions, and a nonempty
region is explicitly *not* evidence for a counterexample. `blocked_inferences` has
several `no_fixed_degree_result_unrestricted_jc2` /
`fixed_degree_f2_exclusion_would_not_settle` entries: this is a sector filter only,
never progress toward closure — its stated scope. Cost low.

## INV-B-fibres-7 — Exact singularity budget of each nonproper component

**Claim (PROVED-HERE, conditional on Chau).** `h_i` is the birational image of `A^1`
under `(u,v)` of degrees `(m'_i r, m'_i s)` with one place at infinity, so its closure
has degree `m'_i s`, arithmetic genus `(m'_i s-1)(m'_i s-2)/2`, geometric genus 0:

        sum_{affine sing. p of h_i} delta_p = (m'_i s-1)(m'_i s-2)/2 - delta_infinity(h_i).

Honest caveat: `delta_infinity` is **not** determined by `(r,s,m'_i)` alone (the leading
exponents `(m'_i(s-r), m'_i s)` give only a lower bound), so as stated this is an upper
bound on the affine singularity budget.

**Keller input.** Only through Chau's `CHAU04-T1` normal form (itself a Keller theorem);
no further use.

**Why not a detector.** It fixes a passport column (singularities of `h_i`) from two
integers and, via INV-B-fibres-2, bounds the special points available to feed the
`Sigma` genus identity; passports with too many nodes/cusps on `h_i` for their
`(m'_i,s)` are excluded.

**Decisive test.** For explicit `(t^{m'r}+..., t^{m's}+...)` with small parameters:
implicitize by resultant, find affine singular points and `delta_p` (sympy Puiseux),
verify the identity, compute `delta_infinity` in the chart at infinity. Positive
controls `(t^2,t^3)` (cusp), `(t^2,t^3+t)` (node). Cost low–medium.

**Ledger check.** grep `delta invariant|Chau`: delta hits are fiber delta budgets on the
`(4,6)` compactified fiber in the `q=3` sector (1125–1130, 1390–1400); nothing computes
the singularity budget of `S_F`. `blocked_inferences`:
`chau_polynomial_parametrizations_common_point_at_infinity` (REFUTED as a closer). My
claim is a budget, not a node exclusion; it must not be reused as one.

## Rejected by the author

**Escape-direction leading forms.** At an escaping place both `P` and `Q` have finite
limits, so the weighted leading forms there satisfy `J_w(P_w,Q_w)=0` and are common
powers of one weighted-homogeneous `H`. REJECTED: this is the R24/R30 "shared signed
face" mechanism (`repeated_first_face..._independent_restriction`, REFUTED);
repackaging it adds nothing.
