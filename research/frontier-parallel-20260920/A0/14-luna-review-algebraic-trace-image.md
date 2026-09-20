# Luna review: A0-13 algebraic trace image and kernel cohomology

20 September 2026. **PASS WITH SCOPE.** Fresh review of
`13-algebraic-trace-image-and-kernel-cohomology.md` at the current main
author commit `a26eccb4`.

Theorem T, `T=Tlog` inside `A[1/d]`, and Theorem K, the stated de Rham
groups for `T` and `K0`, are correct after one finite-flat repair. The
Keller derivation identities, polynomial top-form primitive, Gram determinant
sign, determinant length `f_E` (not `e_E f_E`), finite-support D-module lemma,
Koszul calculation, rational logarithmic-form computation, and long-exact
sequence degree conventions are consistent. The controls are correctly
scoped: automorphisms, point-supported modules, curve-supported modules,
`F_m`, and localized Jacobian-one sources do not certify or refute the
whole-plane statement.

## Required repair

The sentence that an intersection of target height-one localizations makes
`I=O_Y(-E)` `A`-reflexive/free is not valid from height-one data alone;
codimension-two defects must be controlled. Under the stated source
hypotheses this is repaired by: `S` is a normal surface and hence
Cohen--Macaulay; the rank-one reflexive divisorial module `I` is
Cohen--Macaulay; finite CM over the regular surface `A=C[U,V]` is locally
free by miracle flatness; Quillen--Suslin then gives a free `A`-module. With
this insertion, the trace-dual frames and `Tlog subset T` follow.

## First unsupported bridge

The packet still proves no source-global annihilation:

```text
T=Tlog and H^2_dR(K0) ~= C^r
  => the nonzero K0 classes are impossible (or have an Hsat_0 primitive).
```

No trace regularity, IC identification, branch-count theorem, A0 closure, or
JC2 conclusion follows. The exact new output is a reviewed producer and
cohomology description for the existing A0 class, not its annihilation.

**Status:** independent pass with scope; finite-flat repair required; A0
remains open.
