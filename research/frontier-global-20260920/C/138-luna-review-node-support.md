# Independent proof audit: node-support braid exclusion

VERDICT: PASS (scoped to the packet's actual-source interface and imported
C4/T123 premises)

REVIEWED SCOPE:

- The complete implication in `/tmp/codex-node-support-braid-exclusion.md`:
  actual node branch separation -> disjoint source supports -> simultaneous
  braid transport -> C4/pure-braid transitivity -> the C61 support-weight
  contradiction.
- I did not infer a root factorization from the epimorphism. Hypothesis 2,
  the actual marked node hypothesis 3, and the actual source boundary
  interface are all used explicitly.
- No repository files were edited, committed, or promoted. No duplicate
  node-support review was present; the T123 review is a distinct premise.

FROZEN INPUTS:

- Candidate packet SHA-256:
  `c8c06a762d9c4e8af0c04fdbfcf5c86027667e8dfd5c958095b01c4e8bf71abb`.
- T123 review `/tmp/luna-review-t123-branch-separation.md` SHA-256:
  `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065`.
- T123 source commit
  `10fc6f8f97d249b4b4d963f301324b083f9bb7ec`, source blob
  `530f68f71cbaf8902cebf24e28e4a7d382caebce`; source SHA-256
  `2a871f323347a6389a026b7ae11ee23964342f169a0ed5a40394cc0d89a15a87`.
- Canonical finite-normalization/source-end C/03 SHA-256
  `0ad3c6510bf154b5c16f73513047477d8f5ed40586f0f339eb814abce6cfe302`;
  its Luna review SHA-256 `c362f19bd1a9a6bd8f89d3330d05ad323b6a8d0b0e7847d0694f6ec862fdc401`.
- Independently reviewed actual-source C4 conditions SHA-256
  `28ae0218c966344d526db25b4c24a152fbd9966a926069b2a40bcf011b2aa322`.
- C/22 amended source SHA-256
  `205dffd6f24004504ababc53dc50b38af2548f38db3ba1f05bb0426d674a95b9`;
  C/23 review SHA-256 `ded6efc1dba1a12a90824d0cbee0466b626390238f7157952f0c385ba4eb35ab`.
- C/60 source SHA-256
  `d9c18845d14f943698fab9d089335178e0e6eb1cd1abfb9b11ad4f10336c92cf`;
  C/61 review SHA-256 `492d8639096338ffe5fb0dbefa0dc9c715cfae1f8509f4fed036f9903b08cb45`.

FIRST BAD BRIDGE: none under those frozen premises. The packet's phrase
“polynomial Keller map” is not being used as a bare finite-cover assertion:
the reviewed plane-source C4 theorem supplies retained normal generation,
and C/03 supplies the exact finite-normalization/source-boundary hypotheses
needed by T123. If either premise is omitted, the theorem is only
conditional, as recorded under REOPENING CONDITION below.

EVIDENCE:

1. Local orbit-to-disjoint-support step.

At the node p choose the same actual connector paths used for the two local
branch meridians u,v. Shrinking the target ball separates the finite points
y over p. The T123 review proves that each normal local germ gives one local
monodromy orbit O_y. If y is retained, O_y is a singleton and both branch
meridians fix it. If y is missing, T123's tree/one-attachment argument gives
exactly one missing analytic source branch through y. The other branch has
only retained index-one primes in that germ, so its local meridian is the
identity on all of O_y. Thus at most one of u,v moves O_y, and, after taking
the union over all y,

    Supp(rho(u)) intersect Supp(rho(v)) = empty.

This uses the actual local branch meridians and their common frame. It does
not infer disjoint support from commutation, and it does not replace actual
source labels by `Fix` sets. The stronger wording about branch-normal
subgroups is unnecessary here; only the local meridian action is used.

2. Simultaneous standard-pair transport.

Hypothesis 3 gives one q in B_n with
`nu(u)=q sigma_1 q^-1` and `nu(v)=q sigma_3 q^-1` (up to swapping the two
branches). Since `rho=bar_rho nu`, conjugation by `bar_rho(q)` transports the
disjoint supports to those of `bar_rho(sigma_1)` and
`bar_rho(sigma_3)`. For any `|i-j|>=2`, the two standard disjoint arcs
joining punctures `(1,2),(3,4)` and `(i,i+1),(j,j+1)` are equivalent as an
ordered disjoint two-arc system in the punctured disk. A mapping class gives
a braid q_ij carrying one pair to the other, hence the pair is simultaneously
conjugate, not merely separately conjugate. Therefore

    Supp(bar_rho(sigma_i)) intersect Supp(bar_rho(sigma_j)) = empty
    for every |i-j|>=2.

3. Support weight.

For each sheet x, the moving standard-generator indices form a clique in
the path on 1,...,n-1, so `t(x)<=2`. Transitivity of `bar_rho` and mu>1
exclude a sheet fixed by every generator, so `t(x)>=1`. Consequently the
C/60 support weight W is zero. This is exactly the input forbidden by the
reviewed C/61 theorem; no local three-generator transitivity is assumed.

4. C4 descent and pure-braid transitivity.

For a sheet x put `H=rho^-1(Stab(x))` and
`H_B=bar_rho^-1(Stab(x))`. Factorization and surjectivity give
`H=nu^-1(H_B)` and `nu(H)=H_B`. The actual Keller C4 condition says that H
is normally generated (inside H) by retained meridian lifts. Each such lift
maps to an element of H_B ambient-conjugate in B_n to a positive standard
half twist by hypothesis 1. Hence its normal closure is contained in C/22's
`N_half`, while C4 and surjectivity give the reverse equality
`H_B=N_half`. C/22--23 therefore gives `pi(H_B)=S_n`, equivalently the
image of `P_n` is transitive on the original sheet set. This is the exact
C4 descent; an epimorphism alone would not imply it.

The hypotheses of C/61 now match literally: n>=4, finite nontrivial
transitive B_n action, and transitive pure-braid image. It gives W>=2,
contradicting W=0.

5. Bounded controls.

`python3 research/frontier-global-20260920/C/check_braid_strand_obstruction.py`
exited 0 with the semidirect Artin, conjugation, K-orbit-character, pure
power, and subgroup controls passing. Script SHA-256:
`1bf82c83cfa9101f19ed0152753453d2178d5889352c46fee5c9a830537c0cf3`.

`python3 research/frontier-parallel-20260921/T123/higher-singularities/check_higher_singularities.py`
exited 0 (6000 normalization-Euler ledgers, 3000 local block models, 617
central-product actions, and 9 rejected mutations). Script SHA-256:
`0c0d4aceb294069693fa7f9d8f9cf1919f71187f79e3b9dff6a3d53bd0306202`.
These are controls, not substitutes for the topology or universal theorem.

REPLACEMENT ARGUMENT: none.

CONDITIONAL SUFFIX THAT SURVIVES:

Under the exact source boundary, T123, C4, epimorphism, factorization, and
simultaneously marked node hypotheses, the contradiction is complete. The
result applies to any n>=4 and any finite degree mu>1; it does not need a
peripheral-centralizer theorem, retained-set equivariance under arbitrary
conjugators, a local Euler calculation, or a pure-braid quotient descent.

UNNECESSARY DEPENDENCIES:

No root isomorphism is needed—only the stated epimorphism plus actual action
factorization. No conclusion is drawn from commuting permutations alone, and
no equality of abstract retained sets is used. C/60--61 is used only for its
finite permutation theorem; C/03/T123 are used only for local support
separation.

NON-CLAIMS:

This does not prove that an arbitrary root epimorphism factors the actual
source action, nor that every nonproper divisor has the marked node adapter.
It does not handle a node whose two images are only separately conjugate,
the K=S_n sector without C4, absent source boundary homology, other singular
strata without a node, or unrestricted JC2.

REOPENING CONDITION:

Reopen if the actual source fails the C03/T123 finite-normalization boundary
interface, C4 cannot be imported for the chosen source subgroup, the node
paths are not a common local frame, or the asserted simultaneous conjugator
for the two standard disjoint half twists is unavailable. Under any such
failure, retain the group-theoretic C61 suffix only conditionally; do not
infer pure-braid transitivity from nu alone.

## Appended independent audit: root-kernel transitivity

VERDICT: PASS (scoped corollary; conditional only on the earlier node-support
premises)

REVIEWED SCOPE:

- `/tmp/codex-node-kernel-transitivity.md`, SHA-256
  `ffdb1ed20851bfaab2d3a4c0ee892606364682c3576e0b9d422ff2df6ba21379`.
- I checked only the no-factorization block-system argument. The preceding
  source/boundary review and its frozen hashes remain unchanged.

FIRST BAD BRIDGE: none. Let K=ker(nu), and let B=Omega/K be the K-orbits.
Normality of K makes B a G-invariant block system, and the induced action is
a finite transitive B_n-action. If a permutation u preserves blocks and moves
a block A to a different block, then every point of A moves under u (A and
uA are disjoint). Hence an actual disjoint-support pair on Omega induces a
disjoint-support pair on B: if u moves A, v fixes every point of A and fixes
the block A. The actual common-frame node separation therefore descends
without assuming rho factors through nu.

For x in Omega, H=Stab_G(x), and H_B=Stab_{B_n}(Kx), the equality
`nu(H)=H_B` is exact. The nontrivial inclusion is: if `nu(g)` preserves Kx,
then gx=kx for some k in K, so `k^(-1)g` fixes x and has the same nu-image
as g. The reverse inclusion is immediate. Applying the actual C4 normal
generation in H and then nu shows that H_B is normally generated by images
of retained lifts. Each image is a conjugate of a standard positive half
twist or the identity; identities can be discarded. Thus C/22 applies to
the induced block action and makes its pure-braid image transitive.

If |B|>1, simultaneous standard-pair transport gives disjoint supports for
all nonadjacent standard generators on B, so its C/60 weight is W=0. The
induced action is finite, nontrivial, and transitive, while its pure-braid
image is transitive; C/61 gives W>=2, a contradiction. Therefore |B|=1 and
K is transitive on Omega. This uses no Euler identity, retained-set
equivariance, mixed-kernel claim, or source-condition descent beyond the
already frozen node separation and C4.

CONDITIONAL SUFFIX THAT SURVIVES:

The corollary proves ker(nu) transitive for every n>=4 under the stated
actual-source hypotheses, even when component meridians may map to identity
or half twists. For a root isomorphism K=1, it immediately rules out mu>1.
For separate component-root epimorphisms it gives only separate kernel
transitivity; it says nothing about their intersection.

REOPENING CONDITION:

Reopen if K-orbits are not a G-invariant block system, if the displayed
stabilizer equality is used without the K-correction, if node support
separation is only asserted for abstract commuting permutations, or if C4
images are not ambient half twists/identities. No such gap occurs here.
