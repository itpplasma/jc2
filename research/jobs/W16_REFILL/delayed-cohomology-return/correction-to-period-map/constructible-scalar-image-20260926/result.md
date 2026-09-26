# Constructibility narrows the fixed-profile period image

**Disposition: genuine geometric narrowing, not an image computation.** Consumer:
`W16_INTEGRALITY`. Capsule:
`W16_REFILL/delayed-cohomology-return/correction-to-period-map`.

## Fixed-profile finite locus

Fix one polynomial `R` in the retained three-distinct-root `M=3d` stratum,
with `d>=4`, and fix the degree bounds and leading data of the assigned
`q_chart=1` carrier. Use the same literal source intersection
`I=C[s,t] intersect C[u,c]`, `u=1/s`, `c=s^3*t+s`. Treat every coefficient
of `P,Q` and the complete `A,B,G` arrays as affine coordinates. Impose all
power rows, both complete membership substitutions (including both
endpoints), and all coefficients of `J_st(P,Q)=kappa`; retain the open
condition `kappa!=0`. These are finitely many polynomial equations and one
principal open condition in a finite-dimensional affine space.

For this fixed `R`, the zero-infinity period quotient is a one-dimensional
complex vector space. Choose any nonzero linear coordinate `lambda` on it.
The first-return class is a linear expression in the displayed finite
coefficient coordinates (with constants depending on the fixed `R` and the
chosen coordinate). Therefore its image is the image of a constructible
set under a regular map to `A^1_C`. By Chevalley's theorem this image is
constructible. Every constructible subset of `A^1_C` is finite or cofinite.

Thus, for each fixed `R` and fixed degree profile, the requested scalar image
on the full `kappa!=0` locus has only two possible forms: a finite subset of
`C`, or a cofinite subset of `C` (including the possibility of the empty
set). This conclusion includes all rank-drop strata automatically; it does
not assume generic Jacobian rank. Positive-genus periods remain encoded in
the chosen scalar coordinate and are not killed by this algebraic argument.

## Boundary of the narrowing

Constructibility does not decide which alternative occurs or identify any
values. In particular, the existing `J=0` family is disjoint from the
localized finite locus and cannot establish infinitude. An exact full-row
relation could still make the image empty or finite; a same-array family
with infinitely many distinct scalar values would imply the cofinite
alternative. The image on the requested locus remains undetermined. No
conclusion is made while varying `R` across root-collision or other
rank-drop loci, and no q-chart/cover transfer is used.

For two distinct roots the target quotient is zero, so the return has image
`{0}` on any full finite locus and supplies no obstruction, regardless of
whether that locus has a point with `kappa!=0`.

## Provenance

Base commit: `cad573c12911ab688aa21afc9cea734e9539237a`.
This is a fixed-profile algebro-geometric consequence of the finite-array
formulation. It supplies neither a behavioral oracle for a proposed Keller
pair nor a decisive mathematical image result; no tests or verifiers were
run.
