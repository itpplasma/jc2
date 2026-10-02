# A universal quartic remainder obstruction and the complete 2:3 endpoint

2 October 2026. AUTHOR PROOF; FRESH INDEPENDENT REVIEW PENDING.
Base: `065cb2dc10d97ac64b7f9104847d14a547de97df`.
Existing owner: B0/rns-polynomial-extension/coefficient-coupling.
Consumer: B0_NEW_GLOBAL_INPUT; no parent or canonical graph promotion.

## 1. A source theorem with no degree or chart restriction

Work in the actual S=C[x,y], with J(F,G)=F_x G_y-F_y G_x.
Let J(P,Q)=kappa in C*, beta in C*, a in C, and choose ANY W in S.
Define actual source polynomials

    A=P-W^2,
    B=Q-beta*W^3-(3*beta/2)*W*A,
    Theta=8*W*B-3*beta*A^2-8*a
         =beta*W^4-6*beta*P*W^2+8*Q*W-3*beta*P^2-8*a.

**Theorem 1. Theta cannot be constant.** No monicity, minimum-degree,
coordinate status of W, or choice of a missing prime is required.

Direct differentiation, for arbitrary polynomial W,A,B, gives

    J(P,Q) = (1/4)*J(W,Theta)+J(A,B).              (1)

Suppose Theta is constant. Then J(A,B)=kappa, so B is nonconstant
and in particular nonzero. Taking J(B,-) in the definition of Theta,

    0=8*B*J(B,W)-6*beta*A*J(B,A)
     =8*B*J(B,W)+6*beta*kappa*A.

Since 6*beta*kappa is a unit, B divides A in the unchanged ring S.
Write A=B*T, T in S. Then

    kappa=J(A,B)=B*J(T,B).

This makes B a unit, hence a constant in S, contradicting J(A,B)!=0.
This proves the theorem, including Theta=0 and Theta=-8a. It does
not replace S by C[A,B] or assume a smaller Keller pair is invertible.

## 2. Exact endpoint inputs and before/after claim

For the application use only the pinned, reviewed source conclusions in
`r2s3-endpoint-20261002.md`, its `review.md`, and `two-infinity-gap.md`.
Their Git blob IDs are in the accompanying freeze. In this application

    p>q>=2, gcd(p,q)=1, D=p+q, M=x^p*y^q,
    beta*a*kappa != 0,
    P=W^2+A, Q=beta*W^3+(3*beta/2)*W*A+B,
    W_top=M, deg W=D.

W,A,B lie in the closed (p,q) rectangle, with M the unique northeast
corner of W and absent from A,B. The source packet supplies

    m=deg A, ceil(p/2)+ceil(q/2)<=m<D,
    B!=0, deg B=2m-D,
    rho=P^(1/2)=W+epsilon,
    epsilon in (X,Y)*C[[X,Y]], X=1/x, Y=1/y,
    delta=beta*rho^3+a/rho-Q
         =-kappa/[2(p-q)]*xy*M^(-2)*(1+XY*G),
    G in C[[X,Y]].

The formal rho is only an injective expansion of the same source
identities. No membership rho in Frac(S), convergence on a missing
branch, new coordinate, or change of the target center is asserted.
All Laurent tails remain present. In the remainder of this note W is
the polynomial approximate root, NOT the earlier weighted Wronskian.

**Theorem 2. Every such endpoint satisfies**

    deg Theta = 3m-2D >= 1,
    Theta_top = -(beta/2)*A_top^3/M^2,
    M^2 divides A_top^3,
    ceil(2p/3)+ceil(2q/3) <= m <= D-1.             (2)

In particular the whole interval m<=2D/3 is excluded, uniformly in
p,q and all coefficients. The previous half-degree interval does not
survive. This is still a necessary condition, not the exclusion of the
remaining interval or of general r,s,g sources.

## 3. Complete Laurent proof, including the zero-degree boundary

The definitions give exact identities in the stated complete ring:

    A=2W*epsilon+epsilon^2,
    B=(3*beta/2)*W*epsilon^2+beta*epsilon^3+a/rho-delta,
    Theta=-4*beta*W*epsilon^3-3*beta*epsilon^4
          -8*a*epsilon/rho-8*W*delta.             (3)

The last line follows by substitution, not a truncated expansion.
Since epsilon has strictly negative total degree and W has degree D,

    deg epsilon=m-D,
    epsilon_top=A_top/(2M).

The four terms on the last line of (3) have degrees respectively

    3m-2D, 4m-4D, m-2D, 2-D.

The last three are strictly negative. If 3m-2D<0, polynomiality would
force Theta=0. If 3m-2D=0, it would force Theta constant. Both contradict
Theorem 1. Thus 3m-2D>=1, and the first term is the unique leading
term, yielding (2). Because Theta_top is a polynomial and beta!=0,
x^(2p)y^(2q) divides A_top^3. Unique factorization then forces
x^ceil(2p/3)*y^ceil(2q/3) to divide A_top. No root multiplicity or
residue degree is being identified with p,q.

## 4. Every positive Newton face, not just total degree

Let w=(u,v) have arbitrary positive rational entries. Put

    D_w=p*u+q*v, m_w=deg_w A, A_w=in_w A.

W has unique w-leading monomial M. The complete negative support of
epsilon makes deg_w epsilon<0, and the same argument gives

    deg_w B=2m_w-D_w,
    in_w B=(3*beta/8)*A_w^2/M,
    deg_w Theta=3m_w-2D_w>0,
    in_w Theta=-(beta/2)*A_w^3/M^2.              (4)

Indeed the other three degrees in (3) are 4(m_w-D_w),
m_w-2D_w, and (u+v)-D_w, all strictly negative. Theta is nonconstant,
so its degree for every positive weight is strictly positive. Rational
weights may be cleared to integers; each Laurent homogeneous component
is finite and the supports are bounded above. This justifies extraction
without evaluating a series on a branch or discarding middle terms.
Thus M^2 divides A_w^3 for EVERY such face. In particular each exposed
positive-weight A face is divisible by
x^ceil(2p/3)*y^ceil(2q/3).

## 5. Exact Euler defect and why (A,B) is not the descent

The source packet gives

    E=-8*a*X_W+L0, X_W=W_y*partial_x-W_x*partial_y,
    L0=kappa*(1-5q)/(p-q)*x*partial_x
       +kappa*(5p-1)/(p-q)*y*partial_y,
    C0=E(W)-kappa*W=(L0-kappa)*W,
    EA=2*kappa*A-2*W*C0,
    EB=3*kappa*B-(3*beta/2)*A*C0.

There is a further exact equation

    ETheta=4*kappa*Theta+32*a*kappa+8*B*C0.        (5)

In particular Theta is NOT an Euler eigenfunction; dropping its constant
or BC0 forcing is invalid. The bound on C0 in the source packet sharpens to

    deg C0=m-2,
    (C0)_top=-4*a*J(M,A_top)/M.                  (6)

To see this, the polynomial kernel of J(M,-) is C[M]: on x^i y^j
its nonzero scalar coefficient is p*j-q*i, with distinct image monomials;
gcd(p,q)=1 forces (i,j)=(kp,kq) in the kernel. Since A is supported
strictly below M, J(M,A_top)!=0. Hence the Hamiltonian term in EA has
degree D+m-2>m, and comparison with -2W*C0 proves (6).
The same proof for every positive w gives

    deg_w C0=m_w-u-v,
    in_w C0=-4*a*J(M,A_w)/M.                    (7)

Here D_w>u+v, and A_w cannot be a nonconstant polynomial in M.

Likewise Theta has degree <D and its top cannot commute with M.
Using (1),

    deg J(A,B)=D+deg Theta-2=3m-D-2>0,
    in J(A,B)=-(1/4)*J(M,Theta_top).             (8)

So the smaller pair (A,B) has NONCONSTANT Jacobian. Its smaller degrees
alone do not give a lawful minimum-counterexample descent. The same
noncancellation holds facewise with degree 3m_w-D_w-u-v.

## 6. Exact surviving obligation and falsifiers

The resulting residual is the full source system, now with nonconstant
Theta and equations (1)-(8), in the nonempty interval (2). A closing
argument must constrain the lower coefficients or construct a genuinely
constant-J polynomial replacement with a proved noninverse transport.
The marked R_fin<=0 allocation is not proved by these equations.

For example, p=4,q=3,m=6 with A_top=x^3*y^3 has the compatible LEADING
forms B_top=(3*beta/8)*x^2*y^3 and
Theta_top=-(beta/2)*x*y^3. They meet (2) and every positive-face condition.
This is only a test of the bounds, NOT a realized Keller source or even a
solution of the full coefficient system. It falsifies any claim that the
new degree inequalities themselves make the residual empty.

The verifier checks the universal differential and Laurent identities,
leading coefficients, exact arithmetic boundary controls, and mutations
of the load-bearing constants. It cannot certify the source hypotheses
or replace the universal arguments above. No independent mathematical
review or repository-wide gate has been run for this addendum. Canonical
proof state, shared queue, and the immutable target are unchanged.

No external theorem is imported and no literature-priority claim is made.
The principal review questions are the sign in (1), the B-divisibility
argument including zero cases, complete weighted support in (3)-(4), and
the primitive-kernel step in (6)-(8). General r,s,g, q=1, the conductor
allocation, RNS_SCOPE_ASSEMBLY, and JC2 remain open.
