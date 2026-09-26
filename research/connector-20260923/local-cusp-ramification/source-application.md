# Actual-source cusp costs and the (N)/(1,9) degree-27 survivor

23 September 2026. **AUTHOR-PROOF, conditional on the exact stated source interfaces; fresh independent review required.** This is not a full row-8c, R6, R7, or JC2 closure.

Frozen dependency: `research/coord-20260922/w11r2-row8c-source-bezout-size/proof.md` at `15837cbd7ba5d3fab714bdf1a3cc8b463457a1e5`, blob `3ffc82f4d296903f9ecbdc655ee6738f2e649b98`. Its hand reduction and census are AUTHOR/ECS, not upgraded here. The local analytic theorem used below is `proof.md`, first published in `198efd13f2b79602555aac1172ecb3fc59363f64`.

## 1. Preserve the original finite normalization

Let F:X=A2_C->T=A2_C be an actual hypothetical noninvertible polynomial Keller map. Let pi:Y->T be its full finite normalization. Denote the ORIGINAL missing primes by M_j, their normal indices by e_j, and their global residue degrees by f_j. Keep index-one primes in this list. The whole-boundary identity is

    mu-1 = sum_j e_j f_j + sum_(j,z) beta_j(z),
    beta_j(z) = ell_j(z)-e_j k_j(z) >= 0.                (B)

Here ell is the local degree of the finite surface germ, and k the local degree on the normalization of the selected image branch. These beta_j are the retained-sheet surplus, NOT the Milnor-type b_z used elsewhere in the ADM notation.

The checked source-index route for (B), rather than the older author-only budget note, is the replacement recorded in `docs/audits/cubic-ramification-luna-20260923.md`, section Frozen controls and dependencies: `research/frontier-prompts-20260921/R1-TUBE/source-equality-04b870fa-astra/proof.md` and its `review-source-index-663c97d4/review.md`. This application uses that original-source boundary contract (pairwise disjoint missing primes, analytically unibranch/smooth at the point in question, actual finite local degrees).

Take a point z on M_j such that:

1. Y and M_j are smooth at z;
2. the only ramification divisor through z is (e_j-1)M_j;
3. k_j(z)=1;
4. the selected image branch has multiplicity two and type (2,2s+1).

Then the local germ is precisely Theorem C in proof.md. Therefore

    s+1 divides e_j,
    ell_j(z)=(2s+1)e_j/(s+1),
    beta_j(z)=s e_j/(s+1).                              (C)

There is no replacement of Y or X by a local model. We only read an obligatory local invariant of their actual finite map. If f_j=1 globally, its residue polynomial is degree one, so k_j(z)=1 at every point of M_j. If other image branches pass through pi(z), disjointness of the missing primes means the chosen local summand has no extra ramification divisor; the other branches do not invalidate this application.

## 2. A uniform cusp-weight restriction

For a residue-one prime M_j smooth in a smooth Y, suppose the selected image curve has multiplicity-two singular branches indexed by nu with types (2,2s_nu+1). The degree-one normalized residue map picks one source point above each such branch. At each one (C) holds, so

    lcm_nu(s_nu+1) divides e_j,
    sum_z beta_j(z) >= e_j * sum_nu s_nu/(s_nu+1).       (W)

No equality is asserted if additional singular branches of higher multiplicity occur. Smooth selected branches have zero surplus by the local cyclic-germ input; arbitrary mutual contacts with another image component do not add a singularity to a selected smooth branch.

In particular c ordinary cusps on that image force e_j even and cost at least c*e_j/2. This is actual local analytic compatibility, stronger than treating every cusp cost as an arbitrary integer in [1,e_j-1].

Combining just one cusp with (B) gives

    mu >= 1 + sum_i e_i f_i + s e_j/(s+1).              (M)

Additional boundary points only increase the right side. The rule remains useful when the full divisor is reducible or has special infinity; no global centrality, coprime end, or simultaneous cap theorem is invoked.

## 3. The current (N)/(1,9), mu=27 source candidate

The w11r2 packet, section 4, reports the following necessary data for its degree-27 candidate:

    d_1=24, d_2=9,
    one residue-one missing prime over each C_i,
    e_1=3, e_2=18,
    C_2 has an ordinary cusp,
    total own-component surplus = 5.

The last number also follows immediately from (B):

    27-1-(3+18)=5.

At the M_2 point over the C_2 cusp, assuming the smooth-source contract of that candidate, (C) instead forces

    ell_2=27, beta_2=9.

Since every other contribution in (B) is nonnegative, total surplus cannot be 5. More explicitly (M) yields

    mu >= 1+3+18+9=31,                                (K)

contradicting mu=27. Thus the complete reported degree-27 candidate under this contract is excluded; it is not necessary to examine only the displayed transverse example, enumerate B_3 representations on 23 points, or construct a branched S^3 filling.

The original first-gap germ e=18, ell=23, beta=5 is impossible already by the local theorem. Abstract permutation data with that cycle type are not automatically holomorphic smooth-source germs.

**Important scope:** if Y is singular at the cusp preimage, proof.md does not apply; that is an R5-type alternative. If the local residue degree is not one, it also does not apply. If the w11r2 reduction to the displayed e_1,e_2 data is not accepted, retain only the unconditional-in-those-data implication (K). This packet does not independently review the w11r2 piece enumeration or its source/cap adapters.

The conclusion is not that all degree-27 Keller maps are impossible, nor that all (N)/(1,9) completions at larger mu are excluded. It eliminates the exact smooth residue-one configuration singled out by that checkpoint.

## 4. Why this does not already finish row 8c

The local models in proof.md exist for every allowed l. In the ordinary cusp case they have e=2l and local degree 3l; their target cusp-link fibre can still have nontrivial action. The computation supplies local cost, not a new global central-fibre degree-one theorem.

To finish a larger source family one must combine (W) with all actual missing primes, cusp types, residue maps and finite-distance data. An inequality that remains consistent after (W) is still an open configuration, not a counterexample. The singular-normalizer case needs its own local analysis, and several active components may still fail the common-fibre or generation hypotheses in the existing fixed-core route.

## 5. Review priority

First reconstruct the local theorem without consulting the numerical output. Then check that f_2=1 gives k_2=1, that the cusp preimage is smooth in the exact (N)/(1,9) cell, that beta_2 is the same quantity as the w11r2 a_q, and that the budget includes every ORIGINAL missing prime. The source applicability gate is explicit; no graph or registry promotion is made by this author.
