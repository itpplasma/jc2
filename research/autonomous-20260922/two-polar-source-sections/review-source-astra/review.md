# Independent actual-source audit

22 September 2026. Fresh Astra Low review; no escalation required.

VERDICT: PASS, scoped to actual-source applicability and Sections 1–2.

REVIEWED SCOPE: An original complex plane Keller pair, in any polynomial
target coordinate system, whose generic first-coordinate fibre has genus
zero and exactly two mate-polar ends. The actual normalization compactification
has two disjoint polar sections and every special fibre is reduced,
connected, of arithmetic genus zero, with at most two components. No
independent verdict on the global conic/canonical-form suffix is supplied.

FIRST BAD BRIDGE: none.

## Frozen evidence

Base and observed HEAD: `abd26e9aa9fcd5307e6dcbdd0e12f73a166cf45c`.
SHA-256 values independently recomputed:

```text
continuation-max.md
ceafae0abd0a5413649285b752207e55448639631b012919891a23fe78477717
continuation-check.py
414abe5f41ae9f90239892b3fa16b8214c598bedaef61877892acb04bec11932
/tmp/jc2-two-polar-conic-author.patch
4762b9cda3d9ef5e5fa8fe3c3b26833985c24452eed1ce50c759a8e5745f9ccc
proof.md
fe535bb6f1f41070a07826738f65cda8a76a47e4cf0c508297fb73c24a30d837
review-astra/review.md
01c2c65055768bc8b3a7de6364c6a03c190f0e2e957bcd2e4eedb08315d92350
../universal-two-map-geometry-max/01-directional-ramification-bound.md
aaf2125c0c8267ffc55cb64e2244a8b95f6cb206803ef0bdef97e4118aba3dac
../universal-two-map-geometry-max/review-astra/review.md
3125995e4b2cc4965981daf18f093f9d926a767ab7751b61c6023d7c39953d70
```

The four unchanged dependency files were read and their scoped reviews
reused. Their checked Chau inputs are not claimed as a new literature
audit. The candidate checker was read and replayed with the project SymPy
Python: exit zero, 31 calibrations passed. These are not a universal oracle.

## Reconstruction

Normalization localizes, so the finite V-chart is the actual Y, containing
the original X; no birational substitute is introduced. Excellence makes
the normalization finite, hence its composition with the projective line
projection is projective. The reviewed complete nonproper support includes
unramified missing-prime images. In every target coordinate, each component
is nonvertical and finite over U. A vertical component would be the entire
coordinate line, forbidden by the unchanged actual-source theorem.

Over a relatively compact U-disc that finiteness bounds all nonproper
V-values. The exterior cover consequently contains all original sheets.
The unchanged polar-section proof extends its cyclic annulus covers by
normalization to disjoint smooth sections. Its use here is legitimate:
the directional identity converts g=0,k=2 into the same equality case;
alternatively its covering argument uses only these two polar ends.

For any fibre component T, finiteness of rho preserves its dimension:
its closed image is the whole vertical projective line. Thus it meets both
the finite chart and infinity. If its dense finite part missed X, it would
be a vertical missing prime, contradicting complete-support finiteness.
Meeting the open X means its generic point is retained. There u-c cuts a
smooth reduced curve, so T has multiplicity one. Normal surface local
rings satisfy S2 and are Cohen–Macaulay; their nonzerodivisor quotient by
u-c is Cohen–Macaulay. Hence there are no embedded associated points,
and generic reducedness implies reducedness everywhere.

Torsion-freeness over C[U] proves flatness. Generic fibre P1 has constant
field C(u), so all hypotheses of [Stacks 0AY8](https://stacks.math.columbia.edu/tag/0AY8)
hold, giving connected fibres. Properness, coherence and flatness satisfy
[Stacks 07VK](https://stacks.math.columbia.edu/tag/07VK); its perfect complex
and base-change assertion give constant Euler characteristic one. Both
primary statements and proofs were read during this audit.

Every component contains a polar-section point. Both section points are
smooth fibre points, each belonging to only one component; thus there are
at most two components. The normalization exact sequence gives
sum(genera)+delta=r-1. With r=1 the fibre is smooth P1; with r=2 it is
two smooth P1s joined at one ordinary node. These are precisely the inputs
the conic suffix requires; irreducibility of source special fibres was
never assumed.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the conic construction receives its
claimed fibre and section hypotheses. Its independent audit is separate.

UNNECESSARY DEPENDENCIES: no irreducible-fibre criterion, classification of
rational polynomials, or assumption that the whole normalizer is smooth.

NON-CLAIMS: no unrestricted JC2 solution, historical novelty, or full-suffix
review. In the C3 control, one-coordinate fibres are surfaces; the curve
normalization genus calculation and two-point component bound do not apply.

REOPENING CONDITION: changed complete-support, original-source, polar-section,
or generic-integrality premises, or a concrete defect in their scoped proofs.
