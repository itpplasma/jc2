# Final shortlist after re-screening and concurrent counterchecks

9 September 2026. This packet is the requested bigger-picture pilot, not a
replacement for the sole repository dashboard PLAN.md. ORIGINAL UNRESTRICTED
JC2, HC4 and DC2 remain OPEN. No final inverse, arbitrary-degree certificate,
or proved version of any retained general conjecture is supplied.

## What changed during the screen

The first two commits were cb1936156b86f7411b3cf90ab8678901fbfc459e and
e70872127fb706ca47cead1227a78ec636bdad48. They proposed A1/A2/A3.
Concurrent commit 855bf6e095a0f621126b79e5a5ff153e72663786 correctly REFUTED A1
with the Kulikov surface. Its complete correction to SCREEN.md and SURVIVORS.md
was incorporated byte-for-byte before making these further changes. The
primary HTML of Adjamagbo's Theorem 1 was then inspected by this lane too.
The counterexample has ALL of FSR's listed hypotheses; it is not a near miss.
A1's conditional Galois/uniform-inertia adapter survives, but the proposed
hypothesis-to-inertia argument cannot hold. A1 has no active allocation.

The replacement A5+ is a genuinely different conjecture about POSITIVE
POLYNOMIAL KAHLER METRICS on the standard C2. It refines the discarded
topology-only idea A5, not the false theorem about arbitrary factorial surfaces.
The original final three were A2/HG, A5+/PCY2, and A3/MC.
The subsequent reviewed quartic counterexample retires A2/HG. There were ten initial
frameworks; one additional refined candidate was tested after a survivor died.
This history is retained instead of claiming that the original three survived.

## Pilot after the HG counterexample

| Priority | Candidate | Pilot share | First genuinely new obligation |
|---|---|---:|---|
| Retired | A2/HG | 0% | The reviewed quartic counterexample satisfies every hypothesis; see research/hg-quartic-groupoid-counterexample-20260909.md. |
| 2 | A5+/PCY2: completeness of polynomial Ricci-flat Kahler metrics on C2 | 35% | Prove an intrinsic length/proper-exhaustion theorem under all polynomial, positivity and integrability hypotheses, or give a genuine counterexample with all three. |
| 3 | A3/MC: cubic stabilization with two active coordinate directions retained | 20% | Find an intrinsic mark-sensitive finite invariant or inverse-producing rewrite that is not merely undoing the degree-reduction history. |

The remaining shares are historical allocations, not a new redistribution.
These shares were judgments for THIS pilot, not proof percentages, probabilities,
or a claim of agents running unattended. Other teams' assignments in PLAN.md
are preserved. A retained candidate means no exact falsifier of its COMPLETE
stated hypotheses was found here, not that its central implication is proved.

## A2: incorporate the newer global-presentation result

Concurrent 27c75a578c8768852a6cca594664016fc406054f added the reviewed note
research/hg-control-global-presentation-20260909.md. Its results supersede
any suggestion that the control might fail merely to be a globally nonsingular
complete intersection. In Darboux variables (q,r,p,s), put

    k=q^2*p-2, h=q*k, g=k*s+q*r.

The complete relation ideal is exactly

    (h,g)=(q,s) intersect (r,k),

and h,g give a GLOBAL polynomial submersion. However

    {h,g}=2*q*s*h-q^2*g

is not the zero polynomial. The note proves the full polynomial centralizer
of h is C[h,r,s]. Therefore no commuting replacement of g with h FIXED can
define precisely this relation, in ANY polynomial degree. The subsequent reviewed quartic counterexample changes both generators
and retains the whole zero scheme: A=ks+qr(1-s²), B=qk-q²rs.
Their bracket vanishes globally and their Jacobian minors generate the unit
ideal. Thus the HG test is now completed negatively, with full composition.
See `../hg-quartic-groupoid-counterexample-20260909.md`. The prior
degree-three gate and explicit integrable counterexample remain valid, but
are no longer the best available description of this exact control.

The independent-review claim for that note is the concurrent controller's
record, not a claim that the present full packet was independently reviewed.

## A5+: the complete source adapter and its limits

METRIC.md states PCY2 without assuming flatness. It proves that PCY2 would
make the metric |dP|^2+|dQ|^2 complete, and then obtains both polynomial inverse
compositions by the complete-local-isometry argument. Conversely the flat
polynomial subclass is exactly the polynomial developing-map problem; its
completeness is EQUIVALENT to JC2. Merely constructing that developing map is
not progress on the global inverse.

The further sum-of-squares lemma shows that any finite holomorphic polynomial
immersion with constant positive Gram determinant already has a fixed
2-dimensional tangent plane and produces a flat metric. Adding more squares
does not create a nonflat escape from the original problem. General positive
polynomial Kahler potentials have NOT been reduced to that special form.

Exact controls remove five shortcuts: a positive polynomial determinant-one
non-Kahler metric has an escaping path of length 1; a flat Kahler determinant-
one nonpolynomial metric has another; complete polynomial shears have no
uniform Euclidean lower bound; their potentials need not be real convex; and
the original three-variable control prevents a dimension-free assertion.

### Subsequent reviewed metric tests

The polynomial quadratic-transverse family is now completely classified in
[the triangular normal-form proof](../pcy2-quadratic-transverse-20260909.md).
Its metrics are complete and flat; it supplies no nonflat PCY2 counterexample.
The [logarithmic escape control](../polynomial-metric-nonsemialgebraic-escape-20260909.md)
refutes semialgebraic arc selection from polynomial Hermitian coefficients
alone, retaining positivity and unit determinant but failing Kähler
integrability. PCY2 itself and Kähler-specific arc selection remain open.
Both new proofs received independent review on frozen inputs.

## A3: an explicit equivalence boundary, not a new automatic restriction

The co-rank-two marked cubic statement is in fact EQUIVALENT to JC2 over C.
One direction is the printed terminating product-split reduction and inverse
transport. For the other, complete alpha and beta to polynomial coordinate
systems and conjugate the marked map by those automorphisms. It becomes

    (x1,x2,t) -> (G1(x1,x2,t),G2(x1,x2,t),t).

Its Jacobian is a constant unit. Each fixed complex t therefore gives a plane
Keller pair. Under JC2 every such fiber is bijective, making the entire map
bijective and etale, hence an algebraic isomorphism. Undo the coordinate
changes. This argument does not require an assumed uniform degree bound on
fiber inverses or a silent C-to-C(t) theorem transfer.

Thus this is a change of representation to many-variable cubic algebra with
a protected mark, not evidence for a missing general algebra theorem. Its
value would have to come from a new rule using the cubic presentation AND the
mark simultaneously. The original 47-variable noninjective cubic calibration
has a three-active-coordinate mark; no impossibility of an alternative
co-rank-two mark is claimed.

## Verification and exact return condition

The original check_screen.py was replayed in three fresh processes with
253 matching scalar assertions. The final check_metric.py was replayed twice
with 68 matching assertions, including the Cauchy-Binet identity and the
metric escape curves. Hashes are in evidence.json and metric-evidence.json.
The 321 total assertions are exact finite controls, not proofs of HG/PCY2/MC.
The new author arguments and replacement metric proposal have no independent
review or formal verification. Existing source/review qualifications remain.

Each retained route must return an actual global theorem with its input
adapter, or an exact counterexample to its complete proposed hypotheses.
A failed ansatz, an empty bounded search, or a new name for the same missing
inverse does not close a JC2 branch. The root dashboard may integrate this
pilot without removing the reviewed Kulikov rejection or the stronger HG
control. No terminal status has been promoted by this screen.
