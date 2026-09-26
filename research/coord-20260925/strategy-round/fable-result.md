# STRATEGY/PROPOSAL: Claude Fable, seed A (global algebra of the polynomial source)

25 September 2026. Base `b0a75568590c51ad77e8bad553e75a6602b5c758`. Strategy only:
no proof claim, no promotion, no state edit. Notation as in `docs/target.md`
(`R=C[P,Q]`, `S=C[x,y]`, `A` the normalization, `X=Spec S`, `Y=Spec A`, `Z=Y\X`
the missing curves, `Delta=S_F`, `U=A^2\Delta`); lift derivations `nabla=D1`
(`nabla P=1`, `nabla Q=0`) and `delta=D2` (`delta Q=1`, `delta P=0`) as in
`docs/keller-lift-and-operator-boundary.md`. Exact checks cited in the tables:
`fable/h1h3-check.py` with output `fable/h1h3-check.txt` (sympy, `timeout 120`).

## 0. Seed-A audit: which global inputs exist and where each is already consumed

STRATEGY. Seed A offers exactly four global properties of the polynomial source
that are not chartwise. Each already has an owner; the table is the reason the
verdict below admits nothing new from this seed.

| Global input of `S=C[x,y]` | Exact form used | Owner / status |
|---|---|---|
| Topology: `H^*_dR(A^2)=C`, `Pic=0`, `O(A^2\C)^*=C^* x Z^{#comp C}`, `chi=1` | `nabla` bijective on `M=S/delta S`; `Cl(Y)=Z^{k}` free on `Z_j`; no monodromy-fixed class; Suzuki defect sum | `docs/keller-gauss-manin-poles.md`, `docs/finite-boundary-carrier.md` Thm K, COVERING lanes (E5) |
| Degree filtration / Newton polygon / AMS | leading forms dependent; Heitmann `gcd>=16`; Moskowicz 2.6/2.7 (E3); Makar-Limanov polytope | W16 filters, NEWTON_SOURCE_MARKS, NEWTON_LINK |
| Absence of affine poles (`P,Q in S`) | `v_{L_inf}(P)<0` and `q<=2M-1` (volume-poles H3 separation) | UFC_SIGN volume-discrepancy |
| `A` as f.g. algebra, `Y` a normal affine surface with an open `A^2` | `kappa-bar(Y)=-inf`; BGV 11.2 A^1-fibration for irreducible `Z` | OPEN_SURFACE, W16 boundary-prime-count (`k>=2` premise unproved) |

STRATEGY Claim S (structural, falsifiable). By HTT Thm 3.2.3 and 6.1.5 (direct
image of a holonomic, resp. regular holonomic, module under any morphism of
smooth varieties), `S=F_+O_X` with the Keller-lift action is a regular
holonomic module on the target plane; `R=O_{A^2}` is its trivial submodule and
`V=S/R` is the trace-zero quotient. Every lift-module invariant proposed so
far (Gauss-Manin system `M=V/delta V`, its residues, the Fourier transform,
characteristic cycle, Hodge and weight filtrations, division indices) is a
function of three data: (i) `V|_U`, the rank `mu-1` reduced permutation local
system of the etale cover (covering-lane data); (ii) codimension-one germs of
`Y -> A^2` at the missing primes, i.e. `(q,e,f)`, discrepancies and quotient
germs (exactly what H1, H2, H4 reproduce); (iii) `H^*_dR(A^2)=C` and
`O(A^2)^*=C^*`. Consequences: no lift-module invariant can fail on a formal
ledger (H2, H4) unless it uses gluing to one surface, and its `A^2`-specific
content is exhausted by the three reviewed or author-level facts in the first
table row. Falsifier of Claim S: exhibit one lift-module invariant not
determined by (i)-(iii); the candidate places are the extension classes of `V`
across `Delta` beyond local monodromy, which I checked are fixed by (ii).
Claim S is the argument that none of the Seed-A shapes passes the bar without
a new external theorem; it is not a proof of impossibility.

Kept as exact facts (author level): after Kaliman reduction the `delta`-locally-
nilpotent part of `S` is exactly `R` (induction on nilpotency order with the
slice `Q`), so `delta`,`nabla` are injective on `V`, `V=0` iff `mu=1`, and the
Koszul complex of `(nabla,delta)` on `V` is exact since `H^*_dR(A^2)=C` lives in
`R`. On H1 the lift's Koszul `H^1` is nonzero: `dx/x=a dP+b dQ` with polynomial
`a=Q_y/(24x)`, `b=-P_y/(24x)` (`fable/h1h3-check.txt`).

## 1. Mechanism IGM: invariant-free, weight-graded Gauss-Manin filter (seed A)

PROPOSAL. Exact statement. Let `(P,Q)` be a polynomial Keller pair with `P`
Kaliman-reduced (KAL93-T1: every fibre irreducible). Let `Sigma` be the set of
atypical values of `P`, `F` a generic fibre with genus `g`, `n` places at
infinity, `r=b_1(F)=2g+n-1`, and let `D_1..D_{k_P}` be the P-dicritical divisors
of one resolution, with `deg(P|_{D_i})=d_i`, so `n=sum d_i`. Then for every such
pair:
- (a) `H^0(A^1\Sigma, R^1P_*C)=0`: no monodromy-invariant class in `H^1(F)`.
- (b) `gr^W_2 H^1(F)=C^{n-1}(-1)` is the reduced permutation module of the
  monodromy on the `n` places, and `dim (gr^W_2)^{pi_1} = k_P-1`.
- (c) The connecting map `(gr^W_2)^{pi_1} -> H^1(pi_1(A^1\Sigma), W_1H^1(F))`
  is injective; hence `k_P-1 <= 2g(|Sigma|-1)`, and `|Sigma|=1` forces `mu=1`.
- (d) `sum_{a in Sigma} (chi(F_a)-chi(F)) = r`; with eq. (10) of
  `docs/keller-gauss-manin-poles.md` this reads `sum_a rank(T_a-I)=r`.
Proof sketch (author level, needs review): (a) from Leray for the locally
trivial fibration over `A^1\Sigma`, `b_1(A^2\P^{-1}(Sigma))=|Sigma|` because
`H^1(A^2\C,Z)=Z^{#comp C}`; (b) from the residue sequence
`0->H^1(F-bar)->H^1(F)->(+)_{places}C(-1)->C(-1)->0`, orbits of the places
being the `D_i`; (c) from the long exact sequence of `0->W_1->H^1->gr_2->0`
and `dim H^1(F_m,W_1)=(m-1)2g` for the free group of rank `m=|Sigma|`; (d)
from `chi(A^2)=1` and additivity of `chi` over the fibration.

Global input (B3): `H^1_dR(A^2)=0`, `Pic(A^2)=0`, `O(A^2)^*=C^*` and `chi(A^2)=1`,
applied to the whole polynomial `P:A^2->A^1`, not chartwise.

Separation table (B1):

| Control | Computation | Failing step |
|---|---|---|
| H1 | `P=x^2 z^4+4z` is constant (`=4`) on the retained line and `P-4=x^2(...)` (`fable/h1h3-check.txt`): on `X'=A^2\{x=0}` the fibre `P=4` gains the extra component, so `b_1(X'\P^{-1}Sigma')-|Sigma'|>=1`; the class of `dx/x` restricts to a nonzero invariant on every fibre (`x` is a nonconstant unit on `P=c`). (a) fails; (d) fails: the defect sum is `r'-1` since `chi(X')=0`. | `b_1(A^2\C)=#comp C`, i.e. units and `Pic` of the actual plane |
| H3 Kummer | source `C*xC` in `(s,t)`, `P=t` is a trivial fibration with fibre `C*`: `H^0(A^1,R^1P_*C)=H^1(C*)=C`. (a) fails; (d): `0=r'-1`. | same |
| H3 `P=y/x` | fibres `y=cx` in `x!=0` are `C*`; `H^0=C`. (a) fails. | same |
| H2, H4 | inapplicable: (a)-(d) are cohomology of the actual fibration `P:A^2->A^1`; the ledgers carry `(q,e,f,v(D_b))` and polar-degree sums, which determine neither `Sigma`, `g`, `k_P` nor a local system. The reason is polynomiality: only for `P` regular on all of `A^2` are `P-a` the sole units of `A^2\P^{-1}(Sigma)`. | no surface to evaluate on |

B2: (a) is a global vanishing, not a datum of any single fibre, germ or
valuation vector; the H1 control has the same missing-boundary germs and a
one-dimensional invariant space. B4: strictly weaker than the target ((a)-(d)
are necessary conditions; their conjunction is not known to force `mu=1`);
consumer: COVERING_CASE_ASSEMBLY source-admission audit (E5 first gap) and
KALIMAN_NODROP, as necessary conditions on the P-family of a carrier.
Nearest negative space: "mixed-Hodge or perverse extension of retained local
system" (parked at `7bc628e6`: no precise obstruction, no cheap falsifier), the
note's remark on `cap_a ker(T_a-I)`, and the retired UFC monodromy classes.
Difference: (b)-(d) are the precise obstruction and the H1/H3 rows are the cheap
falsifier; the target is carrier admission, not a UFC sign.
First falsifier: a rational exact-J pair with `P` polynomial, all fibres of `P`
reduced and irreducible on `A^2`, and `Q` with an affine pole. On such a pair
(a) holds unchanged (the pole curve would be a fibre of `P`, so no extra unit),
and IGM separates nothing. The order count in section 3 makes the generic case
impossible (`m=n+1>=2`); the degenerate branch is open and is the first job.
Two-day checkpoint (one Luna worker): prove (a)-(d) at scope with the three
controls as negative checks; settle the degenerate branch of the falsifier;
apply (c),(d) to the frozen degree-eleven R4 carrier and list exactly which
P-family data (projection of `Delta` to the P-line, `k_P`, `d_i`, `Sigma`) the
carrier does not yet fix. Proposed output path:
`research/jobs/COVERING/source-geometry-imports/igm-filter/result.md`.
Literature: Dimca-Saito arXiv:math/9906129v2 Thm 0.3, Prop 1.3 (already
adapted in the note); Deligne LNM 163 II.5.4-5.6; Friedland 1999 Ann. Polon.
Math. 72, Thm 2.5/2.11, Cor 5.2 (`g>=2` for noninvertible with irreducible
fibres; registry line 80); Kaliman 1993 (KAL93-T1); Suzuki, J. Math. Soc. Japan
26 (1974) 241-257, the `chi` formula (not in `literature/`; needed only for (d));
Steenbrink-Zucker, Invent. Math. 80 (1985), for the VMHS and its extension
classes in (c) (not in `literature/`). Missing actual-source adapter: no packet
supplies the P-family (braid) data of any carrier; the carrier in E5 fixes one
fibre and its Q-cover only.

## 2. Declared failed: coordinate-line closure of the missing curves (seed A)

PROPOSAL, FAILED at B1. Statement considered: for each source coordinate `x`
at most one missing curve `Z_j` has `v_j(x)>=0` with `x|_{Z_j}` nonconstant,
and then of degree one (the closure in `Y` of a generic line `x=c` adds at most
one point, and every point of `Z` with `x=c` lies on it). Correct, but it is
the line-pencil geometry: the only divisor with `0<deg(x|_D)<inf` is the first
blowup over `[0:1:0]`. It holds unchanged on H1 and H3, adds nothing to the
marked-source data, and is retired here.

## 3. Mechanism MFC: P-only multiplicity test on retained curves (seed A, chart admission)

PROPOSAL. Exact statement. Let `P in S` and `Q in S[1/h]` with `dP ^ dQ = kappa
dx ^ dy`, `kappa != 0`, and suppose `Q` has a pole of order `n>=1` along the
affine curve `C={h=0}` with unit `u`, `Q=h^{-n}u`. Then `P|_C` is a constant
`a`, and writing `P-a=h^m P_1` (`h` not dividing `P_1`), the local expansion
`dP^dQ = h^{m-n-1}[ -n u dP_1^dh + m P_1 dh^du + h dP_1^du ]` forces `m=n+1>=2`
unless the bracket vanishes along `C`, which requires `u = c P_1^n mod h` (the
degenerate branch). Consequently, for every actual Keller pair, no curve at
finite distance on which `P` is constant is a multiple fibre component, because
`dP != 0` on `A^2`; and every chart model of a Keller source in which some
retained curve carries a pole of one output exhibits the other output as a
multiple fibre component along that curve, computable from that output alone.
Global input (B3): the whole-pair Keller identity as one equation in `S` at
retained affine points, plus `Q in S` (no affine pole).

| Control | Computation | Failing step |
|---|---|---|
| H1 | `P-4=x^2(x^8y^4+...+4y+1)`, `m=2`, `n=1` (`fable/h1h3-check.txt`): the retained line is a double fibre component of `P`; a Keller `P` has `dP!=0` there. Fails. | regularity of `Q` on the retained line |
| H3 Kummer | `P=xy^{1-n}-y^{-n}` and `Q=P^3+y^n/n` both have affine poles along `y=0`; hypothesis `P in S` fails for both outputs, the test is inapplicable, and the model fails polynomiality of `P` outright. | `P in S` |
| H3 `P=y/x` | with roles swapped, `Q=-x^2/2` is the polynomial output and `Q-0=-x^2/2` has `m=2=n+1` along the polar line `x=0` of `P`: the test fires. Fails. | regularity of `P` on `x=0` |
| H2, H4 | inapplicable: the ledgers carry no polynomial and no retained curve with an output constant on it (H2's retained `H=(x=0)` has `e_H=f_H=1` and no `P`-value). The reason is polynomiality: the test is the multiplicity of `P-a` in the polynomial ring along an affine curve. | no polynomial to expand |

B2: the multiplicity `m` is an affine valuation datum, not a missing-boundary
datum; the repository counter-models (H1, the finite-quotient germ) are
precisely models whose missing-boundary data are complete while the affine
side is absent. B4: not an intermediate claim about Keller pairs (they pass
trivially); it is an admission filter: a chart model (W16 `q,e,beta` charts,
finite invariant germs) is admissible only if its rational source pullback has
reduced fibres of both outputs along every retained curve. It retires the H1
class at the cost of one factorization per model. Nearest negative space:
"more pointwise Jacobian jets" (rejected) and the memo's demand for "full
source membership": MFC is not a jet at the missing boundary and does not
prove membership; it detects a membership failure from `P` alone. First
falsifier: a rational exact-J pair in the degenerate branch (`u = cP_1^n`
mod `h`) with `P` reduced along `C`; then MFC misses the pole and fails B1 on
that new control. Two-day checkpoint: decide the degenerate branch exactly
(the cascade `D(x^iy^j)=p_0 j x^iy^{j-1}+(2j-i)x^{i+1}y^j` for `P=xp_0+x^2y`
suggests no polynomial correction, but the rational case is open); if closed,
state MFC as a lemma and run it on every admitted W16 chart model. Output
path: `research/jobs/W16/strategy-astra-max-20260925/continuation-c1feaf2/children/mfc-retained-multiplicity/result.md`.
Literature: none beyond the Keller identity; the source-pullback formula of
the finite-quotient-germ packet is the actual-source adapter, and it is
already exact for H1.

## 4. Short verdict on seed C (separate the controls)

STRATEGY. Minimal violated property per control: H1 violates `Q in S`, equivalently
`dP != 0` along the affine polar curve (section 3: that curve is a double fibre
component of `P`). H3 Kummer violates `P in S` and `Q in S`; H3 `P=y/x` violates
`P in S` and also `v_{L_inf}(P)<0`. H2 and H4 violate gluing: their
codimension-one numbers are the reductions of no single normal finite
`R`-algebra `A` in `S`. The single statement covering all four is "both outputs
are polynomial on all of `A^2` and all boundary data come from one `A`", which
is the target's hypothesis, so no seed-C statement passes B4 as an intermediate
claim. Favre-Jonsson eigenvaluations concern polynomial maps of `A^2`; the
controls are not such maps, so the theory separates them by hypothesis only,
and the dynamical degree is not `mu` (`docs/queue/valuative-dynamics.yaml`).
Recommendation: keep VALUATIVE_DYNAMICS at prior 1; if anything runs there,
only the existing `volume-falsifier` job, the seed-C question in executable form.

## 5. Adversarial self-assessment

Likeliest hidden assumptions. IGM: that eq. (10) of the Gauss-Manin note (defect
equals `rank(T_a-I)`) transfers as reviewed; it is an author proof. And that a
carrier's P-family data can be pinned from single-fibre data; probably they
cannot, which would make IGM a filter with nothing to filter. MFC: that the
degenerate branch is empty; if a rational exact-J pair with `P` reduced along
the polar curve of `Q` exists, MFC fails B1 on it and IGM's H1-type row also
weakens. Claim S: that the extension of `V` across `Delta` is fixed by the
missing-prime germs; if a lift-module invariant sensitive to a global gluing
datum exists, Claim S is wrong and Seed A reopens.
First observation that would make me abandon each: IGM, if (c) turns out to be
implied by Riemann-Hurwitz on the `D_i` plus Suzuki (then it is an Euler
squeeze in disguise, a forbidden inference); MFC, one degenerate-branch
example; Claim S, one invariant outside (i)-(iii).

## 6. Verdict

STRATEGY. No seed-A mechanism merits a new pilot package now. The four global
inputs of the polynomial source (section 0) are each owned by an existing
consumer, and Claim S says every further lift-module construction reduces to
covering data plus codimension-one germs plus `H^*(A^2)`. IGM is worth one
bounded two-day worker job inside the covering admission audit and MFC one
half-day exact job inside the W16 continuation, both as filters, not discoverers.
The exact missing external input is a structure theorem for
normal affine surfaces `Y` containing `A^2` with a reducible boundary curve
(`k>=2` components), the many-prime extension of Borisov-Gabber-Vasiu
arXiv:2609.05746v1 Theorem 11.2, which is the only known theorem whose
hypothesis is the global algebra of `A` rather than its codimension-one shadow;
until it exists, or until a Keller-specific `nabla`-stability of the Deligne
lattice (eq. (14) of the Gauss-Manin note) is proved by a method not factoring
through the covering data, seed A supplies filters only.
