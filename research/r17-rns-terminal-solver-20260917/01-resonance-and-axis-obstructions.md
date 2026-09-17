# Full native rows, resonance, and the first failed closing mechanisms

Status: AUTHOR-PROOF / explicit negative controls, independent review pending.
Terminal verdict OPEN. This uses the integrated RNS problem directly.

## A. Southwest initialization and axis propagation

After constant target translations, write the linear terms as
`U=a10*x+a01*y+...`, `V=b10*x+b01*y+...`. Since `ru,rv>=2`,
the Hamiltonian term cannot contribute to the constant row. Hence

    a10*b01-a01*b10=kappa != 0.                       (1)

In particular neither component can have zero linear part. This does not force
any individual coefficient to be nonzero; both choices of nonzero pivot must
be retained. An arbitrary linear target change could spoil the prescribed
top degrees and is not silently performed.

Write `U=sum x^i U_i(y)`, `V=sum x^j V_j(y)`. For `0<=n<ru-1`, the exact
coefficient equation is

    (n+1)(U_(n+1)*V_0'-U_0'*V_(n+1))
      = kappa*[n=0]
        -sum_{i=1}^n (i U_i V_(n+1-i)'-(n+1-i)U_i' V_(n+1-i)).     (2)

At n=0, `gcd(U_0',V_0')=1` follows. Thus, without the y-degree restrictions,
every subsequent equation is a surjective Bezout problem, with kernel
`(U_0'*T,V_0'*T)`, T an arbitrary polynomial. It is not a uniquely forced
southwest-to-northeast recurrence. The symmetric statement holds on y=0.

There is a sharper finite-degree diagnosis. If `deg U_0=A=rv` and
`deg V_0=B=sv`, with coprime derivatives, the map

    C[y]_(<=A) x C[y]_(<=B) -> C[y]_(<=A+B-1),
    (X,Y) -> V_0' X-U_0' Y

is surjective even with these bounds. Its kernel is exactly
`(U_0' T,V_0' T)` with `deg T<=1`: dimension two. The domain has dimension
A+B+2 and the target A+B, so rank-nullity proves surjectivity. Every right
side in (2) obeys the target bound. Consequently a single axis strip can be
completed recursively within the y-caps, retaining two scalar parameters per
step, until the x-support endpoint is reached. This is an unbounded negative
result for a proof relying only on that strip. It does not assert that the
other axis or the northern/eastern rows can also be completed.

The checker constructs exact examples with `U_0=y^A`, `V_0=y+y^B`. Then
`V_0'=1+B*y^(B-1)` is 1 modulo `U_0'=A*y^(A-1)`, and Euclidean division
constructs each step explicitly. Independent native differentiation verifies
the requested strip. Degree-drop and noncoprime derivative strata are not
covered by this full-degree surjectivity assertion.

## B/C. Resonance and extreme support

Put `E=u*y*d/dy-v*x*d/dx`, `delta=v-u`, and `g=gcd(u,v)`.
The exact grading rule is

    J(U_lambda,V_mu) has E-weight lambda+mu+delta.      (3)

It is not lambda+mu. The Hamiltonian term is
`x^(ru-1)*y^(rv-1)*E(W)`. Its kernel consists of every polynomial in
`T=x^(u/g)*y^(v/g)`, not merely powers of H. With absent coefficients zero,
the complete native row is equation (2) in the working packet.

Let pi_0 project a polynomial onto its E-weight-zero monomials. RNS forces
the polynomial identity

    pi_0(E(U)*V) = sum_lambda lambda*U_lambda*V_(-lambda) = 0.     (4)

Proof: at output `(tu/g-1,tv/g-1)`, the linear term vanishes. For a producing
pair `(i,j)+(k,l)=(tu/g,tv/g)`,

    i*l-j*k = -(t/g)*(u*j-v*i).

Thus that Jacobian coefficient is `-(t/g)` times the coefficient of T^t in
pi_0(E(U)*V). For t>=1 it must vanish, since u!=v prevents this output from
being the constant monomial. At t=0 the projected product is already zero.
All t are accounted for by finite support. This proves (4), including
nonprimitive u,v. It is an explicit nonlinear cokernel identity beyond the
monomial divisibility test, but it is not yet a contradiction.

For a support functional with unique extreme monomials A of U and B of V,
their bracket has a unique extreme producer if det(A,B)!=0. It must either
lie in the Hamiltonian support and match its prescribed coefficient, or
contradict RNS. If det(A,B)=0 its contribution is zero and the next layer
must be examined. If an exposed face contains several monomials, uniqueness
has not been proved and no pair is discarded. Neither operation currently
gives a universal strictly decreasing complexity on all degenerate faces.

## D/E. The exact cokernel is insufficient without the prescribed W

The vector-space image of `L=x^(ru-1)*y^(rv-1)*E` has basis precisely

    x^a*y^b with a>=ru-1, b>=rv-1,
    u*(b+1)-v*(a+1) != 0.                            (5)

Its complement consists of the two low strips and the resonant diagonal.
This is a linear cokernel, not in general a quotient by an ideal. Equation
(4) accounts for the resonant part; the axis equations account for the strips.

For EVERY allowed u,v,r,s, take U=x,V=y,kappa=1 and beta=1. Then J(U,V)=1,
so all the image conditions, both complete axis congruences for that mixed
bracket, and (4) pass. Nevertheless the full native defect is

    J(H^r+x,H^s+y)-1
      = r*u*x^(ru-1)*y^(rv)+s*v*x^(su)*y^(sv-1) != 0. (6)

Both signs are positive. The first checker attempt had an incorrect expected
minus sign on the second term; independent differentiation rejected it. The
compiler itself agreed with every direct coefficient. The expectation was
repaired before any successful evidence was recorded.

Thus no contradiction can follow from these cokernel conditions alone. The
next obstruction must enforce `W=rV-beta*s*H^(s-r)U` simultaneously. The
fixed-P ray certificate in note 02 does exactly that for its stated family.

## F. The U2 bridge remains an explicit missing implication

U2 continuation Theorem BP requires the literal original shape
`S=y L(xy)`, `L(0)!=0`, with every other negative row divisible by its
prescribed power of L and only one designated unsaturated row. None of
(1)-(5) proves these divisibilities. The repeated-root control in U2 note 04
also prevents replacing multiple tied rows by a simple-root binomial.
This run therefore does not invoke BP on arbitrary rectangular survivors.
The native denominator argument in note 02 supplies a restricted, explicit
highest-parameter termination mechanism; extension to several independent
mixed rows is still required.
