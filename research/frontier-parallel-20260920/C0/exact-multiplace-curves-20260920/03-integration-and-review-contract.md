# Exact multi-place curves: integration, review contract, and source boundary

20 September 2026. **New theorems remain AUTHOR-PROOF; fresh independent Luna review required.** Authoring route: GPT-6 Astra Pro. No priority claim. This file is a scoped integration proposal, not a rewrite of PLAN or the canonical graph.

## 1. Live task and actual completed mathematical alternative

The user continued the C0/E work and required live main synchronization. Initial head was `4a2b9c28b473045db1c44fd8c84fbe2d22e4cfbd`. During the continuation PLAN changed at `df57466dd77818de0a1bdda184b87828ae5f8627`: the old weighted-moment route became parked unless plane-specific, and Attack B1 explicitly requested either a new multi-place exclusion or an EXACT smooth positive-genus multi-place plane counter-curve with Ob=[x dy]=0.

Packet 01 supplies the counter-curve alternative for EVERY positive genus:

    C_g: x^(2g+3)(x^2-1)^(2g)y^(2g+1)=1,
    genus(C_g)=g, number of infinity places=2g+4,
    x dy=d[xy(2g+3-(2g+1)x^2)/2] on C_g.

The original embedding is a smooth irreducible CLOSED affine plane curve, not merely an abstract localized curve presented without a plane embedding. Its full normalization and every infinity place are exhibited. It passes all residue and projective-period coordinates of Ob.

Packet 02 strengthens the source-side control. With m=2g+1 and F_m defining packet 01, the WHOLE-plane polynomial

    P_m=x(F_m-1)

is a submersion, witnessed by an explicit polynomial unit identity in (P_x,P_y). Its zero fibre is a disjoint line plus C_g. Every component of that fibre has Ob=0, but its nonspecial fibres have nonzero Ob, proved by a complete rational-ODE obstruction. Exactly three fibres are reducible, at 0,+1,-1; the complete genus/puncture/Euler calculation is included.

Thus this is not another equivalent E detector. It constructs an actual family that defeats a contemplated geometric exclusion and shows exactly which full-family condition still distinguishes Keller maps. It is NOT a Keller counterexample, nor a proof of E, C0, B0 or JC2.

## 2. Actual remote commits and readbacks

All paths below are relative to this directory.

| File | Creation commit | Remotely returned blob |
| --- | --- | --- |
| 01-all-genus-exact-plane-curves.md | 36cba00efc3ce13de5df369eb338356cb08756b5 | 8f470d80bc25b26d488eb2459e3555bc5f0ed683 |
| 02-submersion-family-and-exact-period-transition.md | 4c84e2ba811d36dc6d078179bc63a8c92f29e7a9 | aa27fd190cd3e61236efeb847a31005c2a016450 |
| check_exact_multiplace.py | b0324c741fca186cad4ad2e48e05580ed5fb75cd | 76a0f68c73a17759586939fb4daa94ffa0007dd9 |
| author-control-summary.json | d80a74c7f914d584da54ef97a0065dd7a851839c | a40146a4cc65459f9045ef9523ecec3206a5da97 |

Each contents-API write updated remote main and was fetched by its returned commit. This is not a claim of a local checkout or local git push. Intermediate comparisons incorporated `e7d86783088310b8e2f827641163b6192e43af68`, `4cd2459a540b1ce3d71752260eb3b213e2d4c4a9` and `d141b3d75acf987653444039f72a6a30cbcfcc8f`; these added separate topology/retained-companion reviews and shared integration without changing these mathematical inputs. No concurrent file was replaced.

Pre-write main for this note: `d80a74c7f914d584da54ef97a0065dd7a851839c`, freshly resolved and unchanged. The final commit/ref is reported after remote readback, not predicted here.

## 3. What must be changed in the research interpretation

Do not promote the inference

    smooth affine plane curve + positive genus + several infinity places
      => [x dy] != 0.

Packet 01 refutes it in every positive genus. Nor can one repair it merely by requiring that the selected curve be a component of a fibre of a whole-plane polynomial submersion: packet 02 supplies that additional property.

Keep the VALID reviewed input unchanged:

    polynomial Keller pair
      => Ob=0 on every component of every P-fibre AND every Q-fibre.

Packet 02 violates this full-family condition explicitly away from its zero fibre, and therefore is not a Keller example. The constant-unit property of the all-irreducible generic source also is not present. The generic ring has units from x and x+/-1; three closed fibres are reducible. The rational mate for F_m in packet 01 has genuine poles along all deleted zero-fibre factors.

The squarefree superelliptic exclusion is not refuted. The hyperelliptic normalization coordinates in packet 01 are not a polynomial symplectic change of the original x,y embedding. The two-place question is not answered: the constructed exact curves have 2g+4 places, not two.

The precise remaining realization condition is to couple the period condition to an entire polynomial Keller family and its same mate, or to another independently proved source restriction excluding these curves. A selected-fibre genus/period test alone is no longer sufficient. No terminal red parent is removed; the explicitly requested standalone counter-curve alternative is completed at author-proof level.

## 4. Proposed graph/ledger entries, without editing shared records

Candidate new scoped nodes:

    EXACT_MULTIPLACE_LIOUVILLE_ALL_GENUS
      status: AUTHOR-PROOF
      statement: Packet-01 curves are smooth irreducible plane curves of
        genus g, with 2g+4 infinity places and polynomial primitive for x dy.
      consumer: negative control for a genus/period-only multi-place exclusion.
      boundary: no Keller mate or actual-source coverage; units nonconstant.

    EXACT_MULTIPLACE_SUBMERSION_TRANSITION
      status: AUTHOR-PROOF
      statement: P_m=x(F_m-1) is an all-plane polynomial submersion;
        every component of its zero fibre is exact, while its other
        irreducible fibres have nonzero period class by the rational ODE.
      consumer: forces period arguments to retain the complete family.
      boundary: exactly three reducible fibres; no polynomial mate exists.

If independent review passes, mark only the broad B1 counter-curve search as resolved and retain the more restrictive multi-place/constant-unit/full-family source questions. Do not rename the negative control as a positive JC2 advance or increase a success percentage from its existence.

## 5. Finite execution, exact hashes, and limitations

The actual executed command was

    python /mnt/data/jc2-exact-multiplace/check_exact_multiplace.py \
      --output /mnt/data/jc2-exact-multiplace/author-control-receipt.json

It exited 0 and returned PASS for m=3,5,7,9: 34 assertions per parameter, plus five out-of-contract parameter rejections, total 141. Python 3.13.5; SymPy 1.14.0. The checks include both polynomial differential coefficients, two Jacobian certificates, rational mate and its poles, source submersion Bezout identity, both special-fibre factorizations, rational-ODE residues and infinity coefficient, genus/Euler arithmetic, and deliberately broken primitive/sign/Bezout mutations.

Executed script SHA-256:

    22652d22080c8064cac72ad6978addce58aa78905dc06356933ffad24e59b162

The Git blob calculated from the executed local bytes is exactly the remotely returned `76a0f68c73a17759586939fb4daa94ffa0007dd9`. The full captured JSON has SHA-256

    3a3e5ea11c99230cce8689fb453bcd34811d9160623a5c22acd64b8cf2883bf7.

The committed summary is explicitly a compact extraction, not a verbatim stdout transcript. Repository replay uses the committed script with no command-line arguments.

This is AUTHOR EXECUTION, not independent verification. The checker does not infer smoothness, irreducibility, boundary completeness or the universal rational-ODE exclusion from finite tests; those are the written all-degree proofs. Fresh Luna must independently inspect the original equations AND their mapping to the checker. No full gate or Lean build ran. A direct git ls-remote attempt failed because the shell could not resolve github.com, so no full checkout or local repository gate is claimed.

## 6. Finite independent Luna obligations

1. Rebuild identity 2F(dH-x dy)+x(x^2-1)y dF=0 directly from the original polynomials. Verify its equivalence to the PLAN's J(K,G)=yG_y criterion and retain c!=0.
2. Verify both affine inverse maps u=1/x, v=x(x^2-1)y and x=1/u, y=c u^3 v^(1-m). Check ring-level units, irreducibility and every m+3 boundary point, not just the function field.
3. Recompute all valuations and the odd-m Hurwitz genus. Keep geometric puncture counts distinct from closed residue-field orbits over C(c). Do not substitute the hyperelliptic Liouville form for the original x dy.
4. Rebuild the polynomial submersion certificate and every special-fibre factorization, including the m divisible by 3 cases. Check that the companion lines are disjoint and x=-t is retained on nonspecial fibres.
5. Reconstruct the character projection and rational ODE; prove absence of finite poles, the four required zeros, and the exact degree-three resonance obstruction. Treat t=+/-1 separately.
6. Inspect the checker, run positive/negative/mutation controls, and distinguish arithmetic replay from universal geometric proof. Confirm that neither theorem supplies a Keller pair or the all-irreducible-fibre generic-unit hypothesis.

## 7. Primary literature and novelty boundary

The needed classical geometric theorem is characteristic-zero Riemann--Hurwitz, read at Stacks Project Section 53.12, tag 0C1B, https://stacks.math.columbia.edu/tag/0C1B . The explicitly constructed finite separable maps satisfy its smooth-projective hypotheses. Suggested bibliography integration should record only that scope.

The existing reviewed fibre-period input was read at `research/unblock-round-20260920/verifier-reports/INV-B-5-luna-review.md`, blob `f2eeabb8aa4e11335f5610e673c6591011561a96`, together with its author packet and current PLAN. It provides a necessary Keller-fibre condition, not the false multi-place genus exclusion.

Targeted searches for exact x dy, positive-genus affine plane curves and constant-divergence invariant curves did not establish historical priority. The construction and control remain NOVELTY-UNRESOLVED. No theorem from a secondary search snippet, no compactification regularity assertion, and no open source-transport bridge is imported into these proofs.