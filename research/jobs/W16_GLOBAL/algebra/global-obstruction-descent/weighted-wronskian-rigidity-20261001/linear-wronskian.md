# All-degree exclusion of linear source Wronskians

1 October 2026. Frozen controller candidate for independent Luna MAX audit.
Consumer W16_SCOPE_ASSEMBLY / U3; unrestricted JC2 remains OPEN.

## Statement and remaining gap

Let P,Q in the actual S=C[x,y] be monic in x, with x-degrees n,m>=2,
and J=P_x Q_y-P_y Q_x=kappa in C*. Put W=n P Q_x-m P_x Q.
Then deg_x W>=2. There is no bound on n,m, their gcd, or coefficient
 y-degrees. The previously reviewed theorem handles W in C[y]; the proof
below excludes deg_x W=1 using both complete source outputs.

This is a conditional consumer of low Wronskian degree, not a universal
producer of that condition. It neither proves deg_x W>=min(n,m) nor
eliminates general lower target parameters. Every deg_x W>=2 system,
the unrestricted higher-degree R/B complement and JC2 remain open.

## 1. Actual polynomial source depression

Suppose W=a(y)x+b(y), with a!=0. If the next coefficients of P,Q are
A_1(y),B_1(y), the x^(n+m-2) coefficient of W is m A_1-n B_1. It is
zero since n+m-2>=2. The actual source substitution
x_old=x-A_1(y)/n, y_old=y simultaneously depresses P,Q. It has
polynomial inverse x=x_old+A_1(y_old)/n and determinant one. Both
x-degrees and monicity are retained; W remains linear in x and J=kappa.
All the following statements use this unchanged polynomial source.

Write P=x^n+A_2(y)x^(n-2)+... and Q similarly. In particular
 deg_x P_y<=n-2 and deg_x Q_y<=m-2.

## 2. Full weighted Euler identities force a Lienard field

Define V=n P Q_y-m P_y Q and E=V partial_x-W partial_y. Direct
calculation from the full pair gives

    V_x-W_y=(n+m)kappa,
    E(P)=n kappa P,   E(Q)=m kappa Q.

Since W=a(y)x+b(y), the first identity integrates polynomially to

    V=(a'/2)x^2+(b'+(n+m)kappa)x+d(y).

In E(P)=n kappa P, the x^(n+1) coefficient is n a'/2: W P_y
has degree at most n-1. Thus a'=0 and a is a nonzero constant.
The x^n coefficient then gives b'+(n+m)kappa=kappa. With
w=n+m-1 we have

    W=a x-w kappa y+b_0,   V=kappa x+d(y),  b_0 in C.

The affine source coordinates (y,z), z=E(y)=-W, have determinant a
and polynomial inverse x=(-z+w kappa y-b_0)/a. In these coordinates

    E=z partial_y+(lambda z+B(y)) partial_z,
    lambda=(n+m)kappa,
    B(y)=-w kappa^2 y+kappa b_0-a d(y).

The identity J=kappa is transported through this affine map; we use
invertibility of d(P,Q), not an untransported unit-J convention.

## 3. Every equilibrium has the same two eigenvalues

In either source frame the exact identity is

    d(P,Q) E=diag(n kappa,m kappa)(P,Q).

At any equilibrium E=0 we get P=Q=0. Differentiating there, the
second-derivative term vanishes because E=0, so

    d(P,Q) dE=diag(n kappa,m kappa) d(P,Q).

Since d(P,Q) is invertible, dE is similar to that diagonal matrix.
For E in section 2, its equilibria are exactly (y_0,0) with B(y_0)=0,
and at such a point

    dE=[[0,1],[B'(y_0),lambda]],
    B'(y_0)=-n m kappa^2 !=0.

This uses every root of B and no surjectivity assertion for the
original Keller map. If B=0 identically the equilibrium matrices
have zero determinant, immediately contradicting the displayed identity.

If B is nonconstant, every root is simple and has that same nonzero
derivative. For degree N>=2, partial fractions of 1/B give

    sum_{B(alpha)=0} 1/B'(alpha)=0,

because 1/B has no y^(-1) term at infinity. The left side here is
-N/(n m kappa^2), which is nonzero in characteristic zero. Therefore
B has degree one. This is an exact all-degree residue identity.

## 4. The zero-free case and affine case both contradict the degrees

If B=B_0 is a nonzero constant, set v=z+B_0/lambda. Then

    E=(v-B_0/lambda) partial_y+lambda v partial_v.

Take a nonzero polynomial f with E(f)=rho f, where rho is n kappa
or m kappa, and write its highest y term as f_k(v)y^k. Its coefficient
satisfies lambda v f_k'=rho f_k. A nonzero polynomial solution
requires rho/lambda to be a nonnegative integer. But these ratios
are n/(n+m) and m/(n+m), strictly between zero and one. Such f
cannot exist. In particular P and Q cannot exist. This treats the
zero-free case without assuming that the target origin has a preimage.

In the remaining degree-one B case, E is an affine linear field with
one equilibrium. Its linear part is similar to diag(n kappa,m kappa)
by section 3. Translate that equilibrium and diagonalize by an actual
affine source map, obtaining coordinates xi,eta with

    E=kappa(n xi partial_xi+m eta partial_eta).

Assume n<=m (or interchange the outputs). E(P)=n kappa P says every
monomial xi^i eta^j of P has n i+m j=n. If n<m only xi is possible;
if n=m only xi and eta are possible. Thus P is an affine linear
polynomial in the depressed source coordinates, and its x-degree is
at most one. This contradicts n>=2. The proof of deg_x W=1 exclusion
is complete. The independently reviewed c(y) theorem in result.md
supplies the deg_x W<=0 exclusion, so deg_x W>=2.

## Controls and next action

The exact verifier checks the three universal Euler identities directly,
the equilibrium determinant/similarity consequences on actual polynomial
automorphisms, the residue identity at a cubic with simple roots, the
zero-free eigenvalue test, and affine field polynomial eigenspaces.
The degree-one boundary P=x, Q=x^2+x+y has J=1 and W=-x-2y;
the n,m>=2 premise is essential. An actual automorphism with both
degrees at least two has W of degree two, so this lower bound is sharp.

Next: attack the complete deg_x W>=2 coefficient systems, retaining
negative as well as positive constant Laurent parameters. Do not turn
this exclusion into a low-degree selector or a claim of JC2 completion.
