# Sources, read depth, and methodological provenance

This is an author reconstruction, not an independent review or a claim of
literature priority. All repository dependencies are pinned to
`e81725cb1d2657ffee18a23cdb36ce38a920056b` in `itpplasma/jc2`.

## Mathematical dependencies

1. `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/projectable-euler-20261002/result.md`
   (blob `1ad235b4018fe120aedb806dfa67b417c16aadd0`).
   Full text was present in the preceding connector read; Sections 6-7 were
   fetched again in this pass. Consumed the exact q=1 gap, the retained
   extra-Phi contribution, and the explicit restriction of the existing
   proof to N=1. Its projectability theorem is NOT a premise of Theorem A.
   It remains an author proof without an independent review.

2. `research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/invariant-lines.md`
   (blob `ae09b576515c8910e7bcb652c1e0ba62ab85900f`).
   Read completely through the connector. Used only to infer that a
   noninverse actual source cannot have a common root of a and b.
   This is the existing actual-affine-line inverse mechanism, not a new
   assertion that an arbitrary Darboux curve is a coordinate line.
   Its terminal external theorem is Gwozdziewicz, *Injectivity on one line*,
   alg-geom/9305008v1, Theorem 1.1. The repository identifies its retained
   PDF as `literature/gwozdziewicz-1993-injectivity-one-line-v1.pdf`.
   This pass did not reread that PDF and does not claim a new review of it.

3. `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/global-leading-cofactor-20261001/rectangle-source.md`
   (blob `8cdf3c7c6b32581e0ce087bf156a513ed2d5134e`).
   Read completely. Consumed only its explicitly fresh finite-etale target
   centering, performed BEFORE the subsequent gap parameters are defined.
   No simultaneous preservation of an old N or old marked factorization is
   inferred. Theorem A itself does not need minimum-degree source entrance.

4. `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md`
   and `sol-source-audit.md`, with the corresponding `B0_Q1_COMMON_SOURCE_GAP`
   canonical node at the pinned base. Their complete gap/residue statements
   were available in the preceding connector context. The precise inputs
   used here are restated in result.md Sections 5-6: the full finite Phi,
   the weak y-gap, w^g=Aedge, the polynomial B_edge equation, and its limit.
   No stricter q>=2 support statement is transferred to q=1.

5. `research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/edge-valuation-20261002/result.md`.
   Its complete theorem and proof were present in the preceding connector
   context. ONLY Application C imports its identification
   `mu=D_edge+Delta_high` and its full critical stabilizer. That premise is
   an UNREVIEWED AUTHOR theorem. Theorem A and Application B do not use it.
   This pass does not count a new same-author reconstruction as independent
   acceptance of that packet.

6. `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/weighted-wronskian-rigidity-20261001/linear-wronskian.md`
   (blob `d4ca2c5f1b6454ec27afabfc165f8bd32c2957dc`).
   Read completely to distinguish the new nonmonic, arbitrary-a fibre bound
   from the old monic linear-W exclusion. Both exploit equal equilibrium
   eigenvalues. The new argument keeps every root of a and removes exactly
   gcd(a,a') from the eliminant; it does not assume a is constant.

The degree-two Keller exclusion is reconstructed in Section 6 by quadratic
extensions and squarefree pullback. No normalizer-derivation stability,
Galois-cover classification, or branch purity theorem is imported there.
The degree-one terminal inverse and invariant-line inverse remain inherited
consumers; no independent reconstruction of the entire historical proof
graph is claimed.

## Historical method, not a proof premise

Henri Poincare, *Science et methode* (1908), chapter *The future of mathematics*,
in the Francis Maitland translation reproduced by MacTutor:
https://mathshistory.st-andrews.ac.uk/Extras/Poincare_Future/

Read the complete reproduced chapter portion, specifically its discussion
of unifying scattered facts, extracting reusable laws rather than accumulating
isolated calculations, and maintaining exactness (browser text lines 23-50).
This is Poincare's own methodological text, not a modern attribution of an
invented quotation. No verbatim passage is reproduced here.

The implemented choice was to identify every actual equilibrium with a root
of one squarefree eliminant and use one global equal-residue identity.
The distinction between a complete retained fibre and the generic degree
is essential to that unification. This methodological connection neither
proves the theorem nor characterizes every historical mathematician.

A second global route was screened through the primary abstract of Andriy
Regeta, *Lie Subalgebras of vector fields and the Jacobian Conjecture*,
arXiv:1311.0232:
https://arxiv.org/abs/1311.0232
Only the abstract/search excerpt was read. Its stated equivalence cautions
against treating algebraicity of all lifted affine Lie algebras as a supplied
shortcut. No result from that paper is a mathematical premise of this packet.

## Search and novelty limits

Repository searches for `linear Wronskian` and `Euler rad` located the older
monic result and other source investigations, not this exact eliminant bound.
These limited searches are not an exhaustive duplicate or literature audit.
No priority, new external theorem, remote reviewer, or full JC2 proof is claimed.
