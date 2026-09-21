# Canonical ramification constrains the actual missing-cap slope

21 September 2026. Independent T123 lane; AUTHOR-PROOF, fresh review needed.
This packet couples a marked ramified infinity corner to the exact cap
calculus, rather than choosing a slope to make the boundary S3. It does
not assert that every remaining special-infinity geometry admits the
particular whole-Seifert marking below.

## 1. Literal source and marking contract

Use the minimal plane-source resolution and rooted finite cap of packet
02, with root M, self-intersection -b_0 and finite tail -b_1,...,-b_s.
Let e>=1 be its actual normal ramification index. Let E_0 be the infinity
component meeting M. In the intersection chart let

    E_0={u=0}, M={w=0},
    d=positive u-circle, h_0=positive w-circle.

The cap convention is packet 02's equation (2). Its primitive meridian
is alpha*d-c*h_0, where c=b_0*alpha-beta and (alpha,beta) are the tail
continuants. The curve M maps with local normalized degree one along
the target end in this chart.

The additional geometric input is the following MARKED corner form,
with positive p,q, p+q>2:

    Q=u^(-q),
    P=u^(-p) [A_0(u)+u^k w^e],   A_0(0)!=0, k>=0.        (1)

In the application of interest gcd(p,q)=1 and the whole target link
exterior is the corresponding torus-knot Seifert exterior. Its actual
positive regular fibre is marked by one negative u-turn at constant

    eta=P*u^p-A_0(u).

This fibre marking is part of the contract. It is not inferred from
an abstract relation x^p=y^q. Holomorphic units can be absorbed by local
qth and eth roots only when these choices are compatible with the
exported torus marking. No fixed coordinate-degree passport is silently
kept after changing source or target coordinates.

Finally assume the actual regular-fibre monodromy is trivial (N=1).
The earlier retained-deck theorem supplies this under T2 and its stated
WHOLE exterior-surjectivity/peripheral hypotheses. It cannot be invoked
for a fibre of one arbitrary graph-manifold subpiece.

## 2. The canonical coefficient and the lifted fibre

Direct differentiation of (1) gives

    dP wedge dQ = q e u^(k-p-q-1) w^(e-1) du wedge dw.

For the augmented canonical divisor K_S+E, the coefficients are therefore

    a_M=e,       a_0=k-p-q.                              (2)

They are the coefficients of the actual pulled-back volume form; the
Keller hypothesis makes that form nowhere zero on the affine source.

At eta constant, one negative u-turn requires k/e positive w-turns.
Trivial regular-fibre monodromy means the lift closes after this one
turn, so e divides k. Write l=k/e. In the actual boundary-torus lattice,

    h=l*h_0-d.                                          (3)

This calculation uses eta=u^k w^e and the chosen orientations, not a
framing inferred from the number of missing sheets. A normal-form
certificate without (3)'s actual fibre marking is insufficient.

## 3. Adjunction along the full finite tail

On a smooth rational boundary component V with valency v, adjunction
for K_S+E gives

    a_V V^2 + sum_(neighbors U) a_U = v-2.                (4)

For the chain in packet 02, solving its tail equations yields

    a_1=(beta*e+1)/alpha                                (5)

when the tail is nonempty. This follows equally by the continuant
recurrence or by the first row of the inverse tail intersection matrix:
its relevant entries are beta/alpha and 1/alpha. The terminal valency-one
right-hand side is -1 and must not be omitted.

Adjunction at M then gives

    alpha*a_0=c*e-1.                                    (6)

For the empty tail this is the valency-one equation
 a_0=b_0*e-1, with alpha=1, beta=0, c=b_0. Thus (6) includes that case
without a fictitious extra tail component.

Combining (2), (3), and (6) proves

    e*(alpha*l-c)=alpha*(p+q)-1.                        (7)

## 4. The slope is forced, with a positivity consequence

In the basis (h_0,h), the ACTUAL cap meridian is

    alpha*d-c*h_0
        = a*h_0-alpha*h,
    a=alpha*l-c=[alpha*(p+q)-1]/e.                      (8)

The integer a is strictly positive. Moreover gcd(a,alpha)=1, either
from the primitive cap meridian or directly from (7). Thus this missing
cap cannot be a fibre-slope filling. It adds an exceptional fibre of
order a when a>1 and is regular only when a=1.

If a=1, the normal ramification and tail must satisfy

    e=alpha*(p+q)-1.                                   (9)

For a nonempty tail, integrality of (5) together with e=-1 modulo alpha
gives beta=1 modulo alpha. Since 0<beta<alpha, beta=1. With all b_i>=2,
the tail continuant beta is one only when there is exactly ONE tail
component. Consequently a regular missing filling forces either:

* no finite tail, alpha=1, e=p+q-1; or
* one finite component of weight -alpha, e=alpha*(p+q)-1.

An arbitrary long negative chain cannot be retained in the regular case.

## 5. A simultaneous source-end constraint

Suppose the entire actual lifted exterior is Seifert, and the corner
contract applies to every missing cap. Let s_0 be the number of existing
exceptional fibres of that lifted exterior. All missing caps have a>0
by (8); retained normal-disc caps are regular. If the actual end is S3,
packet 03 therefore forces

    genus=0,
    s_0 + #{missing j: a_j>1} <= 2,                    (10)

as well as its exact signed filling determinant.

In particular, when s_0=2 every missing prime has (9) and a tail of
length at most one. More generally every missing prime with
 e_j < p_j+q_j-1 has a_j>1, so at most 2-s_0 such primes are possible
within this SAME actually Seifert decomposition. Local corner weights
must be those in (1), not unrelated global degree labels.

This is a source-forcing statement: canonical coefficients, ramification
and actual cap slopes cannot be chosen independently. It is conditional
on a marked corner, not on the desired numerical result (9).

## 6. Scope checks and residual

The Laurent model (1) is a local calculation, not a constructed polynomial
Keller map on A2. For example p=2,q=3,e=4,l=2, with no tail and b_0=1,
has k=8, a_0=3, and satisfies (2),(6),(8),(9). It is a useful positive
LOCAL control against claiming that the displayed equations themselves
are inconsistent. No global source realization is certified for it.

Blowing up the crossing E_0 intersect M changes b_0 to b_0+1 and the
neighbor canonical coefficient by +e. In compatible coordinates l also
increases by one. Thus alpha*l-c and the actual subgroup generated by
(8) are unchanged. This is an additional sign/coordinate control.

What remains unproved is not the arithmetic in (7): it is a universal
source adapter to the marked form (1), and an exclusion of all actual
global records still satisfying (8)--(10) and the exact determinant.
Special infinity with several characteristic pairs need not admit this
whole-Seifert model. Zero/one existing cones leave genuine alternatives.
The hypotheses cannot be inferred from a coarse cycle passport.

Imports: the augmented canonical/adjunction convention and the minimal
tail scope are read in Borisov at the pages recorded in packet 02. The
local differential, tail recurrence, angular lift, and slope calculation
are explicitly derived here. The retained-deck N=1 implication remains
at its exact separately stated source scope. Independent reviewers must
check the actual corner/fibre marking and the relative cap identification,
not only the integer equations. Universal JC2 remains OPEN.
