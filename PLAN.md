---
active: []
reserve: []
execution:
  board: docs/discovery-queue.json
---
# JC2 plan: current state, shared gap, next steps

Programme status across all branches: [symplectic-rigidity-programme](https://github.com/itpplasma/symplectic-rigidity-programme/blob/main/PLAN.md).

## 1. Target and rules

The goal is [`docs/target.md`](docs/target.md): for every P,Q in C[x,y] with
J(P,Q)=kappa in C*, prove the four polynomial inverse identities, or exhibit an
exact noninvertible pair. Notation (R, S, L, K, mu, the full normalization A)
follows the target and [the mathematical contract](docs/agent/mathematical-contract.md).
Working rules, the win/publication/full-conjunction gates and early rejection are
in `CLAUDE.md`, [`docs/agent/rules.md`](docs/agent/rules.md) and
[`docs/early-rejection-20261005.md`](docs/early-rejection-20261005.md); they are
not restated here. Current work items live in
[`docs/discovery-queue.json`](docs/discovery-queue.json); recorded claims, scopes
and reviews live in [`docs/proof-graph.yaml`](docs/proof-graph.yaml). This plan
is a dashboard; it accepts no mathematics. JC2 is OPEN.

Status labels below: **reviewed** = independent PASS recorded in the proof
graph, at the stated scope; **author-only** = exact checks by the author, no
independent review; **literature-conditional** = imported at QUOTED-CHECKED
scope, with the stated external dependency.

## 2. Established restrictions on a hypothetical counterexample

The full, deduplicated library of accepted restrictions from the live graph,
the archived graph at c63b7036 and the literature ledger is
[`docs/restriction-library.md`](docs/restriction-library.md) (each row
citing its node or statement ID). **Search it and both graphs before claiming a
new restriction**; three of the 21 Oct "discoveries" were already there.
Summary of rows that bind every counterexample (library row IDs in brackets):

| Restriction | Scope | Status | Row |
|---|---|---|---|
| mu>1 iff A has an affine missing prime | every frame | reviewed | A1 |
| some missing prime has e>1; D_ram nonprincipal; Cl(Y) free on missing curves; constant units | every counterexample | pass | F1 |
| mu>=5 (Orevkov 2,3; Domrina 4); mu>=6 NOT established: full-text audit of Zoladek 6.12 found a one-pole scope gap (Lemma 5.5/Prop 5.11 used outside their domain; p.465 'kappa cannot be integer' fails for u(u-2)/(u-1)^2, kappa=3), independent of the criticized Lemma 4.10 ([audit](research/experiments/source-first/zoladek-612-audit-20261021/full-text-20261022/result.md), author-only) | geometric degree | literature | B1-B4 |
| g=gcd(deg P,deg Q)>=16, g not prime, g!=2p | every counterexample | literature | B5-B6 |
| max degree >=125 unless (72,108); (72,108) excluded conditionally (GGHV22 Prop 4.3 + Helali, replayed here) | degree pair | literature-conditional | B7 |
| d>=2mu+5, m_W>=2e_W+2, mu<=floor((d-2-r*tau*ceil(3/tau))/2) | original frames | reviewed | A2 |
| mu<=(1-1/K) deg P deg Q, Chau multiplicity M'<=K-1 | every counterexample | pass (Opus-only review) | A3 |
| no output of u-degree 2 or 3 in any coordinate system | every coordinate system | pass | A4 |
| balanced affine missing primes excluded | every E, every frame | reviewed | C1 |
| one linear coordinate has poles only on affine missing curves with a>M and e>=a-M+1, and has at least one pole | every source frame minimizing deg P + deg Q | [reviewed](research/experiments/cross-library/forced-ramified-direction-20261117/review.md) | [C23](research/experiments/cross-library/forced-ramified-direction-20261117/result.md) |
| mixed frame (-M,a): e>a-M (archived R30 unit-coordinate; Theorem B extends it) | per mixed frame | pass | C2 |
| weighted pole descent e<=M(deg G-3), descent to mixed frames | E-dependent frame | reviewed | C3 |
| sharp noncoprime layer: image singular at gamma(0) (PR #38); selected branch singular, A_(d-1) germ, ell>e (author-only) | per mixed frame | two derivations / author-only | C4, Cc10 |
| positive-sum mixed W: cofactor T=XY R(Z) | W-dependent frame | reviewed | D1 |
| R_U>=mu for every target coordinate; generic linear target fibre has genus >=1 | every coordinate | pass | C5, G1-G3 |
| missing curves disjoint, unibranch, A1-normalized; never meet over the affine target | actual normalizer | pass (flags) | F2-F3 |
| S_F complete reduced; components rational, A1-normalized, none isomorphic to C; one Chau ratio | every counterexample | pass + literature | E1, B14 |
| S_F not quasi-homogeneous, not a disjoint union of >=2 components, not inside fibres of a coordinate | every counterexample | pass + literature | E12, B15 |
| complement monodromy nonabelian; no proper Galois intermediate field; not nilpotent | every counterexample | pass | E2-E3 |
| fibres: none a disjoint union of lines; P not simple; P,Q not both with rational generic fibres; generic Q-fibre has >=4 punctures; F injective on no line | every counterexample | pass + literature | G6-G7, B10-B16 |
| no Newton edge of P of slope 1 | every Jacobian pair | literature | B8 |
| carrier/profile exclusions and conditional results | named carriers / open premises | various | library sections A-G, conditional rows |

Every surviving distribution in a minimizing frame contains an affine missing
curve with a>M. If the (1,-2)-weighted tops in distinguished coordinates X,Y
are powers of X(X²Y-1) up to constants, both outputs at five or six sheets
belong to Wright's ring and the cluster X²Y→1 has index two.
[Proof and other weights](research/experiments/cross-library/first-binomial-branch-20261118/result.md).
Other resonant cofactor poles and the degree pairs
consistent with the rows above remain open.

## 3. Refuted or parked bridges

None of these excludes a Keller profile; each records why an argument cannot be
completed from the stated input alone. Reopen only with a changed premise.

| Bridge | Outcome | Status | Source |
|---|---|---|---|
| Stafford certificates as a surjectivity producer | exist inside the image algebra B of every Keller pair; refuted | author-only (direct identity) | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Cyclicity of the vacuum defect M_t | holonomic, so cyclic for every mu; cannot separate mu=1 | author-only | [Stafford intake §1](docs/generalized-stafford-intake-20261021.md) |
| Generalized-Stafford fixed-anchor gluing via cancellation-parameter compatibility | the proposed falsifier has no common-frame target: no source automorphism makes both coordinates regular at a missing prime; v(X-F(Y))=v(X)<0 in a mixed frame | author-only; parked | [Stafford intake §3](docs/generalized-stafford-intake-20261021.md), [pole-ratio test](research/experiments/source-first/pole-ratio-compatibility-20261021/result.md) |
| Polar identity G_X H_Y=kappa mod G_Y plus nonsingularity | realized by a non-Keller degree-eight pair with a mixed-sign index-one missing prime | reviewed | [polar unit realizability](research/experiments/cross-library/polar-unit-realizability-20261007/result.md) |
| Second grading on the polar quotient | natural Hamiltonians do not act, even for two-shear automorphisms | reviewed | [second-grading screen](research/experiments/source-first/polar-second-grading-screen-20261007/result.md) |
| Unsigned off-fibre critical budget | refuted on non-Keller hosts | reviewed (packet review.md; no graph node) | [off-fibre budget](research/experiments/cross-library/off-fibre-critical-budget-20261005/result.md) |
| Positive Hamiltonian degree alone removes affine poles | negative-sum resonant pole survives | reviewed | [frontier](research/experiments/source-first/balanced-missing-prime-exclusion-20261007/frontier.md) |
| Degree-frontier casework beyond 125 | no literature list, finite-only method; not a route to JC2 | parked (work decision) | [degree packet](research/experiments/source-first/degree-72-108-attack-20261021/result.md), [Helali transfer](research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md) |
| Gaussian energy, moments, compactness, density; frame/Rees commutators | detectors without a source producer | parked | [early rejection](docs/early-rejection-20261005.md) |
| Idea reservoirs: 36 live-bank formulations and 202 archived (168 BP23/external proposals, 19 ledger, 15 U21; 47 groups) | zero admissions | author-only screens | [live rescreen](research/experiments/source-first/idea-reservoir-rescreen-20261021/result.md), [archived rescreen](research/experiments/source-first/archived-idea-banks-rescreen-20261021/result.md) |

Lesson (21 Oct): the archived September library holds reviewed restrictions
missing from this dashboard (Theorem B rediscovered R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION).
Before any new exclusion is claimed, search the archived graph at c63b7036
(`git show c63b7036:docs/proof-graph.yaml`) as well as the live one.

Unconditional realization ([Theorem A](research/experiments/source-first/unconditional-realization-20261021/result.md),
author-only): actual non-Keller maps realize every mixed pair (-M,a), including
gcd(M,a)>1, every e>=max(1,a-M+2), line image, f=1, any finite Keller order.
So finite-data arguments at those profiles are refuted unconditionally; the
gap e=a-M+1 with gcd>1, f>1, non-line images, several primes and W remain open.

Reciprocity ledger ([packet](research/experiments/source-first/reciprocity-ledger-20261021/result.md),
author-only): in one plane pencil, `chi(C)=2-(d-1)(d-2)+2Delta_inf-r=mu-R_aff-B`
holds exactly; plane adjunction fails for the three-variable map, so this is
plane-specific, but it gives no new restriction. The slack is the infinity
compensation `Theta=2Delta_inf-r`: singularity deltas and branches of the
level curves at infinity. This is the same object that the earlier
Camacho-Sad relation ([obstructions](docs/obstructions.md), "missing datum")
needed: the resolved boundary of the source plane at infinity.

Final round (21 Oct, author-only):
- [Parshin/foliation ledger](research/experiments/source-first/parshin-infinity-ledger-20261021/result.md):
  parked. Marked logarithmic residues reduce to principal-divisor identities;
  at a mixed E they give `M E^2 = sum of v_D(x) over adjacent D`, and that
  adjacent pole sum is uncontrolled. Coupled Camacho-Sad differences take both
  signs even on a genuine automorphism. Theta on controls: G0 9, polar 6,
  automorphisms 5 and 11; no new bound.
- [Residue-curve function field](research/experiments/source-first/residue-curve-function-field-20261021/result.md):
  non-Keller cusp families realize every sharp profile e=a-M+1 with a>M,
  including gcd(M,a)>1, to any finite order. Claimed restriction for any
  polynomial map with J(E)=kappa: at the sharp layer with gcd(M,a)>1 and a>M the
  boundary image is singular at a source-determined point (so line images are
  excluded); now independently reconstructed and merged as PR #38 (row in
  section 2). Hypothesis: with the archived Orevkov 5.2 adapter (ell=e gives a
  smooth image branch) the local fibre length over gamma(0) must differ from e.

Log BMY ([packet](research/experiments/source-first/adjacent-pole-sum-bmy-20261021/result.md),
author-only; primary PDFs moved to `literature/`): unweighted logarithmic BMY is
proportional on the actual cover (K+B pulls back exactly; square and Euler
number both scale by mu), so it bounds neither the adjacent pole sum nor Theta.
Parked. Open: fractional-boundary (orbifold) versions, where retained sheets
over S_F, which the meridian fixes, break proportionality.

Orbifold BMY ([packet](research/experiments/source-first/orbifold-bmy-retained-sheets-20261021/result.md),
author-only): crepant fractional pullback is still proportional; raising
missing coefficients to one gives a nonproportional inequality with
retained-sheet and marked-intersection corrections, but every affine-lc
standard weight leaves positive slack for all sheet counts allowed by the
plane Euler relation. No profile excluded. It also found that archived
`w4r2/proof.md:57` wrongly asserts cubic T_(2/3) effectivity (a nef divisor
has intersection -1 there); that packet's local fold identity stands.

Marked branch ([packet](research/experiments/source-first/marked-singularity-fibre-length-20261021/result.md),
author-only, review pending): strengthens PR #38 from the curve to the selected
branch: the branch through gamma(0) is singular, the normalizer germ there is
A_(d-1) (zs=t^d), and the local fibre length satisfies ell>=e*k+1>e. Removes
for example (M,a,e)=(2,6,5) with a marked node. The case (a-M)/d=1 was already
archived (R30_Y2_MAXIMAL_CYCLIC_INDEX_BOUND) and is credited.

No-go kill audit ([classification](research/experiments/source-first/nogo-kill-classification-20261021/result.md),
author-only, 350 exact checks): of 107 items (PLAN rows, 36 live formulations,
47 archived groups covering 202 IDs, early-rejection and Stafford entries), the
local-realization no-go kills NO additional idea: 67 were already dead for
recorded reasons and 40 use exact or global input (exact germs or mates,
literal-ring descent, degree bounds, infinity data, coupled places) that the
section-5 families do not reach. All reviewed theorems pass the consistency gate.
The repository's open ideas are therefore not finite-local; the gap is the
global input itself.

## Discriminant of the forced coordinate · 11 December

Parked. The discriminant of the C23 forced coordinate over ℂ(P,Q) reproduces
the genus formula and leaves the collision term free. Its by-product, that
output degrees on every affine line are k_L (r,s) with r:s = deg P : deg Q,
follows from the Jacobian identity alone and holds for automorphisms, so it
removes no source. [Proof and automorphism test](research/experiments/cross-library/line-degree-ratio-20261211/result.md)

## 4. The shared gap

Every surviving route stops at the same implication. At a mixed-sign missing
prime E of A (one source coordinate has a pole, the other positive valuation),
the SAME global polynomial outputs with the SAME constant Jacobian must force a
relation that the local data do not already contain. Precisely:

- The local picture at E is realized by non-Keller controls. The degree-eight
  polar-unit pair has the full polar identity and an actual mixed-sign
  unramified missing prime ([polar unit](research/experiments/cross-library/polar-unit-realizability-20261007/result.md));
  the family G0=s^a+s^(2a)y, H0=y has a missing line of index a and, after the
  shear X=s+y^m at a=1, J(G,Y)=1 on the whole retained line Y=0
  ([weighted §7](research/experiments/source-first/weighted-pole-descent-20261007/result.md)).
  In both, the Jacobian defect lies away from E (for a=1 on the curve
  1+2sY=0). Verified in those packets.
- In a mixed frame with weights (p,-q), every XY Z^j, Z=X^qY^p, has the same
  weight, so the cofactor space at fixed weight is infinite (weighted §7);
  positive-weight finiteness does not transfer.
- The reviewed descent frames depend on E, so local conclusions at different
  places cannot be added in one frame ([pole-ratio test](research/experiments/source-first/pole-ratio-compatibility-20261021/result.md)).
- JC2 is equivalent to "no missing prime" (section 2, first row). So the gap is
  the whole problem localized, not a side case.

Results on exactly this gap (21 Oct):

- [Local realization no-go](research/experiments/source-first/local-realization-nogo-20261021/result.md)
  (author-only; constructions checked by the controller). (i) Conditional:
  from a hypothetical Keller pair with missing prime E over the boundary curve
  f=0, `(P+P f(P,Q)^N, Q)` is non-Keller, keeps the completed DVR, residue map
  and index at E, and agrees to order N there. This alone refutes nothing, since
  both maps exist only together. (ii) Unconditional, section 5: explicit
  polynomial non-Keller maps realize every coprime mixed value pair (-M,a),
  residue degree one, line boundary image, e=a+(n-1)M, to any finite Keller
  order (e.g. `g=s+s^2y`, `H_N=-y(1+U+...+U^N)`, `J=1-(N+2)U^(N+1)`, U=1+sy).
  Hence an argument whose only Keller input is finite-order data at affine
  missing primes, with no degree bound, exact identity, infinity data or
  coupling of places, cannot exclude those profiles. Other profiles need a
  non-realizability lemma for all polynomial maps. Exact local data (J=kappa on
  any nonempty open set) is already the global hypothesis.
- [Boundary-defect transport](research/experiments/source-first/boundary-defect-transport-20261021/result.md)
  (author-only): for a generic line preimage C, `chi(C)=mu-R_aff-B` exactly,
  with R_aff the affine critical contribution (zero for Keller maps). Non-Keller
  controls pay for missing boundary with critical points (G0: R_aff=3a-1; polar
  pair: R_aff=11). The SAME identity holds for the three-variable Keller map
  (chi=-5=3-8, missing boundary, no critical points), so generic-line Hurwitz
  alone is dimension-uniform and cannot exclude anything. The reviewed slack is
  exactly `L_local-chi(C)`. The plane-specific input must bound the genus and
  punctures of C using that C is ONE plane curve aP+bQ=c of degree d.

## 5. Diagnosis and vision (strategy, hypothesis; not evidence)

Hypothesis: the gap is a local-global problem. Data at one place cannot see a
global constraint; such constraints are usually expressed by reciprocity laws
that sum over ALL places, including infinity: the residue theorem, Weil
reciprocity, Riemann-Hurwitz, the Fuchs relation. Caution (Hasse principle):
a balanced global law can still admit objects that do not exist, so any law
proposed here must be checked to FAIL on the three-variable Keller control
([control normalization](docs/control-normalization.md),
[BP23 controls](docs/bp23-controls.md)), which a dimension-uniform argument
cannot exclude.

Dimension two enters through curves: Riemann-Hurwitz, Mason-Stothers
(function-field abc), Abhyankar-Moh, Ramanujam's characterization of the
plane, logarithmic Kodaira dimension. Helali's top layer 2AD'-3A'D=t^2 is
already such a curve statement: A^3/D^2 has three branch values, a Belyi-type
(dessins) extremal problem of Davenport-Stothers type
([Helali anatomy](research/experiments/cross-library/helali-72-108-intake-20261021/anatomy.md),
[transfer](research/experiments/cross-library/helali-72-108-intake-20261021/transfer.md)).
Prior art places the conjecture at infinity in the same way: Abhyankar's
"lives at infinity" (BCW82-PTSINF, secondary), Orevkov's boundary budgets and
Neumann-Norbury links at infinity ([literature notes](docs/literature.md)).
Novelty is not claimed.

Structural consequence. The reviewed descent uses E-dependent frames that
cannot be summed. The next object is therefore ONE compactification of Spec A
over P^2, carrying the full boundary (all affine missing primes and all curves
over target infinity), with a ledger of contributions in one common frame:

1. log Riemann-Hurwitz for dP^dQ=kappa dx^dy (ramification only along missing
   primes, e=1 allowed);
2. residues along every boundary component;
3. Euler characteristic additivity 1=mu(1-chi(S_F))+chi(F^-1(S_F)), S_F the
   nonproper set;
4. Riemann-Hurwitz on the boundary curves and on the nonproper components.

Expected shape (hypothesis): in the non-Keller controls the missing-prime
contributions are balanced by Jacobian zeros; a Keller map has none, so a
missing prime must be balanced elsewhere or cannot exist. Which term would carry
that balance is not known.

Kill test, sharpened: a candidate law must not merely separate Keller maps from
the non-Keller controls (J=kappa already does that); it must FAIL for the
three-variable Keller map, which has constant Jacobian, missing boundary and
satisfies every dimension-uniform identity, including generic-line Hurwitz.
It must also FAIL on Orevkov's index-one non-flat immersion (degree 21,
deg P,Q would be 600,90). Its resolved boundary has the graph, canonical
class and output orders of a flat compactification, and it passes the
discrepancy, boundary-residue, level-curve Hurwitz, index/genus-drop and
degree-budget rows. Only rows that read v(x),v(y) at the dicritical fail:
C1 and B8 if alpha2!=0, Theorem B if alpha2=alpha3=0. The case
alpha2=0!=alpha3, a sharp profile (3,6,4), is not decided by those rows
(C4/Cc10 pending); all three positions are excluded by a pole-degree
argument on the genus-one level curves of Orevkov's rho, section 8 of the
[flatness control](research/experiments/cross-library/orevkov-flatness-control-20261109/result.md)
(section 8 reviewed in the packet, PASS, no graph node; the rest author-only).
The underlying test, pole degree of an output on the level
curves of an auxiliary polynomial against their gonality, consumes flatness.
It does not apply to the mu=5 one-pole rows (no boundary tree, no auxiliary
polynomial). On Orevkov's one-dicritical family
([packet](research/experiments/cross-library/orevkov-family-pole-count-20261110/result.md),
author-only) it is silent on Moh's (48,64) case and its series
(8(3R-1),16R), where the pencil is rational, and it excludes the whole series
(30(7R-1),30R), R>=2, which contains Orevkov's example and shares his
elliptic pencil; 211 of the 227 solutions with N<=60 are outside the tree
builder and not evaluated.

Three-variable control, mechanism
([packet](research/experiments/cross-library/three-variable-compression-20261110/result.md),
packet review with repairs applied, no graph node): the map is the universal simple root of binary cubics, with a
pencil of surfaces mapped isomorphically into planes. A plane Keller map with
a field generator of degree one in (P,Q) does not exist (Pic and Euler
characteristic of the plane plus Riemann-Hurwitz for the direction map
P^1 -> P^1), and in any dimension the nondegenerate class (independent
coefficients) forces mu=3, n=3. This adds no exclusion beyond the library
(it also follows from B13 with Abhyankar-Moh); no recorded survivor changes.

One missing prime with a simple coordinate pole
([packet](research/experiments/source-first/series-a-normalizer-20261111/result.md),
sections 1-7 independently reviewed for ramification index e=2, repairs
applied, no graph node;
[scope notes](research/experiments/source-first/series-a-normalizer-20261111/scope-notes.md)
author-only; [literature check](research/experiments/source-first/series-a-normalizer-20261111/literature-check.md)).
Notation of this paragraph: R odd >= 3 indexes Moh's series (not the ring
R of the target), n=(R-1)/2, and mu0..mu3 are the constants of Guccione,
Guccione, Valqui (GGV), not the geometric degree.
If A has one missing prime of index e=2 along which a source coordinate has
a simple pole, the full normalization is an affine A^1-bundle over P^1 with
the missing curve as one fibre, with ring `A = C[y, xy, x^2 y, x^3 y - x]`
(for general index the same holds, author-only). This is Wright's ring with
a1=0 (Wright 1997, read as quoted; the repository had its generators from
Cassou-Nogues in `research/a1-20260922/cassou-ring-scope/`), and "A
contains no Keller pair" is the simplest open case of Wright's conjecture.
67 of the 227 solutions of Orevkov's one-dicritical equations with N<=60
(author-only census; 53 degree pairs) would have this normalizer. On Moh's
series (degrees (8(3R-1), 16R), Heitmann's corner (12,4)) one elementary
automorphism of the surface makes the pair cubic and quadratic along an
A^1-fibration (fibre degrees from the author-only pole-count packet; GGV
2017, Theorem 8.12 gives the same normal form if the minimum of
gcd(deg P, deg Q) over all counterexamples is 16), and the Keller condition
becomes two equations for three polynomials in one variable; GGV 2013 have
this equation and report its cases n<=3 without certificates. Not found in
the literature searched: the link between the surface and the normal form;
a residue functional on the surface that gives the case of row C1 with one
missing prime, simple pole and e=2 in one line, and the relation
mu0 mu3 + mu1 mu2 = 0 on GGV's parameters (also read off their equation at
low order, author-only), which leaves two kinds of normal form, mu3=0 and
mu3!=0. Excluded: pairs in A that are cubic and quadratic along that
fibration with 2 deg_r P != 3 deg_r Q, for n<=3 (reviewed; exact Groebner
bases) and n<=7 (reviewed, PASS; reduction modulo p of the weighted-homogeneous
conditions with a lifting argument, n<=6 reproduced independently; logs in
[higher-n](research/experiments/source-first/series-a-normalizer-20261111/higher-n/)).
For the quadratic output in the first normal form, every rational mate
forces the cubic-mate equations. These exclude every one-term and two-term
shear in all degrees and give a necessary condition on the exponents of
longer shears. [Proof](research/experiments/source-first/series-a-normalizer-20261111/sparse-shear/result.md).
In unbounded degrees, the slope −3 can satisfy every top
coefficient equation and all equations below degree n/7 simultaneously.
[Trinomial exclusion and remaining middle equations](research/experiments/source-first/series-a-normalizer-20261111/trinomial/result.md).
For each shear degree the full equations permit only finitely many normalized
shears, all with algebraic coefficients.
[Coefficient finiteness](research/experiments/source-first/series-a-normalizer-20261111/coefficient-finiteness/result.md).
Guccione, Guccione and Valqui report solving degrees 2, 3 and 4 of their
polynomial $q_1$. On the branch studied here $q_1=2r\beta$, so these
are shear degrees 1, 2 and 3. [Their calculation, §3.5](https://arxiv.org/pdf/1310.8249v3#page=9).
The reversed coefficient equations extend the exclusion on this branch
through shear degree eight for all complex coefficients. Degree nine is the
first open case. Over totally real coefficient fields only degrees of the
form 3m²−1 survive, beginning at eleven.
[Degree eight](research/experiments/source-first/series-a-normalizer-20261111/degree-eight/result.md) · [Real embeddings](research/experiments/source-first/series-a-normalizer-20261111/degree-eight/real-embeddings.md).
Transfer of these exclusions to counterexamples specified only by total
degrees requires the entry hypothesis or GGV's theorem.
Open: the first kind for all n and the second kind beyond n=3 (reported by
GGV for n<=3, recomputed here exactly for n<=3; modulo two primes for n=4,
which is evidence only); by GGV 2013, Theorem 2, these
together are equivalent to "no counterexample has minimal degree gcd 16".
For the first kind the open statement has been narrowed
([geometric note](research/experiments/source-first/series-a-normalizer-20261111/all-n-geometric/attempt.md),
author-only): every such pair is a symmetric family of nodal cubics followed
by a shear, the symmetric families exist for every degree as finite maps
from the same surface (so they are controls for any argument that uses only
that structure), and a Keller pair needs one further condition whose first
order is U'(0) = -3. Conjecture C: no polynomial solution of the symmetric
equation 3(K^2 - K - r) = 2U(rU - r)', U(0) = K(0) = 1, has U'(0) = -3.
It implies the first kind for all n; it holds for degree <= 7 (exactly over
Q for degree <= 5, by a modular computation that lifts for 6 and 7). The
obstruction is 2-adic
([algebraic note](research/experiments/source-first/series-a-normalizer-20261111/all-n-algebraic/attempt.md),
author-only): in characteristic 2 the equation is K^2 + K = r, which has no
polynomial solution, so every solution has coefficients that are not
integral at 2; on every computed solution (degree <= 7) U'(0) has 2-adic
valuation -1 (degree 1, 3, 5), -1 or -7/6 (degree 7, exact over Q, 264
solutions), 1/2 or 3/4 (even degree), never 0. So Conjecture C for odd degree
would follow from one valuation statement: U'(0) is not a 2-adic unit. The
first-order reduction modulo 2 is consistent; a proof needs the higher
2-adic orders.
Proved for odd degree (section 7a of the same note; reviewed, repairs
applied): outside the 2-adic unit disc the dominant terms of U - 1 have odd
index, the largest coefficient of U - 1 has absolute value at least 2, and U
has an odd number of zeros in the open unit disc. Conjecture C for odd
degree follows if that number is always 1; a Keller solution needs at least
three (author-only). Reduction modulo 2 at one radius cannot decide this:
from degree 15 on it admits a configuration with three zeros. Valuations
alone (tropical bookkeeping) cannot settle the general case either: the
patterns a counterexample needs survive at degree 9 and at n=4, which exact
computation excludes; and modulo 2 the leading parts degenerate because
U = 1 + r beta^2 solves them in characteristic 2 (same note, section 7b).
No explicit description of the solutions exists of the recursive kind
([structure note](research/experiments/source-first/series-a-normalizer-20261111/all-n-structure/attempt.md),
author-only, computer-assisted for degree 4, 5): the solutions of each sign
class have full symmetric Galois group, so no solvable construction builds
them from lower degrees. Their counts, real counts and Galois groups match
fibres of the Wronski map of 2-planes of polynomials (numerology only), and
over C the values of U'(0) lie in two clusters on either side of -3
(degree <= 6).
This is not a law of the kind sought in this section: it removes a class
and gives a concrete next target, it does not explain the gap.
Numerically, Conjecture C holds on every solution computed by homotopy
continuation up to degree 13
([homotopy notes](research/experiments/source-first/series-a-normalizer-20261111/homotopy/notes.md),
author-only; complete for degree <= 10, while 3, 44 and 121 paths failed for
degrees 11, 12 and 13): |U'(0) + 3| >= 2.59 and |g'(0)| > sqrt(3)/2 on all of
them. The sharper Conjecture D, |g'(0)| > sqrt(3)/2, which implies C, is not
proved; a deformation of the factor 2/3 in (III) to a parameter kappa shows
that the analogous bound holds at every tested kappa > 1/2 and fails for
kappa < 1/2
([Conjecture D note](research/experiments/source-first/series-a-normalizer-20261111/conjecture-d/attempt.md),
author-only).
Replacing 2/3 by kappa and imposing g1 = 0 gives a finite Keller locus in kappa
for each degree. For d <= 6 (112 values) it lies in |kappa - 1/4| < 1/4,
i.e. Re(1/kappa) > 2, while (III) has Re(1/kappa) = 3/2
([Keller locus](research/experiments/source-first/series-a-normalizer-20261111/kappa-keller-locus/result.md),
computed, author-only). Conjecture E, Re(1/kappa) > 2 for every Keller
solution, implies C. Its boundary passes through kappa = 1/2, where g1 = -1.
Correction to the second kind (mu3 != 0): GGV's printed initial condition
(3.9) is wrong, and q1''(0) is a free parameter
([second-branch packet](research/experiments/source-first/ggv-second-branch-20261111/result.md);
this point passed proof review, the packet as a whole needs repairs). The
earlier exact n<=3 and modular n=4 exclusions of that kind hold only on the
slice q1''(0) = 0. With q1''(0) free: exact for n<=2, modulo primes for n=3
and n=4 (evidence only).
Conditional exclusion of (140, 56) under two boundary hypotheses (one
missing prime of index 2 with a simple pole; GGHV's F11 corner data), and of
the f1 = 0 case for three further members of its family
([packet](research/experiments/source-first/family-140-56-20261111/result.md);
reviews REPAIR, descent unreviewed as a proof). Triage of the GGHV survivors
with maximal degree in [125, 150]
([packet](research/experiments/cross-library/survivors-125-150-20261111/result.md);
reviews REPAIR): no pair is excluded unconditionally.
An everywhere submersive polynomial h has genus-two fibres h=c for c nonzero,
each with a degree-six unramified affine map given by a second polynomial T.
The pair has a ramified missing curve and J(h,T)=-6h^3. These fibre data coexist
with Jacobian zeros on h=0. [Earlier fibre examples](research/experiments/source-first/plane-curve-law-20261111/result.md)
and [reviewed genus-two example](research/experiments/cross-library/forced-ramified-direction-20261117/result.md#a-positive-genus-submersion-for-comparison).

Global mechanisms from other fields (strategy; status of prior use in brackets; full inventory with literature to verify in [global mechanism ideas](docs/global-mechanism-ideas-20261021.md)):

| Mechanism | JC2 reading | Plane-specific? |
|---|---|---|
| Monodromy / Riemann existence | `C^2\F^-1(S_F) -> C^2\S_F` is a connected degree-mu etale cover; a meridian of S_F fixes retained sheets and has cycles of length e_E on missing ones, and meridians generate pi1, so some e_E>=2 (census input) | braid relations of S_F only through a plane section; Zariski-Lefschetz makes them dimension-reducible |
| Open-surface theory: log Bogomolov-Miyaoka-Yau, Kawamata, Lin-Zaidenberg, Abhyankar-Moh | S_F has rational components (JEL93-T15; one place at infinity each is recalled, to verify); the etale cover above preserves log Kodaira dimension | yes: surface-only Chern inequality [target-side orbifold BMY stalled before the plane entered: `research/coord-20260922/w4r1-bmy-target-slack-oracle/`] |
| Plane-curve genus and places at infinity of level curves aP+bQ=c | the slack `L_local-chi(C)` of the transport packet | yes (plane curves of degree d) [running: reciprocity ledger] |
| Fibres of P (Suzuki formula, rational generic fibre implies invertible) | all topology change of P is at infinity | yes [Kaliman-direction work, archived] |
| Arithmetic local-global (mod p bijectivity, Chebotarev) | invertibility as a statement over almost all primes | no: dimension-uniform, fails the three-variable test |
| Residue theorem on level curves C | for dQ restricted to C it is exactly Riemann-Hurwitz, i.e. the transport identity | no: dimension-uniform |
| Two-variable Grothendieck residues (Euler-Jacobi on P^2) | `sum over the mu preimages of h/J` equals minus the residues at infinity; exact, but infinity terms are uncontrolled because Keller tops are dependent | partly; killed as a proof, usable as a ledger column [unconventional ideas #11] |
| Parshin reciprocity (two-dimensional residues on a surface) | polynomial forms g dx^dy are exact, so all flag residues vanish (refuted, [PR #37](research/experiments/cross-library/parshin-polynomial-residue-no-go-20261021/result.md)); only non-exact logarithmic forms or tame symbols with the x,y marks remain | surface-level law; log-form version untested |
| Maximum principle, plurisubharmonic exhaustions, volume | volume and energy arguments reduce to the unit-determinant volume identity | no new input so far [Gaussian packets, early rejection] |
| Anomaly inflow (physics) | a boundary defect must be cancelled by a bulk term; Keller maps have no bulk (no Jacobian zeros) | analogy only; it is the ledger picture |

## 6. Systematic plan

Each step has an entry condition, an exit and a stop. Steps run in order;
step 4 is not admitted before step 3 exits.

1. **Collect the running results.** Entry: the two jobs in section 4 finish.
   Exit: each result labelled, reviewed if it will carry weight, and its
   BEFORE/AFTER recorded. Stop: an OOM, timeout or missing file is reported as
   such, never as emptiness.
2. **Reciprocity ledger in one compactification.** Entry: step 1 closed. Write
   every term of section 5 for one fixed compactification and frame. Exit: the
   ledger is an exact identity on (i) the a=1 and degree-eight non-Keller
   controls, (ii) genuine automorphisms of unrestricted degree, (iii) the
   three-variable control's analogue, which it must NOT exclude. Stop: if the
   ledger is only a restatement of known identities (Euler, volume, norm
   budget) with no term sensitive to Jacobian zeros, record that and park.
3. **Locate the violated curve law.** Entry: step 2 exits with a ledger exact
   on controls. Identify a two-dimensional curve statement (Riemann-Hurwitz,
   Mason-Stothers, Abhyankar-Moh type) that a mixed-sign missing prime with no
   Jacobian zero violates, or locate the exact term that balances it.
   Exit: a reviewed restriction removing a nonempty profile class, or a precise
   statement of the balancing term. Stop: the term is realized by an exact
   construction compatible with all reviewed restrictions.
   Next, in order (decided 2026-11-12):
   (i) a barrier suite that every candidate law must pass before a proof
   attempt: x + x^p in characteristic p (needs characteristic 0), Pinchuk's
   real map (needs a constant Jacobian, not a nonvanishing one), non-injective
   holomorphic maps with Jacobian 1 (needs polynomial behaviour at infinity),
   the pairs (h, T) with J = phi(h) of the
   [plane-curve packet](research/experiments/source-first/plane-curve-law-20261111/result.md)
   (needs more than one level curve), automorphisms of unrestricted degree
   (must not be excluded) and the three-variable control;
   (ii) the [genus-two submersion](research/experiments/cross-library/forced-ramified-direction-20261117/result.md#a-positive-genus-submersion-for-comparison)
   supplies the requested positive-genus fibre test.
   (iii) the weakest law that reads the pair rather than one level curve
   (degree of the image curve of the missing prime; Keller along the missing
   prime across all members of the pencil), run through (i) before any proof;
   (iv) apply the pending review repairs to the GGV (3.9) correction and the
   plane-curve refutation.
   In parallel, as a sharp sub-result rather than a route to JC2: Conjecture D
   (|g'(0)| > sqrt(3)/2) by continuation in kappa, which would settle the first
   kind of GGV's normal form for all n. Finite exclusions ((140,56) for m >= 3,
   survivors in [125,150], n = 5 of the second kind) are not prioritized.
   Candidate formalisms in order: plane-curve genus (fibre tests above), Parshin
   two-dimensional residues on a compactification of Spec A (queued), log BMY
   at the step where the source plane enters (after the Jelonek one-place
   statement is verified).
   Parallel finite route, the mu ladder: for fixed mu the boundary case tree
   is finite (transitive monodromy in S_mu generated by meridians that fix
   retained sheets and act by e-cycles on missing ones, Orevkov's local-degree
   identity sum<=mu-1, some e>=2). mu=4 is already excluded (Domrina 2000,
   AUDIT-DOM00-T1); mu=5 is claimed by Zoladek 2008 Thm 6.12, but the
   full-text audit found a one-pole gap, so mu=5 is the first open rung.
   Heitmann 1990 Prop. 1.10 does not repair it (its |v(w)|=1 clause keeps the
   one-factor form); at Zoladek's predecessor budgets the nonzero-limit
   one-pole rows are (h,s,kappa,mu_D,deg c) = (2,1,3,1,2), (2,2,2,2,1),
   (3,1,4,1,3), (3,3,2,3,1) plus a zero-limit family
   ([repair attempt](research/experiments/source-first/zoladek-one-pole-repair-20261022/result.md),
   author-only). Closing mu=5 needs a polynomiality obstruction at the first
   unremovable one-pole chart. All four rows and the zero-limit family are
   realized by rational exact-J degree-five maps with S5/A5 monodromy
   ([mu=5 packet](research/experiments/source-first/mu5-one-pole-obstruction-20261022/result.md),
   author-only); they fail only the plane: their source U has chi(U)=0, and
   Orevkov's identity mu = chi(source) + affine boundary cost gives cost
   h+(5-h)=5 > mu-1=4. The uniform candidate "an unremovable one-pole chart
   forces affine boundary cost >= mu" is PARKED: the controls' cost=mu follows
   from chi(U)=0 alone, independently of their chart, and an exact
   perturbation keeps the row while changing the boundary
   ([boundary-cost packet](research/experiments/source-first/one-pole-boundary-cost-20261022/result.md),
   author-only). Reopen only with a complete-pair specialization lemma forcing
   affine descendants with sum e_i + sum(d_z-e_i) >= mu. mu has no
   degree-free bound (4<=mu<=(d-5)/2), so the ladder alone cannot finish JC2;
   the aim is an exclusion mechanism that is uniform in mu.
   Parallel concrete route, Wright's ring: decide whether
   `C[y, xy, x^2 y, x^3 y - x]` contains a Keller pair (queue item
   `wright-ring-index3`; ramification index e=2, Danilov-Gizatullin index 3).
   Sub-questions in order: (a) the two-equation system of the series A packet
   for all n (leads: scope notes, section 7); (b) the second kind of GGV's
   normal form (mu3 != 0) beyond n=3; (c) the other families in this ring,
   which appear to be organized by one chart type each (scope notes,
   section 4, hypothesis; the first is the family F11 of Guccione, Guccione,
   Horruitiner, Valqui with (140,56)); (d) a descent that brings an arbitrary
   pair in the ring to such a chart. By GGV 2013, Theorem 2, (a) and (b)
   together are equivalent to the minimal degree gcd exceeding 16, which
   their conjecture mu1 = mu2 = 0 would imply. A solution of any of these
   systems is a counterexample to JC2 and must be checked as such.
4. **Only then producers.** A producer is a source-forced proof of the missing
   relation from step 3. At most one unsupported producer per attempt.

Win gate: progress means completing JC2, an exact counterexample, a new
unconditional restriction removing a nonempty class, or a decisive bridge
refutation. Publication gate: a detector, criterion or representation is not a
packet unless the same work shrinks the surviving class or refutes a serious
bridge. Resources: the acluster/scluster A/B/C campaigns stay stopped; collect
existing results only.

## 7. Repository state

- History archive: branch `archive/main-before-text-only-20260926` (remote) is
  slimmed to tip 90a90ecc; bulk payloads are gone, the c63b7036 history is
  intact (an ancestor of the tip). The proof graph's `metadata.archive` and
  `recent_archives` point there.
- Python: `.venv` created with uv; use `.venv/bin/python` for repo scripts.
- Literature PDFs are gitignored under `literature/`
  (fetched by `scripts/fetch_literature.py`); records live in
  [`docs/literature-statements.yaml`](docs/literature-statements.yaml) and
  [`docs/literature.md`](docs/literature.md).

## 8. Where things are

- `.venv/bin/python scripts/proof_context.py status`: work items and blocks.
- `.venv/bin/python scripts/proof_context.py job ID`: one question with its context.
- `.venv/bin/python scripts/proof_context.py ideas 'terms'`: idea reservoir search
  (ideas are not accepted facts).
- `.venv/bin/python scripts/proof_context.py legacy-job ID`, `graph`, `validate`:
  historical jobs, graph views and consistency.
- Dispatch only proposes work; it launches nothing and needs a fresh runtime
  observation. Sol is the default worker/reviewer profile; capacity is a
  ceiling, not a target.
- Evidence: packets under `research/experiments/{source-first,cross-library}/`,
  each with result.md and, when reviewed, review.md; acceptance only in
  `docs/proof-graph.yaml`. Method rationale:
  [`docs/research-programme.md`](docs/research-programme.md).
