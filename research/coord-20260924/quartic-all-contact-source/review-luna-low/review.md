# Independent Luna Low assembly review: quartic all-contact source

Date: 2026-09-24.

## Frozen inputs

- Base commit: `a1ddb6b5f19458649f805e5f776c363799fd6e15`.
- Candidate proof SHA-256: `ec3c318fbe6d8f4f6a233cbe3a9b3bc06b46e13878fda3567aa2f9a284011b6d`.
- Candidate patch SHA-256: `99461a728c2bd444b6186b05a9a36cd465486908f511a170a6535c85df80af5c`.
- All six imported proof/review hashes in `freeze.json` match.

## Verdict

**PASS WITH SCOPE.** The assembly excludes the stated sole-active quartic
source family, including repeated critical values of `p`, arbitrary smooth
two-branch contact orders, and inactive decorations covered by the imported
original-normalizer contract. It does not establish quartic source admission,
exclude higher projection degrees or multiactive supports, close row 8c, or
prove JC2.

## Reconstructed argument

1. With `R=(t-c0)^6(t-c1)^4(t-c2)^4`, the perturbation `q_h=q+Rh` preserves
the A4 jet through order five and the A2 jets through order three. The fixed
values at the cusp parameters keep their three plane images distinct. At a
regular parameter over any repeated critical value, `R` is nonzero; avoiding
the finitely many corresponding affine hyperplanes prevents collision with
the cusp images. At regular off-diagonal equal-`p` pairs, cubic Hermite
interpolation prescribes the two first jets independently, so nontransverse
equal-image incidence has codimension two. At regular triples, degree-two
interpolation imposes two independent value conditions. These incidences
have dimension at most `dim(H)-1`; generic arbitrarily small `h` avoids
them. The degree-`s` coefficient can also be kept nonzero. The inverse
function theorem excludes regular partial diagonals; the fixed exact cusp
jets exclude new local collisions at critical diagonals. Thus the perturbed
curve has precisely the three prescribed cusps and only nodes elsewhere in
the finite plane. Since `gcd(4,s)=1`, its parametrization is finite birational.

2. At every old smooth-branch contact, the deformation is local in a pair
disk disjoint from other points of that fibre. A contact of order `n` is
replaced by `n` nodes with the same based boundary braid. Simultaneous
contacts and cusp germs in a repeated critical fibre use disjoint disks;
distinct cusp images and absence of triple images are the required
separation. The reviewed embedded-F4 quotient therefore adds exactly the
based commutators `[r_j,s_j]` for the old smooth contacts and retains the
three marked cusp subgroups and a positive generic meridian in one frame.
In the original Keller-source action, the imported branch-separation
contract gives disjoint sheet supports for the two branches at every such
contact. Their meridians commute, so the original action factors through
this quotient with its image, transitivity, and marked cusp images
unchanged. This step does not treat the deformation as a Keller map.

3. Apply the reviewed all-odd-degree quartic nodal marked-frame theorem to
the perturbed curve. It supplies the full-complement frame and support
inequality for that factored action, uniformly for odd `s>=17`; its scope
allows repeated critical values as long as the plane cusp points are
distinct. This yields
`mu <= w + delta_0 + delta_1 + delta_2` in the very original action.
Separately, apply the reviewed saturation budget to the original source and
its original finite normalizer. At the three isolated cusps its local
defects are the same `delta_i`; at each other point the source branch
factors are smooth and have zero defect. All index-one omissions, including
inactive decorations, remain in `u`. Hence
`mu-w-sum(delta_i)=1+u>0`, a contradiction. The two inequalities are
compared in one action and one original-source ledger.

## Scope checks and first bad bridge

- Repeated critical **values** are handled: the two outer cusp images in the
  reviewed anchor are already distinct despite sharing their `x`-value;
  the new perturbation separately excludes regular points in every such
  fibre from the fixed cusp images. Contacts in the same fibre use disjoint
  pair disks.
- Regular diagonal accumulation is excluded by local injectivity of `p`
  near regular parameters. Critical diagonal accumulation is excluded by
  the preserved exact cusp germ. This repairs the possible incidence-boundary
  gap in an argument based only on dimension counts.
- The marked quotient is applied to the original complement action, while
  the full-frame inequality is applied to its factor through the nodal
  complement. The source saturation budget is then evaluated on the
  unperturbed original normalizer. No new source realization is assumed.
- Inactive decorations are retained in the original `u` count by the
  reviewed saturation contract; they are not used as extra punctures in the
  active curve complement.

**First invalid bridge:** none found within the stated admission and imported
contracts. The key hypotheses are distinct plane cusp images, exactly two
smooth branches at every other finite singularity, the original-source
branch-separation/saturation contract, and odd `s>=17`.

## Review fields

**REVIEWED SCOPE:** Repeated-critical-value extension of the fixed-jet
Hermite deformation; local marked contact quotient including simultaneous
contacts; factorization of the same original source action; composition with
the reviewed all-odd nodal full-complement frame and original-normalizer
saturation budget; stated allowance for inactive decorations.

**NON-CLAIMS:** No admission of arbitrary Keller sources to this carrier; no
higher-degree, other cusp-profile, multiactive, or row-8c closure; no JC2
conclusion.

**REOPENING CONDITION:** Reopen if the contact quotient changes its based
connectors, if a contact shares a disk with another singularity, if the
source branch-separation hypotheses are weakened, or if the saturated
budget is applied to the deformed curve rather than the original source.
