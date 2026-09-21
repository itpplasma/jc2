# Independent review: R1-k38 full factorisation

Date: 2026-09-21
Reviewer: fresh independent proof audit
Frozen base: `2cfa527ea5a43c26be36e6f446013eb5218bd8a2`
Packet: `R1-k38-full-factorisation`

## VERDICT

**PASS-WITH-SCOPE.** The algebraic bridge claimed by Theorem 2.1 survives an
independent reconstruction. For the frozen K38n data, the full twelve-relator
ZvK set and the four transported local-piece relators have the same normal
closure, with both directions checked by free reduction. The two bad
tube-frame groups for `j0=3` have the exact words claimed and already generate
the free group `F_3` by an elementary identity. The same independent
reconstruction succeeds for the K38y, c295, and R295 data records.

The scope remains computational and conditional on the single Sirocco
braid-monodromy/factorisation implementation and on the reviewed C/284--285
actual-tube adapter. I did not promote either dependency, and the y-projection
low-index fingerprint remains receipt evidence rather than an independently
completed low-index computation in this review. No universal R1 statement or
JC2 conclusion follows.

## FROZEN INPUTS AND HASHES

The packet was read at the frozen `main` commit above. Worktree changes outside
the new review directory were preserved. SHA-256 values of the principal
inputs are:

| input | SHA-256 |
|---|---|
| `README.md` | `def0c48f06420ae3246f26bb8b221c2e0a194df9dd3a6c8795a511cee71b8125` |
| `01-target-and-bridge.md` | `e8efa58041901e93d6877d7f8230721020ce5871138b9e7855c25a9207a1dca9` |
| `02-result.md` | `14795fbb0993d791211679f4eaab9ad5f605e5c96d92ca1fcc671b24e6455745` |
| `artin.py` | `cc211f7dda6f591f52f53d725aba0500bbe7d08e72b4e0ecd2a5761cb80b949a` |
| `make_data.py` | `579d601674b3f8e671af999a00e9246b178c707b7166b163c38f7ab55af9749b` |
| `bm_sirocco.sage` | `2f45205a6f9391565647b8c44ebcfb52d413c5c6e477f4cbcb6fb0256ac6f9fa` |
| `fold_controls.py` | `7d8720cf7582ca3f14d75013ab7cf74df119b62353f157682859aac2ea3d5926` |
| `gap_checks.g` | `75b279039f906032736677f66423752df4449ec5694c0ac39f584a3975e94d49` |
| `receipt.txt` | `207e01ba406e1c08b2319e28d8c8c1801a067992b000f086eb7ed53b0b3c3520` |
| `data/K38n_bm.json` | `9e5a871b0146bf400131b4326f9f26837cfa7712d5932c90027e7fa616f3fa35` |
| `data/K38n_cert.json` | `7844591e11b1397c2553dbc896ccbe1b11053af777559d2083ada7fcb920c753` |
| `data/K38n_data.g` | `4548240660e966651fc728ff7644888672db3b4540e518ec326f784b222dc7fb` |
| `data/K38n_pieces_data.g` | `2c203a665f30aea789fffa87c220ae3dcfaca915e27a389e0c3ae21fdef03e88` |
| `data/K38n_words.json` | `c9a8475f3e2426b2ab56a532e20444321f117f5391d729080972f6bb77600b70` |
| `data/K38y_bm.json` | `1b8d0ef44ce6a6acaeed050817c6d7e7312b399ae37ebf441de1109fc16d35c6` |
| `data/K38y_cert.json` | `c28ce4b301849f760c47cce7f8adbb82bd97307e5b7962429fd6e40c80973e23` |
| `data/K38y_data.g` | `7e30d261763f765bc52281eefecbbdb02677b3e993581c57fad08ac4d2001172` |
| `data/K38y_pieces_data.g` | `ba5c40d9dfabcff053f3b0ae72e387d725e312fee5b9fddd9a8e979acc1cf3a9` |
| `C/284-heavy-r1-tube-frame-repair.md` | `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` |
| `C/285-luna-review-heavy-r1-tube-frame-repair.md` | `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5` |
| `R1-nofold/review-fable-tube-model-20260921.md` | `e37247082e3d758820a37186c0694800c7a45ae25d242325842393db4fe4eac6` |

The clean-room oracle added by this review has SHA-256
`9ae49146fa4c634374fbd918e7e232747cd6e3cc607577aa4962f97a581eca99` and
imports none of the packet's Python modules.

## 1. CURVE AND BRAID-DATA SCOPE

For

    p(t)=4t^3-3t,
    q(t)=16t^8-32t^7+8t^5+14t^4-8t^2+t,

an independent SymPy calculation gives

    gcd(p',q')=(2t-1)(2t+1),
    gcd(p(T)-p(t),q(T)-q(t))=T-t.

The resultant has degree three in `y`, nonzero constant leading coefficient
in `y`, and is irreducible and squarefree over `Q` (the scalar resultant is
irrelevant). Thus the finite x-projection and birational normalization facts
used by the packet are consistent. The exact singularity profile is consumed
from the frozen R1 profile review; it is not silently inferred from the group
calculation here. In particular, the two critical parametrization points are
the unibranch `A_8` and `A_2` points, while the remaining singularities are
nodes, as required by the C/284--285 consumer.

I reran `bm_sirocco.sage` in a temporary output directory with SageMath 10.9.
It returned the packet's four braids, exponents `9,2,3,2`, total exponent
sum `16=8(3-1)`, and exact braid-group conjugation checks; the generated
`K38n_bm.json` was byte-identical to the frozen file (SHA-256
`9e5a871b...`). This is a reproducibility check, not a second braid
monodromy implementation: Sirocco remains the only source of the geometric
braid factorisation.

The resulting full affine presentation is correctly the twelve relators

    D_beta(g_j)=g_j^{-1}(g_j . beta_i)

for the three fibre generators and four finite critical-value loops. No
additional infinity relator is required for the affine `x`-plane presentation
under the finite monic projection hypothesis.

## 2. INDEPENDENT ARTIN RECONSTRUCTION

The clean-room oracle reconstructs the right Artin action from scratch. It
uses

    g_i . s_i = g_i g_(i+1) g_i^{-1},
    g_(i+1) . s_i = g_i,

and the inverse letter, applying braid letters left to right. It checks the
inverse-letter identities and, for each of K38n, K38y, c295, and R295:

* every full relator, permutation, and cocycle against the frozen data;
* every `beta=gamma alpha gamma^{-1}` identity on all free generators;
* every transported factor `X=F(D).gamma^{-1}`, cluster `S`, and conjugator
  `v`; and
* both normal-closure directions for every local piece.

The independent run returned:

    PASS_CLEAN_ROOM_K38_ORACLE
    factorisation/full-piece counts:
      K38n (12,4), c295 (24,6), R295 (35,7), K38y (72,9)
    normal-closure directions: forward and reverse exact for all pieces

It also exercised the abstract theorem on `72` deterministic examples with
`3<=n<=5`, adjacent local strands, exponents `1<=m<=8`, and nontrivial
positive/negative conjugators.

## 3. THEOREM 2.1: BOTH DIRECTIONS AND EXACT SCOPE

For a right Artin action write

    D_b(w)=w^{-1}(w.b),
    N_b=<<D_b(g_j):j>>.

`N_b` is exactly the normal subgroup whose quotient makes `b` act trivially.
If `beta=gamma alpha gamma^{-1}`, then

    D_beta(y).gamma = D_alpha(y.gamma).

As `y` ranges over `F_n`, this gives

    N_beta.gamma=N_alpha,
    N_beta=N_alpha.gamma^{-1}.

This is the direction needed for the full-to-piece inclusion. For
`alpha=s_i^m`, the local relator

    r_alpha = X_(i+1)^(-1) W^h X_i W^(-h)       (m=2h+1),
    r_alpha = X_i^(-1) W^(-h) X_i W^h           (m=2h),
    W=X_i X_(i+1),

generates the normal closure of all `D_alpha(g_j)`: the unaffected generators
have trivial defect, and the two affected defects are explicit conjugates of
`r_alpha` or its inverse. Applying the cocycle identity

    D_b(uv)=v^{-1}D_b(u)vD_b(v)

then writes every full `D_beta(g_j)` as a product of conjugates of
`r_alpha.gamma^{-1}`. Conversely, one of the two affected `D_beta(X_k)` is a
conjugate of `r_alpha.gamma^{-1}` (or its inverse), and its cocycle expansion
writes that piece relator as a product of conjugates of the full relators.
The clean-room oracle checks both products by free reduction, not by finite
quotient testing.

Therefore the theorem is valid exactly for a single positive two-strand piece
`s_i^m` (including `m=1`) and its braid conjugate. For a factorisation with
several commuting local factors, one must apply this argument to each factor
and retain all local relators. The theorem does not by itself certify a
multi-strand local braid, an arbitrary positive braid, a different Artin
convention, or the correctness of the Sirocco factorisation.

The frozen K38n/K38y records satisfy this scope: every listed piece is a
single two-strand positive power and all local pieces are retained. The
hard-coded `m=2` metadata field in the generated GAP record is not used for
the local exponent; `expsum` is the exponent used by the certificates and
consumer scripts. It should not be generalized as a theorem input.

## 4. K38N TUBE WORDS AND GENERATION

The independent reconstruction identifies the bad clusters as

    A_8: [2,3],    A_2: [3,1].

Thus `j0=3` lies in both, and the base loops in formula (1.1) are trivial.
Using `v^{-1}Xv` gives exactly

    K_A8 = < g2, g3 >,
    K_A2 = < g3, w >,
    w = g2^{-1}g3^{-1}g2^{-1}g1 g2 g3 g2.

With `h=g2 g3 g2`, one has `h w h^{-1}=g1`. Hence the joint subgroup contains
`g1,g2,g3` and is exactly `F_3`, before imposing any presentation relators.
This is an exact index-one certificate, stronger than a bounded coset search.

I also ran a fresh GAP reconstruction, independently scripted from the full
`K38n_data.g`, which returned index one and abelianization `Z`. These are
corroborating computations only; the free-group identity is the decisive
certificate.

For mutation controls, the clean-room oracle found a degree-four action

    g1=(3 4), g2=(2 3), g3=(1 3)

that satisfies all full relators and is transitive. The genuine tube words
have orbit size four, while both the far-based mutation and the specified
`g1 g2` wrong-frame mutation have orbit size three. This independently
reproduces the load-bearing distinction without relying on the packet's GAP
receipt. The mixed-frame mutation that still generates is not treated as a
negative control.

## 5. Y-PROJECTION CROSS-CHECK

The clean-room reconstruction independently verifies the K38y record's 72
full relators, nine two-strand pieces, factorisations, and both normal-closure
directions. The packet's Sirocco output reports the expected eight-strand,
nine-braid factorisation and the low-index fingerprint

    [1,1,2,5,2,12,7].

The same fingerprint was independently recomputed for K38n from its full
presentation. A fresh K38y low-index run in the available Sage/GAP build did
not finish within the review wait and was interrupted; therefore the K38y
fingerprint is retained as packet receipt evidence, not called independently
passed here. In any event, a fingerprint match is only a consistency check,
not an isomorphism proof. Both presentations have the intended geometric
meaning only conditional on their respective Sirocco braid data.

## 6. ACTUAL TUBE/SOURCE ADAPTER BOUNDARY

The reviewed tube model (current C/285 scope) applies to a complete
irreducible curve with finite monic projection, a full affine ZvK relator set
(or a set with the same normal closure), and tube paths that are lifts of
geometric-basis base paths. It identifies the actual tube-whiskered local
group with

    c v_{j'}^{-1} X_t v_{j'} c^{-1},

where `j'` is the continued base sheet in the local cluster and the cocycle
`c` is taken in the same far-based presentation. The K38n packet supplies the
full factorisation, and Theorem 2.1 supplies the same normal closure for the
four frozen pieces. Since `j0=3` belongs to both bad clusters, `c=1` for the
two required local groups. No arbitrary independent rewhiskering is used.

Under this reviewed adapter and C/284's actual-source Euler hypotheses,
generation of the two groups forces the common retained fixed-sheet set to be
empty, contradicting `mu>1`. The algebraic result therefore composes to the
stated exclusion of this literal `(3,8)` member at the packet's author/
computational scope.

This review does not independently reprove the C/284--285 source adapter,
the finite normalization/source boundary hypotheses, or the Sirocco geometric
path tracking. It also does not use the node groups in the generation
certificate; the two unibranch bad groups and their common tube frame are the
consumer input.

## FIRST BAD BRIDGE

No invalid algebraic bridge was found inside the frozen packet. The former
pieces-versus-full-relator bridge is repaired by Theorem 2.1 and the exact
certificates. The remaining dependency is external to that theorem:

1. Sirocco's braid factorisation must be the actual geometric basis
   factorisation for the stated curve; and
2. the reviewed C/284--285 tube/source hypotheses must apply to this complete
   irreducible divisor.

The first item still has no independent braid-monodromy implementation. The
second is reused reviewed input, not promoted by this audit.

## EVIDENCE AND NON-CLAIMS

The author replay reported the Sage/GAP receipt claims, and the clean-room
oracle independently checked the word-level content. The exact commands and
outputs are recorded in the review workspace; the oracle run was:

    PYTHONDONTWRITEBYTECODE=1 python3 -B \
      .../review-independent-20260921-2cfa527e/independent_oracle.py

No repository-authoritative file, PLAN, graph, ledger, commit, or push was
changed. Only this new review directory was written.

This review does not prove a universal R1 producer, a second braid
implementation, an isomorphism between the x- and y-presentation groups, any
special-infinity statement, any fold or reducible-union statement, or JC2.
It certifies one literal K38n member conditional on the stated geometric and
source interfaces.

## REOPENING CONDITION

Reopen if the Artin convention, Sirocco factorisation, local piece type,
full-relator contract, C/285 tube scope, or C/284 source hypotheses change.
