# Independent audit: simultaneous m=9 allocation ledger

**VERDICT: PASS WITH SCOPE.** I found no invalid implication in the necessary partition ledger or in the equation-level curve controls. They do not construct a common Keller source or exclude any partition.

## Reviewed scope and freeze

Reviewed continuation.md, SHA-256 899fc321d7779126727c3c77a285642bcb4352ac3f94abe209b327d7d87a0cfe, against base main 784e9df58475816e482952e86088ec9897f1a29b (tree 40eb7f2b1edb8633ffe88c05e69b2f2067295d6a). Current main 8ea8158a8ed56833230d6611f9e0c802bda778fa was observed but not used; the controller identifies its added M7 template/queue pointer as unrelated. The candidate freeze manifest and patch hashes match, and all 19 listed inputs passed the recorded base/worktree hash checks.

Reviewed: the seven-root retained-incidence result and review; complete root-fiber and contact identities; source-plane proximity identity; complete finite-sheet capacity and source Bézout identity; the modulo-three descent premise used by the controls; and the candidate's scope and nonclaims.

## Evidence

### Partition ledger and complete contacts

For a block A, r_A counts distinct roots and s_{i,A} sums their contact weights. Thus sum_A r_A=7, sum_A s_{0,A}=sum_A s_{1,A}=4, and sum_A s_A=8; the double root contributes one to r_A and two to s_{0,A}. Every marked block is retained with epsilon=1, and its forced point has e=3 and I(B_A,M_i)=m_i(alpha).

For every actual B, the finite map gives sum_{b->alpha} e_b=delta_B and the complete divisor restriction gives S_{i,B,b}=e_b m_i(alpha). Since each phi_i has zero divisor of degree four and pole order four at target infinity, the finite contact and pole totals are each 4 delta_B. Separating the coefficient-three M_i term yields

$$
T_{i,B_A}=4 delta_A-3 s_{i,A}
=sum_{alpha in Z_i} m_i(alpha)(delta_A-3 1_{alpha in A}) >=0.
$$

This retains the residual points in carried fibers and all retained, missing, and exceptional categories. For unmarked or missing primes the stated no-crossing result gives I_{i,B}=0, hence T_{i,B}=4 delta_B. The congruence T_{i,B_A}=s_{i,A} mod 4 is correct. None of these scalar identities sets an individual category to zero.

### Full Riemann–Hurwitz and the controls

On a marked retained normalization of genus g_{B_A}, the forced finite points contribute 2 r_A to ramification. The residual term includes every other finite point and target infinity. The full identity

$$
2 r_A + R^{rest}_{B_A}=2 g_{B_A}-2+2 delta_A
$$

gives g_{B_A}+delta_A >= r_A+1; the infinity contribution is delta_B minus the number of points over infinity. The candidate correctly leaves retained genus open and does not transfer the rationality of missing primes.

For each nonempty block A, the cover w^3=product_{alpha in A}(z-alpha), normalized and projected to z, is connected of degree three. It has one index-three point over each assigned root, three unramified points over each other finite value, and at infinity one index-three point if 3 does not divide r_A, otherwise three unramified points. Therefore R_total=2 r_A+2 chi_{r_A}, g=r_A+chi_{r_A}-2, and Riemann–Hurwitz holds exactly. The finite contact ledger is 12=3 s_i(A)+3(4-s_i(A)), including weight two at the double root; the pole degree over target infinity is also twelve. These are curve controls only. They do not supply category-by-category source terms or a common source.

### Source degree, squarefreeness, and global capacity

The reviewed projection formula gives d_{B_A}=2 s_A+R_{B_A}, R_{B_A}>=0, so the marked source curves have total degree 16+sum_A R_{B_A}>=16. This is independent of delta_A.

Under the stated actual-source hypotheses, F is étale and f_3=Q^2-P(P+1)^2 defines a reduced target curve. Its pullback is reduced: étale base change preserves reducedness here. A curve component cannot map to a point because F is quasi-finite; each component dominates Gamma_3 and corresponds, via the open immersion into the finite normalizer, to one retained prime. Conversely every retained prime contributes one affine component. Thus

$$
deg f_3(P,Q)=sum_{B retained} d_B >=16,
$$

and

$$
deg f_3(P,Q)<=max(3 d_P,2 d_Q),
$$

which implies d_P>=6 or d_Q>=8. This argument makes no residue-degree inference.

Weighting the complete per-prime ledger by epsilon_B, the seven forced intersections give sum_B epsilon_B I_{i,B}=4. Hence sum_B epsilon_B T_{i,B}=4 mu-12 and C_i=4 mu=4 d_P d_Q-4 iota_infinity. For k=|Pi|, mu>=3k and the nonlinear source Bézout identity gives d_P d_Q>=3k+1. These are lower bounds with uncontrolled source degrees and infinity correction, so no contradiction follows. Source-line infinity, target-map infinity, and R_{B_A} remain distinct terms.

## First gap and nonclaims

**FIRST BAD BRIDGE:** none in the displayed necessary formulas or the equation-level cover check. The first missing global input for exclusion is a same-source relation connecting the complete retained residue maps and their finite/target-infinity data to R_{B_A}, the full contact categories, or d_P d_Q-iota_infinity.

The candidate correctly does not infer d_B–delta_B relations, determine the actual partition or residual contacts, construct a Keller source, or promote an m=9/JC2 exclusion. Abstract covers are not normalizer primes.

**REOPENING CONDITION:** a source-valid global relation or complete same-source incidence table coupling the retained maps to source proximity and source infinity.

## Provenance

The candidate and dependency digests are recorded in review-freeze.json. I checked the exact candidate freeze manifest, its candidate patch, and all listed input hashes against the requested base/worktree state. The source-degree and source-capacity continuations have separate independent reviews; the root-support and modulo-three controls also have scope-matched reviews.
