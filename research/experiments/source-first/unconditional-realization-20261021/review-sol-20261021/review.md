# Independent review: Theorem B

**VERDICT: PASS-WITH-SCOPE — Theorem B is correct under the stated
Jacobian-residue hypothesis; it gives no new Keller exclusion relative to
the complete archived independently reviewed library.**

Read base: 71f49b52e3da9c7d9378ee24ff4641ded62f148a.
Frozen candidate result.md SHA256:
cb569ea2cc452d4bcd8db3ddf27f8d475a76e1e75e04b9ec3ab41f21d8c42155.
Only Theorem B, its claimed Keller consequence, and frame/novelty scope are
reviewed. Theorem A is outside this review. No source or shared state is edited.

## Proof audit

**VERIFIED; first invalid step: none.** result.md in this review directory
contains the independent proof in full. The load-bearing checks are:

1. A finite normalization maps E onto a curve D. At its generic point choose
   h defining D and separating tangential u. The target differential change
   is a unit. In the completed DVR h=t^e c and u has nonconstant residue.
   The leading coefficient of dh wedge du is e c_bar d(u_bar), so its order
   is e-1. Finite residue degree f>1 contributes no extra t factor.
   In characteristic zero k(E)/k(D) and k(E)/C(u_bar) are separable;
   d(u_bar) cannot vanish. This checks candidate lines 171-175.
2. The same-source Jacobian residue gives v(J)=0. Direct differentiation of
   x=t^-M(alpha+O(t)), y=t^a(beta+O(t)) gives wedge order at least a-M-1
   and coefficient -M alpha beta'-a alpha' beta, as in lines 178-185.
3. At equality theta=alpha^(a/d) beta^(M/d) has nonzero differential.
   The differential constant field of k(E)/C is exactly C. Thus theta is
   transcendental. Any same-weight polynomial support is a monomial times
   a Laurent polynomial in theta; none cancels. This proves the valuation
   is monomial on all of C[x,y], not just on its two generators. All values
   in C(x,y) would belong to dZ, so normalized v forces d=1. Candidate
   lines 188-197 are valid, including the d>1 case.
4. Regularity of BOTH P and Q implies P,Q belong to C+yC[x,y]. Their full
   polynomial bracket is divisible by y. The no-cancellation conclusion
   and v(J)=0 give res(J) in theta C[theta], contradicting a nonzero
   constant residue. This checks lines 199-215. The candidate's second
   reconstruction is a useful explicit justification of divisibility.

**VERIFIED dependency minimization.** Equality can also be excluded without
first forcing d=1: weight-zero monomials are powers of x^(a/d)y^(M/d), and
their residues lie in theta C[theta]. The d=1 argument is correct, not a gap.
The local proof does not need an exact global Keller identity or a degree
bound; it does retain both global polynomial outputs and the actual finite
normalization. The condition e>=1 is retained without replacing it by e>1.

## Exact checks and actual-source adapter

**VERIFIED.** check.py uses exact SymPy arithmetic over Q, without importing
the author's checker. It covers deterministic random polynomial maps,
parabolic and cuspidal image curves, f=1,2,3, the earlier no-go packet's
section-5 family, a normalized gcd(M,a)>1 positive control, raw equality and
sub-equality counterexample attempts, sign/index/truncation mutations, and
genuine two-shear automorphisms with all four inverse identities.

For each explicit non-Keller map, actualness is supplied by the proved DVR
adapter: its own R is contained in O_v, a nonconstant target residue makes
the center on its finite full normalization height one, and its DVR equals
O_v because the fraction field is the same. A polar source coordinate
precludes a source point over that prime. No open-immersion claim for a
non-Keller map is needed. The checker does not compute a global integral
basis; the adapter is a proof, not a numerical normalization guess.

The controls with e=a+(n-1)M all pass e>a-M. For M=1,a=3,e=2, the weighted
line-image ansatz P=A(theta), Q=xy B(theta), theta=x^3 y, gives
J=2 theta A' B. Its residue cannot be a nonzero constant. The lower-index
control P=x^3 y,Q=x^2 y instead has J=z/t in the same raw chart, so fails
v(J)=0. These are failures of the proposed counterexamples at the exact
missing hypothesis, not a theorem inferred from unsuccessful searches.

The first checker run had a helper bug at original check.py line 36:
Poly.terms() exponent tuples were subtracted instead of their scalar
entries. failure-01.log preserves the traceback. It was corrected before
continuing. The final complete run passed 394 exact checks, recorded in checks.json/check.log;
no mathematical assertion failure was encountered.

## Novelty and the win gate

**VERIFIED current comparison.** None of the five named current reviewed
packets states the strict affine bound at this general scope:

| Current source | Actual scope | What it supplies |
|---|---|---|
| weighted-pole-descent §§3-6 | affine E | upper bound e<=M(deg G-3); two-pole descent stops at mixed signs |
| balanced-missing-prime-exclusion §§1-3 | affine E | a=M excluded for exact Keller maps; unequal values left open |
| mixed-cofactor-polynomial-cost §§1-3 | target-infinity W | M-a>=2e+1 and polynomial cofactor cost; not an affine-E adapter |
| target-infinity-source-gap §4 | target-infinity W | equality exclusion with source volume order -2e-1 |
| nonproper-degree-field-budget §§1-4 | all primes, common frame | norm and degree budgets; no lower affine bound involving a |

The target-infinity equality argument is a close mechanism predecessor, not
the same theorem. The census at lines 106-112 already records the weak
affine bound e>=a-M and strictness when the zero-weight residue is constant.
It expressly allows (M,a,e)=(1,2,1) with nonconstant residue at lines
253-256. Thus the candidate improves that incomplete census, but not the
full earlier reviewed library.

**VERIFIED decisive archived antecedent.** At archive
c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7, graph lines 11770-11779 record
R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION as
INDEPENDENT-PASS-WITH-SCOPE. Its exact source, preserved here as
archive-packet00.md, says at lines 20-23 that at least one output's initial
form must vanish at a mixed Keller missing prime; lines 77-98 prove it by
support minimum and divisibility of J. archive-review00.md, lines 9-19,
independently passes that claim. The localized normalizer of the target DVR
in that packet is the localization of the same full normalization used here.

Swap its coordinates. If theta were nonconstant, no initial form could
vanish. Therefore the older reviewed theorem forces theta constant, hence
the coefficient of t^(a-M-1) in the source wedge is zero. The reviewed affine
volume order e-1 immediately implies e>=a-M+1. This is an exact implication
from an accepted result, not an argument based only on similar terminology.
The older author-only boundary-valuation dictionary, lines 93-101, also
proves the no-monomial-place fact; it is not needed for reviewed status.

**VERIFIED BEFORE/AFTER: unchanged against the complete reviewed library.**
The class a>M, 1<=e<a-M already fails the elementary volume bound. The
remaining equality class e=a-M already fails the archived reviewed
nonresonance restriction. No member of 1<=e<=a-M was previously surviving
the full reviewed conjunction. Scalar compatibility with e<=M(deg G-3),
sheet loss, or a dashboard is insufficient to call it a surviving profile.

The candidate's theorem is mathematically correct, including the broader
finite-Jacobian-residue version. Its result.md lines 14-20 and §4 need a
full-library qualification if used as a win-gate claim. There is no invalid
proof arrow; the unsupported claim is the proposed new Keller-class delta.
The finite-residue extension is not supplied by the older exact-Keller
statement, but it does not itself shrink the Keller counterexample class.

## Frames and remaining gap

**VERIFIED.** A general source change must recompute M'=-v(X), a'=v(Y),
transport both outputs by its polynomial inverse, and scale kappa by its
constant determinant. In fact, between two strictly mixed polynomial
frames at this SAME E the ordered values cannot change, up to swapping
coordinates. result.md proves this from the recorded Jung reduced-word
description: any polynomial coordinate other than c y+d has positive
x-degree with constant leading coefficient, hence a unique most polar
pure x term. A positive-valued coordinate must be c y; its companion is
b x+F(y). Those automorphisms preserve (-M,a) and have explicit inverses.
Shearing y by a nonconstant polynomial in x instead leaves the mixed locus.
No assumption that an unknown Keller map is an automorphism occurs here.

Consequently e_E>=sup_mixed_frames(a_frame-M_frame+1), with the supremum
equal to a-M+1 once one mixed frame is fixed. Distinct E can require distinct
frames; this does not license summing separately transported degree data.

**HYPOTHESIS / first unproved implication left.** The surviving resonant
mixed places (constant theta and e>a-M) are incompatible with one whole
polynomial Keller source, or arbitrary admissible finite data can be
polynomially realized. Neither follows here. Recommend correcting the
dashboard/census omission and banking the finite-residue extension without
claiming a new Keller exclusion or opening an automatic successor lane.
