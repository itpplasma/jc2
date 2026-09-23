# Independent review: unbounded quadratic deformations

23 September 2026. Fresh Astra Low reviewer, independent of the author.

**VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.**
**FIRST BAD BRIDGE: none.**

Reviewed scope: on the literal smooth complex surface z²−1=4x²w,
F=x p(z)+h(z)+w²q(z) has an actual critical point with x≠0 under all
hypotheses of the frozen statement: p nonzero squarefree and p(±1)≠0,
q nonzero with root multiplicities at most four away from ±1 and at most
two there, d=deg h≥2, and 5d>deg q+4+4deg p. Consequently no regular
nonzero-constant-bracket mate exists. This is an unconditional surface
statement, not an adapter for arbitrary plane Keller pairs.

## Frozen inputs

Base commit 1f64c43f8352e72f4199aaac9e63316432cd1967 exists as a commit;
the candidate path is absent from its tree. The new-file frozen.patch has
SHA256 040ce39839d1822871a560c9d1a0582d73e70188669a5eb6a3ec46bd602e2d89.
I verified that its added content reproduces proof.md exactly. The proof SHA256
is 387cadb5b73da2d9f52ff34fe97149d57c54056495c2e6e84d2aa71a3c83cc49.
This updated freeze changes only the final calibration and its scope explanation;
the theorem and decisive proof map retain the preceding independent review. Read the
predecessor proof and independent review, PLAN F, frontier/atlas/registry,
the predecessor graph slice, and the exact VL theorem and mixed-rectangle
review. The candidate has no graph node yet; an initial candidate-node
query returned unknown, and the predecessor-node query succeeded. Fetch
advanced origin/main to bb12a918; no checkout or integration was performed.

## Independent reconstruction

The defining surface is smooth, and x≠0 is precisely the chart with free
coordinates (x,z). Thus the displayed two derivatives are actual surface
derivatives. Set t=(z²−1)²q/16. The polar divisor is p x⁵−4t=0.
Its vertical components are exactly the shared roots of p and t.
A shared simple root gives the displayed degree-five polynomial in x
with nonzero constant and leading terms, hence a nonzero root. At any
shared root of multiplicity k≥2, the vertical restriction instead is
p'(r)x+h'(r); it already gives a critical point if h'(r)≠0. The proof
validly ignores these optional extra solutions.

After excluding shared simple roots, ord_1(4t/p) is 2, 3, or 4. This
forces irreducibility of the fifth-degree Kummer equation over C(z),
so its projective normalization is connected and has degree five.
Vertical components do not change that horizontal function field.

At an unshared t-root, only t'/x⁴ has negative valuation, because its
root multiplicity is at most four. At an unshared p-root, only xp' has
negative valuation, by squarefreeness. Hence neither can hide a zero.
At a shared root with k=2,3,4, the valuation of t/p is k−1, coprime to
five. There is one place, with ord(z−r)=5 and ord(x)=k−1.
Using t'/x⁴=xpt'/(4t) gives the coefficient
(1+k/4)p'(r) of x, respectively 3/2, 7/4, or 2 times p'(r).
It is nonzero. The nonconstant h' terms have order at least five;
all other corrections have order at least k+4. Thus the omitted zero
order is exactly k−1 if h'(r)=0 and zero otherwise. Summing gives
E≤sum shared multiplicities≤deg q. Every other finite place maps to
an actual finite point with x≠0, even if the polar curve is singular.

At infinity ord(x)=−(T−l)e/5, where T=deg q+4 and l=deg p.
The two competing derivative terms have pole order at most
((T+4l)/5−1)e; this remains valid if that number is negative or p'=0.
The strict degree inequality makes h' dominate with pole order (d−1)e.
This prevents cancellation and establishes that G is nonzero.
The ramification indices above infinity sum to five, including when
infinity splits into five places. Consequently its pole divisor has
degree at least 5(d−1). For l≥1 this exceeds deg q+4l−1≥deg q+3;
for l=0 there are no shared roots and d≥2 supplies a positive pole
degree. Equal degrees of principal zero and pole divisors therefore
force an actual finite chart zero of G on the polar locus. No omitted
place or component is being silently assumed to lie on the surface.

## Behavioral calibration, controls, and overlap

Independently differentiated the ambient F and H=z²−1−4x²w for
p=z⁵+2, q=z³+2, h=z⁸ using exact SymPy arithmetic. Substitution of
z=0,w=−1/(4x²) gives H=0 and minors
[-2(4x⁵−1)/x³,0,0] in coordinate order (x,w,z).
Hence x⁵=1/4 gives actual critical points, and the deliberate mutation
x=1 fails. A first structural-expression equality assertion failed;
expanding/simplifying the rational difference established exact equality
and the corrected run passed. No finite scan is used as universal evidence.

The revised calibration exceeds both predecessor degree ceilings and lies
outside the displayed VL nonvanishing entrance. Exact denominator clearing
gives H=x⁵p+x⁴h+t, of z-degree eight with leading coefficient x⁴,
which vanishes at zero. In the surface normal form z²=1+4x²w,
the top w-degree is four, supplied by z⁸, with coefficient 256x⁸;
VL-B's literal L(0) guard therefore fails as well. This establishes
noncoverage by these displayed entrances, not novelty under every change
of coordinates. The previous h=z⁶ calibration was already covered by VL;
the revised example removes that particular overlap. In general the theorem
still overlaps VL wherever its cleared leading coefficient is nonzero at
zero and the other VL guards hold.
The mixed-rectangle entrance is not automatic: odd p and q produce
coupled z terms and its constant-extreme guards need not hold.

The original q=0 hostile output remains critical-free: in the chart its
F_x=f has simple roots, h'=z²f, and F_z=xf' there is nonzero; on the
retained lines dF=dx. It is excluded by the new nonzero-q hypothesis.
The proof depends specifically on this surface chart and a complete
polar curve, and asserts no dimension-free inversion principle.

Replacement argument: none required. Unnecessary dependencies: prior
VL and mixed-rectangle theorems are scope comparisons, not premises.
Non-claims: no universal submersion classification, rational-mate
exclusion from criticality alone, arbitrary-source normalization,
historical priority, or JC2 resolution. Reopening requires changed root
or degree guards, carrier, decisive map, or a concrete defect.
Only this review directory was written; no authoritative status changed.
