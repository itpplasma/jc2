# Unbounded sparse-component exclusion and native polynomial termination

Status: AUTHOR-PROOF; independent mathematical review pending.
Terminal verdict OPEN. No priority claim is made. The statements below have
no mate-degree bound. They exclude families inside RNS, not arbitrary U,V.

Prediction registered before the extension checker: all three cases of the
two-lower-monomial theorem below must be verified directly; their determinant
and pole-order signs must match native differentiation. A constant f and an
axis-free exponent provide automorphism controls and must remain allowed.

## 1. The fixed-P ray gives an all-parameter exact certificate

Put `a=ru>=2`, `b=rv>=2` and fix `P=x+x^a*y^b`. For arbitrary polynomial Q,
let c_t be its coefficient at `x^((a-1)t)*y^(bt+1)`. Native differentiation
at output `x^((a-1)t)*y^(bt)` gives

    e_0=c_0-kappa,
    e_t=(bt+1)c_t+(a+b(t-1))c_(t-1), t>=1.             (1)

No other Q coefficient contributes to these rows. For any finite support,
c_t=0 eventually. If J(P,Q)=kappa!=0, (1) starts at c_0=kappa and forces
every later c_t nonzero, a contradiction. This proves unrestricted no-mate
for this P, uniformly in a,b.

For the prescribed Q rectangle, `M=floor(s/r)` is the largest possible t;
the y-bound gives this value and the x-bound does not reduce it. With
c_(M+1)=0 define

    w_t=(-1)^t product_{j=0}^{t-1} (bj+1)/(a+bj), w_0=1.

Then the exact left-kernel identity is

    sum_{t=0}^{M+1} w_t e_t = -kappa.                 (2)

Every denominator is a nonzero positive integer. Together with
`kappa*kappa_inv-1=0`, this is an explicit unit-ideal certificate:

    1=-kappa_inv*sum w_t e_t-(kappa*kappa_inv-1).       (3)

The rows are full native Jacobian rows, not a mate ansatz. Beta and every
other Q coefficient are arbitrary. The JSON report records concrete exact
instances, each verified against a independently differentiated full Q.

## 2. Signed-homogeneous family, arbitrary polynomial along the ray

Let A,B be coprime positive integers, f a nonconstant polynomial, and
`P=x*f(z)`, `z=x^A*y^B`. There is no polynomial Q with J(P,Q)=kappa!=0.

Give x weight B and y weight -A. P is homogeneous of weight B, so J(P,-)
shifts weight by A. The constant source can only come from Q's weight -A
component. Every polynomial monomial of that weight has the form `y*z^t`,
t>=0: solve `B*i-A*j=-A` using coprimality. Therefore that component is
`y*g(z)` for a polynomial g, and its required equation is exactly

    f*g+z*(A*f'*g+B*f*g')=kappa.                      (4)

For m=deg f>=1 and n=deg g>=0, the top coefficient has nonzero multiplier
`1+A*m+B*n`. Its degree m+n is positive, a contradiction. g=0 cannot produce
kappa. A nonprimitive ray is reduced by absorbing its gcd into f; no kernel
term is removed. Constant f!=0 is excluded from the theorem and gives the
automorphism control P=c*x,Q=y/c.

## 3. Resonant-potential family: actual denominator removal

For arbitrary positive integers A,B and nonconstant f in C[z],

    P=x+f(z), z=x^A*y^B                               (5)

has no polynomial Keller mate. The proof uses actual native polynomiality,
not just exactness of a differential over a function field.

Suppose Q is a polynomial mate. For B>=2, project Q onto the character 1
of y -> zeta*y, zeta^B=1. The resulting polynomial Q_1 still has Jacobian
kappa with P: each summand zeta^-1 Q(x,zeta*y) has that same Jacobian. It
contains only powers y^(Bk+1). For B=1, replace Q by
`Q-Q(P-f(0),0)`; this legal target subtraction preserves its Jacobian and
makes it vanish at y=0. In both cases

    Q_1=y*A0(x,z), A0 in C[x,x^-1,z].                 (6)

Indeed each monomial x^i*y^(Bk+1) divided by y becomes x^(i-Ak)*z^k.
The character projection only constructs another polynomial mate; it is not
asserted to be an invertible target coordinate change.

Use p=P as a parameter and x=p-f(z). The ORIGINAL field is preserved, and
(6) gives `A0 in C[p,z,(p-f)^-1]`. Direct differentiation of the same mate gives

    B*z*(p-f)*partial_z A0
      +((p-f)+A*z*f')*A0 = kappa*(p-f).              (7)

Over K=C(p), every root alpha of p-f(z) is nonzero and simple: p is
transcendental, so it differs from f(0) and every critical value of f. If A0
had a pole of order k>0 there, the lowest term of (7) would have coefficient
`(B*k+A)*alpha*f'(alpha)` times its nonzero leading coefficient. This cannot
vanish. These are the only possible denominators in (6), so none survive.
The removal descends literally to `A0 in C[p,z]`: division by powers of p-f
in z has a nonzero CONSTANT leading coefficient, so absence of a remainder
over C(p) is absence of that same polynomial remainder over C[p].

Reduce (7) modulo p-f. It gives
`A*z*f'(z)*A0(f(z),z)=0`. Since f is nonconstant and C[z] is a domain,
`A0=(p-f)*C0` with C0 in C[p,z]. Thus the original polynomial mate Q_1 is
`x*y*C0(P,z)`. Its two first derivatives vanish at (0,0), contradicting its
nonzero constant Jacobian with P.

There is an independent highest-p termination version of the final step.
Substitution into (7) and cancellation of the nonzero polynomial p-f gives

    B*z*(p-f)*partial_z C0
      +((p-f)+(A-B)*z*f')*C0=kappa.                   (8)

If p^N c_N(z) is the highest nonzero p-row, its p^(N+1) equation is
`B*z*c_N'+c_N=0`. Every polynomial coefficient has multiplier B*j+1>0,
so c_N=0, a contradiction. Both closures require the produced denominator
removal. Dropping it would permit rational c_N and would invalidate the proof.

Guards: A,B>0 and f nonconstant. If A=0, P=x+f(y^B),Q=y is an automorphism.
If f is constant, P is affine. Neither control is excluded by the theorem.

## 4. A complete arbitrary-exponent two-lower-monomial theorem

Let a,b>=2. For any c in C and any nonnegative i,j in the rectangle
`[0,a] x [0,b]` except (a,b),

    P=x+x^a*y^b+c*x^i*y^j                            (9)

has no polynomial Keller mate. Constants can be removed. The coefficient of
x can be any nonzero scalar: divide by it and absorb the resulting nonzero
top scalar into the f or torus constants used below.

If c=0 use section 1. If j=0 and i>=2, set y=0 and take any root of
`1+c*i*x^(i-1)`; both derivatives of P vanish there. For i=1 the resulting
linear coefficient is either zero (a monomial with a critical point) or
nonzero (section 2 after scalar normalization). i=j=0 is a target translation.

Now c!=0,j>0. Set

    D=b*i-a*j, Delta=(a-1)*j-b*(i-1).

If D and Delta are nonzero, put

    X=x^(a-1)*y^b=j/D,
    Y=x^(i-1)*y^j=-b/(c*D).                           (10)

Both right sides are nonzero. The monomial map on (C*)^2 has determinant
Delta!=0 and is surjective (integer Smith normal form, or extraction of
nonzero complex roots). Hence (10) defines at least one actual finite point.
At that point

    P_x=1+a*X+c*i*Y=0,
    (y/x)*P_y=b*X+c*j*Y=0.

This is a critical point, so no polynomial mate can have constant nonzero
Jacobian. Negative exponent i-1=-1 is used only to describe a torus point;
P remains a polynomial and x,y are nonzero.

If Delta=0, both nonlinear terms lie on the same signed homogeneous ray
through the x monomial. With primitive positive A,B, (9) is exactly
`x*f(x^A*y^B)` with f nonconstant, excluded by section 2.
If D=0, put g=gcd(a,b), R=x^(a/g)*y^(b/g). The perturbation is a power
of R and (9) is `x+f(R)`, excluded by section 3. D and Delta can both vanish
only at the forbidden top corner. Thus every stratum is covered.

## 5. Consequence for a full RNS survivor and precise boundary

A component with zero linear part has a critical point at the origin. If U
has at most two nonconstant monomials, at least one must therefore be x or y;
source exchange, scalar normalization and section 4 exclude it. The same
argument applies to Q, since it too has a polynomial Keller mate. Thus any
RNS survivor must have **at least three nonconstant lower monomials in each
component**, after constant target translations.

This is an unbounded necessary support condition. It does not say that every
larger support reduces to (9), that two arbitrary mixed rows can be removed,
or that RNS is impossible. With several independent lower monomials, the
critical-point equations acquire additional terms; with a general P, the
single denominator p-f and character separation in (6)-(8) need not exist.
These are the next load-bearing gaps, not premises of this theorem.
