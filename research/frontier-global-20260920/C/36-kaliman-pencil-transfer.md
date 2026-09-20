# Kaliman connectivity requires the transformed pencil

AUTHOR SCOPE CORRECTION; independent review pending. Base: `f2a7426a`.
Consumer: `torsion/10-kaliman-fibre-connectivity-condition.md` and any
combined Euler/connectivity exclusion using its fixed quartic pencils.

## First unsupported inference

Kaliman's theorem does not say that every fiber of the first coordinate of
every Keller pair is irreducible in the coordinates already chosen. It
constructs a polynomial target automorphism alpha such that the first
coordinate of alpha composed with the Keller map has irreducible fibers.

This distinction is explicit in the primary paper, *On the Jacobian
conjecture*, Proc. AMS 117 (1993), pages 45 and 50, DOI
`10.1090/S0002-9939-1993-1106179-7`. Both pages were read from the existing
`literature/kaliman-1993.pdf`. The construction and coordinate warning are
also recorded in `docs/literature-statements.yaml`, `KAL93-T1`, and
`research/r20-kaliman-transfer/00-compatibility.md`.

Therefore the initial assertion in torsion/10 does not justify applying
fiber connectivity to either fixed coordinate pencil of the canonical
quartic. In particular the computed three node-pencil orbits are not, by
that citation alone, an additional unconditional exclusion. This does not
affect the independent source Euler exclusion in C/35.

## Valid conditional statement

Let f be an actual Keller map and let ell be a polynomial coordinate on
the target for which every fiber of ell composed with f is irreducible.
For every t such that the line-in-coordinates L_t={ell=t} is not contained
in D, put V_t=L_t minus D. The restriction of the complement cover to
V_t is connected.

Indeed the fiber X_t is smooth, because ell composed with an etale map is
a submersion. It is irreducible by hypothesis. The finite set L_t intersect D
has finite inverse image under the quasi-finite map f. Removing this finite
set from the connected smooth complex curve X_t leaves a connected curve.
That curve is exactly the restricted complement cover. Equivalently the
image of pi_1(V_t) acts transitively on its sheets.

Thus a correctly transported special-pencil subgroup must be transitive
under this additional irreducibility hypothesis. This proof does not
identify that subgroup from a presentation relator alone.

## Coordinate repair

Choose the automorphism alpha supplied by Kaliman, replace the complete
divisor by alpha(D), and recompute the critical-pencil inclusions there.
Equivalently, keep D and use the polynomial-coordinate fibers
alpha_1(u,v)=t, with their actual inclusions into the original complement.
The target automorphism preserves the marked complement cover under its
induced isomorphism. It does not preserve the original vertical lines,
their critical values, or their two-collision meridian words.

To reuse the three quartic subgroups from torsion/10 one must instead prove
irreducibility of the original coordinate fibers, or supply a pencil
transport identifying those subgroups with the transformed ones. Neither
step follows from Kaliman's reduction alone. Requiring both original
coordinate pencils needs both hypotheses, not a second implicit use of
the existential reduction.

The finite orbit computations remain computations for their stated words.
Their interpretation as necessary conditions for every actual quartic
Keller cover is conditional on this missing source-to-pencil bridge.
