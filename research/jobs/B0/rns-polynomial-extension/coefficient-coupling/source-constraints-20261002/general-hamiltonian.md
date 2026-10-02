# General coupled-gap Hamiltonian and primitive-root source constraint

MODE / RESULT: DISCOVER -> exact uniform coefficient classification and
source narrowing for primitive Hamiltonian; no terminal JC2 claim.
2 October 2026. Controller alone owns integration and promotion.

## Frozen source and quantifiers

Base HEAD: 065cb2dc10d97ac64b7f9104847d14a547de97df.
Observed tracked binary-diff SHA256:
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
No repository edits, commits, pushes, protected-host or cluster access.
Read inputs:
- mathematical-contract.md SHA256
  9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5.
- committed two-infinity-gap.md SHA256
  ef3e8842dc56f4fa86f1ac02497413e3a9dc2093ff262fba4bf76d1a6f52e522.

One arbitrary ACTUAL polynomial Keller pair in S=C[x,y], R=C[P,Q],
K=Frac(R), L=Frac(S), with

    d=r*g, e=s*g, 1<r<s, gcd(r,s)=1, g>=1,
    p>q>=2, gcd(p,q)=1, M=x^p*y^q, D=p+q>=5,
    P_top=M^d, Q_top=beta*M^e, beta*kappa!=0,
    J(P,Q)=kappa.

Use its reviewed strict rectangles and common-source coupled gap:

    X=1/x, Y=1/y, B=C[[X,Y]][X^-1,Y^-1],
    P=M^d*f, f in 1+XY*C[X,Y],
    rho=M*f^(1/d) in B,
    Phi(T)=sum_(j=1-d)^e c_j*T^j, c_e=beta,
    delta=Phi(rho)-Q=C*xy*M^-d*h,
    C=-kappa/[d*(p-q)], h in 1+XY*C[[X,Y]].        (1)

The formal root is only a coefficient carrier; no rho membership in L or
series evaluation on a missing branch is used. Every operation below
retains this same P,Q source. No new generic marked center is asserted.

## 1. Exact Hamiltonian identity for arbitrary d,e,g

Set lambda=(d+e)*kappa and use the actual polynomial field

    E=(d*P*Q_y-e*Q*P_y)*partial_x
       -(d*P*Q_x-e*Q*P_x)*partial_y.

Direct differentiation gives div E=lambda, EP=d*kappa*P,
EQ=e*kappa*Q. Thus a polynomial H exists, unique up to a constant, with

    E=X_H+lambda*x*partial_x,
    H_x=d*P*Q_x-e*Q*P_x,
    H_y=d*P*Q_y-e*Q*P_y-lambda*x.

Here X_H=H_y*partial_x-H_x*partial_y. Define the genuine polynomial

    F(T)=sum_(j<e) [d*(j-e)*c_j/(d+j)]*T^(d+j).    (2)

All denominators d+j are positive integers. Substitution of Q=Phi(rho)-delta
and P=rho^d gives the exact identity in B:

    d(H-F(rho))=-d*P*d(delta)+e*delta*dP-lambda*x*dy. (3)

In this display the isolated d preceding a function means its exterior
differential; d multiplying P means the fixed integer. To remove this
notational overlap, the coefficient formula is explicitly

    (H-F(rho))_x=-d*P*delta_x+e*delta*P_x,
    (H-F(rho))_y=-d*P*delta_y+e*delta*P_y-lambda*x.

Using (1), their leading terms are respectively b*y and b*x, where

    b=C*d*[(d+e)*p-1]
     =-kappa*[(d+e)*p-1]/(p-q).                   (4)

The y coefficient agrees because C*d*(d+e)*(p-q)=-lambda.
All x-derivative corrections lie in X*C[[X,Y]], and all y-derivative
corrections lie in Y*C[[X,Y]], since both f,h belong to 1+XY*C[[X,Y]].
Therefore Tform=H-F(rho)-bxy has Tform_x in X*C[[X,Y]] and
Tform_y in Y*C[[X,Y]]. If a Laurent monomial X^iY^j has i!=0, its
x derivative forces i>=0,j>=0; if i=0,j!=0 its y derivative does so.
Only the constant is invisible. Hence

    H-F(rho)=bxy+c_*+tau,
    tau in (X,Y)*C[[X,Y]].                        (5)

No logarithmic primitive is introduced: Tform already exists in B.

## 2. Exact coefficient classification of the Hamiltonian top

F is not zero. Otherwise polynomiality in (5) gives H=bxy+c_*, and

    E=L0=eta_x*x*partial_x+eta_y*y*partial_y,
    eta_x/kappa=[1-(d+e)*q]/(p-q)<0,
    eta_y/kappa=[(d+e)*p-1]/(p-q)>d+e.             (6)

At the source origin E=0; EP/EQ force P(0)=Q(0)=0. Their independent
differentials are eigen-covectors of the linearization of E with eigenvalues
d*kappa,e*kappa. These positive rational multiples of kappa cannot be the
opposite-sign rational multiples in (6), a contradiction.

Let j_* be the largest j<e for which c_j!=0 and N=d+j_*.
Then 1<=N<=d+e-1, and

    H_top=[d*(j_*-e)*c_(j_*)/(d+j_*)]*M^N,
    deg H=N*D.                                   (7)

Indeed the binomial unit gives a unique corner M^N; lower F powers have
smaller ordinary degree, bxy has degree2<D, and tau has degree<=-1.
Because gcd(p,q)=1, M is not a proper polynomial power. Consequently

    H_top=a*M, a!=0
      IFF Phi(T)=beta*T^e+c*T^(1-d), c!=0,
    a=-d*(d+e-1)*c.                              (8)

This is an equivalence for each actual source, not an assertion that every
source has primitive Hamiltonian. For N>1, (5) does not extract rho itself.

## 3. A uniform zero coefficient before the primitive specialization

There is a source restriction even for N>1. The exact formal eigen-equation
E(rho)=kappa*rho and (5) give

    (L0-kappa)rho=-X_tau(rho),                    (8a)

because X_(F(rho))(rho)=0. Since deg tau<=-1 and deg rho=D, the right
side has ordinary degree at most D-3. The only possible rho correction
of degree D-2 is gamma*x^(p-1)*y^(q-1), with gamma=[XY]f/d. This monomial
has L0 weight (1-d-e)*kappa, so its (L0-kappa) multiplier is
-(d+e)*kappa!=0. Hence gamma=0. In particular, for EVERY source in (1),

    [x^(dp-1)y^(dq-1)]P=0,
    [x^(ep-1)y^(eq-1)]Q=0.                       (8b)

For Q, lower Phi powers differ in ordinary degree by at least D>2, and
delta has negative ordinary degree, so only beta*rho^e could contribute.
The polynomial part of rho therefore has no terms of degree D-1 or D-2.
This is a consequence of a polynomial Hamiltonian/no logarithmic primitive,
not merely the highest Jacobian row, which only couples the two coefficients.

## 4. Uniform primitive-H approximate root and forced source correction

Assume the equivalent primitive conditions (8). Equation (5) now supplies
an ACTUAL polynomial

    W=(H-bxy-c_*)/a,
    rho-W=epsilon=-tau/a in (X,Y)*C[[X,Y]],
    W_top=M, deg W=D.                            (9)

W has the strict rectangle p,q: no other term has x degree p or y degree q.
No coordinate status or replacement of P,Q by W is claimed. Rewriting E,

    E=a*X_W+L0,
    eta_x*p+eta_y*q=kappa,
    C0=EW-kappa*W=(L0-kappa)W in S.               (10)

Here L0 uses (6). W MUST contain a monomial of ordinary degree1 or2.
If it did not, X_W vanishes at the origin and its linearization there is
zero, so E(0)=0 and lin E(0)=L0. The same eigen-covector contradiction
used above would apply to dP(0),dQ(0).

None of the degree1/2 monomials has L0 weight kappa: eta_x/kappa<0,
eta_y/kappa>d+e>=5, and (eta_x+eta_y)/kappa=d+e. Thus such a W term
survives in C0. In particular

    C0!=0, deg C0>=1.                            (11)

Put A=P-W^d, an actual polynomial. A!=0 because a nonconstant perfect
power P=W^d cannot have a nonzero constant Jacobian mate. Write m=deg A.
Since epsilon has negative ordinary degree, the binomial expansion gives

    deg epsilon=m-(d-1)*D<=-1,
    m<=(d-1)*D-1,
    deg_x A<=(d-1)*p, deg_y A<=(d-1)*q.           (12)

E(rho)=kappa*rho in the formal carrier, and therefore

    C0=kappa*epsilon-E(epsilon),
    deg C0<=m-(d-2)*D-2.                         (13)

This uses deg E=D-1. Together with (11) it yields the NEW uniform bound

    (d-2)*D+3<=m<=(d-1)*D-1.                     (14)

The complete actual polynomial remainder equation is

    EA=d*kappa*A-d*W^(d-1)*C0.                   (15)

No multiple of D lies in the interval (14). Therefore X_M(A_top)!=0:
the homogeneous polynomial kernel of X_M is C[M], by its monomial equation
q*i-p*j=0. Comparing the leading terms in (15) proves the stronger exact
conclusions, with l=deg C0,

    l=m-(d-2)*D-2, 1<=l<=D-3,
    a*X_M(A_top)=-d*M^(d-1)*(C0)_top,
    x^((d-2)*p+1)*y^((d-2)*q+1) divides A_top.    (16)

The divisibility is termwise: X_M maps x^i*y^j to
(q*i-p*j)x^(p+i-1)y^(q+j-1), and no term in A_top has q*i-p*j=0.

## 5. A further necessary diagonal-weight obstruction

Let omega=(L0/kappa) be the rational monomial-weight functional, so
omega(x)=eta_x/kappa<0, omega(y)=eta_y/kappa>t=d+e, and omega(M)=1.
In the primitive class the actual W MUST satisfy

    max omega(support W)>=t.                     (17)

If the maximum were <t, each monomial Hamiltonian term of a*X_W would
strictly decrease omega weight: its shift is omega(w)-t. The top omega
parts of EP=d*kappa*P and EQ=e*kappa*Q would then force max omega(P)=d
and max omega(Q)=e. Every nonconstant pure y monomial has weight>t>e,d,
so both P(0,y) and Q(0,y) would be constant, making J vanish on x=0.
This contradicts J=kappa. All polynomials here are the actual source ones.

Every W monomial of omega weight>=t survives in C0=(L0-kappa)W; by (16)
it has ordinary degree<=D-3. Thus a genuinely lower W monomial of degree
<=D-3 must have omega weight>=t. The equality case, including xy, is
not eliminated, and no signed-weight completeness theorem is claimed.

## 6. Scope, controls, and remaining implication

The zero coefficients (8b) apply throughout the common-gap scope; the
further gain is uniform for every g and every reduced d/e ratio in the
primitive Hamiltonian class. It replaces an unconstrained root remainder
by (11), (14), (16), and (17), and requires genuine low-degree structure in W.
It does not prove primitive H for N>1, a polynomial inverse, a conductor
allocation, properness, or a lawful degree-decreasing transformation.
The first remaining implication is to contradict the FULL polynomial P,Q
system with these source constraints, or construct a lawful reduction.

The hypotheses q>=2 and gcd(p,q)=1 are essential to the input common-Phi
cutoff. No extension to q=1 or resonant edge cases is made here. Nothing in
the proof replaces the Keller extension degree mu by d or a root orbit.

Bounded independent exact controls: four rational full-J pairs
P=M^d,Q=beta*M^e+c*M^(1-d)-C*xy*M^-d satisfy both H derivatives exactly;
they have W=M and C0=0. These are excluded by Q polynomiality and show
why (11) cannot be transferred to rational sources. Doubling the delta
coefficient changes J from kappa to 2*kappa and is detected. The actual
polynomial Keller calibration P=x,Q=y verifies the basic H equations,
but is outside the literal-rectangle class. These controls are not a
universal proof; the proof is (3)-(16). Independent child algebra checking
is not fresh Luna review and does not promote repository mathematics.
