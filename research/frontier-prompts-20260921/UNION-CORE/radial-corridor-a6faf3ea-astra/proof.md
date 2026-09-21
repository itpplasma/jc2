# Actual two-core generation from a rational-ray degree inequality

21 September 2026. AUTHOR-PROOF; independent reconstruction pending.
Owner: UNION-CORE/radial-corridor-a6faf3ea-astra only.
Initial source pin a6faf3ea3c6f610df7bbd8daafbbe4e07fc1b784;
first fixed-ray checkpoint 5334dce8cf8f1d76ac4e2db5548b244c01a148a4.

## EXACT TARGET

Let r0,r1>=1 and let f0,f1 be nonzero complex polynomials. Choose distinct
complex a0,a1 such that fi has order ki>=1 at ai, gcd(ri,ki)=1, and

    f1(a0)!=0,                 f0(a1)!=0.                  (H1)

Put

    Ci={y^ri=fi(x)},           D=C0 union C1,
    R(x)=f0(x)^r1 / f1(x)^r0,
    d=degree(R:P1->P1) AFTER cancelling common factors,
    n0=r1*k0,                 n1=r0*k1.

Theorem. If

    n0+n1>d,                                               (H2)

the actual full local groups at v0=(a0,0) and v1=(a1,0), with the explicit
section/radial connectors constructed below, jointly generate
pi1(C^2 minus D). If this D is the COMPLETE reduced nonproper divisor of
an actual plane polynomial Keller source, with both component
normalizations A1 as in the assigned source scope, its original field
degree cannot exceed one.

The integer d is the degree of one explicit rational function. The integer
r0+r1 is the number of projection punctures. NEITHER is the original
Keller field degree mu, on which there is no bound. No action is replaced
by a quotient or a fingerprint. All coefficients are arbitrary complex
numbers satisfying the displayed hypotheses. All other finite singularities,
common zeros, tangencies and higher contacts remain in the complete D.

A useful fully parametrized corollary is recorded in section 6. In
particular it closes the preceding negative-contact pair for EVERY coprime
r>k>=1, including the omitted k=1 endpoint, without its older positive-ray
arc argument and without using the contact-cover deformation candidate.

## FIRST UNSUPPORTED BRIDGE

The earlier positive-ray construction lost inverse branches through the
point at infinity. Equal labelled puncture sets cannot repair that loss or
prove endpoint disk isotopy. Here we choose a ray avoiding all finite
critical values, the image of infinity, all simultaneous-zero values, and
the positive real ray. The strict valency count H2 forces one inverse arc
with the DESIRED two finite endpoints. Along it the relative angular
positions are fixed, so the entire meridian star, not merely its labels,
is transported. This is the new geometric producer.

There is no claim that arbitrary source divisors have equations of this
form or satisfy H2. The universal union producer remains OPEN.

## 1. The two local cores and the finite projection

At ai write fi(x)=(x-ai)^ki*ui(x), with ui(ai)!=0. In a small simply
connected analytic disk choose an rith root of the unit ui. The germ Ci
is analytically y'^ri=(x-ai)^ki. Since gcd(ri,ki)=1 it has one analytic
branch, parametrized by x-ai=t^ri, y'=t^ki. For ri=1 it is smooth.

This also proves irreducibility of Ci globally. Every monic factor of
Y^ri-fi(x) is monic over C[x]: its roots are integral over C[x], so its
coefficients, lying in C(x), belong to the integrally closed C[x]. At
x=ai such a positive-degree factor reduces to a power of Y. Two nontrivial
factors would therefore produce at least two local factors at (ai,0),
contradicting the irreducible local binomial germ. Thus Ci is irreducible.
The components are distinct by H1.

The projection x on D is finite, and its reduced equation

    H(x,y)=(y^r0-f0(x))*(y^r1-f1(x))

is monic in y of degree N=r0+r1. Only finitely many vertical fibres fail
to have N distinct punctures. Each selected vi lies only on Ci and has
one analytic branch. Other fibres need not have these properties.

## 2. Rational-ray endpoint lemma

Lemma. Let R:P1->P1 be a nonconstant rational map of degree d. Let
z0,z1 be finite distinct points with R(z0)=0 of order n0 and R(z1)=infinity
of pole order n1. Let E be any finite subset of P1 not containing z0,z1.
If n0+n1>d, there is a compact embedded arc gamma from z0 to z1, finite
throughout, whose interior avoids E and all zeros and poles of R, and such
that R maps its interior bijectively onto an open radial ray

    {s*exp(i*theta): 0<s<infinity},          theta not 0 mod 2*pi.

Proof. There are finitely many critical values of R. Choose theta so the
open ray misses every nonzero finite critical value, every nonzero finite
value R(E), and R(infinity) when that value is finite and nonzero. Also
exclude theta=0. This removes only finitely many angles.

Over the open ray the rational map is an unramified degree-d covering.
The ray is an interval, so its inverse consists of d disjoint arcs, each
mapped homeomorphically to it. At the zero end, exactly n0 arcs approach
z0: in a local coordinate R=c*w^n0*(1+O(w)), and its n0 inverse branches
are distinct over a sufficiently short ray segment. Likewise exactly n1
arcs approach z1 at the pole end. Among d arcs the two collections have
intersection of size at least n0+n1-d>0. Choose one in the intersection.

Properness of R on P1 and the local inverse expansions show that this arc
extends continuously with exactly the endpoints z0,z1. Its open part
cannot hit infinity, since the ray avoids its image; neither endpoint is
infinity. Its closure is therefore compact in the affine x-plane. It
cannot meet a point of E mapping to 0 or infinity in its interior, and all
other images of E were excluded. Injectivity follows from injectivity of
R along the chosen lift. This proves the lemma. QED.

For our R, H1 makes n0=r1*k0 and n1=r0*k1 exact, even after cancellation
elsewhere. Take E to include every common zero of f0 and f1, and every
other finite zero or pole. The latter add no interior restriction, but
common zeros at which R has a nonzero finite value must be explicitly
included. Thus on the interior of the resulting gamma BOTH f0 and f1
are nonzero. R is nonconstant by its zero at a0 and pole at a1.

This argument is uniform over complex coefficients, repeated zeros and
arbitrary critical-value collisions. It does not move either polynomial
curve or any contact at infinity.

## 3. A simultaneous geometric meridian star

Parametrize the chosen arc by s>0 with R(x(s))=s*exp(i*theta). Choose
continuous rith roots qi(s) of fi(x(s)); this is possible on an interval.
Write their continuously chosen arguments as phi_i(s). Then

    r0*r1*(phi_0(s)-phi_1(s)) = theta + 2*pi*m             (1)

for one FIXED integer m. Indeed the left side is a continuous argument
of R along the ray. Hence the relative angular difference of the two
root polygons is constant, not just constant modulo a changing braid.

The punctures in the fibre are

    qi(s)*exp(2*pi*i*j/ri),       i=0,1; j=0,...,ri-1.

No ray from 0 contains punctures of both colours. Otherwise some two
punctures u,v would satisfy u/v>0 real, and

    R(x(s))=(u/v)^(r0*r1)>0,

contrary to theta!=0. Punctures within one colour are on distinct rays.
After a COMMON rotation by exp(-i*phi_0(s)), all N rays are therefore
fixed and distinct. Their positive radii can change arbitrarily without
a crossing. This common rotation is just a description of an actual
homotopy in the original fibres, not a polynomial/rational source change.

Choose s*=1, or any other interior parameter, and b=(x(s*),0). Draw a
radial stem from 0 to a small circle around every puncture. The stems
intersect only at 0. Their positive meridians form a free basis of the
punctured-line group: a regular neighborhood of the star and circles
supplies the usual disk cut system, with complement a boundary collar.
This statement specifies an actual star embedding, not just a list of
puncture labels.

Move the star by the common rotation and the individual positive radial
motions. On every compact parameter interval the angular gaps and
positive radii admit sufficiently small continuous disjoint puncture
circles. The result is a homotopy of all based loops in the TOTAL
complement, based along the section

    sigma(s)=(x(s),0).                                    (2)

This section stays outside D because both fi are nonzero there.
Any winding of its common rotation is retained in the homotopy; it is
not dropped as a pure braid or replaced by independently rewhiskered loops.

## 4. Endpoint inclusion and global generation

As s tends to 0, x(s) tends to a0. Every colour-0 puncture has modulus
|f0(x(s))|^(1/r0) tending to 0, while the colour-1 moduli tend to the
positive number |f1(a0)|^(1/r1). Thus all colour-0 radial stems and their
circles lie in any prescribed sufficiently small ball U0 about v0 once
s is small enough. Angles need not be replaced or straightened: their
whole loops shrink in modulus. The point sigma(s) also lies in U0.
Choose such an s0 and set tau0 to be the actual section path from b to
sigma(s0). Let K0 be the image of pi1(U0 minus D,sigma(s0)) based by tau0.
The star homotopy shows that K0 contains EVERY initial colour-0 meridian.

At the other endpoint choose large s1. All colour-1 stems and circles
are contained in a small ball U1 about v1, while colour 0 stays away.
The same construction with tau1 along (2) proves that K1 contains EVERY
initial colour-1 meridian. U0 and U1 can be chosen disjoint and with their
standard local curve-germ topology. No whole N-puncture disk is transported
into a prescribed isotopy class at an endpoint; the individual displayed
stems themselves shrink into the specified local balls.

For completeness the initial regular fibre surjects onto the full affine
complement group. Remove the finitely many exceptional x-values of the
monic polynomial H. The complement above this punctured base is a
punctured-line bundle. It admits a section extending over all C: choose
positive real y greater than 2 plus the sum of the absolute values of
H's nonleading coefficients. The polynomial root bound makes it disjoint
from D. The fundamental group over the punctured base is generated by
fibre loops and lifts of base loops along this section. On restoring the
exceptional fibres, the section lifts contract. Inclusion of the restricted
complement surjects on pi1, since loops can be perturbed away from those
finitely many real-codimension-two exceptional fibres. Hence the full
complement group is generated by the initial N meridians.

They all belong to K0 or K1, so

    <K0,K1> = pi1(C^2 minus D).                            (3)

This is ordinary subgroup generation in an EXPLICIT common frame.

## 5. Composition with the actual-source consumer

Suppose that D is the COMPLETE reduced nonproper divisor of an actual
polynomial Keller map F:A2->A2 of original field degree mu>1 and that its
component normalizations are A1. Retain its exact finite normalizer,
original sheet set Omega, retained degrees di and ei=mu-di>0. C/201--202
supplies the actual-source boundary interfaces needed by C/126 and
C/287--288; no converse reconstruction or arbitrary normal cover is used.

Let S contain all finite singular points and v0,v1. In the reviewed
notation,

    e0+e1+sum_(p in S) Delta_p=mu-1,       Delta_p>=0.

Let Ai be the actual source-point sheets over vi transported using taui,
EXACTLY as for Ki. Because each vi has one branch of its own component
and none of the other, Ki fixes Ai pointwise and

    sum_i |Omega minus Ai|
      =e0+e1+Delta_v0+Delta_v1 <= mu-1.

Thus A0 intersect A1 is nonempty. Equation (3) makes that sheet fixed by
the entire original sheet action, contradicting transitivity for mu>1.
This is C/288's finite-set proof, with its ordinary generating groups now
actually constructed. Both component occurrence counts are one. Every
unselected singularity, including an intrinsic multiple point or a mutual
multibranch point over a common zero of f0,f1, is retained in S. No
repetition is paid by invented defect slack.

## 6. Explicit A1-normalized families and coefficient-uniform bounds

Let ai be distinct complex numbers, gamma_i!=0, and let hi in C[x] be
nonzero polynomials with hi(a0)*hi(a1)!=0. Choose ri,ki>=1 coprime and
actual parametrizations

    Ci: x=ai+t^ri,   y=gamma_i*t^ki*hi(ai+t^ri).            (4)

They are finite by t^ri=x-ai. They are birational since t^ki equals
y/(gamma_i*hi(x)) in the function field and gcd(ri,ki)=1. Their
normalizations are therefore A1. They satisfy the theorem's equations with

    fi(x)=gamma_i^ri*(x-ai)^ki*hi(x)^ri.

The hi may have arbitrary repeated common zeros away from a0,a1, creating
multibranch contacts outside the selected arc. Let g be their monic gcd,
write hi=g*hi_red, and put mi=deg hi_red. The selected nonvanishings ensure
that the only common factor in the numerator and denominator of R is
exactly g^(r0*r1). Thus

    d=max(r1*k0+r0*r1*m0, r0*k1+r0*r1*m1).

For this explicit family H2 is consequently EQUIVALENT to

    k1>r1*m0,                 k0>r0*m1.                   (5)

This includes all coefficient values and gcd strata satisfying (5), not
just generic ones. Cancelling g in the AUXILIARY rational function does
not delete a point or branch from D: its zeros are excluded from the arc
and still enter the actual source ledger.

In particular, if h0=h1=H is ANY common nonzero complex polynomial with
H(a0)*H(a1)!=0, then m0=m1=0 and (5) always holds. Hence all two-component
unions in (4) with a common multiplier H are excluded, for arbitrary
multiplicities and degree of H, arbitrary gamma_i, and all coprime ri,ki.
The proof never divides a global source coordinate by H or assumes that
its zero fibres are absent. For nonconstant H this common-multiplier case
also lies in the earlier complete-union collapsed-fibre packet
C/one-fibre-source-saturation-unions-20260921.md, section 3 (blob
b093a98f71a48383c9c7443a3185fceaa947bc6b). It is not claimed as a new
source exclusion here, nor used as a dependency.

For a monomial anchor h0=1, k0=s0, condition (5) becomes simply

    s0>r0*deg h1.                                         (6)

There is no restriction on the second exponent k1 beyond coprimality.
This includes every complex linear h1, in all second projection degrees,
whenever s0>r0, with its zeros away from the two selected centres.

In particular take r0=r1=r, k0=r+k, k1=k, h0=1,
h1=x+k/r, a0=0, a1=1. Then m1=1 and r+k>r, so EVERY coprime r>k>=1
negative-contact pair is covered. The rational ray proof includes even k,
where the fixed real interval's rays coincide, and k=1, where the former
positive-ray inverse-arc count failed. Section 5 of 01-odd-endpoint.md
supplies the complex affine copies and the literal two-cubic adapter.

A second all-degree family exhibits new coverage beyond the previous
nonnegative-Puiseux-part condition. Choose coprime r,k with r<k<2r and
alpha=k/r. Take

    C0=(t^r, t^k*(t^r-(alpha+1)/2)),
    C1=(1+u^r, u^k*(u^r+(alpha+1)/2)).                     (7)

Here h0=x-(alpha+1)/2 and h1=x+(alpha-1)/2 are distinct linear factors,
nonzero at both 0 and 1. Both inequalities (5) are exactly k>r. Their
matched infinity roots have IDENTICAL nonnegative polynomial parts:
with A=(alpha+1)/2 and B=(alpha-1)/2,

    (1-z)^alpha*(1+B*z)-(1-A*z)
      =alpha*(alpha^2-1)*z^3/12+O(z^4).

Multiplying by x^(alpha+1), z=1/x, puts the first difference at exponent
alpha-2<0. Thus the earlier contact-translation theorem's PP hypothesis
fails. Each curve also retains its intrinsic ordinary r-fold point, at
x=A for C0 and x=-B for C1, besides its selected unibranch cusp. This
whole family, with unbounded r,k and all its complex affine copies, is
excluded by the present direct two-core proof without deforming infinity.
For r=2,k=3 the literal equations are y^2=x^3*(x-5/4)^2 and
y^2=(x-1)^3*(x+1/4)^2; this is not the earlier two-cubic test bed.

One may also replace y in (4) by B(x)+gamma_i*t^ki*hi(x) with ANY common
complex polynomial B. Apply the global target automorphism
(x,y)->(x,y-B(x)), whose inverse is (x,y)->(x,y+B(x)). This is a lawful
Keller/source transport, unlike dividing a source coordinate by hi.

## 7. Decisive controls and exact residual

Strictness in H2 is essential to the endpoint-count argument. For
R=(x^2-1)/(x^2-4), take z0=1,z1=-2. Both valencies are one and d=2.
Over the negative real ray the two arcs pair 1 with 2 and -1 with -2:
solving R=-s gives x^2=(1+4s)/(1+s), 1<|x|<2. There is no selected-endpoint
arc, even though n0+n1=d. This refutes the relaxed counting lemma, not
all based generation for the corresponding target curves.

For R=x/(x-1), the positive ray crosses R(infinity)=1; its inverse
x=s/(s-1) goes through infinity. Avoiding that value is not optional.
For f0=x*(x-i), f1=(x-1)*(x-i), the reduced R is again x/(x-1), but the
common zero i has R(i)=(1-i)/2. A ray through that value makes sigma hit D
inside the arc; this is why simultaneous-zero values are excluded too.

Independent rewhiskering destroys an S3 generating pair, and replacing
mu-1 by mu loses the common-sheet conclusion. These unchanged controls
are replayed with the exact checker, as are normalization, reduced-degree,
angular noncoincidence and polynomial coefficient identities.

RESIDUAL: arbitrary intersecting unions can have more than two components,
need not admit the common power-equation/backbone form, and can fail H2
at every eligible pair of unibranch cores. None of those cases is declared
excluded. The multicore radial idea in the first checkpoint is not consumed
or promoted; the present continuation instead has the complete proof above
for an all-complex two-component structural class.

## Frozen inputs and review

C/287 blob 0cdd83ccdd375743d361b5ec4d14ff4182b9513d;
C/288 blob db6f86eafde5aef79f1e3ad05f3a415339578f3e;
C/126 review blob ee7313cd1d7a4da094d91d0278128519ec0edad7;
C/202 review blob e6c763738a67c59bb47d75887cf32fa24b9e2dea.
Their original-source prerequisites are retained. The rational-map and
star arguments are proved here; no stronger deformation or literature
quotient theorem is imported. Novelty remains UNRESOLVED.

Independent review must reconstruct endpoint valency counting, exclusion
of common zeros/infinity, the actual moving meridian star, endpoint local
inclusions, and C/288 source applicability. Computational certificates are
finite algebra/control regressions, not proofs of the topology. No gate,
Lean execution, self-review or universal JC2 completion is claimed.
