# Essential-jet continuation: mathematical results and remaining survivor

20 September 2026. The universal positive-essential-jet gap remains OPEN.
Initial main was 0b9e4ce6. Concurrent notes 156, the monic-key contraction,
review163, and the Y1/Y3--Y7 work were read and preserved. PLAN.md remains
the only live task dashboard. The entries below distinguish independent
reviews from newer author proofs.

## Results and exact dependency order

| Note | Mathematical content | Status and boundary |
| --- | --- | --- |
| 01-exact-jet-depth-and-polynomial-shadows.md | A nonexact depth-k solution has deg T >= (k-1)deg P+2. For P=x^r y^s-y, d_k=1+(r+s-1)(k+ceil(k/(s-1))-1), with coherent minimum-degree lifts and no exact mate. | Review163 PASS WITH SCOPE after the explicit invariant-ring repair. No endpoint-to-growth theorem follows. |
| 02-polynomialization-kummer-and-boundary-points.md | Primitive root arithmetic; polynomial auxiliary plane over the actual normalizer reaching every finite point of E; disjoint missing A1 components and specified cyclic quotient points; g<e for g>1. | INDEPENDENT-PASS WITH SCOPE after review164 and the local-stabilizer wording repair. Conditional on the algebraic d=1 root chart and finite-normalizer embedding. |
| 03-horizontal-degree-and-common-source-survivor.md | Generic horizontal n divides e and N, gcd(n,m)=1, support congruences, a central-curve power map, a polynomial control and multi-boundary torsor. | INDEPENDENT-PASS WITH SCOPE after review164 and target-field/central-curve wording repairs. The n=g=1 positive-tail class remains. |
| 04-simultaneous-missing-sheet-budget.md | For actual missing weights M_i and analytic branch counts b_(i,p), sum_i b_(i,p)M_i<=N; boundary purity and Euler consistency. | INDEPENDENT-PASS WITH SCOPE after review164, conditional on note02's actual finite-flat/disjoint boundary classification. Cubic examples are calibration. |
| 04-monic-key-contraction-and-positive-jet-survivor.md | Concurrent monic normal-monomial contraction, positive two-term jet exclusions, and a nonmonic survivor. | INDEPENDENT-PASS WITH SCOPE after review164. The universal monic-adapter and positive-jet closure remain open. |
| 05-prior-art-and-degree-scope-audit.md | Orevkov's cubic exclusion, Makar-Limanov's reported N>=6 bound, and geometric-basis overlap with Peretz. | Read depths are explicit; this is not a reconstruction of every cited proof. |

Concurrent SG note156's nonpositive-jet contraction and the earlier boundary
normal form now have review163 at their stated scopes. The undefined
associated-graded paragraph of note156 was not promoted.

Review 164 independently audits notes 02--04. The Kummer/polynomialization,
horizontal-degree and missing-sheet statements are conditional on an actual
algebraic `d=1` root chart and the finite-normalizer boundary classification.
The monic-key contraction passes at its fixed-valuation hypotheses, including
the two-term positive-jet corollary and the explicit nonmonic survivor replay.
The review artifacts are the three files under
`164-y2-polynomialization-review/`, `164-y2-horizontal-budget-review/`, and
`164-monic-key-contraction-review/`. The note02 local-stabilizer and note03
target-field/central-curve repairs are textual; no terminal JC2 implication
is promoted.

The strongest new, still author-level geometric chain is

    actual polynomial source + reviewed generic root normal form
       -> every finite-normalizer function polynomializes
       -> auxiliary plane is open in a finite Galois normalization
       -> all finite boundary points are covered
       -> disjoint missing affine lines / specified cyclic quotients
       -> simultaneous missing-sheet budget at a multibranch value.

The new arrows are now independently reviewed at their conditional scopes.
A flaw in the still-open generic-normal-form-to-Kummer adapter would affect
all descendants, not the independently reviewed degree theorem in01.

## What became smaller

The nonpositive contraction leaves at least one positive coefficient c_r.
The new root/symmetry arguments further require, with M=m+e and
J=support(phi),

    gcd(m,e,J)=1,
    g=gcd(m,J),  g>1 => g<e,
    n|gcd(e,N),  gcd(n,m)=1,
    n|(r-m) for supported r not divisible by m.

The source functions must satisfy simultaneous membership in

    C[z,w] intersect C[z^-m,phi(z)+z^M w]

and their Jacobian must be exactly -m z^(e-1). The actual retained ideals
and all other boundary records must belong to this same source. The
monic-key theorem excludes an additional explicit positive class. None of
these deductions eliminates every positive primitive jet.

## Next exact mathematical interface

Pull the ACTUAL retained-prime symbolic ideal at q through the finite-cover
chart of note02, and couple it to simultaneous polynomial membership and
the constant-Jacobian identity. Prove an additional restriction on the
remaining g=n=1 class or exhibit exact compatible source-level data.
Do not replace the retained curve by the arbitrary central curve w=0.
Do not seek a contradiction from cancellation order or zero residue alone.

## Execution and canonical graph status

The frontier author supplied written proofs and primary-source reads.
No new CAS or repository-wide gate execution is claimed by the frontier
author. Luna supplied the separately cited independent reviews; their receipts
and repaired sources were preserved, not manufactured by the frontier author.

The canonical graph contains the depth and boundary nodes integrated under
reviews 163--164; the newer root-cover, horizontal-degree, budget and monic
nodes are integrated by the coordinator with their review files. The frontier
`graph-additions.yaml` remains an author-level handoff and is not a gate
receipt. No terminal JC2 node closes here.
