# JC2 live plan

Updated 20 September 2026; synchronized with fetched `main@a36bd4c5` before
this checkpoint. **Unrestricted JC2 is OPEN.** This is the sole live strategy
and task dashboard.
`docs/proof-graph.yaml` records evidence/dependencies,
`docs/route-ledger.md` records route history and controls, and `AGENTS.md`
governs routing. Fetch `main` before writing; a new discovery overrides this
plan only after its scope and first unsupported bridge are recorded.

## Full-scope objective

Prove that every `P,Q in C[x,y]` with `J(P,Q) in C*` is a polynomial
automorphism, including the inverse identities in `docs/target.md`, or exhibit
an explicit characteristic-zero polynomial Keller nonautomorphism with a
rigorous noninvertibility certificate.

## Coordinator verdict

The active architectures are native/trace, proper-power/RNS, one-source global
gluing, the D-HG high-genus/infinity experiment, and an explicit counterexample
lane. None is complete. **GREEN** means independently reviewed and usable at
stated scope; **YELLOW** means viable but missing a source-uniform/legal bridge;
**RED** is the first universal theorem still required. Current programme-level
estimate: **about 25%** (rough range **15--35%**), planning metadata only.

## Secure foundations

1. **GREEN — nonproper source setup.** Reviewed reductions supply a finite
   normalizer/source record, retained and missing divisors, and an actual missing
   endpoint over a finite target value. Every final argument must use one literal
   polynomial source.
2. **GREEN — M1 trace dichotomy.** For `N>=2`, a missing branch is equivalent to
   a pole in a lower coordinate-power trace. Do not reprove the trace pole; the
   live issue is its Keller-specific incompatibility.
3. **GREEN — native mixed-sign pruning.** Reviewed TR-Keller packets remove
   nonresonant minima, nonconstant residues, contracted constant-residue lines,
   and the `W>=0` slice with nonzero weighted initial Jacobian. Surviving classes
   are common-power/resonant cancellation, `W<0`, positive-degree constant
   residue, and both-polar valuations; highest forms alone do not close the last.
4. **GREEN — R24/RNS scoped machinery.** Transverse recurrence, residual-class
   dichotomy, simple/multiple-root filters, deep-jet exclusion, `ell>=2`, and
   the primitive `(1,2)` squarefree approximate-root assembly have independent
   passes. Source-uniform support contradiction and legal descent remain open.
   All-face saturation and Hamiltonian image-sieve controls are explicit scoped
   non-Keller families; center-preserving Hamiltonian flow/descent is refuted.
5. **GREEN — global scoped restrictions.** Retained-sheet coverage, class/norm
   identities, Euler/Hurwitz budgets, source-labelled local monodromy, retained
   ideals, trace/codifferent modules, boundary profiles, the R28 polar-torsion
   decomposition, supplied-time annihilator criterion, generic-time dichotomy,
   face-root residue filter, and all-order variational gauge pass at stated
   hypotheses. Abelian monodromy is excluded; nilpotent/subnormal stabilizers
   force degree one. These are not source-uniform infinity or de-Rham closures;
   Kaliman/Friedland and Chau prior-art boundaries remain tracked.
6. **GREEN — negative controls.** Finite-depth Keller jets, source-faithful
   non-Keller normalizers, anonymous covers, local power-sum cancellation, and
   fixed-`(P,B)` repair can imitate the desired structure without proving JC2.

## Viable proof tracks

### A. Native Keller / trace endgame — YELLOW, red parent A0

**A0:** prove an actual Keller source cannot support the M1 lower-trace pole,
equivalently exclude every surviving missing valuation by a Keller-specific
global argument.

- **A1:** consume the full Keller identity through common-power/resonant,
  `W<0`, and both-polar classes. The resonant compiler has a scoped pass, but
  its canonical-source/no-pole adapter is not uniform.
- **A2:** the all-tail Kummer/monic-key theorem excludes coprime low-index
  positive-pole cases; constructing its hypotheses from a source is open.
- **A3:** combine source multiplication, trace/codifferent data, retained ideals,
  compactification, and the native mate-pencil/time-degree interface. The
  filtered-codifferent contraction failed without a source adapter/infinity
  balance; do not reopen it unchanged. The reviewed A0 dilation-torsion tower
  is an unclosed candidate (`frontier-a0-dilation-torsion-20260920/`).

### B. Proper-power / RNS endgame — YELLOW, red parent B0

**B0:** obtain a literal native support contradiction or a legal polynomial
descent.

- **B1:** close surviving `q=3`, `ell=0,1` and then `q=5` passports with
  degree-dependent Hermite/contact data; native support and infinity adapters
  remain open.
- **B2:** prove the reviewed polynomial approximate root `H_+` lies in
  `C[P,Q]`, or find another Keller-preserving first-generator change.
- **B2a:** the reviewed Poisson-content lemma needs a legal one-seed adapter;
  the two-seed control shows later tied rows can add generators. The Hamiltonian
  image sieve gives `1-J(U,V) in J(H,B)` and exact annihilators, but no legal
  peel (`frontier-rns-e-cokernel-sieve-20260920/`).
- **B3:** use the complete smallest `q=3` polar/time restrictions with the R28
  rational-time, Newton-edge, and vertical-polar/de-Rham obstructions; keep the
  source-to-normalized-cell bridge explicit.

### C. One-source global gluing / monodromy — YELLOW, red parent C0

**C0:** show that all locally legal retained/missing records cannot coexist on
one polynomial source `A^2` with `J=1`.

- C1: global retained-ideal selector/transition obstruction.
- C2: source-labelled nonabelian monodromy/filling using transported words and
  infinity relations; anonymous cover data are invalid.
- C3: complete the narrow affine characteristic-two boundary profiles,
  including rank-zero, `e>=3`, and infinity strata.
- C4: compare one retained ideal, trace, discriminant, period, norm, or filling
  class from source polynomiality and boundary transport.

### D-HG. High-genus / infinity experiment — YELLOW, red source bridges

Package: `research/r30-general-polar-rules/path-d-high-genus-20260920/`;
executable `dhg_exact.py`. Luna review 04 is
**INDEPENDENT-PASS-WITH-SCOPE**; controls are
**EXACT-COMPUTATION-SCOPED**. The theorem is not a JC2 closure.

The exact object is `o_log=[j]` in the cokernel of the complete evaluation map
`L(E) -> direct_sum O_b/(z_b^e_b)`, where `E` is the actual pole divisor of
Q and `j=(d alpha_b/dr)` at every finite omitted point. The reviewed
conditional equivalence is with a boundary-preserving generic horizontal lift;
in genus `>=2` it is unique if it exists. Basis completeness and
original-source provenance are separate geometric hypotheses.

Sufficient chain and first unsupported arrows:

    actual reduced Keller plane
      -> RED DHG-GENERIC: distinguished full jet class vanishes
      -> REVIEWED D-HG1: unique generic logarithmic lift
      -> RED DHG-SPECIAL: extension over every finite exceptional value
           on a proper model of the same source
      -> conditional local-flow consumer: constant genus
      -> classical Chau: coordinate P -> polynomial inverse.

The controls `y^2=q^n+q+r` (nonzero full obstruction) and
`y^2=q^n+r` (generic lift but unavoidable `1/r` pole) are localized etale
sources, not polynomial Keller examples. Polynomial-in-Q interpolation is only
a subtest unless `L(E)=span{1,Q}` is proved; transvections refute the bare
invariant-cycle shortcut. Keep DHG-GENERIC and DHG-SPECIAL separate.

### D. Explicit counterexample lane — RED (historical label retained)

A candidate must be polynomial in the original ring, satisfy `J in C*` globally,
and carry a rigorous noninvertibility certificate. Localized/formal systems,
finite jets, row survivors, and nonconstant-J maps are controls only.

## Priority and execution

For frontier invention: **A0**, **B0**, **C0**, then D-HG source bridges, then a
real counterexample. For yellow execution: literal `q=3/q=5` Hermite closure;
`H_+` membership/descent; source-to-cell adapters; retained-ideal transitions;
source-labelled nonabelian filling/transport; characteristic-two profiles; and
D-HG independent source-to-jet records with tracked denominators.

Dead routes: highest-form-only both-polar exclusion; fixed-`(P,B)` descent;
monic-key hypotheses without Keller input; beta/residue-only closure; finite-depth
global arguments; independent branchwise budgets; anonymous covers; row survivors
as counterexamples; reproving M1; commuting affine lifts as compactified lifts;
generic logarithmic lifting as all-value regularity; and transvections as a common
invariant. A retired route needs a changed hypothesis, source adapter, or new
global consumer.

## Model routing

1. **Astra frontier machine:** invent on A0/B0/C0/D-HG or replace architecture;
   never serve as its own reviewer.
2. **Frontier Luna:** build exact context, run CAS, implement frontier ideas, and
   freeze candidates.
3. **Pure Luna:** independently review every load-bearing candidate, make scoped
   repairs, and execute yellow tasks. The coordinator validates and promotes.
4. **Local clean-room models:** bounded heterogeneous ideas/literature leads;
   Luna reviews all outputs before repository promotion.

Escalate execution only after repeated Luna failure; new architecture is Astra's
normal role. Keep publication cross-model policy separate from discovery.

## Cycle success

Prefer: (1) full proof or explicit Keller counterexample; (2) a universal theorem
removing A0/B0/C0 or completing D-HG; (3) a decisive mechanism with a finite
verification path; (4) a precise failure criterion that retires a major route;
(5) rigorous review/implementation making an existing yellow candidate usable.
More notes, degree searches, bounded eliminations, or compatible identities count
only when they change the final frontier.
