# Mathematical specification of exact checks

The paper, not finite testing, supplies every universal quantifier.

check_ramification_core.py has six categories. Local tests take direct
products of retained singleton, missing singleton, cyclic ramified, and
phantom-fixed-sheet blocks. Whole-group fixed sets, orbit partitions and
meridian support are computed separately. The ledger tests derive all
new counts from an original integer ledger; they do not claim any such
profile is realized by a Keller source. Set tests check the union bound
and its exact overlap identity on all triples of subsets through five
sheets. Polynomial tests use exact SymPy rings over Q: finite power maps,
a cusp normalization, and the cubic cusp discriminant. Credit is one
explicit numerical comparison, not an actual degree-ten source.

The nine named negative/mutation controls cover separation, residue
multiplicity, curve smoothness, phantom cycles, sharp budget threshold,
independent whiskers, support-versus-index, and non-plane Euler misuse.

check_coordinate_branch.py checks four actual polynomial automorphisms,
both directions of each inverse, a nonlinear target coordinate change,
and a literal graph-ideal elimination. It verifies the chain-rule identity
and non-Keller power-map controls. The bounded Riemann-Hurwitz scan merely
checks signs; the all-degree argument is the inequality in the paper.
Four named mutations are recorded; seven extra one-infinity failures are
listed separately in the count categories.

Neither checker verifies normalizer uniqueness, local inertia topology,
source branch separation, geometric irreducibility, or an unknown source's
membership in a geometric class. Inputs/invalid-source controls are not
Keller counterexamples. No Sage/GAP or external solver is required.

check_exact_open.py verifies the source embedding of a^n b=p(z), its
local boundary charts, the global primitive of the nonvanishing volume,
and the weighted-residue obstruction, for n=2,3,5 and exact real/complex
root configurations. Its 238 checks are samples; the all-parameter proof
is in exact-open-saturation-control.md. No map to a target polynomial
ring is manufactured for this surface.
