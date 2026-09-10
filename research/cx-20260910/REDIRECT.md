# CX redirect: from property-mining to two-ended escape globalization

10 September 2026. Controller decision after Phase 1 and a partial Phase 2.

## 1. Why the original CX shape is being abandoned

The packet's Phase 2 asked: find a property of the three-variable
counterexample that is necessary for every Keller counterexample and
impossible in the plane. Three candidates have now been tested and the two
strongest are REFUTED (research/cx-20260910/controller/report.md):

- boundary budget: F has a sole branch divisor with e=2, f=1, b=0, so
  mu=3=1+2+0, exactly a plane-permissible configuration under SR;
- Euler characteristic: the bookkeeping is dimension-free and forces
  chi(jump locus)=1, the same value a plane boundary line A^1 has;
- sole-branch inertia of support above mu/2: plane-impossible by HS, but not
  universally necessary, since nothing forces a single branch divisor.

The pattern is that the counterexample's boundary data is plane-permissible.
Mining it for further properties is not expected to produce a universal
necessary ingredient. In addition, the user reports that the broad
"anatomize the counterexample" programme has already been carried out
elsewhere, including a quasi-torus mechanism result and a Canal Theorem
excluding a weighted-lift recipe in the plane. NOVELTY NOT VERIFIED: web
searches in this session returned nothing matching those terms and one search
errored, so the citations could be neither confirmed nor refuted here. They
must be resolved by a dedicated audit with actual links before any priority
or duplication claim is made either way.

## 2. The retargeted question

The distinctive asset of this repository is not counterexample anatomy. It is
the forced residual normal form: rectangle supports, aligned rows,
gcd(alpha,beta)=1, nondividing p,q, the arithmetic exclusions, both ramified
charts, the exact Magnus relations with all constants retained, original
descent, forced deck characters, and now the two-ended condition.

The two-ended condition (research/scalar-tail-descent-20260910/theorems.md,
Section 7) states precisely: for a surviving Laurent branch s=eta z^L,
delta*M>L, and at BOTH ends the dominant system has all first n-1 tails zero,
so A_*=D_*^(n/g) and B_*=D_*^(m/g) with g=gcd(n,m)>1 and, in the nondividing
sector, n/g and m/g both greater than one. The branch escapes along a PROPER-
POWER COMPOSITION LOCUS at z=infinity, and the pole forced at z=0 gives a
common-power initial system there as well.

Restated geometrically, this is a moduli statement, which is the point:

    the branch is a rational curve in the resonance parameter space, whose
    generic point lies OFF the proper-power composition locus, and which
    lands ON that locus at both z=0 and z=infinity.

The resonance space is the reduced initial variety of
research/two-line-compatibility-20260910/universal-pole-initial.md: pairs
A=D^(n/g), B=D^(m/g) with D monic depressed of degree g and D(k)=0, an affine
space of dimension g-1. The composition locus is where the exponents n/g,
m/g are attained by an actual common root of higher multiplicity structure.

**Target (RE).** Prove that no such rational curve exists subject to the full
original descent conditions, the forced deck characters, the support
constraints, and the coupled Magnus equations; or construct one and hence a
counterexample.

## 3. Honest statement of what (RE) is

(RE) is NOT a smaller theorem than (SECTOR). Refuting the two-ended condition
in the residual sector IS emptiness of that sector, hence JC2 there. What
changes is the SHAPE of the problem: from an unbounded family of coefficient
equations to a finite geometric condition on a curve in a finite-dimensional
parameter space with prescribed degenerations at two points. That is the kind
of statement deformation theory, intersection theory and Ritt-style
decomposition theory can address, and it is not the shape any of the refuted
ingredients had. No claim is made that it is easier, only that it is
differently shaped and uses the repository's own forced normal form rather
than generic counterexample anatomy.

## 4. Role of the counterexample after the redirect

Negative control only, with one specific question: in dimension three, escape
happens exactly at a multiple root of the cubic g, i.e. on the irreducible
discriminant, and two of three sheets escape (one over the triple-root curve
leaves none). Ask precisely how that escape data fails to globalize into a
contradiction there, and whether the plane's resolved boundary geometry, a
curve configuration on a rational surface, removes the obstruction. Do NOT
mine F for further properties.

## 5. Lane disposition

- controller/, jelonek/, sheets/: Phase 1 complete; results stand. No further
  property extraction.
- family/: its Sym^a x Sym^b theorem is retained as a scoped negative control
  on one construction family. Its ingredient table is superseded by
  controller/report.md Sections 3 and 4.
- hilbert/: unchanged, report-only.
- NEW two-ended/: the (RE) geometry, per Section 2.

Prerequisite before (RE) work is resourced: an independent audit of
research/scalar-tail-descent-20260910/ Section 7, which is a concurrent
author derivation this session has NOT reviewed. The two-ended condition is
load-bearing for the entire redirect, and it must not be built on until it
has been checked.
