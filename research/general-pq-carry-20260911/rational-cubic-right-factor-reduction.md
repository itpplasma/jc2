# Rational cubic right factors: a genuine degree reduction and an exact control

13 September 2026. **PROVED HERE at the stated actual-source hypotheses;
independently audited. Original unrestricted JC2 remains OPEN.**

In the actual cubic source model, a proper rational right factor either
contradicts original polynomial descent or produces a strictly smaller
polynomial Keller counterexample. Thus a globally minimal counterexample
has C(R,P,Q)=C(x,y). The proof retains all cubic multiplicities and does
not assert that R belongs to C(P,Q).

The exact proof candidate was frozen at max
`f32fb092ff8e965070f3c9d6c048cacd5014359c`, containing main
`8e6fc0f444b42b41894162538307e95d4ad0d89a`, SHA256
`93b333a33ff8201bd3ff39588ccc523216121cb604a1ca3e1534376f477049e2`.
Independent review gave PASS, including rational-generator descent,
all local ramification indices and the polynomial degree reduction;
review SHA256
`1b29d3dccba2ec91399ea1fa4a6531450c5a149517db0f89b81856c170d1d08d`.
The argument below includes the audit's explicit descent details and
requires no scratch artifact.

## Scope and packet

TERMINAL CLAIM: advance the actual active-gap-two family with
`a=alpha*g=1`, not a general rational or localized substitute for JC2.

ESTABLISHED INPUT: the reviewed model in
`active-gap-two-finite-source-model.md` and the cubic-slope conclusion in
`universal-left-face-slope-obstruction.md`.
Here `g=1, alpha=1, beta=3`; `P,Q` are original polynomials with
`J_xy(P,Q)=kappa != 0`, rectangles `(p,3p),(q,3q)`, and ordinary degrees
`4p,4q`. The polynomial approximate root is

    R=x*C(y)-c*y+d0,  C(y)=y^3+u*y+v,  c != 0.

The source model proves that on a generic fibre `R=r`, both original
polynomials are regular at `y=infinity`: they are integral over C[x,R],
and x=(r+c*y-d0)/C(y) is regular at this place. All roots of C and their
multiplicities are retained.

Minimality means the least ordinary degree sum among ALL genuine plane
Keller counterexamples, as in `unrestricted-minimal-source-front-end.md`.
Minimality within the cubic family would not suffice.

PROPOSED MECHANISM: classify a rational common right factor over C(r)
using the divisor of the exact Jacobian differential. In the triple-root
case a nontrivial factor produces an actual smaller polynomial Keller
pair, rather than merely a smaller function-field extension.

FALSIFIER TO A STRONGER CONTINUATION: polynomial maps with Jacobian w can
have a primitive critical parametrization of nondividing degrees with
gcd greater than one. Section 4 gives an exact such map. It does not
descend to the original polynomial plane.

NONCLAIMS: no universal classification of Jac=w maps; no production of
the quadratic factor; no assertion that R has a Keller mate; no claim
that a finite projection by itself gives a plane degree decrease.

## 1. Rational differential and all cubic multiplicity strata

Set k=C(r), L=k(y), and K=k(P,Q). The substitution

    x=(r+c*y-d0)/C(y)

is an equality in the original function field. Chain rule gives

    J_(r,y)(P,Q)=kappa/C(y).                         (1)

By rational Luroth, K=k(h) for a rational h, of degree m=[L:K]. Write
P=F(r,h), Q=G(r,h). The h_r terms cancel in the determinant, so the
nonzero rational differential

    eta=J_(r,h)(F,G) dh

pulls back to omega=kappa*dy/C(y). This statement can be checked over
an algebraic closure of k. For every point z and its ramification index
e_z under h,

    ord_z(omega)+1=e_z*(ord_(h(z))(eta)+1).          (2)

The divisor of omega has one zero of order 1 at infinity and poles at
the roots of C with their actual multiplicities. At every other point,
(2) forces e_z=1. At infinity e_z is 1 or 2.

If C has a triple root, its pole has order 3 and e_z is at most 2.
Riemann--Hurwitz gives 2m-2 <= 2, hence m<=2. If m=2, the only two
ramification points are that root and infinity, both with index 2.
Consequently K=k((y-a)^2)=k((y-a)^(-2)). This is equality of subfields,
not an unproved choice of a root cover. Depression of C forces a=0.

If C has one double and one simple root, (2) makes the double root
unramified and its image a pole of eta of order 2. Every other point
above the same image would give another pole of omega, whose order is
e+1>=2. No such second pole exists. Thus that fibre has degree one and
m=1.

If C has three simple roots and m>1, the following precise description
is forced. Every pole of eta is logarithmic, and all its inverse images
are the three roots of C. If eta has k0 poles, the ramification over
them is k0*m-3. There is at most one additional ramification contribution,
at infinity, denoted delta in {0,1}. Riemann--Hurwitz says

    (k0-2)*m=1-delta.

Thus delta=1 and k0=2; no bound m<=2 follows in this squarefree case.
Both pole values are k-rational, because each is the image of a constant
root of C. After a Mobius change over k placing them at zero and infinity,
the divisor of h is supported on the three constant roots. Hence
h=lambda(r)*h0(y) with h0 in C(y). Removing the factor lambda in k*
does not change k(h0). This proves constant-generator descent even
when the original rational factor depends on r.

In fact this last possibility contradicts the ORIGINAL Keller condition.
At a simple root a of C, let the zero or pole index of h0 be e. Write
z=y-a and r_a=d0-c*a. Locally,

    r-r_a=(C'(a)*x-c)*z+O(z^2),
    h0=k_a*z^e*(1+O(z)), k_a != 0,

after replacing h0 by its reciprocal if necessary. Since P,Q have poles
only over the two pole values of eta, they lie in k[h0,h0^(-1)]. Their
coefficients actually lie in C[r]: original substitution puts P,Q in
C(y)[r], while the finitely many powers of h0 are C-linearly independent.
A finite r-pole in any coefficient would produce a nonzero C-linear
combination as its highest polar coefficient, a contradiction.

Original polynomiality at y=a forces the coefficient of h0^(-j) to
vanish to order at least e*j at r=r_a. Indeed the least z-order among
the Laurent summands has a polynomial coefficient in C'(a)*x-c with
distinct powers for distinct pairs of Laurent order and r-order; it
cannot cancel identically unless each offending coefficient is zero.
It follows that both restrictions P(x,a),Q(x,a) are polynomials in
(C'(a)*x-c)^e. If e>1, both x-derivatives vanish at x=c/C'(a), contrary
to J_xy(P,Q)=kappa. All three indices therefore equal 1. Only infinity
could then ramify, with total contribution at most 1; Riemann--Hurwitz
forces m=1, a contradiction.

Thus a proper common right factor is possible only for the triple-root
stratum, and its degree is exactly two.

## 2. The quadratic case is a genuine strictly smaller Keller pair

Assume C=y^3 and m=2. Translate r by d0 so that

    r=x*y^3-c*y,   w=1/y,
    x=c*w^2+r*w^3.

The regularity at infinity furnished by the source model, together with
original polynomiality away from y=0, proves

    Ptilde(r,w), Qtilde(r,w) in C[r,w].

Their Jacobian is

    J_(r,w)(Ptilde,Qtilde)=-kappa*w.                 (3)

Section 1 proves K=C(r,w^2). Since a polynomial in r,w fixed by w -> -w
is even in w, there are actual polynomials Pbar,Qbar in C[r,h], h=w^2,
such that Ptilde=Pbar(r,h), Qtilde=Qbar(r,h). Equation (3) gives

    J_(r,h)(Pbar,Qbar)=-kappa/2 != 0.               (4)

The degree decrease is explicit. A source monomial x^i*y^j, with i<=p,
contributes after substitution only terms

    constant * r^A * w^(2*i-j+A), 0<=A<=i<=p.

If the w exponent is 2B>=0, then

    A+B=i+(3/2)*A-j/2 <= (5/2)*p.

Cancellation cannot create a new monomial, and odd terms disappear.
Thus deg(Pbar)<=floor(5p/2), and similarly deg(Qbar)<=floor(5q/2).
Their degree sum is strictly below 4(p+q).

Moreover this new Keller pair cannot be an automorphism: a polynomial
inverse would express h as a polynomial in Pbar,Qbar, which after the
original rational substitution would make h=1/y^2 a polynomial in the
original P,Q in C[x,y]. That is impossible. Hence (4) is a genuine
smaller plane Keller counterexample. Global ordinary-degree-sum minimality
therefore excludes the proper-right-factor case completely.

Conclusion: for an actual a=1 source pair minimizing ordinary degree sum
among all genuine polynomial Keller counterexamples,

    C(R,P,Q)=C(x,y).

This is a proved field identity with a genuine plane-reduction argument
behind its only exceptional case. It is not a new Keller mate for R.

## 3. Exact descent ring in the triple-root chart

The remaining primitive case must still consume original polynomiality.
It is not enough to retain equation (3). A useful exact description is

    A=C[r,w] intersect C[x,y],
    x=w^2*(c+r*w), y=1/w, r=x*y^3-c*y.

Give r weight 1 and w weight -1, and put t=r*w. A homogeneous component
of negative weight -h has the form w^h*phi(t). It belongs to A exactly
when phi(t) is divisible by (t+c)^ceil(h/2): after substitution it is
y^(-h)*phi(x*y^2-c). Nonnegative weight components belong to A
automatically. This is equivalent to the finite generator presentation

    A=C[r, r*w, w*(c+r*w), w^2*(c+r*w)].

This ring condition is retained as an exact input, not declared solved.

## 4. Laurent-coordinate degree-reduction obstruction

The tempting Laurent rewrite does not supply the missing descent. Put

    t=r*w,       x=(t+c)*w^2,

so `J_(t,w)(P,Q)=-kappa` whenever `J_(r,w)(P,Q)=-kappa*w`. For the source
corner coefficient `H_P(y)=[x^p]P` with degree `3p`, the coefficient of `t^p`
is

    a_P(w)=w^(2p)*H_P(w^(-1)),

of exact w-valuation `-p`. Every Laurent-ring automorphism with constant
Jacobian has the form

    U=mu*w^(1-epsilon)*t+f(w),
    V=lambda*w^epsilon,
    epsilon in {1,-1},  lambda*mu != 0.

For `epsilon=1`, the coefficient of `U^p` still has a pole of order `p` at
`V=0`, so the fixed source pair is not polynomial in `U,V`. For
`epsilon=-1`, that coefficient is

    mu^(-p)*H_P(V/lambda),

and likewise for `Q`; if both components are polynomial in `U,V`, their
ordinary degrees are at least `4p` and `4q`, respectively. Thus no Laurent
automorphism yields the needed strict degree loss.

Direct denominator clearing is also not a Keller reduction. For
`P,Q in C[r,w]` of r-degrees `p,q`, the polynomial candidates

    P_hat=w^p*P(t/w,w),   Q_hat=w^q*Q(t/w,w)

have `P_hat(t,0)=a*t^p` and `Q_hat(t,0)=b*t^q`, with `a*b != 0`; for
`p,q>=2`, `J_(t,w)(P_hat,Q_hat)(0,0)=0`. Finally, the constant-Jacobian
Laurent control `U=(t+c)w^2`, `V=kappa/w` shows that a constant determinant
does not force `w` into the polynomial target subalgebra. This route therefore
does not prove `R in C[P,Q]`, polynomial descent, or a degree reduction.

## 5. Exact primitive noncoprime critical-degree control

The following polynomial pair falsifies the suggested continuation that
every primitive map with Jacobian w must have dividing or coprime
critical degrees. Put

    S=w+r^2,
    U=S^2+r,
    V=-S^5/5+(2*U/3)*S^3+S^2/2-U^2*S.

The pair (U,S) is a polynomial automorphism with Jacobian 1 and

    w=S-(U-S^2)^2,   partial_S(V)|_U=w.

Therefore J_(r,w)(U,V)=w exactly. On the critical line w=0,

    U0=r^4+r,
    V0=-(8/15)*r^10-(4/3)*r^7-r^4/2.

The degrees (4,10) are nondividing and have gcd 2. The parametrization
is primitive even against rational common factors. Luroth gives a common
generator, and the unique pole of U0 permits choosing it polynomial by
placing its unique pole value at infinity. A proper common generator then
has degree dividing both 4 and 10, hence degree 2. A monic quadratic
right component for r^4+r would have
zero linear coefficient by comparing the cubic term, and could then
produce no linear term. Thus C(U0,V0)=C(r).

This is not an original Keller counterexample. The precise failure is
visible even on the original line x=0:

    U(-c*y,1/y)=c^4*y^4+(2*c^2-c)*y+y^(-2).

So it violates A-membership and original polynomial descent. Its
approximate-root scale still mimics the intended source: after the
substitution r=x*y^3-c*y,w=1/y, the leading term is x^4*y^12 and
U-r^4 has y-degree 5; hence the positive part of its fourth root is r.
This control prevents discarding the descent ideal on the grounds that
the transformed map already has the right critical and root behaviour.

`check_cubic_right_factor_controls.py` replays the predicted Jacobian,
critical restrictions, original descent failure, chart determinant and
3,765 monomial bounds for p=1,...,12. It also retains the squarefree
rational map h0=y^2*(y-3)/(y-1)^3 with dlog(h0)=6dy/[y*(y-1)*(y-3)]:
a degree-three right map satisfies the differential condition and is
excluded only by the original-descent argument. The written proof,
not this finite replay, establishes the universal reduction. The
independently written checker was frozen at SHA256
`cf43aa654b5e48b86deafdb0afebebeff8379c20e7b751f3093ad11d1d96c1bd`.

## 6. The constructed root has no polynomial slice

For every R=x*C(y)+B(y) with C nonconstant, no polynomial S satisfies
J(R,S)=kappa in C*. This includes every cubic root constructed above,
with every discriminant stratum and every value of B.

Suppose such an S exists and write S=sum_(j=0)^N s_j(y)*x^j. If N>0,
the coefficient of x^N in the constant Jacobian must vanish:

    C*s_N'-N*C'*s_N=0,
    (s_N/C^N)'=0.

The second equality is in C(y), so s_N=a_N*C^N for a_N in C. Subtract
a_N*R^N from S. Its Jacobian with R is unchanged and its x-degree
strictly decreases. Repeating finitely many times gives a polynomial
T(y) with C*T'=kappa. A nonconstant polynomial C cannot divide a nonzero
constant, a contradiction. The case N=0 is the same final step.

This proof was independently reconstructed after the cubic checkpoint;
the audit checked arbitrary B, repeated roots of C and N=0, and gave PASS.
It is a decisive obstruction to the polynomial-slice proposal in main
3f6ef9d, not a counterexample to JC2: the original components P,Q are
different polynomials. The exact source valuation and the field identity
C(R,P,Q)=C(x,y) still need a further argument to give a contradiction.

## Next genuine dependency

The field-factor lane has terminated positively: all proper factors are
eliminated, with an explicit smaller plane pair in the only exceptional
stratum. A further argument must now use the exact original descent
ring together with J=-kappa*w in the primitive case, or change object.
Constructing a polynomial slice for R is excluded by section 5.
The control forbids replacing this by a general assertion about the
degrees of the critical curve of a Jac=w map.

## 4. Laurent-coordinate degree-reduction obstruction (ported from max 4b00257)

The tempting Laurent rewrite does not supply the missing descent. Put

    t=r*w,       x=(t+c)*w^2,

so `J_(t,w)(P,Q)=-kappa` whenever `J_(r,w)(P,Q)=-kappa*w`. For the source
corner coefficient `H_P(y)=[x^p]P` with degree `3p`, the coefficient of `t^p`
is

    a_P(w)=w^(2p)*H_P(w^(-1)),

of exact w-valuation `-p`. Every Laurent-ring automorphism with constant
Jacobian has the form

    U=mu*w^(1-epsilon)*t+f(w),
    V=lambda*w^epsilon,
    epsilon in {1,-1},  lambda*mu != 0.

For `epsilon=1`, the coefficient of `U^p` still has a pole of order `p` at
`V=0`, so the fixed source pair is not polynomial in `U,V`. For
`epsilon=-1`, that coefficient is

    mu^(-p)*H_P(V/lambda),

and likewise for `Q`; if both components are polynomial in `U,V`, their
ordinary degrees are at least `4p` and `4q`, respectively. Thus no Laurent
automorphism yields the needed strict degree loss.

Direct denominator clearing is also not a Keller reduction. For
`P,Q in C[r,w]` of r-degrees `p,q`, the polynomial candidates

    P_hat=w^p*P(t/w,w),   Q_hat=w^q*Q(t/w,w)

have `P_hat(t,0)=a*t^p` and `Q_hat(t,0)=b*t^q`, with `a*b != 0`; for
`p,q>=2`, `J_(t,w)(P_hat,Q_hat)(0,0)=0`. Finally, the constant-Jacobian
Laurent control `U=(t+c)w^2`, `V=kappa/w` shows that a constant determinant
does not force `w` into the polynomial target subalgebra. This route therefore
does not prove `R in C[P,Q]`, polynomial descent, or a degree reduction.
