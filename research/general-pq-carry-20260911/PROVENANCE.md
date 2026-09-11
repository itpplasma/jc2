# Provenance and novelty boundary — general p,q carry programme

11 September 2026. This file separates inherited prior art, repository author
proofs, computational conjecture mining, retracted inferences, and novelty
status. It is not independent review or a historical novelty proof. See
`LITERATURE.md` for the scoped bibliography.

## 1. Inherited mathematical inputs

The repository does NOT claim as new:

- Abhyankar--Moh/Moh/Russell approximate roots, Tschirnhausen changes,
  Newton-Puiseux/root configurations and degree-reduction methods;
- the Guccione--Guccione--Valqui canonical polynomial systems and their
  counterexample equivalence/finiteness framework;
- Guccione--Guccione--Horruitiner--Valqui degree-frontier work;
- Ramirez--Valqui Groebner analysis of special canonical systems;
- contemporary exact/computer-assisted work on the `(72,108)` frontier.

These are context and upstream inputs only.

## 2. Repository universal block lineage

For

    A=D^p+LD+E,
    S=sum_r a_r A^(r/p),

the repository independently derived the block rule

    k=(p-1)i+p j-r.

No novelty claim is made for this elementary binomial bookkeeping. The current
AUTHOR-PROOF package then derives:

- `generating-function.md`: one Laurent generating function for all `F_k`;
- `differential-chain.md`: `partial_L F_k=partial_E F_(k+1)`;
- `proof.md`: `F_p=-(L/p)F_1`;
- `ladder-operator.md`: the mixed higher differential/block-shift ladder;
- `quotient-hankel.md`: Euclidean quotient and Hankel-defect recursion;
- `order-lower-bound.md`: the safe actual-Laurent first-order lower bound;
- `tail-differential-recursion.md`: the post-scalar differential recursion,
  in particular `T'_n=0` for depressed `A` and fixed Magnus constants.

Representative commits on the live lineage include `0eccb012`, `65070248`,
`74db43ce`, `38e0375c`, `0d6a6d0a`, and `004839c5`.

No exact published match for the combined package above was located in the
scoped literature search. The permitted wording is only:

> No exact match was located in the scoped literature search performed on
> 11 September 2026.

Do not promote this to a historical novelty claim.

## 3. Computational provenance

The finite-field campaigns are conjecture-mining only.

The massive campaign contains 1,704 verified artifacts and 4,089,600 sampled
systems. Exactly two records were modularly consistent. Both reduce to the
same p=6,q=9,beta=3,s=2 sparse family. Exact characteristic-zero replay shows
24 zero negative tails followed by

    [t^-25]S=-7/384.

`search/truncated-survivor-theorem.md` proves the corresponding all-c family
exactly. These are truncated-tail controls, not scalar survivors or Keller
maps. No finite-field result is promoted to characteristic-zero proof.

The false leading-degree first-tail proxy remains preserved in
`actual-first-orders.md`; negative powers of a nonmonomial `D` have infinite
Laurent tails, so leading t-degree is not the actual first-tail order.

## 4. p=6,q=9 frontier lineage and CORRECTION

The valid first-five quotient/carry work reaches the beta=9,s=7
(deg R=16) boundary with

    Pi=(3/8)[L^2/D]_+, N=[L Pi/D]_+, Q=[L N/D]_+,
    R3=L N-DQ.

The first-five equations express the previous Euclidean remainders in the old
finite state and express `J` linearly in `R3`, so `R3` is the only new
Euclidean remainder at this level.

### Retracted inference

Commits `d0c81b2` and `ff0a314` originally continued by calling the sixth and
seventh polynomial parts zero and inferred an extra `s-1` degree drop. This is
WRONG for the forced scalar system. The target is

    T_1=...=T_(6 beta-2)=0,
    T_(6 beta-1)=sigma!=0,

so

    [D^6S_-]_+=sigma t+rho,

not zero. The first failed inference and corrected equations are frozen in
`research/next-69-remainder-20260911/forced-scalar-correction.md`.
`degree-drop.md` now labels the old suffix RETRACTED.

The structural prefix (`R3` is the only new Euclidean remainder entering `J`)
remains valid; the claimed tail-forced sub-beta degree drop does not.

### Corrected live result

The corrected sixth carrier is

    E6=18 Omega D+LH+E Pi+X1+Y1-18Z7
      =-18(sigma t+rho).

`top-remainder-constraints.md` proves that the degree-eight equation forces a
nonzero cross-block coefficient `B` and fixes the leading coefficient of R3.
`triangular-r3.md` proves by monic long division that the zero coefficients of
E6 determine `r8,...,r2` successively and the linear forced-scalar coefficient
determines `r1`. Only the constant-in-t carry `r0` remains at that Euclidean
level.

`tail-differential-recursion.md` further proves `rho=T_(6 beta) in C` because
`A` is depressed. This is a valid full-Jacobian constraint; it does not yet
force `r0` itself to be constant.

The beta=9,deg R=16 family therefore remains OPEN. The current finite state is

    Pi, N, Q + one scalar carry r0,

not a free degree-eight polynomial remainder and not a proved contradiction.

## 5. Claim-status table

| Object | Current status | Prior-art boundary |
|---|---|---|
| approximate-root/canonical-system framework | inherited | Abhyankar--Moh, Moh, GGV |
| block rule | independently rederived | elementary expansion; no novelty claim |
| generating-function packaging | author proof | no exact match located in scoped search |
| differential block chain | author proof | no exact match located in scoped JC search |
| `F_p=-(L/p)F_1` | author proof | no exact match located in scoped search |
| mixed ladder operator | author proof + replay | no exact match located in scoped search |
| Euclidean/Hankel framework | author proof | elementary Euclidean identities; JC packaging no exact match located |
| safe p,q tail-order theorem | author proof + countercontrol | replaces refuted proxy |
| post-scalar tail differential recursion / `T'_n=0` | author proof | novelty not established |
| old R3 `s-1` degree drop | **RETRACTED** | crossed forced scalar row |
| R3-only structural state | scoped author proof | valid first-five prefix |
| triangular determination of nonconstant R3 coefficients | scoped author proof | corrected forced-scalar analysis |
| universal JC2 consequence | **NOT PROVED** | JC2 remains open |

## 6. Verification/authorship boundary

The work was developed in repository-owner-directed AI-assisted sessions.
AI assistance and symbolic replay are not independent mathematical review.
Unsigned commits are provenance records, not cryptographic proof of authorship.
The commit graph, source hashes, controls and explicit retractions are retained
so later review can reconstruct the exact claim history.

Before publication, every load-bearing identity should receive a lemma-by-lemma
human prior-art audit against Moh 1980--83 and adjacent approximate-root work,
and an independent mathematical proof review.

## 7. Copyright/source-use rule

External papers and repositories may be read and cited. Do not copy unlicensed
proof prose, code, tests, tables or figures. Independently rederived
mathematical facts should cite the relevant prior source. Licensed imports must
record revision, license, attribution and scope.
