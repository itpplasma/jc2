# A nonzero leading root produces an actual missing prime

23 September 2026. AUTHOR-PROOF, pending fresh independent review.
Owner: astra_row8c_global_bridge. This is a positive actual-source
adapter. It does not prove row-8c chart admission or unrestricted JC2.

The first leading-integral theorem supplies roots of the D0-leading
polynomial but explicitly leaves their interpretation as missing primes
open. The full Keller equation supplies that interpretation: a nonzero
root is a genuine projective base point, and the two-form order forces
an affine dicritical above it. The finite normalization then identifies
an actual missing prime of the same original map.

The new ingredient beyond the previously reviewed canonical-order
calculation is the **whole exceptional fibre over a genuine base
point**, together with descent if every component is contracted. One
divisor's change-of-variables formula alone does not make this argument.

## Exact original-source statement

Let P,Q in C[x,y] satisfy J_xy(P,Q)=kappa in C*, and let Y be the
normalization of A2_target in C(x,y), with its actual open immersion
X=A2_source into Y. Fix m>=1 and the original rational chart

    t=xy, B=x^(m+1)y^m,
    x=B/t^m, y=t^(m+1)/B.

The toric predecessor D0 has t-order one and B transcendental. It is
a divisor of a smooth completion obtained by boundary blowups of the
original plane. Suppose P has positive D0 pole r and expansion

    P=t^-r a(B)+higher t powers,     r>0.

Every coefficient is Laurent polynomial in B. In fact a is polynomial,
as in the reviewed original-support calculation. Let d in C* be any
root of a.

**Theorem R.** There is a prime Z_d of Y minus X whose divisorial
valuation has center `(t=0,B=d)` on this toric model. Its ramification
index over its target image is at least two. Distinct roots d give
distinct missing primes. Neither the multiplicity of d nor a bound on
either output degree is needed.

In the marked first-free carrier `E: B=c+ts, M: s=ell+tw`, every d!=c
therefore gives a missing prime different from the marked M. This is
an actual consequence of the same global Keller pair, without assuming
a short stub, a pole-one coordinate, or a NQ/TD/T chart.

**Corollary GI.** In the reviewed visible-face setting m>=2,
`r=mD`, `ord_0(a)=D`, and a chosen nonzero root c whose multiplicity is
not divisible by r, GI1 supplies a distinct nonzero root d of
multiplicity divisible by r. Theorem R makes at least one such d an
actual additional missing prime of ramification at least two. In
particular, a complete same-source contract allowing only the marked
M cannot carry this visible face.

This last exclusion is conditional on a complete one-prime contract;
it is not a claimed new closure of a reviewed one-prime sector. The
general row-8c residual permits multiple missing primes, and the
first-free local contract puts no upper bound on their global number.

## A surface base-point lemma

Let U be a smooth complex surface, p in U, and let

    f:U --> P2,       omega_target=dr wedge ds

be a dominant rational map. Assume f is a morphism on U minus {p},
after shrinking U, and that the rational two-form
`eta=f^*(omega_target)` extends to a nowhere-zero regular two-form
near p. If p is a genuine base point of f, then a resolution by point
blowups over p has an exceptional curve whose image is a curve meeting
the affine target A2. At its generic affine image, its ramification
index is at least two.

Resolve f over p by a finite composition pi:V->U of ordinary point
blowups, with morphism g:V->P2. Its exceptional fibre is a connected
tree of projective lines. Every irreducible component C of that fibre
has strictly positive coefficient

    k_C=ord_C(pi^*eta)>=1.                               (1)

Indeed a free blowup of a point where a form has one smooth divisor
of order k creates order k+1. At a crossing of orders k1,k2 it creates
order k1+k2+1. Starting from a unit form gives order one, and every
subsequent order remains positive. The same statement follows directly
by differentiating the two ordinary blowup charts. The support stays
an SNC exceptional tree.

Suppose C maps nonconstantly to the target line at infinity L. At its
generic point choose target coordinates z,u with L={z=0}. The standard
affine form has order -3 along L. Write g^*z=t_C^e h, where e>=1 and
h is a unit. The residue map C->L is nonconstant and separable over C,
so its tangential derivative is nonzero at the generic point. Thus

    ord_C g^*(omega_target)=-3e+(e-1)=-2e-1<0.           (2)

This contradicts (1). Consequently any exceptional curve mapped to a
curve must have an image meeting the affine target.

If no exceptional curve were mapped to a curve, every component would
map to a point. Connectedness of pi^-1(p) makes that point the same q
for every component. Choose an affine target chart W containing q.
The closed set V minus g^-1(W) has closed image under the proper pi,
and its image avoids p. After shrinking U, g(pi^-1(U)) lies in W.
Since pi_*O_V=O_U for these smooth point blowups, the coordinate
functions of g descend to U. They define a morphism extending f across
p, contrary to the genuine-base-point assumption. This proves that
some C has affine curve image.

At the generic point of that affine image, omega_target is a unit form.
The same local calculation gives

    k_C=e-1,       e=k_C+1>=2.                           (3)

Here e is the divisorial ramification index of this actual map. The
argument has not constructed labels for an unrelated abstract cover.

The identity pi_*O_V=O_U can also be checked without a descent theorem:
a regular function on pi^-1(U) restricts to a rational function regular
on U minus {p}, and normality of the smooth surface extends it across
the codimension-two point p. Equality on the dense open set then gives
the asserted descent.

## Both leading outputs give a genuine base point

Near `p=(0,d)` with d!=0, the source volume identity is

    dx wedge dy=-dt wedge dB/B.                          (4)

It is a unit two-form on this local smooth chart. The FULL Keller
identity makes `dP wedge dQ=kappa dx wedge dy` a unit there as well,
as a rational form. This is precisely what the non-Keller control in
the sibling packet fails to supply.

Let s=-v_D0(Q), so s may be positive, zero, or negative. Put
`h=max(r,s)>0`. Then

    [t^h P : t^h Q : t^h]                                (5)

is a regular triple near p defining the projective rational map.
Every denominator in B is a unit at p. If s<r, the second and third
entries vanish at p, and the first equals a(d)=0. Thus all three
entries vanish.

If s>=r, then s>0. Write `Q=t^-s b(B)+higher t powers`.
The coefficient of t^(-r-s-1) in the exact equation

    P_t Q_B-P_B Q_t=-kappa/B

is zero, giving

    s a' b-r a b'=0.                                    (6)

Therefore a^s/b^r is a nonzero constant rational function. In particular
`s ord_d(a)=r ord_d(b)`, and b(d)=0. This proves that the maximal-pole
output also has zero leading coefficient at d; again all entries of
(5) vanish. A root of P alone was not used when Q is more polar.

The triple (5) has no common codimension-one factor in O_(U,p). Its
third entry is t^h, so any such factor would divide t. At least one
output has exact pole h, and the corresponding entry is not divisible
by t: its nonzero leading coefficient is a rational function of B,
even though it vanishes at the one point d. The regular local ring is
a UFD, so there is no other possible common factor.

For completeness this proves that the base point is genuine. If the
map extended near p, it could be represented locally by a regular
triple with a unit entry. The triple (5) would be a common scalar
multiple of it. The scalar would be regular by that unit entry; since
all entries of (5) vanish at p, the scalar would be a nonunit. A prime
factor of that scalar would divide all entries of (5), the contradiction
just obtained. After shrinking U to omit the other finitely many
indeterminacy points, the surface lemma applies.

## The same finite normalization supplies the prime

Apply the surface lemma at p and retain a resulting curve C. Resolve
the global projective map on the original source completion as well,
without changing X, obtaining a smooth projective S with morphism
phi:S->P2_target. This can be chosen to dominate the preceding local
resolution, so the same divisorial valuation C remains present.

The reviewed actual-source interface identifies the Stein middle
surface with the normalization of P2_target in C(x,y). Its restriction
over A2_target is exactly Y. Since phi(C) is a curve meeting A2,
the proper birational morphism S->Y over this affine open sends C
to a prime Z. A finite map cannot send a point to the nonconstant
curve phi(C). Normality of Y makes the birational morphism an
isomorphism at the generic point of Z; the normalized valuation of Z
is the original valuation v_C on C(x,y).

This prime is missing. Every divisor above p has v_C(t)>0 and
v_C(B)=0, whence

    v_C(x)=-m v_C(t)<0.                                 (7)

It cannot have its generic point in X, where x is regular. Thus
Z is a prime component of Y minus X. Formula (3), with the source
form (4), gives its actual ramification index e>=2.

Valuations centered at distinct points `(0,d)` of the same toric
model are distinct. A normal surface prime determines one normalized
divisorial valuation of C(x,y). Consequently primes produced from
distinct roots are distinct. If d!=c, this valuation also differs
from the marked M, whose center on this model is `(0,c)`.

## Consequences for the complete covering data

If a has q distinct nonzero roots, the complete missing divisor has
at least q distinct prime components. Their images in the target need
not be distinct, and their residue degrees are not supplied by the
argument. For those new primes lying over one fixed target curve C,
the actual finite cover obeys the usual valuation-degree inequality

    sum_(Z_d over C) e_d f_d <= mu.

In particular `2 sum f_d<=mu` for this selected subcollection. This
inequality must not be summed over different target curves. The
theorem gives neither an upper bound on the total number of roots
nor a uniform degree/support bound.

The current FA/22 row-8c residual permits more than one missing prime.
For example, the source-Bezout packet's historical (N)/(1,9), mu=27
record explicitly had one prime of index 3 over C1 and another of
index 18 over C2. That record is cited only to demonstrate the scope
of the covering contract, not as a surviving realization or a current
smallest cell. FA/22 retains broader mu>54 and higher-level patterns.
The first-free E/M hypotheses themselves specify one marked prime,
not the whole missing divisor.

Thus Theorem R supplies the previously absent actual-source
root-to-prime adapter. The next missing bridge is a **complete-source
count, ramification, or placement constraint** incompatible with these
additional primes. No such constraint is proved here. In particular,
this packet does not produce NQ, a common TD/T chart, a pole-one
coordinate, polynomial inversion, or a universal row-8c contradiction.

## Controls and novelty scope

The algebraic formula (2) and descent for a contracted curve are already
reviewed in `row8c-actual-chart-admission-low/single-leaf-proof.md`.
There they remove an assumed leaf of two-form order -1. Here a
genuine base point supplies a whole connected exceptional fibre, every
component has positive order, and nonextendability forces a new affine
dicritical. The root-to-base-point and actual-normalizer steps are new
applications and require a fresh review. The existing valuation
restriction states properties of a known missing prime; it does not
produce the prime from a leading root. No historical priority for the
surface lemma is asserted.

The sibling frozen control with lambda!=0 has exactly the same root
and no finite-target valuation above it. It has nonconstant Jacobian,
so its pullback target form is not a unit near that root. This identifies
the hypothesis used in the repaired bridge. The c3 control has
v_E(J)=-3 over its marked root, which also rules out a unit form in
the preceding smooth chart. The formal nonstub construction gives no
rational global pair near every D0 root. The C* x A1 control does not
contradict this local surface lemma; no inference here turns that
surface into the original plane or inverts its etale map. Unbounded
E/M tails still prevent a support bound, but genuine full-J tails
must retain a finite-target place at each genuine root.

The decisive dimension-two step is that a nonconstant image of an
exceptional **curve** lying in the target line at infinity must
dominate that line. Formula (2) then applies. For a threefold, an
exceptional divisor may map nonconstantly to a curve inside the target
infinity divisor; its image has smaller dimension than that divisor,
so (2) is unavailable and the whole exceptional fibre need not be
contracted to a point. The actual three-variable control is therefore
not incorrectly inverted or excluded.

`check.py` calibrates the surface lemma on the explicit rational map
`(t,u)->(u/t,t^2/2)`, whose unit pullback form creates an index-two
finite divisor after one blowup. It also verifies an exact pole-form
control with a genuine base point and no common finite Newton limit.
These checks are independent examples, not a replacement for the
all-degree surface and normalization proofs. Frozen provenance is
recorded alongside the proof; the earlier negative packet is unchanged.
