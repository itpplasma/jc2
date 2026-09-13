# A nonzero source period and the complete target moment constraint

13 September 2026. PROVED HERE at the displayed source scopes; independent
Astra/max audit PASS. Mathematical base:
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md`. Unrestricted JC2 remains OPEN.

## Working packet

TERMINAL CLAIM: rule out or reduce an actual globally minimal active cubic
Keller pair; all four inverse identities remain the unrestricted target.

ESTABLISHED: `P,Q` are literal source polynomials, `J_xy(P,Q)=kappa!=0`,
and the polynomial effective root is

    R=x*(y^3+A*y+B)-c*y+C, c!=0.

The source theorem proves `P,Q` integral over `C[x,R]`.  The original
source ring has `C[x,y] intersect C(P,Q)=C[P,Q]` by Keller flatness.

FIRST GAP: use the determinant and the complete source coefficient bounds
to turn the all-target moment identities below into a genuine quotient or
degree decrease.  Moment vanishing alone does not supply that step.

FALSIFIER: the explicit two-generator non-Keller family in section 5 has
all target moments zero, source polynomiality, primitive actual-field
attachment and generic simple ramification on the distinguished boundary.

MODE / RESULT: DISCOVER, followed by FALSIFY and a scoped proof audit.

## 1. The actual two-chart surface

Set `r=xy^3-cy`, `w=1/y`.  Glue

    U=Spec C[x,y], V=Spec C[r,w]

along `y!=0`, equivalently `w!=0`, by

    x=c*w^2+r*w^3, y=1/w.

Call the resulting smooth surface `N`.  This is the actual affine
modification described in the source audit, with coordinate ring

    A_N=C[x,xy,xy^2,xy^3-cy]
       =C[x,y] intersect C[r,w] in C(x,y).

The notation `r` in this note is the monomial-root chart coordinate; the
actual effective root is `R=r+A*xy+B*x+C`.  Neither is assumed to be a
target coordinate.

Both `x` and `R` are regular in `V`.  The literal transforms of `P,Q`
are in `C[r,w,w^(-1)]`, and integrality over `C[x,R]` puts them in the
valuation ring at `w=0`.  Since the only possible denominator is a power
of `w`, they lie in `C[r,w]`.  Consequently `P,Q` are regular on all of
`N`, in every cubic discriminant stratum.  No target normalization or
auxiliary root cover has been substituted for `N`.

The global regular two-form

    Omega=dx wedge dy=-w dr wedge dw

vanishes simply along `w=0`.  It is itself exact: `x dy` is the global
one-form whose `V` expression is `-(c+r*w)dw`.

## 2. A complete elementary period test

For `H=sum h_ij x^i y^j` in `A_N`, define

    L_c(H)=-sum_(i>=0) c^(i+1)*h_(i,2i+1)/(i+1).       (1)

Then `H*Omega` is exact on `N` if and only if `L_c(H)=0`.

Proof. On `U`, take the polynomial primitive

    alpha_U=sum h_ij*x^(i+1)*y^j*dy/(i+1).

On `V`, write `Htilde=H(c*w^2+r*w^3,1/w)` and take

    alpha_V=-w*(integral from 0 to r Htilde(t,w)dt)*dw.

These are genuine polynomial one-forms on their respective charts, with
derivative `H*Omega`.  Their difference on the overlap is a closed form
`phi(w)dw`: its `r` derivative vanishes.  Evaluating at `r=0` gives

    phi(w)=-sum h_ij*c^(i+1)*w^(2i-j)/(i+1).           (2)

The residue of (2) at zero is exactly (1).  A Laurent polynomial
one-form in `w` is a Laurent polynomial derivative precisely when its
`w^(-1)` coefficient vanishes.  If the residue vanishes, choose such a
primitive `psi(w)`.  Split `psi` into its nonnegative and negative powers:
the former extend to `V`, and the latter are polynomials in `y` and extend
to `U`. Subtract their differentials from the two primitives with the
appropriate signs; the corrected one-forms agree and give a global
primitive.

Conversely, if a global primitive exists, subtracting it from `alpha_U`
and `alpha_V` gives closed polynomial one-forms on each affine plane.
Each is polynomially exact (integrate successively in the two variables).
Their difference is exact on the overlap, which has zero residue.  This
proves both implications without importing a de Rham comparison theorem.

In particular, the form `r*Omega` is not exact, since

    L_c(r)=c^2/2 !=0.                                 (3)

For the actual root, `L_c(R)=c^2/2` as well: `L_c(x)=L_c(xy)=L_c(1)=0`.
For the triple-root coordinate,

    L_c(h(r))=(c^2/2)*h'(0), h in C[T].                (4)

The linear functional is not an `A_N`-module map.

## 3. Determinant-sensitive target moments and anti-descent

For every target polynomial `H0(S,T)` one has

    L_c(H0(P,Q))=0.                                   (5)

Indeed choose a polynomial antiderivative `B(S,T)` in the first variable,
so `partial_S B=H0`.  The global regular one-form

    kappa^(-1)*B(P,Q)dQ

has derivative `H0(P,Q)*Omega`. Apply section 2. This uses the constant
Jacobian and regularity on BOTH source charts.

Equation (3) therefore gives

    R notin C[P,Q].                                   (6)

Since `R` is an original polynomial and the established Keller
intersection theorem gives `C[x,y] intersect C(P,Q)=C[P,Q]`, it follows
more strongly that

    R notin C(P,Q).                                   (7)

These statements apply to squarefree and triple-root cubic models, and
indeed do not require a discriminant restriction beyond the displayed
source model and integrality.  They do not contradict
`C(R,P,Q)=C(x,y)`: the latter says that `R` generates the remaining
extension, whereas (7) says this extension is nontrivial.

This rules out using target membership of the actual effective root as an
unproved intermediate simplification.  It does not exclude the cubic
model, produce a target quotient, or settle the general `g*Delta>2` sector.

## 4. A one-variable presentation of the complete moment problem

Put `b=xy^2=c+rw`, and use the original source grading

    wt(x)=-2, wt(y)=1; wt(r)=1, wt(w)=-1, wt(b)=0.

For a regular `H` on `N`, let `H_[1]` be its weight-one component.  Source
polynomiality on `U` writes this component as `y*f(b)`.  Polynomiality on
`V` forces `f(c)=0`, so

    H_[1]=r*h(b), h in C[b].

Formula (1) becomes the finite polynomial integral

    L_c(H)=integral from 0 to c (c-b)*h(b) db.          (8)

Here an integral means evaluation of a polynomial antiderivative; no
ordering or positivity of the complex constant `c` is assumed.  In the
`(r,w)` coefficient expansion an equivalent expression is

    L_c(H)=-sum_(a>=1) H_(a,a-1)*(-1)^a*c^(a+1)/(a+1).

Thus (5) gives the complete two-generator moment system for weight-one
coefficients of all `P^i Q^j`.  The canonical two-form in `(r,b)` is

    Omega=(c-b)*dr wedge db/r^2.

Any attempt to obtain degree decrease from (5) must still use the actual
constant determinant and finite source bounds.  Equation (8) is not by
itself a composition theorem.

## 5. Exact hostile controls to stronger continuations

### 5.1 No Mathieu or localization inference

For `b=xy^2`, all `L_c(b^n)` vanish, but

    L_c(r*b^n)=c^(n+2)/((n+1)*(n+2)) !=0, n>=0.

Hence `ker L_c` is not a Mathieu subspace, even on `A_N`.  The same
obstruction persists for a monic positive-degree function `r^2+b`:
all its powers have zero moment, while multiplication by `r` retains
the displayed nonzero `b^n` contribution for every power.  In particular
target nullity cannot be multiplied by `r` or extended after rational
localization without a new theorem.

### 5.2 Two independent generators with the full moment nullity

Fix `p>=2`, and choose a polynomial `g(r)` whose nonzero exponents are
at least `p+2`.  Put

    u=rw=xy^2-c,
    a(r)=g'(r)/(p*r^(p-1)) in C[r],
    F=r^p+u, G=g(r)+a(r)*u.                            (9)

All displayed functions are original source polynomials and regular on
`N`.  If `g` is monic of degree `q`, their source rectangles are at most
`(p,3p),(q,3q)` and their leading x coefficients are `y^(3p),y^(3q)`.
Every grading weight of `F,G` is zero or at least two, so

    L_c(F^i*G^j)=0 for all i,j>=0.                     (10)

Direct differentiation in the ACTUAL field, using
`J_xy(r,b)=r^2/(c-b)`, gives

    J_xy(F,G)=r^2*a'(r),
    J_rw(F,G)=-r^2*a'(r)*w.                           (11)

When `a'!=0`, the two functions are algebraically independent and have
generic simple ramification on `w=0`.  They also have the primitive
actual-field attachment `C(r,F,G)=C(r,u)=C(x,y)` since `u=F-r^p`.

For example take `p=6`, `g=r^9+r^8`. The r-degree pair is `(6,9)` and
the ordinary source degree pair is `(24,36)`. The displayed r exponents
have gcd one, but

    J_xy(F,G)=(9/2)*r^4+(8/3)*r^3,

not a nonzero constant.  This is NOT a Keller pair or a counterexample.
It demonstrates that the full moments, source ring, source rectangles,
primitive field attachment and generic simple boundary ramification do
not alone force the desired quotient.  In the entire family (9), a
constant nonzero determinant would require `a'=kappa/r^2`, impossible
for polynomial `a`.  That elementary exclusion does not cover arbitrary
moving source coefficients.

## 6. Repair of the opposite-boundary residue order

This section assumes the TRIPLE-ROOT stratum, not a squarefree cubic.
The reviewed original-y trace in
`dc2-full-moment-boundary-transfer.md` remains

    Tr_(C(x,y)/C(P,y))(R^(p-1)*y^2*dQ)=kappa*dy/y.

Thus its nonzero residue at `y=0` is still supplied by at least one
missing place with `x=infinity,y=0`; original affine points have no pole
of the displayed differential.  The following correction concerns only
the order calculation after that valid trace identity.

At a residue-contributing place use a uniformizer `t`, and write

    R=t^r U(t), y=t^b V(t), b>0,
    Q=q_0+t^l W(t),

where `U,V,W` are power series units and `l!=0` is the leading
nonconstant Q order (negative for a pole, positive for a finite value).
Then

    R^(p-1)*y^2*dQ=t^(e-1)*Z(t)dt,
    e=(p-1)*r+2*b+l,
    Z(0)=l*U(0)^(p-1)*V(0)^2*W(0)!=0.

The residue is `[t^(-e)]Z(t)`.  Its nonvanishing therefore implies only

    (p-1)*r+2*b+l<=0.                                (12)

If `j=-e>=0` is the contributing unit-expansion index, the exact equality
is `(p-1)*r+2*b+l+j=0`.  The former displayed equality without `j`
silently omitted subleading unit terms.

An exact hostile control is

    p=3, y=t, R=t^(-1)+a, Q=R, a!=0,
    x=t^(-4)+a*t^(-3)+c*t^(-2).

It satisfies the literal source identity `R=xy^3-cy` and has

    R^2*y^2*dQ=(-t^(-2)-2*a*t^(-1)-a^2)dt,
    Res=-2*a!=0, e=-1.

This is not a Keller map or an actual counterexample fibre.  It refutes
the proposed order-only argument, not the valid source trace.

The two useful branch consequences survive exactly.  If `r>=0`, then
`l<=-(p-1)*r-2*b<0`, so Q is polar.  If Q is finite, write `r=-h<0`;
then

    0<l<=(p-1)*h-2*b,
    v(x)=-(h+3*b)<-3*b.

The latter equality follows from
`x=(R+c*y-d0)/y^3`, whose numerator has the same pole as R.  In
particular the polar-R, finite-Q branch remains allowed.  The local
relation does not classify the missing places or create a contradiction.

## Audit result and first remaining gap

Scoped audit: PASS for the elementary period test, the all-target
moments, the actual cubic target-field separation, and the hostile
controls.  This is a worker self-audit; independent controller review is
still required before any repository promotion.

No full-moment source-infinity divisor is identified with an affine
Kummer divisor.  No conductor or canonical-class strictness is inferred.
The opposite-boundary trace remains compatible with both finite-Q and
polar-Q branches. Section 6 repairs its leading-order inference and
preserves the valid trace and both branch consequences.

The next exact question is whether the complete monic finite source
coefficient bounds and `J_xy(P,Q)=kappa` force a polynomial subalgebra
factor or degree decrease inside the null algebra (5).  The all-moment
condition and target-field separation alone do not close that gap.
