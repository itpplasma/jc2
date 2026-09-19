# Essential-jet continuation: mathematical results and remaining survivor

20 September 2026. These notes contain **author proofs, not independent
review passes**. The universal positive-essential-jet gap remains OPEN.
Initial main was 0b9e4ce6; concurrent notes 156 and the monic-key contraction
at 65d72fbe were read and preserved, together with the compressed PLAN and
Y1/Y3--Y7 work. PLAN.md remains the only live task dashboard.

## Results and exact dependency order

| Note | Mathematical content | Boundary |
| --- | --- | --- |
| 01-exact-jet-depth-and-polynomial-shadows.md | A nonexact normal-depth-k solution obeys deg T >= (k-1)deg P+2. For P=x^r y^s-y, d_k=1+(r+s-1)(k+ceil(k/(s-1))-1), with coherent minimum-degree lifts and no exact mate. | No endpoint-to-growth theorem. This is a uniform non-Keller source control and an exact audit of note155. |
| 02-polynomialization-kummer-and-boundary-points.md | Primitive root arithmetic; polynomial auxiliary plane over the actual normalizer reaching every finite point of E; missing divisors are disjoint A1, with at most one specified cyclic quotient point on each; g<e for g>1. | Depends on the author's generic boundary normal form. The normalizer/open-immersion/going-down/quotient argument requires fresh review before use as certified geometry. |
| 03-horizontal-degree-and-common-source-survivor.md | Generic horizontal n divides e and N, gcd(n,m)=1, with support congruences; central-curve power map; explicit polynomial control and multi-boundary torsor. | The n=g=1 positive-tail class remains. A root-cover torsor is not automatically an original-plane compactification. |
| 04-simultaneous-missing-sheet-budget.md | For actual missing weights M_i and analytic branch counts b_(i,p), sum_i b_(i,p)M_i<=N at every finite value; boundary purity and Euler consistency. | Uses the new unreviewed disjointness theorem. Its cubic illustration is a calibration, not a live degree frontier; read note05. |
| 04-monic-key-contraction-and-positive-jet-survivor.md | Author result: monic normal-monomial basis yields contraction, explicit positive two-term jet exclusions, and a nonmonic survivor. | Fresh Luna review passes with scope; global monic-adapter implication and universal positive-jet closure remain open. See the paired review note. |
| 05-prior-art-and-degree-scope-audit.md | Primary-source reading on Orevkov's cubic exclusion, Makar-Limanov's reported N>=6 bound, and Peretz's geometric-basis framework. | Bibliographic read depths are explicit. This is not a reconstruction of every cited proof. |

The strongest new geometric chain is

    actual polynomial source + generic root normal form
       -> every finite-normalizer function polynomializes
       -> auxiliary plane is open in a finite Galois normalization
       -> all finite boundary points are covered
       -> disjoint missing affine lines / specified cyclic quotients
       -> simultaneous missing-sheet budget at a multibranch value.

Each arrow is proved in note02 or note04, but none has acquired an
independent-review label in this run. A flaw in the root-normalizer chain
would affect all its descendants, not the independent degree theorem in01.

## What became smaller

The nonpositive-jet contraction already supplied independently by concurrent
SG note156 leaves at least one positive c_r. The root and symmetry arguments
further require, with M=m+e and J=support(phi),

    gcd(m,e,J)=1,
    g=gcd(m,J),  g>1 => g<e,
    n|gcd(e,N),  gcd(n,m)=1,
    n|(r-m) for supported r not divisible by m.

The source functions must satisfy simultaneous membership in

    C[z,w] intersect C[z^-m,phi(z)+z^M w]

and their Jacobian must be exactly -m z^(e-1). The actual retained ideals
and all other boundary records must belong to this same source. The
concurrent monic-key result excludes an additional explicit positive class.
None of these deductions eliminates every positive primitive jet.

## Next exact mathematical interface

Pull the ACTUAL retained-prime symbolic ideal at q through the finite-cover
chart of note02, and couple it to simultaneous polynomial membership and
the constant-Jacobian identity. Prove an additional restriction on the
remaining g=n=1 class or exhibit the exact compatible source-level data.
Do not replace the retained curve by the arbitrary central curve w=0.
Do not ask for a contradiction from cancellation order or zero residue alone.

## Execution and canonical graph status

The frontier author supplied written proofs and tool-grounded source reads.
The monic note now has a fresh Luna review with scope; no repository-wide
gate was run for that review. Existing replay receipts and review files were
not overwritten.
Existing replay receipts and review files were not overwritten.

`graph-additions.yaml` is a reconciled author-level integration handoff,
NOT a replacement for `docs/proof-graph.yaml`. The canonical graph was read
at relevant nodes but was not rewritten in this connector-only run; its
large concurrent contents must not be truncated to insert these candidates.
The graph owner should integrate the exact pending nodes after reconciling
current dependencies and the review of note02. No terminal JC2 node closes
from this packet alone.
