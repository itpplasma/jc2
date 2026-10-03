# Sources and actual read depth

## Repository provenance

Pinned `itpplasma/jc2` main: `5c3bb93b93607e140cfd01f085c54f2943ba8b15`.
Authenticated GitHub branch read confirmed that commit before the work.

- `AGENTS.md`, blob `6555c5b38d75b1d4d08c83912806f6f490088726`: read fully.
- `docs/proof-graph.yaml`, blob `d3db5397935e4dbf66d05c8ba12c212473493322`:
  read the current B0 global-input block and adjacent no-go/consumer statements
  (requested lines 2980-3120). No re-review of the whole graph is claimed.
- `research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/global-leading-cofactor-20261001/result.md`,
  blob `4bf555c94715bd1fa2101b19085a41ac2acaf321`: complete proof read.
- The complete radial audit committed in `5c3bb93b` is retained in the
  preceding connector context, with its locally-finite-part argument and
  explicit failure to produce a bounded orbit. This packet does not
  claim to independently validate the entire earlier filtration proof.

Repository searches for `Bezoutian`, `Bisi` and `subtree shuffling` returned
no results. This is a limited duplicate screen, not a novelty certification.

## Primary mathematical sources actually inspected

1. Stephen McKean, *Bezoutians and injectivity of polynomial maps*,
   Journal of Pure and Applied Algebra 227 (2023), 107298.
   DOI: 10.1016/j.jpaa.2022.107298.
   Publisher HTML:
   https://www.sciencedirect.com/science/article/abs/pii/S0022404922002961
   Author/arXiv abstract: https://arxiv.org/abs/2005.09797
   Read: the publisher's accessible Definition 1.1, Theorem 1.3 and
   Corollaries 1.4-1.6 and introduction. The direct publisher open attempt
   failed once; indexed publisher text and the official abstract were
   available. No claim of a full-PDF read, proof of every paper theorem,
   or archived PDF is made. Sections 1-4 of result.md reconstruct the
   exact algebra used here without appealing to an unread proof.

2. Elia Bisi, Piotr Dyszewski, Nina Gantert, Samuel G. G. Johnston,
   Joscha Prochno and Dominik Schmid, *Random planar trees and the
   Jacobian conjecture*, Journal of the London Mathematical Society
   113 (2026), e70416; published online 22 January 2026.
   DOI: 10.1112/jlms.70416.
   Publisher HTML: https://londmathsoc.onlinelibrary.wiley.com/doi/10.1112/jlms.70416
   arXiv: https://arxiv.org/abs/2301.08221
   Read: introduction, Theorems 1.4, 1.6-1.8 and Theorem 5.4 including
   bounds (5.7)-(5.9), the displayed proof estimate and the paragraph
   explicitly noting the exponential growth of the remaining majorant.
   No full-paper proof audit or figure inspection is claimed. The theorem
   is used only to screen an approximate-to-exact proposal, not to promote
   a plane-source reduction or the shuffle conjecture.

3. *Global residues for sparse polynomial systems*, Journal of Pure and
   Applied Algebra, DOI 10.1016/j.jpaa.2006.06.012.
   https://doi.org/10.1016/j.jpaa.2006.06.012
   Read: publisher-indexed Definition 2.2 and Theorem 2.3 with its proof's
   explicit no-common-zero-of-leading-forms premise. No broad residue
   theorem beyond the elementary simple-zero formula is imported here.

## Historical method, not proof evidence

Henri Poincare, *The future of mathematics*, reproduced from his
Science et methode by the University of St Andrews:
https://mathshistory.st-andrews.ac.uk/Extras/Poincare_Future/

Read the reproduced HTML, especially the paragraphs on laws joining
many cases and the need for exactness. The method used here is to keep
all equal-output pairs in one algebra and identify the exact missing
implication. This is not a quotation-based argument or a generalization
about all historically important proofs. No picture, biography, or
historical analogy is a mathematical premise.

## Execution and delivery boundary

verify.py was run locally with exact SymPy arithmetic. Independent
review and the repository-wide gate did not run. Source examples in
characteristic ell and on a punctured plane are explicitly controls,
not characteristic-zero polynomial-plane counterexamples.

GitHub read/search actions succeeded. The complete available GitHub action
inventory in this turn had 48 read/search/compare/download/account actions
and no file/blob/tree/commit/ref mutation action. Searches for create and
update_ref did not expose a write action. Plugin discovery confirmed the
already-installed GitHub plugin but supplied no additional writer. The
container had no GH_TOKEN/GITHUB_TOKEN, no gh credential file, and GitHub
DNS resolution failed. No repository write or remote commit is claimed.
