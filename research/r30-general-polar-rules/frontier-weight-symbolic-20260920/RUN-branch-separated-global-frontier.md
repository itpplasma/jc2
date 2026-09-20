# Branch-separated / source-global discovery checkpoint

20 September 2026. Initial actual main:
`93bdc78cb9b744c32ac4ec73c52b09b174a72711`.
Latest pre-index synchronization:
`d557c7f9995f62cd24831be80e6cb47d1fd7353b`.

**Unrestricted JC2 remains OPEN. No polynomial Keller counterexample was
constructed.** The results below are AUTHOR-PROOF or exact author replay,
not independent-review promotions. This index does not overwrite PLAN.md,
the canonical proof graph, reviewed scopes, or concurrent notes.

## Mathematical outputs and exact consumers

| Output | Proof file | Scope and next consumer |
| --- | --- | --- |
| Positive maximal hyperbolic primitive-initial exclusion | 01-filtered-hyperbolic-descent-and-differential-bound.md | An actual polynomial Keller component with positive maximal initial form not a proper power has initial form scalar y. Legal target shears terminate. Proper-power and nonpositive sectors are NOT closed. |
| Correct divisorial differential inequalities | Same note, section 4 | The omitted correction is Delta_E=k+1-nu(x)-nu(y)>=0. The fixed nonmonic chart has Delta_E=9. Do not equate its divisorial valuation with a monomial weight. |
| Actual polynomial multipair falsifier | Same note, section 5 | The automorphism (x+y^2,y+(x+y^2)^2) has two essential contributions to the raw weight-zero Jacobian layer. One-pair extraction needs a legal reduction. |
| Source-uniform local symbolic automaticity | 02-branch-separated-symbolic-containment-is-automatic.md | If one target branch group G carries no missing prime in the normal source germ, I_n(FG)=G^n I_n(F) subseteq (F^n,G^n), with multiplier 1 for ALL n. The single-missing-germ endpoint supplies this at its recorded source scope. |
| Full finite nodal nonmonic polynomial-source family | 03-finite-nodal-nonmonic-source-family.md | For every M>=7, P=L+H^3 and Q=U-V(1-K+K^2-K^3)+H^M have full normalizer S, degree 6M, the actual nodal cubic nonproper locus, e=4, and actual retained/missing endpoints. They are explicitly non-Keller. M=7 also has squarefree target pullback. |
| Complete one-boundary immersive exclusion | 05-one-boundary-immersive-global-exclusion.md | For finite smooth Y with Y minus E=A2, E=A1, critical divisor (e-1)E and immersive boundary, Euler gives N=e+1; two boundary points over one target point require N>=2e, impossible for e>=2. |
| Abelian actual-monodromy exclusion | 06-abelian-monodromy-retained-sheet-completion.md | Every generic meridian has an actual retained fixed sheet. In a transitive abelian image it is the identity; normal generation gives N=1 and an automorphism. This also completes the e=1 scope of the concurrent nodal-cubic argument. |

The homogeneous no-mate theorem itself was concurrently committed as survivor-
gluing note 179; note 01 credits it and adds the filtered/differential results.
The general formula I_n=S intersect d^n B was ALREADY in the retained-
localization note; note 02 does not claim to discover it again.

## Exact remaining discovery obligations

### Global geometry: the finite nonmonic sector has a smaller residual split

For the fixed reviewed nonmonic algebra S and a hypothetical pair P,Q in S
with J=1 and nonconstant boundary image, the source adapter supplies an open
embedding Spec S into its actual finite normalizer, not automatic finiteness
of S over C[P,Q]. If S IS the whole finite normalizer and the boundary map
is immersive everywhere, note 05 excludes the self-identifying boundary
required by the reviewed finite-cycle input.

Consequently any remaining hypothetical realization in this fixed S must
use at least one of:

1. additional actual missing components outside Spec S in the complete
   finite normalizer;
2. critical points of the boundary parametrization, with their full local
   fiber excess and possible cuspidal/higher-order behavior.

The corresponding universal obstruction must track those data on ONE source.
Other positive jets and other nonmonic algebras are not reduced to this S.

### Polynomial algebra: the proper-power assembly is genuinely open

The positive primitive-initial case is closed by note 01, but when the
initial forms are A^r and beta A^s with coprime r,s>1, fractional subtraction
is not a target polynomial automorphism. The exact nonlinear residual

    A^(r-1) J(A,rV-beta*s*A^(s-r)U)+J(U,V)=1

has not been excluded universally. Concurrent proper-power and mixed-
hyperbolic audits are preserved. In particular main@d557c7f9 rejects the
claim that the finite negative Hamiltonian chain is automatically closed
under ambient division by powers of A. No promotion to all mixed valuations
or to a same-sign-only remaining sector is justified.

### Monodromy: the nonabelian same-source step remains

Note 06 excludes abelian actual monodromy, not all transitive monodromy.
The permutations (12),(23) each have fixed sheets and generate a transitive
nonabelian action. This is only a group control, not a Keller source.
A universal theorem must use the actual source-labelled filling/transport
or another source-global invariant, rather than assume local commuting
node meridians commute globally.

### Symbolic ideals: do not spend another degree box on an identity

At a branch-separated endpoint the local all-power containment is automatic.
A genuine symbolic/Rees/section-algebra obstruction must be a GLOBAL
compatibility not already implied by that equality. Concurrent note 180
provides the exact two-section realization and logarithmic Jacobian identity;
its source-global contradiction remains unsupported. The new finite nodal
family proves that polynomial A2 realization, the boundary volume exponent,
a nodal endpoint, and actual retained ideals alone do not supply it.

## Proof-flow interpretation

Complete proof supplied at stated scope (new entries still AUTHOR):

    reviewed actual finite normalizer and endpoint
      -> actual root chart and signed/retained/source-labelled data
      -> nonpositive and qualifying monic-key exclusions
      -> new positive primitive-initial exclusion
      -> new branch-separated symbolic automaticity
      -> new finite one-boundary immersive exclusion
      -> new abelian-monodromy exclusion.

Unresolved mathematical discovery, not replay chores:

    proper-power / saturation assembly;
    nonimmersive and additional-boundary realizations;
    nonabelian complete-source filling/transport;
    coverage and contradiction for all remaining positive survivors.

These routes are alternatives or intersecting restrictions; they are not
independent conjunctive lemmas whose percentages can be multiplied. Closing
one complete universal route would suffice. No all-green terminal proof is
recorded.

## Replay and independent review

`check_finite_nodal_nonmonic.py` was executed twice locally and both runs
passed all 19 exact assertions. The committed
`nodal-nonmonic-author-replay.json` records Python 3.13.5, SymPy 1.14.0,
checker SHA-256 d93b884bbaab5f3cca4edeca32667d6871fc6eab8568990392be10175144cf78,
and explicitly states repository_gate=NOT_RUN.

A GitHub repository checkout was unavailable because the container could
not resolve github.com. Writes were made directly through the GitHub
connector. No full integration gate or independent review is claimed.
Luna should audit the finite-shear termination, normal-domain ideal equality,
norm/Smith-form degree proof, nodal local unit, and Euler/monodromy consumers.
The all-M finiteness theorem is an author proof, not extrapolation from M=7.

## Commits authored in this run before this index

- 036f7e2f83e93a2e24123422d96af23f90715056: filtered theorem and differential bounds.
- 71ecf711d02e6be634c485adf36d72946cc5cec4: correct Jeffrey Lang attribution.
- ffa02878317e499e4f7065be63858e8c5080f805: automatic symbolic containments.
- 91d658a694a6c3b1ed68ce8750cb77cbfe0a6d31: full finite nodal nonmonic family.
- e2f41c3b3e21fd802948df3ab54e7889878e68c6: one-boundary immersive exclusion.
- 4a6b30b813aaccec418f2fcf75b00793b79ce340: exact checker.
- 2b25f4acabfdf26b933d9edeee188ea57fdc0d49: author replay receipt.
- fa5cec147a40b1cb798a9e0d51fa6874aee76874: abelian-monodromy completion.

Concurrent notes 179, 180, 182, 184 and the other weight-symbolic audits were
preserved, not attributed as commits authored in this run. The new results
remain separate from canonical independent-review status until audited.
