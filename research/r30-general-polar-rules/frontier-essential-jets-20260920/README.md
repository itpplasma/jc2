# Essential-jet continuation: mathematical results and remaining survivor

20 September 2026. The universal positive-essential-jet gap remains OPEN.
Initial main was 0b9e4ce6. Concurrent notes 156, the monic-key contraction,
reviews163--164, the Y1/Y3--Y7 work and the g1 retained-curve countercontrol
were read and preserved. PLAN.md remains the only live task dashboard.
The entries below distinguish independent reviews from newer author proofs.

## Results and exact dependency order

| Note | Mathematical content | Status and boundary |
| --- | --- | --- |
| 01-exact-jet-depth-and-polynomial-shadows.md | A nonexact depth-k solution has deg T >= (k-1)deg P+2. For P=x^r y^s-y, d_k=1+(r+s-1)(k+ceil(k/(s-1))-1), with coherent minimum-degree lifts and no exact mate. | Review163 PASS WITH SCOPE after the explicit invariant-ring repair. No endpoint-to-growth theorem follows. |
| 02-polynomialization-kummer-and-boundary-points.md | Primitive root arithmetic; polynomial auxiliary plane over the actual normalizer reaching every finite point of E; disjoint missing A1 components and specified cyclic quotient points; g<e for g>1. | INDEPENDENT-PASS WITH SCOPE after review164 and the local-stabilizer wording repair. Conditional on the algebraic d=1 root chart and finite-normalizer embedding. |
| algebraic-root-realization-of-the-generic-chart.md | Explicit z^m=1/x unit-root extension is unramified at the boundary DVR; w=(y-phi(z))/z^(m+e) is rational in that extension. Normalizer polynomialization and finite axis coverage follow. | INDEPENDENT-PASS WITH SCOPE after review165. Supplies the generic-to-algebraic adapter conditional on the reviewed generic normal form and actual divisorial e; it is not a polynomial coordinate change or positive-jet exclusion. |
| 03-horizontal-degree-and-common-source-survivor.md | Generic horizontal n divides e and N, gcd(n,m)=1, support congruences, a central-curve power map, a polynomial control and multi-boundary torsor. | INDEPENDENT-PASS WITH SCOPE after review164 and target-field/central-curve wording repairs. The n=g=1 positive-tail class remains. |
| central-curve-collisions-and-horizontal-specialization.md | Equal finite SOURCE points with distinct curve branches prohibit their identification on the target normalization. For each slice, the appropriate root-of-unity difference is zero or a Laurent monomial; the nonmonic m=2,e=4 example has only n_s=1 or 3. | INDEPENDENT-PASS WITH SCOPE after review165. The central source curve is not silently identified with a retained prime; n_s=1, one-term jets and positive primitive survivors remain possible. |
| 04-simultaneous-missing-sheet-budget.md | For actual missing weights M_i and analytic branch counts b_(i,p), sum_i b_(i,p)M_i<=N; boundary purity and Euler consistency. | INDEPENDENT-PASS WITH SCOPE after review164, conditional on note02's actual finite-flat/disjoint boundary classification. Cubic examples are calibration. |
| 04-monic-key-contraction-and-positive-jet-survivor.md | Concurrent monic normal-monomial contraction, positive two-term jet exclusions, and a nonmonic survivor. | INDEPENDENT-PASS WITH SCOPE after review164. The universal monic-adapter and positive-jet closure remain open. |
| 05-prior-art-and-degree-scope-audit.md | Orevkov's cubic exclusion, Makar-Limanov's reported N>=6 bound, and geometric-basis overlap with Peretz. | Read depths are explicit; this is not a reconstruction of every cited proof. |
| 07-all-branch-weighted-periods-and-blind-endpoint.md | Exact polynomial primitive on every normalized branch of one actual fibre; signed-face no-mate theorem when d divides b-a; mixed-moment semigroup obstruction; coherent blind-endpoint controls showing one endpoint can pass all moments and arbitrary normal depth while a companion branch has a fixed nonzero period. | AUTHOR-PROOF CANDIDATE. 60 exact identity checks replayed before integration; independent review and actual-source coverage remain open. |
| 06-global-euler-missing-sheet-identity.md | Same-source exact identity N-1=sum e_j f_j+sum epsilon_q with nonnegative local corrections. | INDEPENDENT-PASS WITH SCOPE after review165 and repair review. The explicit exceptional set and finite-miracle-flatness input are stated; preserve the boundary-classification dependencies and historical precursor in docs/normalization-boundary-budget.md. |
| maximal-cyclic-boundary-and-index-four-budget.md | For quotient order g=e-1>=2, the selected branch has pair (r,gr-1), local degree gr and correction g(r-1)-1. Coupling to the global budget gives N>=2e; any e=4 missing prime requires N>=8. | AUTHOR-PROOF in 40be1f25, reference repaired in fa332d7d. Local hypotheses are explicit; global consequences require the algebraic-root/boundary and Euler inputs. Other indices and arbitrary positive jets remain. |
| 06-astra-g1-source-adapter.md | Concurrent nonmonic g=n=n0=1 polynomial control with normalized curve primitives, J=1 modulo the curve ideal and a finite escaping end; full transverse/global Jacobian fails. | AUTHOR-DERIVATION. Not a full Keller/source-normalizer record; whole-source quasi-finiteness and an actual nonproper multibranch identification are not claimed. |

The duplicated prefixes 04 and 06 name DIFFERENT notes. Cite their full
filenames rather than saying only "note04" or "note06".

Concurrent SG note156's nonpositive-jet contraction and the earlier boundary
normal form have review163 at their stated scopes. The undefined
associated-graded paragraph of note156 was not promoted.

Review164 independently audits notes02--04. The Kummer/polynomialization,
horizontal-degree and missing-sheet statements are conditional on an actual
algebraic d=1 root chart and the finite-normalizer boundary classification.
The monic-key contraction passes at its fixed-valuation hypotheses, including
the two-term positive-jet corollary and explicit nonmonic survivor replay.
The review artifacts are under `164-y2-polynomialization-review/`,
`164-y2-horizontal-budget-review/` and `164-monic-key-contraction-review/`.
The note02 local-stabilizer and note03 target-field/central-curve repairs
remain intact. No terminal JC2 implication is promoted.

## The new algebraic adapter and dependency boundary

The new author proof constructs the finite root field using the same
source x, rather than trying to algebraize an arbitrary infinite formal
coordinate change. Its key equalities are

    z^m=1/x,
    w=(y-phi(z))/z^(m+e),
    L(z)=C(z,w).

An unramified DVR extension identifies the chosen z-adic valuation with
the normalized actual E-valuation. A polynomial in x,y substitutes to a
finite Laurent polynomial in z,w. Nonnegative E-value therefore forces
polynomiality in z, including for every actual normalizer element. A
nonconstant polynomial on the auxiliary axis then makes that axis finite
and surjective over E. This is intended to supply the premise left open
by review164, not to relabel that review retroactively.

If this adapter passes, the conditional geometric chain can be used for
the original missing divisor:

    actual polynomial source + reviewed generic normal form
       -> algebraic d=1 root chart
       -> auxiliary plane open in a finite Galois normalization
       -> every finite boundary point covered
       -> disjoint missing affine lines / specified cyclic quotients
       -> simultaneous and global missing-sheet budgets.

The adapter is now independently passed at that conditional scope. The
generic analytic/formal normal form and identification of the actual
divisorial ramification index remain explicit dependencies. The global Euler
proof is also independently passed after its finite-exceptional-set repair;
the new cyclic-budget applications remain author-level.

## What became smaller

The nonpositive contraction leaves at least one positive coefficient c_r.
With M=m+e and J=support(phi), the root/symmetry arguments require

    gcd(m,e,J)=1,
    g=gcd(m,J),  g>1 => g<e,
    n|gcd(e,N),  gcd(n,m)=1,
    n|(r-m) for supported r not divisible by m.

The source functions must satisfy simultaneous membership in

    C[z,w] intersect C[z^-m,phi(z)+z^M w]

and their Jacobian must be exactly -m z^(e-1). The actual retained ideals
and all other boundary records must belong to this same source. The monic
key theorem excludes a class. The new source-collision theorem restricts
exceptional horizontal degrees, and the cyclic-budget theorem restricts
which ramification components fit into a given global field degree.
None of these deductions eliminates every positive primitive jet.

For the explicit nonmonic example m=2,e=4,phi=z^-3+z, the two new author
consequences are n_s in {1,3} on every horizontal slice and N>=8 for any
actual Keller realization. They are compatible with a remaining N>=8,
g=n=1 class and are not a universal contradiction. The concurrent g1
countercontrol shows why normalized curve primitives and first normal
order do not replace the full transverse Jacobian equation.

## Next exact mathematical interface

Pull the ACTUAL retained-prime symbolic ideal at q through the finite-cover
chart and couple it to simultaneous polynomial membership and the constant
Jacobian identity. Preserve the full transverse equations away from the
retained curve as well. Do not replace the retained prime by the arbitrary
central curve w=0, and do not infer exclusion from cancellation order or
zero residue alone.

The source-collision note supplies a finite specialization test once a
specific polynomial pair G is given. This is not an exhaustive algorithm
at fixed N without further bounds on the unknown source data.

## Execution and canonical graph status

The frontier author supplied written proofs and primary-source reads.
The reviewed chart/collision/Euler packets have their separate Luna review
artifacts and the repository gate has passed with generated outputs restored.
The cyclic-budget and all-branch period notes remain author-level candidates.

The canonical graph now includes the reviewed chart adapter, collision
filter and global Euler identity, with their explicit boundaries.
`graph-additions.yaml` is an older candidate handoff, not a gate receipt or
an authority to overwrite the canonical graph. No final JC2 node closes
here.
