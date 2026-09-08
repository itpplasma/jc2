# JC2 — sole live dashboard

Updated 9 September 2026, after the verified mathematical commits through bd454d6f8f96a1c8af691ac21539c1567d918676. Refresh remote main before continuing; these hashes are provenance, not assumed-current heads.

**ORIGINAL UNRESTRICTED JC2 IS NOT PROVED OR REFUTED.** There is no unrestricted polynomial inverse and no genuine plane counterexample here. There are complete author proofs of new-to-this-repository universal restrictions and unbounded monodromy-family exclusions. Independent mathematical review and historical priority certification remain pending. Paper proofs, not the graph or the finite checks, carry the conclusions.

## 1. Strongest current universal theorem

Read docs/uniform-small-support-monodromy.md, then docs/projective-and-holomorph-exclusion.md and docs/unramified-boundary-refinement.md.

For EVERY original complex plane Keller map of generic field degree mu>1, some nonidentity GENERIC BRANCH INERTIA permutation satisfies

    2 <= #supp(sigma) <= floor(mu/2).                  [HS]

This is uniform in mu and polynomial degree, and does not assume favorable monodromy. Its actual normal-closure sheet action is used; the normal closure need not be inside the source field and is not assigned an affine-plane source.

The proof gives more concrete universal geometry:

- PF: at EVERY closed target point, #F^(-1)(v)=mu-sum_D m_D r_D(v)-B_v, retaining distinct boundary images, all normalization branches and all nonnegative point corrections. An omitted value requires a self-identification of an individual boundary-image curve; intersections between individually unibranch image curves alone are insufficient.
- NT: every local finite-normalization fiber length is at most mu-1. Thus every fiber of the entire finite normalization has at least two distinct points when mu>1. This does NOT assert that every original F-fiber is nonempty.
- IB: a sole irreducible branch curve cannot have injective normalization. The exact imported contractible-curve classification and the local-to-global covering argument are in the proof.
- UR: every removed component with e=1 is everywhere etale, has residue degree f=1, and has zero point correction. The components themselves are not eliminated. All positive exceptional corrections occur on ramified components.

HS removes entire all-degree permutation classes, not only a finite degree range. Excluded actual actions include all transitive subgroups of natural AGL_d(F_p) for odd p; natural PGL_d(F_q), except the proof exception (d,q)=(2,3); natural PΓL_d(F_q), except (2,3) and (2,4); natural Hol(N) when N has zero or exactly one index-two subgroup; and the printed product-action wreath constructions whose base action has a strict half-support bound. The linear subgroups need not be solvable. These are statements about actions, not abstract group names. The degree-four/five projective proof exceptions are not claimed to be Keller examples. No blanket generic-degree-at-least-six assertion is imported.

## 2. Mathematical inputs preserved and credited

PROVED HERE / RECONSTRUCTED STANDARD SUFFIX: docs/proof.md proves algebraic independence, etaleness, finite separable L/K, S intersect K=R, the actual finite normalization and open immersion, automatic finite local freeness in dimension two, an explicit finite-etale open, trace compatibility, and ALL FOUR inverse identities from mu=1. Its derivation-preservation consumer remains CONDITIONAL.

PRE-EXISTING PAPER INPUT: docs/finite-boundary-carrier.md constructs the fixed pure curve module C_F=(A^vee/A) direct-sum A/I_Z, exact generic missing-sheet lengths, logarithmic action and canonical-divisor coordinates. docs/plane-boundary-and-fibers.md retains the resolved-map canonical and curve-fiber arguments. These were not rediscovered as new results in the current wave.

CONCURRENT INPUT PRESERVED: aefe00365db9bca5362ea36f7b8d8eb8d5db5ca8, docs/normalization-boundary-budget.md, proves that the entire source boundary has pairwise disjoint, finite bijective A^1 normalizations and

    mu=1+sum_j e_j f_j+sum_(j,t) b_j(t),  b_j(t)>=0.

The new HS chain consumes this actual plane theorem. It does not infer a sheet budget from Cohen-Macaulayness alone. A degree-six precedent for IB in alok/jacobian-two is explicitly credited; historical novelty of the uniform extension has not been exhaustively audited.

REUSED OPERATOR BRIDGE: docs/keller-lift-and-operator-boundary.md gives full CCR, actual differential-order frame expansions, both exact division indices equal to mu, the generic defect Delta_t^(mu-1), its explicit Fourier slice kernel/cokernel, the faithful FOUR-variable p-center frame, and fixed-map exact index specialization. These package the DC2 Theorem P/graph arguments; they are not new producers of mu=1.

RECONSTRUCTED NEGATIVE TRANSFER: docs/all-affine-target-sections.md excludes every affine target-plane extraction from the exact three-variable map except x=0 over c=0, where the restriction is an explicit degree-one triangular automorphism. The refreshed DC2 FE theorem already covers this mechanism and more. AS is retained as an exact standalone reconstruction, not credited as a novel discovery or a plane counterexample.

## 3. The FIRST remaining universal implications

The main geometric gap is now **realizability or exclusion of the SMALL-SUPPORT ramification forced by HS**, with the original source A^2 retained. Symmetric and alternating actions with small cycles, binary-affine actions and other small-support actions remain. More group cataloguing is not the primary next producer.

The binary-affine residual is precise: mu=2^d, d>=2; exactly one branch curve; generic inertia an affine transvection moving mu/2 sheets; every normalization collision has exactly two preimages, zero point correction, no other boundary-image curve at that value, and an EMPTY original fiber. This is not excluded. In particular b=0 at a ramified point does not prove k=1, smoothness of its image branch, or an ordinary node. The proof does not silently make an intermediate normalization surface another plane Keller source.

Protected support route: no SAME-MAP operation deleting a curve while controlling all new components and preserving finite tests has been proved. Logarithmic derivations preserve the branch ideal. A transverse scalar pencil can have at most one good scalar, not cofinitely many. The actual finite carrier is already available; do not replace this gap by a request for another carrier.

Operator route: derive an EXTRA original-plane property excluding Delta_t^(mu-1), or actual adapted slice surjectivity together with its required noncharacteristic condition. Holonomicity/cyclicity and generic slicing do not do this.

Characteristic-p route: prove degree one for the actual structured four-variable cotangent/frame center map with a spread fixed before p. Exact preservation of the integer mu alone is not progress toward bounding it.

Negative route: affine target sections of the fixed control are closed. A nonlinear transfer must prove the actual plane source, the full constant Jacobian, and a noninvertibility certificate; a localized surface, a normal closure or a Hamiltonian quotient is not that certificate.

## 4. Exact plane gate and higher-dimensional failure

The ORIGINAL three-variable control has det JT=-2, the supplied three-point collision, and generic degree three. Its normalization is smooth and globally free of rank three, yet its lifted coordinate derivation has a pole. At (a,b,c)=(4/27,4/3,1), the actual normalization fiber polynomial is (t-2/3)^3: one point has local length THREE. This violates the would-be higher-dimensional NT theorem. Its generic inertia is a transposition on three sheets, moving two>3/2, and its natural S_3=AGL_1(F_3) action violates the would-be dimension-independent HS/AF conclusion.

The first failed plane input is the positive finite POINT-correction budget: in the three-dimensional control the jump lies on a C* hyperbola with Euler characteristic zero. Smoothness, finite freeness or automatic CMness cannot replace that surface/curve argument. UR is vacuous on its ramified-only boundary, not a contradiction to it.

## 5. Source and upstream audit boundary

Read notes/literature.md and notes/decision-log.md for exact hypotheses and provenance. The relevant current heads inspected were symplectic-stafford 6d544c3dbf658d0bb6c49654f0deb8f1fdf9787e, dc2 87fa7057989f915851574957a599e941041906b0, and hc4 66c7e866922987ae93f38c0783cc0f5cf2d47243. The new all-dimensional Stafford main paper and parts I-III were read; its exact common-colon and lower-index mechanism was audited without calling the candidate independently settled. The older rational-orbit gap mentioned in the previous PLAN has been repaired upstream; it is NOT retained as a current gap.

The old plane Stafford claim and the pinned formal guide were read only for the slice interface. No upstream repository was changed. JC2 implies automorphy of its Keller lifts and the HC4 null-pivot class, not arbitrary DC2 or unrestricted no-pivot HC4. All implications remain in the printed direction.

## 6. Executed checks, publication correction and verified checkpoints

Current canonical evidence is:

    research/check_section_and_center.py          46 assertions
    SHA256 7eaac6105ec0b43be423c26ff41fee7a0e91b0556921c61d02d6de24c89d0791
    Git blob 4758a67ed4ff32a51bebe3e14df0fdddf7e4fb8f

    research/check_monodromy_refinements.py       13861 assertions
    SHA256 ae3c4fe5d242054eada17b415bf5b11250a8e6ca508386571952a473779cab59
    Git blob ea6e4a7a5742b859db41a10fa12b2d094e353744

Both canonical scripts were run twice in fresh isolated processes with matching outputs; their source Git blobs were compared with the fetched remote correction tree. These are exact finite polynomial/PBW/permutation regressions, NOT universal geometric proofs. The old 90-assertion suite was preserved but was not rerun in this final wave. No independent mathematical reviewer, parallel agents, Lean kernel, formalization project or complete-suite replay is claimed.

Publication correction: f08b82d copied nonexecuted checker revisions. The section file had a power-call arity error and a restricted-power exponent error; the monodromy file did not match the executed source. bd454d6 corrected the source bytes and result records. Earlier 47-assertion/source metadata is superseded by the 46-assertion canonical record above. No paper theorem depended on that finite checker pass.

Verified ordinary fast-forward checkpoints, each reread remotely:

- dbaee67053f5a0c7fe35faaad20f8665533f6822 — exact affine target sections;
- a648e798e80971648125c38a9e0b790132b4bb6a — universal pointwise/half-sheet theorem;
- 13ee75d8603f4afaf655430e48f15e2200b9cda7 — projective/holomorph/product exclusions and UR;
- f08b82d1f36632cdc18516313daa11cdea95231f — reused operator bridge and initial evidence integration;
- bd454d6f8f96a1c8af691ac21539c1567d918676 — corrected byte-verified evidence.

The final integration commit containing this PLAN is identified by ordinary remote Git history, not a self-referential assumed hash. Continue with prompts/continue-frontier.md and attack the geometric implication in Section 3, not the already completed suffixes.
