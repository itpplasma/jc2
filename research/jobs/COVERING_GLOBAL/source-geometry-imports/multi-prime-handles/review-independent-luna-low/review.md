# Independent Luna Low review: multi-prime handles

## Verdict and freeze audit

**PASS WITH SCOPE** for the stated conditional result and its negative claims. The result accurately presents the R6 calculation as conditional same-source boundary topology, records the missing source/Stein adapter, and makes no exclusion claim.

I checked the freeze at base `89c38626386f21f571971dd9279c9006487d414e`. Every recorded digest reproduced:

- Final candidate `result.md`: SHA-256 `8f2f4a2fdf91d8bd81648942d86ee87d45e369ae2982941231dcf1844e7bcba4`.
- Complete tracked worktree diff from the frozen base: SHA-256 `50a425b248a63ce8fbce802c8fdfedf621e6be3d82ecd0f971aeead56534d5d1`.
- All five local source-override SHA-256 values in `freeze.json` (conditional R6 proof/review, Q4 source-filter proof/review, and Q3 failed-transfer review) match their bytes.
- For all four archived overrides, both the archived Git blob ID and SHA-256 match `git show <commit>:<path>`: the coprime two-prime Stein author proof and README, and the I=2 route-kill proof and review.

The tracked patch digest is explicitly the whole tracked worktree diff at freeze time, including unrelated tracked edits; it does not make those edits part of this result. The result and override files are untracked evidence at this freeze, individually pinned as recorded.

## Reconstructed R6 joint calculation

The R6 conditional proof uses the exact `(4,14)` end, cable `C_(2,13)(T(2,7))`, and one assumed smooth normalization/source contract with two distinct missing primes, a common marked tube, one transitive degree-nine action, and simultaneous restoration to source `S^3`. Under that contract, its arithmetic is internally consistent:

1. `c_infinity=24`, `w_Q=37`, and `B=2`. For each corner, the local map gives `m_i -> 2m_1`; with `lambda_i=d_i-b_i m_i`, the common tube and common `A_0(u)` yield `lambda_i -> -ell_1-24m_1`. The matrix has determinant `-2`. This is a shared-frame derivation for the two actual corners under the assumed common collar; it is not two applications of a one-prime source theorem.
2. In the single nine-sheet action, the two missing peripheral orbits consume four sheets, with `m_1` acting by a 2-cycle on each and `ell_1` acting trivially there. On the other five sheets `m_1` is fixed and the retained longitude-cycle lengths sum to five. For each missing component the preferred-longitude identity in the *same full source link exterior* includes the other missing component and all retained components. Using `m_i=ell_i^s+nu_i lambda_i`, `pi_i(lambda_i)=-ell_1-24m_1`, `pi_i(r_a)=m_1`, and `[ell_1]=0` in the target exterior gives
   `2=-24(nu_i+lk(K_i,K_(3-i)))+sum_a lk(K_i,R_a)`.
   Thus the mutual-linking term is genuinely required and the displayed pair of equations is a joint restoration relation. It leaves the framings and linking data unknown; it is not a numerical obstruction.
3. For each actual orbit `U` of the same restricted splice-torus action, its stabilizer is the kernel lattice `L_U` in `Z^2`; transitivity gives index and determinant `|U|`. The cable and companion sides restrict the same action on the amalgamated torus subgroup, hence share this edge lattice. The two fibre columns are their stated slopes multiplied by their actual permutation orders, so they lie in `L_U`; expressing them in a basis gives the displayed integral matrix, with determinant magnitude `15 N_C(U)N_0(U)/|U|`. No action, edge-orbit list, or evaluated intersection data are supplied. These are genuine shared-lattice formulas, conditional on the one-action/source contract.

These conclusions are not obtained from the Q4 scalar census or the I=2 local-germ control. Those cited controls do not supply the smooth source, missing divisors, common collar, degree-nine action, or simultaneous source filling. The review of the conditional R6 packet is therefore correctly treated as validating its calculations under the full contract, not admitting that contract for an actual Keller source.

## Exact boundary and first unsupported bridge

The first unsupported bridge for the requested application is **actual-source admission plus construction of its oriented Stein trace**: no cited R6 datum produces the required actual source with these two missing primes and common marked collars, or constructs the actual oriented attachments from it. Even after such admission, the calculation must derive the actual handle framing matrix and the original complex `c_1` pairing before Stein adjunction can be used. Peripheral boundary maps, longitude equations, shared edge lattices, and an outgoing boundary do not determine those trace data.

The archived simultaneous two-prime Stein proof is explicitly **AUTHOR-PROOF**, with independent reconstruction of its new bridges listed as the first open implication. Its hypothesis is a coprime complete-curve contract (`2<=r<s` with coprime degrees); `gcd(4,14)=2`, so it does not apply to this end. Its claims about handle framings, intersection matrix, Chern vector, or adjunction have not been reviewed or promoted here. The I=2 control is likewise only a scalar route-kill and does not establish or exclude a global source.

## Scope retained

The result establishes no multi-prime Stein inequality, no contradiction from the joint equations, no actual `(4,14)` source exclusion, and no JC2 exclusion. Its defensible content is the conditional R6 peripheral/linking and shared-edge-lattice calculation, together with the explicit block on transfer to an actual Stein attachment. No graph, queue, or PLAN change is warranted by this review.
