# Fourth reassessment: the primitive is now indispensable

22 September 2026. Worker strategy, not a proof or authority update.
Writing follows research revision `28f19566fb3eeab8d2a34c99e74668c6b950328e`;
the exact reviewed packets below govern scope. Priorities measure useful
information, not numerical chances of proving JC2.

## What changed

The [marked constancy theorem](../adjoint-constancy-max/review-astra/review.md)
and [constant-residue theorem](../constant-adjoint-residues-low/review-astra/review.md)
pass independent review. On the original polynomial Keller source,
`M_D=C[u] U_D`, with `U_D` a fixed space of polynomials of degree at most
`deg(u)-2`; its source ideal is the unit ideal and every mate-pole residue
is constant. Neither statement produces a constant member.

Two new exact controls remove proposed shortcuts. The
[single-boundary control](../single-pole-ideal-low/proof.md), independently
reviewed, has a genuine degree-one horizontal divisor of volume order -2.
Its entire positive-valuation cutoff space generates the unit ideal without
containing 1, while both complete adjoint lattices have ideal `(x)`.
No conclusion about a complete marking follows from one valuation.

More decisively, the [Briançon double cover](../briancon-double-cover-low/proof.md)
and its fresh independent review refute the full-boundary implication
`U_E S=S => 1 in U_E`. For `u=b(x²,y)`, a nonsingular degree-sixteen
polynomial, the complete genus-two fibre has five source punctures.
Its entire rank-six logarithmic lattice has a fixed polynomial basis,
is saturated, generates `S`, and excludes every nonzero base function.
The sole pole of the source differential is a double pole. Even marking
only that point gives the entire rank-two holomorphic coefficient space
`C(u) span{x,p}`, where `p=x⁴y+x²+1`; its source ideal is the unit ideal
and all residues are zero. The form has no rational primitive: a primitive
would have one simple pole on a genus-two curve. This is not a mate marking
or Keller counterexample. Constant residues belong to this rank-two marking;
the full rank-six space has variable residues at infinity.

These controls must remain separate from the reviewed rational-slice
families, whose complete lattices generate proper ideals. They cannot be
combined into a source satisfying both the primitive and unit-ideal inputs.

## First information priority: a corrected connection with bounded denominators

Retain the SAME source `S=C[x,y]` and actual pair normalized by
`Jac(u,v)=1`. Put

    delta=Jac(u,-), epsilon=Jac(-v,-), B=C[u],
    H=S/delta(S), nabla[a]=[epsilon(a)],
    N=sum_(n>=0) B*nabla^n[U_D] inside H.

The two derivations commute. This quotient records exact relative
differentials; it is not an orbit of polynomial degrees. The proposed
global producer is **finite generation of the nonzero module N over B**,
using the complete marked geometry, source-unit ideal, and actual
polynomial primitive together. It is OPEN. Fixed generators of `M_D`
do not establish it, and preservation of the holomorphic subspace is
not assumed.

There is a concrete conditional consumer to verify before escalation.
A finite connection module is torsion-free. Its generic connection is a
subconnection of curve Gauss–Manin; regular singularity, including infinity,
would make a connection regular everywhere on `A1` algebraically trivial.
It would therefore supply a nonzero horizontal class. But
`epsilon(a)=delta(b)` makes the polynomial one-form `a dv+b du` closed;
polynomial Poincaré makes it exact, forcing `[a]=0` in H. The exact global
kernel calculation and the regular-singularity hypotheses need a scoped
Low proof, not promotion from this planning argument. The curve de Rham
identification and nonzero logarithmic class are the dimension-two inputs;
the C3 control supplies neither adapter.

**First decisive checkpoint:** at one finite exceptional base value,
derive the connection's principal parts at ALL relevant missing ramification
branches, subtract actual relative exact forms, and test whether repeated
connection derivatives have a uniform denominator bound. Polynomial lifts
alone do not give such a bound. A local second-kind pole that disappears
modulo exact forms is not a counterexample; an unbounded surviving class is.
Use exact Laurent jets and de Rham reduction as the CAS oracle, with all
inverted divisors stated. Stop at the first uncontrolled global gluing or
denominator step. Escalate to Max only with that explicit surviving defect.

The controller has assigned `adjoint_hamiltonian_stability_low` to the
new `adjoint-connection-orbit-low/` checkpoint. Separately,
`finite_connection_consumer_low` is checking the conditional consumer,
including regular singularity and the analytic-to-algebraic step; it is
not yet reviewed. The former worker's completed zero-overlap theorem now
passes independent review: `delta(W_D) intersect W_D=0`. Raw stability is
therefore impossible; only the corrected quotient connection remains a
candidate. An exponential finite connection defeats a consumer omitting
regular singularity. Lean should follow a reviewed quotient or consumer
lemma, rather than formalize the missing finiteness claim.

## Retirements and allocation

The two new control authors are finished; no broader cover scan is queued.
The full-boundary literature search no longer has a positive endpoint.
Triad degree bounds supply no reopening: rewriting the existing exact
identity already bounds the degrees of A, B and B-A, including positive
weighted degrees. Constant residues add higher-genus structure, not a new
Cremona restriction.

A1 conductor descent, asymmetric C reconstruction, scalar secant moments,
boundary counts and the completed surface seed orbit remain parked with
their valid conditional consumers. The surface counterexample hedge reopens
only for a concrete mixed candidate outside reviewed entrance classes that
first passes an exact whole-surface submersion test. No such candidate is
currently assigned. The immediate research allocation is the
primitive-sensitive connection checkpoint above, not another family already
excluded by an affine source line.
