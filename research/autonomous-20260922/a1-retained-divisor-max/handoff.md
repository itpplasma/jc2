# Exact retained divisor; the conductor comparison does not close A1

22 September 2026. Astra Max continuation after the two Low checkpoints.
Writing base: `dd6f65e5a781ef523952dc18635db448064e4171`.
**OPEN producer; author mathematics and scoped exact controls only.**
No independent review, source exclusion, authoritative status change, or
novelty claim is made. In particular, the field-generation input below is
a classical Formanek-type consequence, not a new producer.

The attempted implication was that the reduced retained divisor, its
conductor, and the different on the actual cyclic chart contradict the
constant source Jacobian. The retained divisor can be determined exactly.
The proposed conductor-unit conclusion fails already for an explicit
all-orders formal Keller completion of a nodal retained line. A second
attempt at a ramification-ratio descent fails at a shared Laurent prefix.
Neither falsifier has the full polynomial W16 hypotheses.

## Fixed carrier and what the resultant actually says

Keep the original source and the **already degree-normalized** reviewed
W16 chart:

    R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S),
    Jac_(x,y)(P,Q)=kappa in C*,
    P,Q monic in y, of the fixed positive degrees d,N,
    x=u^(-q), y=u^(q+e)c-T(u), q,e>=1,
    A=P o theta, B=Q o theta in C[c,u].

No generic coordinate change is made after fixing this chart or the line
`x=0`. Monicity is the one supplied by the reviewed same-source frame;
one monic coordinate would suffice for the resultant argument.
Let `h0(a,b)` be the reduced irreducible equation of the image of `x=0`.

**Exact sharpening.** Up to a nonzero complex scalar, the primitive
irreducible relation of `u` over the literal target ring has leading
coefficient exactly `h0`, with exponent one.

Here is the argument, including the scope of the classical field input.
For any fixed `x=a0`, put `p(y)=P(a0,y)`, `r(y)=Q(a0,y)`. The constant
Jacobian implies that `p',r'` have no common zero. The polynomial
parametrization is finite onto its image because `p` is monic and
nonconstant. Factoring through the normalized image, a parametrization
of generic degree greater than one would factor through a polynomial
`h(y)` of degree greater than one. Indeed its normalization is a rational
curve with a single point at infinity, and the induced map from `A1`
is finite; choosing that infinity point as the pole gives the polynomial
`h`. The chain rule would make `h'` divide both `p'` and `r'`, impossible
in characteristic zero. Thus every such parametrization is birational.
The same argument over the algebraic closure of `C(x)` gives

    C(x,P,Q)=C(x,y), hence L=K(x).

Now form, with independent symbols `a,b,X,Y`,

    H(a,b,X)=Res_Y(P(X,Y)-a, Q(X,Y)-b).

Over `C(X)`, the birational parametrization makes this the implicit
equation with exponent one. Its coefficient of `b^d` is the nonzero
constant `(-1)^d`; it has no factor depending only on `X`. Gauss's lemma
therefore makes `H` irreducible in `C[a,b,X]`. Its specialization at
`X=0` is again the resultant of a finite birational parametrization, so

    H(a,b,0)=constant*h0(a,b).                         (1)

Write `mu=[L:K]`. As the irreducible relation of `x`, `H` has `X`-degree
`mu`. Since `x` is a source coordinate, adjoining `u` with `u^q=1/x`
has degree `q` over `L`. Also `L(u)=K(u)`, because `L=K(x)`. Consequently

    G(a,b,U)=U^(q*mu) H(a,b,U^(-q))                  (2)

is primitive and irreducible of `U`-degree `q*mu`, with leading
coefficient (1). There is no factor `U` to remove, and reversing the
coefficients preserves primitiveness. This identifies the generator of
the complete elimination ideal from the Low packet, not merely one
resultant containing an unknown extra factor.

The conclusion strengthens `h0 | lc_U(G)` to equality up to a unit. It
still supplies no monic relation: its coefficient is the equation of a
genuine retained curve. Increasing the number of equations cannot change
it. The identity Keller source `P=x+y^2,Q=y` already has
`H=X-a+b^2`, and reciprocal relation
`1+(b^2-a)U^q`; it fails W16 infinity polynomiality, as it must.

## First failed bridge: the retained conductor need not be a unit

On the same fixed source line write `p=P(0,y)`, `r=Q(0,y)`. Since
`gcd(p',r')=1`, differentiating `h0(p,r)=0` gives a polynomial `lambda`
such that

    h0_a(p,r)=lambda*r', h0_b(p,r)=-lambda*p'.

The source polynomial `h0(P,Q)` is divisible by `x`; write it as `xR0`.
Differentiating in `x` and using the full source Jacobian gives the exact
identity

    R0(0,y)=kappa*lambda(y).                           (3)

On the W16 chart the same polynomial is

    R0 o theta = u^q h0(A,B).                          (4)

Equation (4) is automatically polynomial and vanishes to order at least
`q` at `u=0`. It does not make `R0` or `lambda` a unit. Equations (3)--(4)
are retained first-order data, not an additional all-orders global
constraint on the interior source.

The cheapest all-orders falsifier of the proposed unit conclusion is
explicit. In `C[y][[x]]` use the binomial branch

    z=(1+3x)^(1/2), z(0)=1,
    P_form=y^2+(2/3)(z-1),
    Q_form=y^3+y*z.

Because `z_x=3/(2z)`, direct differentiation gives

    Jac_(x,y)(P_form,Q_form)=1                         (5)

as an exact formal identity, not only to a prescribed finite order.
The retained profile is `(y^2,y^3+y)`. Its implicit equation and the
factor in (3) are

    h0(a,b)=b^2-a(a+1)^2,
    lambda(y)=-(y^2+1).

In fact an exact calculation in `C(y,z)` gives

    h0(P_form,Q_form)
      =x[-y^2-2(2z+1)^2/(9(z+1))].                    (6)

The bracket is regular in the chosen formal ring and has restriction
`-(y^2+1)`. The two distinct retained points `y=i,-i` map to the node
`(-1,0)`. Thus an exact formal Keller coframe along the **entire**
retained line is compatible with this nonunit conductor.

This is not a polynomial Keller pair: `z` is not polynomial in `x`.
If it is instead treated as a source coordinate, the displayed two
polynomials have Jacobian `(2/3)z`, not a constant. No polynomial W16
pullbacks or actual missing prime are asserted for (5). The failed
implication is precisely the promotion of retained conductor/different
information, even with an all-orders local Keller completion, to a
global conductor-unit or injective-line theorem. The remaining global
polynomial condition cannot be omitted.

## Second failed bridge: a pole does not force a smaller different

A contemplated descent chose an actual missing prime with minimal
`e/q`. At a second valuation, one might try to infer from a pole of `c`
and a zero of `u` that this ratio must decrease, using the exact form

    q*kappa*u^(e-1) dc wedge du.

The implicit assumption is that the first residues of `c` and `u` are
independent. A shared Laurent prefix invalidates it. The birational
substitution, for positive integers `b,k`,

    u=v, c=v^(-b)+v^k t

has the exact differential identity

    u^(e-1) dc wedge du = v^(e+k-1) dt wedge dv.       (7)

Here `c` has a pole of order `b`, but the new different order corresponds
to `e_new=e+k`, not `e-b`. The original source expressions are still
literally

    x=v^(-q), y=v^(q+e-b)+v^(q+e+k)t-T(v).

No source or target polynomial has been changed. The term with the pole
is a function of `v` alone and drops out of the wedge. Thus a numerical
minimum of `e/q` gives no contradiction at this checkpoint. A new
argument would have to exclude this shared prefix using actual joint
polynomial regularity. Equation (7) does **not** assert that its second
valuation is an actual missing prime for an existing Keller pair.

## The existing joint controls also match both ends to finite order

This observation prevents repairing (3) by adding a fixed number of
retained normal derivatives to the already reviewed missing-boundary
jets. Use the unchanged `frontier-max` family, with its actual smooth
partial normalizer and its original source coordinates `(s,t)`:

    k=1+s^2 t, v(k)=k^2(k-1), alpha=-4/27,
    p(k)=k(3k-2),
    S_m(k)=(3k+1)/4 * sum_(j=0)^(m-1)(v(k)/alpha)^j,
    q_m(k)=(k-1)S_m(k),
    P=s*p(k), Q=t*S_m(k).

The reviewed full source determinant is

    J_source=1-(m+1)(v(k)/alpha)^m.

Consequently, on the retained line and the selected infinity chart,
simultaneously,

    P(0,t)=0, Q(0,t)=t,
    J_source=1 mod s^(2m),
    J_chart/u=1 mod u^(2m).                            (8)

The first equality uses `S_m(1)=1`, and the second uses
`v(1+s^2t)=(1+s^2t)^2 s^2t`. Both errors have exact indicated order as
polynomials in the respective transverse variable. All target moments
still vanish by the unchanged reviewed proof.

For `m>=2`, even every `s=a0` line is an immersed birational
parametrization. For nonzero `a0`, it suffices to check `(p,q_m)`:
`p'=6k-2` has its only zero at `1/3`, while differentiating the reviewed
identity `p^2q_m=f_m(v)` gives

    q_m'(1/3)=-3[1-(m+1)/2^m] != 0.

Since `p` is quadratic, the nonzero derivative of `q_m` at its reflection
centre also shows that `q_m` is not in `C[p]`; hence `C(p,q_m)=C(k)`.
At `a0=0` the restriction is already `(0,t)`. In particular this family
has `C(P,Q,s)=C(s,t)` for `m>=2`.

**Do not merge this control with the monic resultant frame above.**
For fixed `x=s`, its fibre degrees drop at `s=0`, and neither required
leading coefficient is constant. Extra primes of its finite normalizer
may have `s=0`. Its retained restriction and the two jets in (8) are
on this unchanged chart, not on a later generic coordinate frame.
Indeed direct elimination with

    Res_k(p(k)-a U, U^2 q_m(k)-b)

gives leading coefficients `-6561*a^5/256` for `m=2` and
`4782969*a^8/4096` for `m=3`, of `U`-degrees nine and twelve respectively.
Thus this control must not be advertised as also realizing the reduced
`h0` coefficient of (1). A generic frame can restore monicity but does
not preserve the particular retained-line data (8).

## Evidence, stop, and surviving consumer

`check.py` directly differentiates the formal algebraic example, tests
(6) after clearing its stated denominators, and checks the shared-prefix
Jacobian. Independently of the closed formulas, it differentiates the
original source and chart polynomials for `m=2,3,5` and computes the two
displayed resultants. It also checks the elementary monic Keller source.
It ran with the infrastructure Python/SymPy and exited zero. These are
exact scoped controls; finite runs do not prove all-parameter assertions
or the classical field-generation argument.

The C3 control was recalibrated by direct differentiation: its Jacobian
is `-2` and its displayed cubic and derivative identities vanish. No
new plane-specific contradiction is obtained. The two-dimensional
content of (1) is the plane-curve parametrization/resultant argument;
the conductor and different identities alone do not supply inversion
in any dimension.

FIRST FAILED BRIDGE: (3)--(4), even strengthened by local all-orders
Jacobian information, do not force `lambda` to be a unit. The explicit
formal pair (5)--(6) refutes that inference. The independent ratio
descent fails at (7). No replacement global producer was obtained.

SURVIVING CONDITIONAL SUFFIX: any actual monic relation for `u` over
the literal `C[A,B]` still feeds the reviewed retained-reciprocal
normality contradiction. The exact coefficient in (1) remains the
divisor which such a proof must contradict.

NON-CLAIMS: no full-hypothesis counterexample, no source class excluded,
no lawful infinite descent, no monic relation, and no inverse identity.
There is no proposed next step within these failed conductor or ratio
mechanisms. A further attack needs genuinely global polynomial
information beyond them; further elimination matrices, finite jets,
or ordinary target-degree descent do not address the missing step.

Frozen source SHA-256 values:

    a1-subresultant-unit-low/handoff.md
      985541845adc6e486d6c7ec022f082d5b027acbac741c7e1e74f014947e88ac7
    a1-approximate-root-descent-low/result.md
      ebffe512d38ab38cbb965811d100d8533f671f24173a8c99e98af49ec3096bc4
    W16-DEGREE-COVERAGE/02-result.md
      a299f68525a4040b600017768e811ad942c99e9161bc4b374ecf77b94cf5426d
    W16-DEGREE-COVERAGE/review-luna-20260922/review.md
      57e92fecc1c7bd5befe424cd92933c05cfa4109594daa2b5d2da1bb89dd151a7
    singular-chart/review-luna/review.md
      47f7cad698f8624ea6aaac36a771c5a85c89bab709a188e052a8819d88516a27
    research/a1-20260922/frontier-max/proof.md
      4b825d72d9144b3ac3ef0bf9496d0ed1fe551e4d5fc6f9575cd29df716dea605
    research/a1-20260922/frontier-max/review-luna-20260922/review.md
      c694a9d975f3305e76bfb94c03cc1e7a17458150b7e0d3b87d3dbbb6d0b6301f
    docs/control-normalization.md
      6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5
