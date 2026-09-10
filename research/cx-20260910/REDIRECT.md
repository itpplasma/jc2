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

## 6. Necessity audit: the redirect is confirmed by a second counterexample

Merged at 178eea0 from research/cx-necessity-audit-20260910. Its load-bearing
claim was independently re-verified by this controller before merging, with
SymPy 1.14.0: for Gao's quartic map with gamma=2-4xy-x^2z, w=gamma(1+xy),
p(w)=w^3-6w^2+6w, q(w)=3w^4/8-2w^3+3w^2/2 and
G=(gamma*x, (p(w)+2gamma)/(gamma*x), (q(w)+gamma*w)/(gamma*x)^2),
both quotients ARE polynomials, of degrees 11 and 12 with deg G_1=4;
det DG=2 exactly; (1/2,0,0) and (-1/18,24,8208) both map to (1,0,0); and the
dictionary identities X=p(W)-2gamma, W'(w)=p(w)-X and W(W_expr)=0 hold
identically. The perfect-square locus of W is exactly the single point
X=-4, Y=1/2 with W=(w^2-4w-2)^2/4 and the two distinct double roots 2+/-sqrt6.

So there are now TWO genuine plane-independent Keller counterexamples with
DIFFERENT omitted-point structure: the cubic's omitted locus is the
triple-root curve (unibranch), the quartic's is nodal. The candidate universal
property "every Keller counterexample has an omitted unibranch point" is
therefore false, and the plane gate derived from BUDGET, though valid, has no
universal input to consume.

This kills CX property-mining more decisively than the controller's own
plane-permissibility argument in controller/report.md, and by a different
route. The redirect of Section 2 stands and is reinforced.

CALIBRATION. The plane gate is a short corollary of the pointwise budget the
repository already had, not a major new theorem, and it inherits BUDGET's
unreviewed author-proof status. The correct weight to give it is: a valid
plane-impossible property, with its universal input refuted.

STRUCTURAL LESSON, stronger than either refutation. Gao's construction is a
FAMILY, not two isolated maps; the factorization mechanism produces
counterexamples of unbounded degree. Any property extracted from one member
can be broken by another, as the cubic-versus-quartic omitted-point structure
already demonstrates at the first two members. A universal necessity theorem
proved by inspecting examples would have to survive the whole family. That is
the general reason CX was the wrong shape, and it applies to any future
proposal of the same form regardless of which invariant it picks.

SCOPE NOTE. The audit did not review the two-ended geometry of Section 2 or
the scalar-tail Section 7 it rests on, and correctly says so. Those remain
governed by their own audit, which returned PASS separately.

RECORD CORRECTION. The audit's prose cited its work as
"research/cx-necessity-audit-20260910", which is the BRANCH name; the
committed directory is research/cx-20260910/necessity-audit/.

## 7. The sanctioned Hilbert experiment was badly designed

The audit is right that the three specified sectors have ordinary degree pairs
(12,18), (10,15) and (8,12), whose gcds 6, 5 and 4 all fall under the classical
exclusions already recorded here (Heitmann's gcd>=16; the prime-gcd theorems).
With the Jacobian constant fixed, the full coefficient ideal is therefore the
unit ideal, its initial ideal is the unit ideal, and its Hilbert function is
zero. The complete-intersection question the experiment was meant to answer is
vacuous on those inputs.

This is a design error by this controller, not a worker failure, and the audit
was right to reason from the theorem rather than run a computation whose
answer was determined in advance. Any redesign must use sectors NOT already
classically excluded, which by those same bounds means total degree at least
108 and gcd at least 16, far beyond Groebner reach. The honest conclusion is
that the experiment as conceived cannot be run at all, and the Hilbert lane
should be closed rather than retargeted.
