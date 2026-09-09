# A finite polynomial target ring can have every volume moment zero

9 September 2026. Independent falsification of the finite-subring moment
bridge, at mathematical base `jc2@2280872595025a1e6b625ab93e31d92f85e71571`.
The complete coefficient-functional argument passed independent review.
See `finite-subring-zero-moments-review-20260909.md`; no terminal JC2 result is claimed.

## Claim and exact counterexample

The proposed implication is false:

> If a smooth affine surface X contains the original plane
> U=Spec C[t,z], the original volume form extends regularly, and
> A=O(X) is finite over a polynomial subring R=C[P,Q], then the
> canonical period functional L cannot vanish on all of R.

For every integer d>=2, use the same complete finite surface
X=X_(d+1,d) from `research/source-cross-direction-20260909.md`:

    X={z T^(d+1)+T S^d-w S^(d+1)=0}
          inside P1_[T:S] times A2_(z,w).

Its two charts are

    U=Spec C[t,z],       w=t^(d+1)z+t,
    V=Spec C[s,w],       z=s^(d+1)w-s^d,
    s=1/t.

Set

    P=z,       Q=w^d,       R=C[z,w^d].                 (1)

Then A is finite free of rank d(d+1) over R, the original form is
regular and globally exact, and

    L(P^i Q^j)=0 for every i,j>=0,
    L(w^(d-1))=-1/d != 0.                              (2)

In particular, keeping P as an original source coordinate does not repair
the implication. These are exact identities for all d,i,j in the stated
ranges, rather than a finite moment computation.

## Geometry and finiteness

Both displayed charts are affine planes and their common open is dense;
thus X is smooth and integral. The omitted divisor is exactly
E={s=0} inside V, isomorphic to A1_w. Projection to A2_(z,w) is projective.
Every fiber is the zero scheme of a nonzero binary form of degree d+1:
its T S^d coefficient is the constant 1. Thus every fiber has finite
support and the projection is finite by the proper finite-fiber criterion
([Stacks, Lemma 37.44.1](https://stacks.math.columbia.edu/tag/02LS)).
This proves that X is affine as well.

For B=C[z,w], the defining hypersurface sequence on P1_B is

    0 -> O(-d-1) -> O -> O_X -> 0.

Projective-line cohomology gives
H0(O)=B, H1(O)=0, H0(O(-d-1))=0, and H1(O(-d-1))=B^d
([Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS)).
Therefore 0 -> B -> A -> B^d -> 0 splits as B-modules and A is free
of rank d+1 over B. The inclusion R=C[z,w^d] into B is free of rank d,
with basis 1,w,...,w^(d-1). Hence A is free of rank d(d+1) over R.
In particular P,Q are algebraically independent and X->Spec R is
surjective and finite, with the original U retained in full.

The normal ring A is exactly the integral closure of R in C(t,z).
Indeed A is integral over R and has that fraction field. Conversely,
an element of C(t,z) integral over R is integral over A and therefore
belongs to A by normality. There is no change of function field or
deletion of another boundary component in this counterexample.

## Original form and the universal moment calculation

In the second chart,

    omega=dt wedge dz=-s^(d-1) ds wedge dw,
    alpha=-z dt=(s^(d-1)w-s^(d-2)) ds,
    d alpha=omega.                                      (3)

Thus omega and alpha extend regularly for every d>=2, and
div_X(omega)=(d-1)E. The torsor translation is a(s)=-s^d, whose s^1
coefficient vanishes.

For f in A, viewed in the original polynomial coordinates C[t,z], set

    F_f(t,z)=integral_0^z f(t,v) dv,
    L(f)=[s^1] F_f(s^-1,-s^d).                          (4)

This is the proposed canonical period functional in the assigned
convention. The following calculation uses its literal definition, so
the falsifier does not require another global period-adapter theorem.

For any integers a,b>=0, substitute v=-s^d u into the original-source
expression of the integral. Since
w(s^-1,v)=s^(-d-1)v+s^-1, this gives

    F_(z^a w^b)(s^-1,-s^d)
       =(-1)^(a+1) s^[d(a+1)-b] integral_0^1 u^a(1-u)^b du
       =(-1)^(a+1) a! b!/(a+b+1)! s^[d(a+1)-b].        (5)

The last equality follows by repeated integration by parts; it is the
elementary beta integral for nonnegative integers. Consequently

    L(z^a w^b)=
       (-1)^(a+1) a! b!/(a+b+1)!  if b=d(a+1)-1,
       0                             otherwise.         (6)

The minus one in the resonance is essential: L extracts s^1, not s^0.
For P^i Q^j=z^i w^(dj), its resonance would require

    d j=d(i+1)-1,

which is impossible modulo d. This proves L(R)=0. Setting a=0 and
b=d-1 instead gives L(w^(d-1))=-1/d, proving L is nonzero on A.

## Generator repairs and the precise Keller failure

Vanishing on R is invariant under replacing P,Q by another polynomial
coordinate pair generating the same R. In particular take

    P'=z+w^d,       Q'=z+2w^d.

These generate R and still have every mixed moment zero. Neither is a
nontrivial univariate composite as a polynomial in C[t,z]. To see this,
restrict to t=0: both become z. If P'=h(g(t,z)) with deg h>=2, restriction
would make the polynomial z a univariate composition of degree at least
two, which is impossible. The same argument applies to Q'. Thus requiring
the two chosen target generators to be individually noncomposite does
not repair the failed bridge. This says nothing about every target
coordinate or every linear combination simultaneously.

The pair in (1) is not Keller. Its original-plane Jacobian is

    J_(t,z)(P,Q)
      =-d w^(d-1) [1+(d+1)t^d z].                       (7)

It has both the critical curve w=0 and the critical curve
1+(d+1)t^d z=0 in the original U. The latter does not meet the former:
if w=t(t^d z+1)=0, then either t=0 and the bracket is 1, or t^d z=-1
and the bracket is -d. On the second chart the same expression is

    J=d w^(d-1) [d-(d+1)s w].                           (8)

Hence at a generic point of E the original Jacobian ratio is nonzero;
it vanishes at w=0 on E. The finite map has generic boundary index d
over P=0 and residue degree d, since Q|E=w^d. Its generic canonical
coefficient d-1 therefore matches ord_E(omega), while the global Keller
identity still fails on the explicit interior curves.

## First obstruction and surviving suffix

The first invalid inference is that finiteness of A over R transfers the
nonzero functional L on A to a nonzero restriction on R. In formula (6), the finite subring misses the entire resonant congruence
class. The cohomology quotient is not an A-module,
and taking integral powers can move every base monomial away from its
nonzero period class.

The actual-Keller implication L(P^i Q^j)=0 remains a valid conditional
input when its adapter has been proved; this counterexample only defeats
the next implication from those moments and finiteness to a contradiction.
A repaired producer must use additional coupled differential information
from the actual Keller map. Neither a global primitive, a positive canonical
boundary, finite freeness, an integral original source coordinate, nor
individual noncompositeness of the target generators supplies it here.

Primary source statements above were opened and their literal hypotheses
checked on 9 September 2026. The hypersurface, module specialization,
Jacobian, and universal moment identities are independent calculations
using the existing project control. No external proof text was copied.
