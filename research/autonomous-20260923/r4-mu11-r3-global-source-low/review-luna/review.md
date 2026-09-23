# Independent Luna review: R4 degree-eleven vertical degree three

23 September 2026. Fresh hostile review of the frozen adapter.

## Frozen inputs

- Base commit: `ab7c900d49af031a96a600557ce0d3b48d78a8e6`.
- Candidate patch SHA-256: `afce9c67ad1c4af89cea4f5e3e24f7995a5f366c52e41a249accdd0d086b2384`.
- Candidate proof SHA-256: `d92ced37224ef221a7adb0d70468b75e9aaff2da1c3254fec7454647c0f20729`.
- The candidate and patch hashes match `freeze.json`; all listed dependency hashes were recomputed and matched.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE (IPWS)** for the stated actual R4 carrier: an actual plane Keller map of field degree `mu=11`, with the complete nonproper support `D union D'`, `D={x^2=y^3}`, and exactly the two missing primes specified in the candidate, cannot have `r=deg(y|D'^nu)=3`. With the independently reviewed vertical-orbit bound, the remaining carrier has `r>=4`. No assertion is reviewed for `mu>=12` or unrestricted JC2.

No invalid bridge was found in the theorem. The independent genus/pole reconstruction in Section 2 is consistent with the directional argument, including its count of seven finite omitted points. It remains unnecessary to the short proof in Section 1.

## Reconstruction of the decisive adapter

The target changes putting the cusp in the displayed frame and then swapping its coordinates are polynomial target automorphisms. Thus `u=y o F`, `v=x o F` remain an actual Keller pair on the same original `A2`; they preserve the field degree, finite normalizer, and complete nonproper support. The cusp normalization `(t^3,t^2)` has degree two over `y`. The other normalized component has degree `r` over `y` by definition. Finiteness follows from the nonconstant polynomial parametrization and the finite intermediate coordinate ring; normalization is birational, so the image curve has the same generic projection degree. Singularities, self-intersections, and mutual contacts affect only finitely many values and do not alter this degree calculation.

The reviewed R1/R2 carrier gives the complete ramification list: `E` over `D` has `(e,f)=(3,2)`, and `E'` over `D'` has `(e',f')=(2,1)`. Any other missing prime is excluded by that exact carrier; ramification cannot occur on the retained `X`, where `F` is etale. Hence the every-target-coordinate directional formula applies with both primes counted:

```text
R_y = (3-1)*2*deg(y|D^nu) + (2-1)*1*deg(y|D'^nu)
    = 2*2*2 + 1*1*r
    = 8+r.
```

These are residue degrees and degrees of the normalizations over the chosen coordinate, not total degrees or generic local degrees. At `r=3`, `R_y=11=mu`. The reviewed directional theorem applies to every polynomial target-coordinate direction for this original plane pair. Its equality case has rational generic source fibre and exactly two poles of the actual mate. The separate reviewed actual-source and conic arguments exclude that case for every such direction, yielding `R_y>=mu+1` for a noninvertible map. The field degree eleven ensures noninvertibility. This contradiction excludes `r=3`.

The composition of scopes is exact: the first theorem supplies the equality implication for the same `(u,v)` and complete normalizer; the source review supplies the two global polar sections and retained-source interface; the conic review supplies the contradiction under that interface. The R4 adapter adds no generic-direction substitution, smooth-branch assumption, or contact restriction.

## Independent curve and missing-point audit

For a generic `y=c`, the finite-normalizer fibre is a connected degree-eleven curve over the `x`-line. The two cusp intersections have ramification type `3^2 1^5`, contributing `2*(3-1)` each; the three partner intersections have one transposition each, contributing one each. Thus finite ramification is `11`. If `k` is the number of points at `x=infinity`, ordinary Riemann--Hurwitz gives `2g+k=2`, hence `g=0,k=2`.

The count of omitted points from the retained source fibre is seven: each of two generic cusp points has `f=2` points on `E`, and each of three partner points has `f'=1` point on `E'`. Their transverse multiplicities `e=3` and `e'=2` are not additional distinct omitted points. Thus the retained fibre is `P1` with those seven points and the two polar points removed, with Euler characteristic `2-9=-7`. The alternate expression `11-(2*6+3*2)=-7` counts the escaping sheet multiplicities at the five nonproper values; it is compatible with, but not needed for, the distinct-point count. This avoids confusing ramification weights with the number of punctures.

A generic projection avoids the finitely many singular, contact, and critical values, so this calculation remains valid even when `D'` is singular or passes through the cusp. The primary proof does not need this optional curve reconstruction or a full complement presentation.

## Controls, scope, and non-claims

The local transitive `r=3` permutation control is not itself refuted; the contradiction uses the actual original-plane Keller mate through the reviewed two-polar theorem. The punctured Laurent-surface control does not instantiate the source hypotheses: its nowhere-zero form can differ by a nonconstant unit after deleting a divisor, whereas a polynomial unit on the whole `A2` is constant. The dimension-two curve-fibre and source-unit argument does not apply to the three-dimensional control.

This review does not exclude `r>=4`, raise the degree-eleven conclusion to `mu>=12`, establish an actual Keller example, or settle JC2. It does not reassess historical novelty or re-review the frozen dependencies.

REPLACEMENT ARGUMENT: none required.

CONDITIONAL SUFFIX THAT SURVIVES: the full Section 2 genus, pole, and Euler calculation, as an optional reconstruction; the direct Section 1 contradiction already proves the stated theorem.

UNNECESSARY DEPENDENCIES: the local-orbit control and the optional Section 2 reconstruction are not needed for the r=3 exclusion. No Orevkov smooth-branch or boundary-cap premise is used.

REOPENING CONDITION: a concrete defect or changed dependency in the exact R1/R2 carrier, the directional ramification theorem, or either reviewed component of the two-polar source exclusion.
