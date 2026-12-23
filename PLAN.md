---
active: []
reserve: []
execution:
  board: docs/discovery-queue.json
---
# JC2 plan: current state and shared gap

Updated 12 December 2026. This file holds only the current state and stays
under 150 lines (`frontier.py check`). History is in git, accepted claims are
in [`docs/proof-graph.yaml`](docs/proof-graph.yaml), restrictions in
[`docs/restriction-library.md`](docs/restriction-library.md). Workflow and
roles: [math-frontier](https://github.com/krystophny/prompts/blob/d52dff205c3f74818e718687c244203acc69ecd8/skills/math-frontier/SKILL.md)
and [AGENTS.md](AGENTS.md). Query memory, do not read it whole:
`frontier.py ideas QUERY`, `frontier.py dup FILE`.

## 1. Target and rules

The goal is the two-dimensional Jacobian conjecture over C ([`docs/target.md`](docs/target.md), pure complex affine algebraic geometry, unrelated to cryptography): for every P,Q in C[x,y] with J(P,Q)=kappa in C*, prove the four polynomial inverse identities, or exhibit an exact noninvertible pair. Notation (R, S, L, K, mu, the full normalization A)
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

None excludes a Keller profile. The table, with reopen conditions, is in
[docs/parked-bridges.md](docs/parked-bridges.md); query it before reopening a bridge.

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

## 5. Next work

**Paused (Chris, 12 December 2026).** Work concentrates on generalized-stafford.
Do not resume JC2 without his request. The last packet, Blind3 B1, is filed
unexecuted.

New idea packets arrive in [docs/idea-inbox.md](docs/idea-inbox.md); work items
in [docs/discovery-queue.json](docs/discovery-queue.json). The earlier
diagnosis and step plan are in [docs/strategy.md](docs/strategy.md).

## 6. Where things are

- `.venv/bin/python scripts/proof_context.py job ID | ideas 'terms' | validate`:
  one question with its context, idea search, consistency.
- Evidence: packets under `research/experiments/{source-first,cross-library}/`
  with `result.md` and, when reviewed, `review.md`; acceptance only in the proof
  graph. Lean lives in `jc2-formal`, never here.
- History archive: branch `archive/main-before-text-only-20260926`.
