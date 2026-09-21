# T123 source forcing: concentration, actual cap transfer and collision bounds

21 September 2026. User-assigned independent T123 research.

**Universal T1/T2/T3 incompatibility and unrestricted JC2 remain OPEN.**
These are four new AUTHOR-PROOF packets plus executed finite controls.
No independent review or Lean certification is claimed. The new cap
theorems consume the actual source/cap producers at their explicit
pending-review scope, not merely a cycle passport.

## Mathematical checkpoints

### 01: dispersed defects and an arbitrary-singularity exclusion

The exact higher-singularity equations have an integer defect allocation
iff Dtot>=0, all A_p>=0, and Dtot<=sum_(intrinsic p) A_p. This equivalence
is only the numerical relaxation; it does not construct a source.
For the COMPLETE irreducible divisor, if every intrinsic singular branch
occurs at one point with at least two analytic branches, source capacity
forces n_p=1-(b_p-1)m<0. Thus that class is excluded under the actual
boundary/source hypotheses in every degree. This includes arbitrary
Puiseux types and imposes no coprime-infinity hypothesis.
A reducible concentration variant retains all component coefficients;
it does not assume that each component individually ramifies.

### 02: transfer fixes the actual simultaneous filling determinant

For the actual connected coprime (p,q) exterior with trivial fibre
monodromy, homology transfer gives pq*sum(m_j)=mu*h. Combining this with
actual canonical cap slopes a_j*m_j-alpha_j*h and
 e_j*a_j=alpha_j*(p+q)-1 yields the exact determinant, including its
relative section convention. Two surviving ORIGINAL cone orders p,q
are impossible. Proper-divisor cone orders and zero/one-cone cases are
not silently discarded. A degree-10 genuine exterior/S3-filling control
is excluded only when the finite-source collision constraint is also used.

### 03: retained normalizations and finite/end compatibility

Normalized(F^-1(D_i)) is the actual etale base change X x_(A2) C_i.
Its weighted lost finite degree satisfies
 L_p=Delta_p+(b_p-1)*(mu-n_p), not just Delta_p.
When the whole-Seifert N=1/unit-winding hypotheses hold, a retained curve
of global residue degree f has f unramified infinity places; it need
NOT have global degree one. The exact further constraint is
 L_i-q_i=2*d_i+2*G_i-2*c_i.
The control t+1/t separates local infinity degree from global degree.

### 04: finite numerical cap types and an all-degree collision barrier

For fixed coprime p,q, set s=p+q. At the actual-capping scope:

    number of missing caps c <= floor((s+2)/2),
    added cone orders a <= s+q,
    finite tail length <= a,
    alpha_j=alpha_(0,j)+a_j*k_j,
    e_j=e_(0,j)+s*k_j,
    mu=mu_0+pq*sum_j k_j.

The six possible existing/added-cone types are completely listed in 04.
Their number is finite for fixed p,q, but k_j and mu may remain unbounded.
The combined source/end theorem gives

    mu/m <= pq/(p+q-1),
    b_p <= pq/(p+q-1) at every finite target point.

Thus high-branch collisions are excluded in ALL covering degrees. For
example three-branch points are excluded at types (3,7) and (4,5), and
four-branch points at (5,7), within the stated complete-divisor/cap scope.
For b*(p+q)>pq, each template also has the explicit finite upper bound
 K<=floor((mu_0-b*E_0)/(b*(p+q)-pq)). This is not an all-p,q degree bound.

## Evidence and source dependencies for coordinator integration

The canonical graph remains docs/proof-graph.yaml. The following are
PROPOSED AUTHOR-PROOF entries, not a second authoritative proof graph or
self-promoted PASS labels:

| Proposed ID | File | Essential dependencies |
| --- | --- | --- |
| T123_DEFECT_ALLOCATION_ELIMINATION | 01 | actual local source Euler and C126 separation |
| T123_CONCENTRATED_INTRINSIC_EXCLUSION | 01 | preceding budget, complete irreducible D, purity |
| T123_TRANSFER_CANONICAL_FILLING | 02 | actual-gluing/02--05, actual transfer and Seifert marking |
| T123_ORIGINAL_TWO_CONE_EXCLUSION | 02 | preceding determinant and canonical cap relation |
| T123_RETAINED_NORMALIZATION_END_COUPLING | 03 | etale base change, actual local source counts, stated N=1/end input |
| T123_FINITE_CAP_TEMPLATES | 04 | 02 and minimal actual negative-tail convention |
| T123_COPRIME_COLLISION_BARRIER | 04 | 02 actual cap identities and 01 local capacity |

C126's existing independent review covers higher-singularities/01 sections
1--3 ONLY. It does not automatically promote every later Euler/capacity
consumer. The cap producer actual-gluing/02--05 and the common meridian
basis must be independently checked before applying the new end barriers.
We do not change the coordinator's authoritative PLAN/graph status here.
Their universal source-forcing node stays OPEN; concurrent C-sector,
UNIFORM and Fable developments were preserved at each source refresh.

## Executed regression and byte checks

Both checkers require only the Python standard library:

    python check_source_forcing.py
    python check_cap_templates.py

Each was run repeatedly with byte-identical JSON outputs and passed byte
compilation. Git blob IDs read remotely match the executed local code.
The exact outputs are validation.json and templates-validation.json;
05-verification-receipt.json records commands, hashes and counts.

Coverage: 4,006 numerical capacity systems against exhaustive allocation;
10,266 concentration controls; 3,000 filling determinants (250 also via
permutation expansion); 2,236 section changes; 636 canonical Euler
ledgers; 3,000 retained-loss models; 1,000 curve RH ledgers; 1,292 exact
six-case comparisons; 15,704 tail/continuant cases; and deliberate bad
inputs. The checked finite instances do NOT replace the all-degree paper
proofs or certify their actual algebraic source hypotheses.

Numerical survivors are deliberately retained in the regression, including
(3,4) and (3,5) passports. They are not counterexamples: no global cover,
T1, or polynomial source is supplied by the arithmetic alone.

## Remote-main commits

| Commit | Content |
| --- | --- |
| d407919d | Defect allocation and concentration exclusion |
| 1b2703f9 | Actual transfer/canonical filling coupling |
| de310fe8 | Retained normalization/end degree coupling |
| ef3d47f0 | Executed source-forcing checker |
| 596097c4 | Finite cap types and uniform collision barrier |
| d22e63c7 | Executed cap-template checker |
| fd2de186 | Source-forcing regression output |
| 7c6968da | Cap-template regression output |
| 99e1b75c | Verification receipt with concurrent-write record |

Writes are GitHub API commits directly to remote main, not claimed local
git pushes. Two attempted atomic metadata updates were rejected because
main advanced. The metadata was instead committed using sequential contents
writes, without overwriting another owner's paths or forcing any ref.
No repository-wide gate, fresh clone, Sage/GAP, Lean, or independent
reviewer ran in this session.

## Exact residual

Concentration and high-branch cases are addressed at the stated scopes.
What this work has NOT excluded is the actual realization of all remaining
dispersed-defect, low-branch records; special/noncoprime infinity outside
the whole-Seifert producer; and arbitrary reducible source gluing. Finite
numerical cap types still have unbounded integer parameters in general.
The terminal implication remains

    actual mu>1 source -> not (T1 and T2 and T3).

These packets are source-forcing inputs and review handoffs, not a completed
proof of that implication or of JC2.
