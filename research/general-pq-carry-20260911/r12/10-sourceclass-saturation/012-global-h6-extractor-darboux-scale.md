# The H6 source extractor is a global polynomial Darboux mate at the strict smaller scale

Date: 2026-09-16.
Branch: `worker/r12-10-sourceclass-saturation-20260916`.
Status: **AUTHOR PROOF; independent review pending.**
Universal A-DESC, H9, H10 and JC2 remain OPEN after this note.

This note composes the literal H6 source equation with the exact deck arithmetic
proved on the R12-07 lane.  The new point is that the smaller arithmetic scale
is represented by an **actual original-plane polynomial**, not merely by the
degree of a radial residual.  The H6 ODE becomes a global Darboux-Jacobian
identity for that polynomial.  What is still missing is a theorem that this
Darboux mate is a legal next complete marked Keller state.

## 1. Descending both H6 polynomials to the original plane

Use the actual translated H6 chart

    X=x-c=u*t^rho,
    Y=y=t^(-h),
    rho>h>=1, gcd(rho,h)=1.                           (1)

Put

    v=X^h Y^rho=u^h.                                   (2)

Write the common face and its source extractor as

    M(u)=u^r F(u^h),
    S(u)=u f(u^h).                                     (3)

The first form is the standard H6 factorization.  The second follows from the
exact deck character `S(zeta u)=zeta S(u)` for `zeta^h=1`; for `h=1` it simply
means that `S` is divisible by `u`, which follows from `rad(M)|S`.

Let

    W=rho*r-h*s.                                       (4)

Define two original-plane polynomials

    A(X,Y)=X^r Y^s F(v),
    B(X,Y)=X Y f(v).                                   (5)

Then, literally under (1),

    M(u)t^W=A(X,Y),
    S(u)t^(rho-h)=B(X,Y).                              (6)

Indeed `X^rY^s=u^r t^(rho*r-h*s)=u^r t^W`, while `v=u^h`;
and `XY=u t^(rho-h)`.  Thus neither A nor B is a formal root, a chosen sheet,
or a completion-only object.  Both are polynomials in the original source
coordinates.

## 2. The H6 ODE is exactly a Darboux-Jacobian identity

The H6 sourced extractor satisfies

    W S'-(rho-h)(M'/M)S=C,       C!=0.                 (7)

Write derivatives of (5) logarithmically.  Since

    X*v_X=h*v,      Y*v_Y=rho*v,

one gets

    A_X=(A/X)(r+h v F'/F),
    A_Y=(A/Y)(s+rho v F'/F),                            (8)

    B_X=(B/X)(1+h v f'/f),
    B_Y=(B/Y)(1+rho v f'/f).                           (9)

The cross terms cancel in the determinant, giving

    J(A,B)
      =A[(r-s)f+W v f'-(rho-h)v(F'/F)f].              (10)

On the other hand, substituting (3) in (7) gives

    C
      =h[(r-s)f+W v f'-(rho-h)v(F'/F)f].              (11)

Therefore

**Theorem 19 (global extractor identity).**

    J_(X,Y)(A,B)=(C/h) A.                              (12)

This is a polynomial identity in the original plane.  Equivalently, on the
open set `A!=0`,

    J(log A,B)=C/h.                                    (13)

So B is a polynomial Darboux mate for the old common face: the Hamiltonian
vector field of B scales A by a nonzero constant.

No reduction, root selection, fraction field of coefficients or generic
coefficient stratum is used to derive (12).

## 3. The source forces the lowest monomial of B

The H6 theorem gives `rad(M)|S`, hence `ord_0 S>=1`.  Let `a=ord_0 S`.
At the toric root, the coefficient of the lowest power in (7) is proportional
to

    W*a-(rho-h)r.                                      (14)

The H6 sign identity gives

    0<(rho-h)r<W.                                      (15)

If `a>1`, the left side of (7) starts in positive degree unless (14) vanishes;
but (15) makes `(rho-h)r/W` lie strictly between zero and one, so no positive
integer `a` makes it vanish.  Therefore the nonzero constant right side is
impossible for `a>1`.  Hence

    ord_0 S=1,
    f(0)!=0.                                           (16)

Thus B has the nonzero lowest monomial `X Y`.

Moreover `rad(M)|S` says that every distinct nonzero factor of `F(u^h)` also
divides `f(u^h)`.  After (2), every irreducible factor of the old face A also
divides B; the X factor is present by (16), and when `s>0` the Y factor is
present as well.  Consequently

    rad(A) | B.                                        (17)

When `s=0`, B simply has an additional harmless Y factor.

Equations (12),(17) make the smaller object genuinely global, but they do not
make B a polynomial coordinate.  For example identities of the form
`J(X^r,XY)=r X^r` show that a Darboux mate can have reducible fibres; no
coordinate theorem is inferred from (12).

## 4. Its endpoint is exactly the strict smaller H6 scale

Use the exact arithmetic of R12-07.  Let

    U=alpha*d_T,
    V=beta*d_T,
    W=d_T*w0,
    gcd(alpha,beta)=1,                                  (18)

and write

    deg S=1+h*q=alpha*g,                               (19)

where

    beta-alpha=w0*q,
    rho=h+g*w0,
    0<g<d_T.                                           (20)

Since `deg f=q`, the highest monomial of B in (5) has exponent

    (1+h q, 1+rho q).                                  (21)

The first component is `alpha*g` by (19).  For the second,

    beta*g
      =alpha*g+q*g*w0
      =(1+h q)+q(rho-h)
      =1+rho q.                                        (22)

Therefore

**Theorem 20 (global strict-scale face).** The actual source polynomial B is
supported on the primitive line segment from `(1,1)` to

    (alpha*g, beta*g),                                 (23)

and its top endpoint is exactly the old primitive endpoint `(alpha,beta)` at
the strict smaller integer scale

    0<g<d_T.                                           (24)

Every monomial `X^(1+h j)Y^(1+rho j)` of B has

    rho*i-h*j=rho-h,                                   (25)

so this is a genuine original-plane weighted face polynomial, not just a
numerical degree match.

This strengthens the R12-07 arithmetic statement `deg S=alpha*g`: the same
object has the correct **two-dimensional endpoint**, deck descent and an exact
global Jacobian identity.

## 5. Relation to the binomial defect and the next-state problem

The H9/H10 source-defect calculations identify the first sourced residual of
`Q^m-Lambda P^n` with the same extractor S (up to units and powers of the old
common factor).  Theorems 19-20 therefore show that the first sourced defect
already contains a global polynomial at the strict smaller primitive scale.

What is not yet proved is the state-realization implication

    global Darboux mate B at scale g
        => legal next complete marked Keller/H6 state at scale g.    (26)

To justify (26) one must exhibit a transformation/rechart of the **same**
polynomial Keller pair for which B becomes the relevant common face while:

- the constant Jacobian source is retained exactly;
- both endpoint/source inverse graphs are transported;
- coefficient-zero and repeated-root strata are retained;
- no nonlinear target operation changes the Jacobian by a nonconstant factor;
- the old scale `d_T` cannot be regenerated before a separately decreasing key
  coordinate drops.

The tempting map `(P,Q)->(P,Q^m-Lambda P^n)` is not legal: its Jacobian carries
the factor `m Q^(m-1)`.  Theorems 19-20 therefore do **not** hide (26) behind
the defect polynomial.

What they do supply is a much sharper input for that final theorem: the
candidate next face is explicit, polynomial, deck-descended, source-linked by
(12), radical-linked by (17), and has exactly the strict endpoint (23).

If a future state-realization theorem establishes (26), the integer `d_T`
strictly decreases.  Together with the R12-07 legal key-degree moves and the
low-scale base theorem, that would give a genuinely well-founded A-DESC route.
Until (26) is proved, universal H9/H10/JC2 remain open.
