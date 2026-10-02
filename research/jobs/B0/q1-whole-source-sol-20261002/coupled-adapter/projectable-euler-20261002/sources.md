# Source provenance and methodological boundary

The mathematical proof in result.md uses elementary polynomial algebra,
coefficient comparison, partial fractions, and the explicitly pinned
whole-source q=1 adapter. No external theorem about integration of Lie
algebras, algebraic group actions, completeness, line injectivity, or
normalizer stability is invoked in the proof.

## Repository inputs

Read at main commit 2730c71426958e809f44467015611518fec35fbc through the
GitHub connector:

- docs/target.md, blob de4fa08a07b74bb7659891830e1619e69a063f3c.
  The target requires all four inverse identities; they are explicitly
  constructed at the projectability hypothesis, not for all Keller pairs.
- research/jobs/B0/q1-whole-source-sol-20261002/coupled-adapter/sol-source-adapter.md,
  blob f91e6cab9d4aa0b64e2feff147c700149d7e6947. Read the full 201-line
  source argument, including the exceptional strip S0(X), complete edge
  A(x), source translations, and algebraic-root phases. The present
  application uses only deg_y rho=1 and deg_y delta<=1-d from that result.
- Its independent audit, sol-source-audit.md, blob
  398bcc5c221384111bcbf27bf4b45028ee186b1a, was already available in the
  conversation's connector evidence. That review does not certify the new
  projectable-lift argument or its N=1 application.
- research/jobs/B0/rns-polynomial-extension/coefficient-coupling/source-constraints-20261002/invariant-lines.md,
  blob ae09b576515c8910e7bcb652c1e0ba62ab85900f. Read in full. Its
  positive-eigenvalue/reciprocal-residue argument and actual-line inverse
  criterion are inherited mechanisms. The present argument supplies a
  constructive projectable normal form and the previously unconsumed
  source premise for q=1 N=1. No claim of inventing the invariant-line
  method is made.
- research/jobs/W16_GLOBAL/algebra/global-obstruction-descent/global-leading-cofactor-20261001/result.md,
  blob 4bf555c94715bd1fa2101b19085a41ac2acaf321. Read in full; in particular
  the affine Euler-field inverse and the boundary on formal normalizers.

The canonical proof graph, shared queue and scheduling rules were not
edited. Existing author/review provenance remains untouched.

## External reading: motivation and a restriction on strategy, not premises

1. Alexander Grothendieck, Recoltes et Semailles, 1986 preface and
   introduction, Roy Lisker's English translation:
   https://www.fermentmagazine.org/rands/preface
   https://www.fermentmagazine.org/rands/intro1
   Read as HTML. The preface distinguishes discovery and understanding
   from a heroic image of research. The practical methodological choice
   here is to demand an actual constructive mechanism on the complete
   source, rather than interpret more necessary edge data as a proof.
   This is motivation only; no mathematical premise is imported.

2. Andriy Regeta, Lie Subalgebras of vector fields and the Jacobian
   Conjecture, arXiv:1311.0232v1, submitted 1 November 2013:
   https://arxiv.org/abs/1311.0232v1
   Read depth: official abstract and metadata only, NOT the full proof.
   The abstract explicitly records the equivalence between JC2 and
   algebraicity of the indicated affine Lie subalgebras. Accordingly,
   algebraicity of a lifted infinitesimal action cannot simply be assumed
   as the missing argument. No theorem from this paper is used to prove
   result.md; its role is to delimit the strategy. Repository search for
   Regeta and the identifier returned no matching entry. No PDF was needed,
   downloaded, vendored, or byte-hashed.

Other broad search hits were not used as proof dependencies. No current
JC2 proof status, third-dimensional claim, priority claim or other result
from an unreviewed external research repository is imported.
