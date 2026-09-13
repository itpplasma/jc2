# Prior-art audit: all-polar effective root and immersed-source Keller reductions

13 September 2026. Scoped literature/provenance audit against `jc2/main`
`1f414a95d157b598a5f718825de0e6132bea8f3e`.

This note audits only the two newest theorem packages:

1. `all-polar-window-and-effective-root.md`;
2. `immersed-source-cyclic-keller-reduction.md` and
   `nonmonic-immersed-squarefree-keller-reduction.md`.

It is **not** a historical novelty certificate, does not change proof status,
and does not claim JC2. Older Abhyankar--Moh/Moh root-configuration literature
is large and partly difficult to search. Every negative search result below
therefore means only: **no exact match was located in this scoped audit**.
A publication-level priority claim still requires a specialist, lemma-by-lemma
human comparison with the original sources.

## 1. Executive verdict

The strongest safe conclusions are:

* The language of approximate roots, fractional powers, Newton/Puiseux
  resolution, edge-by-edge radical/power conditions, polynomiality conditions,
  root configurations, meromorphic Jacobian pairs, degree reduction at
  infinity, integrality/conductor arguments, Luroth, Riemann--Hurwitz and
  finite cyclic invariant rings is **inherited technology**.
* In particular, Makar-Limanov--Trakhtenberg, *Properties of a Jacobian mate*
  (MPIM preprint 2024-33; Sao Paulo J. Math. Sci. 20, article 16 (2026), DOI
  `10.1007/s40863-025-00520-4`) is close prior art for the claim that rational
  powers/radicals attached to successive Newton edges satisfy polynomiality
  conditions. It contains a `Lemma on radical` and later explicit
  `polynomiality conditions` along the Newton-resolution chain. Therefore the
  repository must **not** claim novelty merely for "powers at every polar
  edge" or "successive radicals become polynomial".
* No exact published statement was located for the stronger conjunction proved
  in `all-polar-window-and-effective-root.md`: one fixed active denominator
  `N=p/g` is forced at every discrete source valuation with `v(x)>=0` and
  `v(P)<0`; the resulting local roots are then globalized to the single
  **original polynomial**

      R=(P^(1/N))_+=(P^(g/p))_+ in C[x,y],

  with the same bounded source paths as `P`, `v(R)=v(P)/N` on every polar
  path, both integrality directions

      R integral over C[x,P],     P,Q integral over C[x,R],

  equality of the two integral closures in `C(x,y)`, and the explicit source
  projection drop `beta*p -> beta*g`. This is a **candidate strengthening / new
  interface theorem**, but with **high prior-art overlap** because of the
  Makar-Limanov--Trakhtenberg radical/polynomiality machinery.
* No exact match was located for either immersed-source theorem that starts from
  the stated original polynomial source model, **constructs a new full
  polynomial Keller pair of strictly smaller ordinary degrees**, proves that
  new pair is itself noninvertible, and then contradicts global minimality.
  These are the strongest candidate-novel scoped theorems in this audit.
* Consequently, the corollary that a globally minimal surviving gap-two cubic
  must lie in the **cuspidal** rather than immersed squarefree/triple-root
  subfamilies also had no exact match located. The word `cuspidal` itself and
  singular-curve phenomena at infinity are of course classical; only this
  exact reduction consequence is a candidate new result.

## 2. Closest inherited literature

### 2.1 Approximate roots and root configurations

Classical sources include:

* S. S. Abhyankar and T. T. Moh, *Newton-Puiseux expansion and generalized
  Tschirnhausen transformation I, II*, J. Reine Angew. Math. 260/261 (1973).
* S. S. Abhyankar and T. T. Moh, *Embeddings of the line in the plane*,
  J. Reine Angew. Math. 276 (1975), 148--166.
* T. T. Moh, *On the concept of approximate roots for algebra*, J. Algebra 65
  (1980), 347--360.
* R. Biggers, T. T. Moh, M. Fried, *On the Jacobian conjecture and the
  configurations of roots*, J. Reine Angew. Math. 340 (1983), 140--213,
  DOI `10.1515/crll.1983.340.140`.

These make approximate roots, characteristic/root configurations, Newton
transitions and degree-reduction ideas inherited. The present effective-root
theorem can only be compared at the level of its **uniform fixed-N global
source projection and normalization conclusions**, not at the level of using
fractional powers or root clusters.

### 2.2 Meromorphic Jacobian pairs

Abhyankar--Assi, *Jacobian of meromorphic curves*, Proc. Indian Acad. Sci.
(Math. Sci.) 109 (1999), 117--163, DOI `10.1007/BF02841532`, derives
factorizations of Jacobians from contact structures of meromorphic curves.
Their *Jacobian pairs*, arXiv:`math/0209159` (2002), studies meromorphic
Jacobian pairs in one variable over meromorphic series in another, formulates
meromorphic Jacobian conjectures and revisits Newton polygons.

This is directly adjacent to any source-chart argument with a monomial
Jacobian in a reciprocal parameter. It prevents a novelty claim based on the
mere passage to `C[r,w]`, a Jacobian proportional to a power of `w`, or the use
of meromorphic source expansions.

### 2.3 Modern Newton/minimal-pair restrictions

Relevant modern sources include:

* J. A. Guccione, J. J. Guccione, C. Valqui, *On the shape of possible
  counterexamples to the Jacobian Conjecture*, J. Algebra 471 (2017), 13--74,
  arXiv:`1401.1784`.
* J. A. Guccione, J. J. Guccione, C. Valqui, *The two-dimensional Jacobian
  conjecture and the lower side of the Newton polygon*, arXiv:`1605.09430`
  (journal version accepted/in press 2026).
* L. Makar-Limanov, *On the Newton polyhedron of a Jacobian pair*, Izvestiya
  Math. 85 (2021), DOI `10.1070/IM9067` / `10.4213/im9067`.
* L. Makar-Limanov, *On the shape of a counterexample to the two-dimensional
  Jacobian conjecture*, Serdica Math. J. 51 (2025), 299--314, DOI
  `10.55630/serdica.2025.51.299-314`.
* K. Lee and L. Li, *On the two-dimensional Jacobian conjecture: Magnus'
  formula revisited, IV*, arXiv:`2408.01279` (2024).

These papers already impose strong edge/corner restrictions on hypothetical
minimal counterexamples and develop generalized fractional-power/Magnus
expansions. The repository should not market the effective-root result as the
first approximate-root or Newton-boundary restriction for minimal pairs.

### 2.4 Makar-Limanov--Trakhtenberg: the closest overlap

The closest source found for the all-polar theorem is L. Makar-Limanov and
L. Trakhtenberg, *Properties of a Jacobian mate*, MPIM Preprint 2024-33,
published in Sao Paulo J. Math. Sci. 20 (2026), article 16, DOI
`10.1007/s40863-025-00520-4`.

The preprint performs a Newton-resolution chain for a Jacobian mate. In its
`Integrality conditions` section it states a `Lemma on radical`: when a
rational power of the relevant edge form lies in the appropriate Laurent
ring, the corresponding rational power of the full resolved expression lies
in the expansion algebra. Later, under `Polynomiality conditions`, it obtains
explicit rational powers attached to later edges lying in subsequent
polynomial/Laurent algebras. It also tracks divisibility/gcd restrictions along
the successive edges.

**Audit consequence.** Any wording such as

> "we prove for the first time that the approximate root persists through all
> Newton edges"

would be unsafe. The defensible delta is narrower:

> the repository fixes the active denominator `N=p/g` from the actual Magnus
> window, proves local `N`-th roots in **every** source valuation with
> `v(x)>=0,v(P)<0`, and globalizes those local constraints by root disks and
> contour estimates to one original polynomial `R=(P^(1/N))_+`, followed by
> the two integrality directions, equality of integral closures and an explicit
> finite source-projection degree drop.

No theorem with that complete conclusion was located in the inspected
Makar-Limanov--Trakhtenberg paper or the adjacent sources above. This is a
negative search result, not a priority certificate.

## 3. Audit of the all-polar effective-root theorem

Repository theorem under audit: `all-polar-window-and-effective-root.md`.

The candidate-new content is **not** the local existence of radicals. It is the
combination:

1. the denominator is the single actual active quantity `N=p/g`, not an
   independently changing denominator chosen edge by edge;
2. the same `N` is forced at every discrete source valuation with
   `v(x)>=0,v(P)<0` by the complete source-attached Magnus/characteristic
   window, including moving prefixes, repeated roots, zero coefficient strata
   and later tails;
3. every first-bounded root cluster has multiplicity divisible by `N`;
4. analytic root-disk/contour gluing then removes all negative `x` powers and
   proves `R=(P^(1/N))_+` belongs to the **original** polynomial ring;
5. `P` and `R` have the same bounded source paths and exact polar order ratio;
6. finite norm/specialization gives both integrality directions and the same
   integral closure;
7. the original finite source projection strictly drops from `beta*p` to
   `beta*g` whenever `N>1`.

Closest predecessors supply several ingredients separately, especially
edge-radical and polynomiality conditions, but no exact statement with items
1--7 was located.

**Safe status:** `candidate strengthening/interface theorem; no exact match
located; high prior-art overlap`. Do not label the theorem historically new
without a specialist comparison with Moh 1980--83 and the complete published
Makar-Limanov--Trakhtenberg proof.

## 4. Audit of the immersed cyclic Keller reduction

Repository theorem under audit: `immersed-source-cyclic-keller-reduction.md`.

Its individual ingredients are classical in isolation:

* finite cyclic invariant rings;
* depression/Tschirnhausen normalization;
* coefficient comparison in a Jacobian identity;
* source valuations and pole budgets;
* quotient-coordinate chain rules;
* contradiction by global minimal degree.

The scoped theorem, however, is substantially more specific. From

    r=x*y^beta+B(y),  w=1/y,
    J_rw(F,G)=-kappa*w^(beta-2),
    gcd(F_r(r,0),G_r(r,0))=1,

it **derives**, rather than assumes, a complete cyclic action and a translation
`E(w)` such that

    F=F0(r+E(w),w^(beta-1)),
    G=G0(r+E(w),w^(beta-1)),

with

    J(F0,G0)=-kappa/(beta-1).

It then proves explicit strict ordinary-degree bounds and separately proves the
new Keller pair noninvertible because an inverse would make
`y^(-(beta-1))` polynomial in the original `P,Q`.

The Abhyankar--Assi meromorphic-Jacobian literature is the closest structural
background located, and finite cyclic invariant theory is classical, but this
audit found no published theorem matching the full implication

    immersed original source curve
      => constructed invariant quotient plane
      => smaller polynomial Keller pair
      => independent noninvertibility certificate
      => contradiction to global minimality.

The explicit degree bounds (`3p,3q` in the cubic case and
`2p+floor(p/(beta-1)), 2q+floor(q/(beta-1))` for `beta>=4`) were also not found
in the compared literature.

**Safe status:** `candidate novel scoped degree-reduction theorem; no exact
match located`. Do not claim novelty for cyclic invariants or meromorphic
Jacobians themselves.

## 5. Audit of the nonmonic immersed squarefree cubic reduction

Repository theorem under audit:
`nonmonic-immersed-squarefree-keller-reduction.md`.

Classical ingredients again include Kummer extensions, Luroth's theorem,
Riemann--Hurwitz and Newton/Puiseux pole accounting. Nguyen Van Chau,
*Non-zero constant Jacobian polynomial maps of C^2*, Ann. Polon. Math. 71
(1999), 287--310, DOI `10.4064/ap-71-3-287-310`, is relevant background for
using branches/poles at infinity of component fibres to obtain JC restrictions.
Hamann, *Algebraic observations on the Jacobian conjecture*, J. Algebra 265
(2003), 539--561, DOI `10.1016/S0021-8693(03)00226-6`, is relevant background
for integrality, seminormality, conductor and ring-equality criteria. Neither
source supplies the present quotient construction.

The repository theorem starts from the actual squarefree cubic source model
and immersion. Local parity on a **separate coefficient extension** is promoted
to a proper original rational coefficient field; a global pole/centroid
argument removes every centroid pole simultaneously; Riemann--Hurwitz and
original polynomiality force the rational factor to have degree two; and the
original pair descends to

    C[xy^3-cy-b/y, 1/y^2].

This produces a full polynomial Keller pair with

    J=-kappa/2,
    deg <= floor(5p/2), floor(5q/2),

and a separate noninvertibility proof because a polynomial inverse would
recover `1/y^2` from the original polynomial pair.

No exact published theorem or construction matching this chain was located in
the sources inspected here. In particular, the audit did not find the explicit
`xy^3-cy-b/y,1/y^2` quotient, the `floor(5p/2),floor(5q/2)` bounds, or the same
inverse obstruction in the classical/root-configuration or modern
Newton/minimal-pair literature.

**Safe status:** `strong candidate novel scoped theorem; no exact match located
in this audit`. This is the cleanest current publication-level novelty
candidate, subject to full human proof and prior-art review.

## 6. The cuspidal corollary

Combining the two immersed-source reductions with the independently established
cubic source classification shows that every globally degree-sum-minimal
surviving gap-two cubic model must have a common critical derivative zero on
the escaping parametrization: the immersed squarefree and immersed triple-root
subfamilies produce genuine smaller Keller counterexamples and are therefore
impossible.

Singular/cuspidal curves, branches at infinity and nonproper-value geometry are
classical subjects in the JC literature. The safe statement is therefore not
"cusps are new", but:

> No exact published result was located that derives this particular
> minimal-gap-two **cuspidal-only residual class** via the two explicit
> degree-lowering Keller quotient constructions above.

**Safe status:** candidate new consequence of the scoped reductions, not a
historical priority claim about cuspidal geometry.

## 7. Additional close sources and route boundaries

* L. Makar-Limanov, *A Jacobian mate defines the Jacobian pair*, Israel J.
  Math. (2025), DOI `10.1007/s11856-025-2863-6`: given a Jacobian mate `f`,
  the subalgebra `C[f,g]` is determined and `g` can be recovered up to adding a
  polynomial in `f`. This is relevant structural background, but no exact
  immersed quotient/degree-drop theorem was located there.
* Hamann 2003 shows why integrality/conductor/ring-equality mechanisms are
  established JC technology. This reinforces the repository's current policy
  not to claim conductor ideas as new.
* Nguyen Van Chau 1999 gives strong infinity-pole criteria and Newton-Puiseux
  analysis. It is relevant prior art for boundary arguments but not an exact
  match to the new polynomial quotient pairs.
* General degree-lowering arguments for minimal counterexamples are classical;
  the candidate delta here is the **explicit construction of another full
  noninvertible Keller pair with quantified lower degrees** from these residual
  source models.

## 8. Claim-by-claim publication wording

| Repository statement | Audit verdict | Safe wording |
|---|---|---|
| approximate roots / edge radicals / Newton transitions | classical | inherited |
| rational powers satisfy later-edge polynomiality conditions | close published prior art, especially Makar-Limanov--Trakhtenberg 2026 | inherited/adjacent; do not claim novelty |
| local root/power at every polar edge | high prior-art overlap | not a novelty claim by itself |
| fixed `N=p/g` propagated through all actual polar valuations | no exact match located | candidate strengthening |
| global `R=(P^(g/p))_+ in C[x,y]` with bounded-path equivalence | no exact match located | candidate new interface theorem |
| both integrality directions + same integral closure + `beta*p -> beta*g` source degree drop | no exact combined match located | candidate strengthening/interface |
| cyclic invariant ring construction | classical algebra | inherited ingredient |
| immersed monic source -> explicit smaller noninvertible Keller pair | no exact match located | candidate novel scoped theorem |
| immersed squarefree cubic -> pair in `C[xy^3-cy-b/y,1/y^2]` with `5/2` degree bound | no exact match located | strongest candidate novel scoped theorem |
| minimal gap-two cubic is forced into cuspidal residual classes | no exact match located as this consequence | candidate new corollary, phrase narrowly |
| unrestricted JC2 | OPEN | no claim |

## 9. Recommended paper positioning

Do **not** lead with:

* "new approximate roots";
* "first propagation of radicals through Newton edges";
* "first use of cyclic quotients for JC";
* "first degree reduction for a minimal counterexample".

A defensible positioning, if the proofs survive specialist review, is:

> We combine the classical Newton/approximate-root framework with an
> source-attached fixed-denominator propagation theorem that produces a single
> original polynomial effective root and preserves the finite source
> normalization. In the first cubic residual sector we then construct explicit
> quotient polynomial Keller pairs of strictly smaller degree for immersed
> source curves, with an independent noninvertibility certificate, reducing
> globally minimal cubic survivors to cuspidal configurations.

For publication, separate clearly:

1. classical Newton/approximate-root/meromorphic-Jacobian inputs;
2. the high-overlap effective-root strengthening;
3. the two explicit immersed-source quotient theorems;
4. the cuspidal residual corollary.

The two quotient theorems should receive the highest-priority human
prior-art/proof audit because they carry the strongest defensible novelty.

## 10. Sources checked in this targeted audit

Primary or authoritative sources checked on 13 September 2026 include:

* Abhyankar--Moh, *Newton-Puiseux expansion and generalized Tschirnhausen
  transformation I, II*, J. Reine Angew. Math. 260/261 (1973).
* Abhyankar--Moh, *Embeddings of the line in the plane*, J. Reine Angew. Math.
  276 (1975), 148--166.
* Moh, *On the concept of approximate roots for algebra*, J. Algebra 65
  (1980), 347--360.
* Biggers--Moh--Fried, *On the Jacobian conjecture and the configurations of
  roots*, J. Reine Angew. Math. 340 (1983), DOI
  `10.1515/crll.1983.340.140`.
* Abhyankar--Assi, *Jacobian of meromorphic curves*, Proc. Indian Acad. Sci.
  Math. Sci. 109 (1999), DOI `10.1007/BF02841532`.
* Abhyankar--Assi, *Jacobian pairs*, arXiv:`math/0209159` (2002).
* Nguyen Van Chau, *Non-zero constant Jacobian polynomial maps of C^2*, Ann.
  Polon. Math. 71 (1999), DOI `10.4064/ap-71-3-287-310`.
* Hamann, *Algebraic observations on the Jacobian conjecture*, J. Algebra 265
  (2003), DOI `10.1016/S0021-8693(03)00226-6`.
* Guccione--Guccione--Valqui, *On the shape of possible counterexamples to the
  Jacobian Conjecture*, J. Algebra 471 (2017), 13--74.
* Guccione--Guccione--Valqui, *The two-dimensional Jacobian conjecture and the
  lower side of the Newton polygon*, arXiv:`1605.09430`.
* Makar-Limanov, *On the Newton polyhedron of a Jacobian pair*, Izvestiya Math.
  85 (2021), DOI `10.1070/IM9067`.
* Makar-Limanov, *On the shape of a counterexample to the two-dimensional
  Jacobian conjecture*, Serdica Math. J. 51 (2025), DOI
  `10.55630/serdica.2025.51.299-314`.
* Makar-Limanov, *A Jacobian mate defines the Jacobian pair*, Israel J. Math.
  (2025), DOI `10.1007/s11856-025-2863-6`.
* Makar-Limanov--Trakhtenberg, *Properties of a Jacobian mate*, MPIM Preprint
  2024-33; Sao Paulo J. Math. Sci. 20 (2026), article 16, DOI
  `10.1007/s40863-025-00520-4`.
* Lee--Li, *On the two-dimensional Jacobian conjecture: Magnus' formula
  revisited, IV*, arXiv:`2408.01279` (2024).

This list is targeted, not exhaustive. Absence of a match here is not proof of
historical priority.