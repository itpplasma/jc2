# Spectral adapter: precise connectedness and restriction

21 September 2026. AUTHOR repair; fresh review required. Applies to frozen
UNIFORM/parity-spectral/06, SHA256
0d22c72531f8e98536ab2cf9946f27d73c8c661bade5b321e4cbdee374ad39c8.

## Exact generic-fibre premise

In section 1 require the smooth projective generic fibre over K=C(t) to
be geometrically connected, equivalently H^0(C_K,O)=K. Keep its unique
geometric missing point as a marked K-rational section. The actual pencil
of 05 satisfies this premise by its geometrically irreducible generic
fibre; C234 independently checked that interface. This does not broaden
the abstract lemma to disconnected geometric fibres.

## Restrict before capping

Let R be the saturated regular neighborhood of the two multicurves used
in section 2. Its surviving boundary circles are essential nonperipheral
on the ambient punctured surface. Work up to isotopy; discard trivial
circles and combine parallel circles where needed. The map phi=T_A T_B
is supported in R and fixes each boundary circle. Suppose phi^e is a
multitwist M on the ambient surface.

Every boundary circle delta of R is fixed by every power of M. A curve
intersecting the essential support of a nonzero multitwist cannot be fixed
by all its powers: in disjoint annular covers the relative winding grows
linearly with the nonzero twist exponent. Equivalently use the standard
twist intersection-growth estimate, applied to a transverse test curve.
Consequently each support curve of M has zero geometric intersection with
each delta. Realize these disjointness conditions simultaneously.

Each twist curve of M now lies in a component of R or its complement, or
is boundary-parallel. Restricting the equality phi^e=M to each component
of R and capping its boundary by marked disks therefore gives an equality
between the capped phi^e and a multitwist. A possible ambiguity in lifting
the ambient stabilizer to the cut surfaces is a boundary twist and vanishes
under this capping. Twists supported in the complementary surface contribute
nothing to the capped component. Thus the capped component image is indeed
a multitwist, without applying an undefined capping map to a general
ambient mapping class.

For a component with geometric bipartite spectral radius lambda>2,
Thurston's two-multitwist construction makes the capped phi pseudo-Anosov:
the two derivative matrices have product trace 2-lambda^2<-2. Its positive
power cannot be a multitwist. Therefore every component has lambda<=2.
Single-curve components have radius zero. The exact construction and capping
kernel are those of Leininger's Appendix A, as inspected in the review of 06.

## Scope

This is a clarification/repair to the semistable-spectrum adapter, not a
connectedness proof or a source marking theorem. It uses geometric mapping
classes and actual geometric intersections, never finite-order homology.
The original semistable orientation argument is unchanged. A reviewer must
check the boundary reduction and restriction step, not just accept the word
"capping" as an ambient homomorphism.
