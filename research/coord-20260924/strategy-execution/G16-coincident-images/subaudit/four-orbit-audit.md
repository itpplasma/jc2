# G16 subaudit: coincident nodal image and four local orbits

Status: scoped derivation from already reviewed actual-source results; no
claim that the coincident-image profile is realized by a Keller pair.

## Claim and exact hypotheses

Let \(\pi:Y\to\mathbb A^2\) be the finite normalizer of an actual plane
Keller map of degree \(\mu\), with complete reduced nonproper divisor \(D\).
Suppose two distinct missing primes \(M,N\subset Y\) map onto the same
ordinary nodal component \(W\subset D\). Assume for each prime:

1. its normal ramification index is \(e=3\);
2. its residue degree over \(W\) is \(f=1\); and
3. its normalization map to \(W^\nu\) is the finite birational map in the
   actual-source setup.

Then the fiber over the node \(p\in W\) contains four distinct points
\(q_{M,+},q_{M,-},q_{N,+},q_{N,-}\). The common local monodromy action at \(p\)
has four disjoint orbits of size three. In particular \(\mu\ge12\). The
positive meridian of either local branch of \(W\) moves at least two
disjoint 3-cycles, one from each source prime.

The residue-degree hypothesis is essential to this deduction: \(e=3\) alone
does not give the three-sheet orbit required by the nodal-transport theorem.

## Derivation

1. Since \(f=1\), the finite map of smooth normalizations
   \(M^\nu\to W^\nu\) (and likewise \(N^\nu\to W^\nu\)) has degree one,
   hence is an isomorphism. The two branches of the ordinary node correspond
   to two distinct points of \(W^\nu\), so each normalization has two
   distinct points over \(p\).
2. Theorem A gives that each missing prime is analytically unibranch at every
   finite point and that distinct missing primes are disjoint. Thus each of
   the four normalization points yields one point of \(Y\), and the four
   resulting points are pairwise distinct. They all lie in \(\pi^{-1}(p)\).
3. Apply the reviewed C/126 local-orbit statement in one small target ball
   around \(p\), using one connector to a common fiber of the degree-\(\mu\)
   etale cover over the punctured ball. Its local monodromy orbits are indexed
   by points \(q\in\pi^{-1}(p)\); distinct points give disjoint subsets of
   this one fiber. At each of the four points, the unique missing local source
   branch maps to one smooth local branch \(\beta_+\) or \(\beta_-\) of \(W\).
   Other target branches, if present, act trivially on that orbit by C/126.
4. The reviewed nodal-transport local calculation applies separately at each
   such point: \(e_q=3\), local residue degree \(f_q=1\), and the local orbit
   is transitive after the other branch meridians are filled. The resulting
   cyclic one-branch action has one cycle. The C/126 count
   \(|O_q|=e_qf_q+r_q\), together with this one-cycle property, forces
   \(r_q=0\), hence \(|O_q|=3\).
5. The four orbit subsets are disjoint subsets of the same \(\mu\)-element
   fiber, so \(\mu\ge 4\cdot3=12\). The two points over \(p\) on each prime
   map to opposite node branches; therefore each branch meridian has a
   3-cycle on the orbit from \(M\) and another disjoint 3-cycle on the orbit
   from \(N\).

This count uses C/126's common local fiber and orbit partition. It does not
identify the global tube-transported sets \(S_M\) and \(S_N\), compare
whiskers chosen on their normalizations, or infer disjointness from setwise
preservation. The one-prime nodal longitude theorem is used only for its
reviewed local-orbit calculation, not its global longitude conclusion.

## Relation to the S14 split face

The reviewed S14 application produces two distinct actual primes at the two
split roots. Its marked prime has restriction degrees \((2,3)\), and its
second-prime producer under the complete same-coordinate projection menu
also has restrictions \((2,3)\). Since these degrees are coprime, both
primes have residue degree one over their images. If the two image curves
coincide and are nodal, all hypotheses above are met; that profile is
therefore impossible for \(\mu\le11\). This is a conditional source
exclusion, not a proof that the S14 carrier is realized or that all
coincident-image row-8c sources have this profile.

## Source-pinned evidence

The reviewed source application/review and actual-source nodal
transport proof/review were read at the following current hashes:

| Input | SHA-256 |
|---|---|
| `research/autonomous-20260923/row8c-index-placement-max/application.md` | `97b0d5a1cd44ed1f49b8e9a5e5b3269c9516c217fa0a4458851af82f388e67fe` |
| `research/autonomous-20260923/row8c-index-placement-max/review-astra/review.md` | `c205c13595965f79f01a1900b01d6bf2b8996348b98ad07d503527137a94d13d` |
| `research/coord-20260922/bp1-row8c-nodal-transport-repair/proof.md` | `f540e1c9d860b3f881e3bf353ed67fc0e4a489c848a39c876de6db264e807596` |
| `research/coord-20260922/bp1-row8c-nodal-transport-repair/review-luna-max/review.md` | `5804e04ee2ce7f57d988dcec2858700aaaa60f867a278bb92d0f1f0185428d09` |
| `research/coord-20260922/genus-drop-attack/proof.md` (Theorem A) | `6f59a9ac5f01bfb142130fbb7e36b3631a40b13a0b5e07672c8397b9a9cf7b79` |
| `research/coord-20260922/genus-drop-attack/review-theoremA-sonnet/review.md` | `f9f74db9a04fa10a0b497263d9d0d2831889ad983094cd1ed23a7b0e59153e35` |
| `research/frontier-global-20260920/C/126-luna-review-t123-branch-separation.md` | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| `research/frontier-global-20260920/C/201-actual-keller-source-interface.md` | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| `research/frontier-global-20260920/C/202-luna-review-actual-keller-source.md` | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |

Theorem A's independent review identifies density/irreducibility of the
\(\mathbb A^2\) open as a scope condition; the actual finite normalizer is a
domain and \(\mathbb A^2\) is dense, as supplied by C/201. C/126's review
requires the full actual-source boundary interface, also supplied by C/201.

## Limits

- If either prime has \(f>1\), the nodal-transport orbit-size argument above
  does not apply as stated.
- The deduction is conditional on both image maps being the same nodal
  component and each prime being residue-one; equality of projection degrees
  without equality of the target image is not enough.
- It excludes \(\mu\le11\) in this profile, not arbitrary degree and not
  unrestricted JC2.
