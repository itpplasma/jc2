# Horizontal scalar and the opposite source edge

13 September 2026. **PROVED HERE at the stated original source hypotheses;
independent audit PASS.** Original unrestricted JC2 remains OPEN.

The two source expansions have a common coefficient ring. Comparing them
identifies every pre-scalar constant, including the infinity constant of
the first horizontal scalar. This constrains the opposite leading edge
and the active Magnus modes of an actual source pair.

Mathematical source proofs were frozen at main
`e84d328b81c025c55a854868f4b7c66526615fdc`. No all-polar root theorem is used.

## 1. The horizontal scalar for an arbitrary leading degree

Let P,Q be original polynomials over C with J_xy(P,Q)=kappa in C*,
m=deg_x P>=1, and A(y)=[x^m]P monic of degree n>m. Assume A is depressed.
In K=C(y,a), a=A^(1/m), choose the branch a~y^(n/m) at infinity. The
horizontal formal root X=P^(1/m)=a*x+O(1) and its inverse have coefficients
in K. Write Q=sum_i b_i(y)X^i. Exact differentiation at fixed X gives

    partial_y Q = kappa/(m*X^(m-1)*X_x),
    b_i'=0 for i>1-m,
    b_(1-m)'=kappa/(m*a).

K/C(y) is cyclic Kummer of degree h dividing m. If sigma(a)=zeta*a,
then sigma(X)=zeta*X and sigma(b_i)=zeta^(-i)*b_i. Thus

    H=(m/kappa)*a*b_(1-m) in C(y),
    H'-(A'/mA)*H=1.                                  (1)

The argument includes h=1 and h<m. At a finite pole of H of order k<0,
the first coefficient in (1) is multiplied by k-M/m, where M>=0 is the
multiplicity of A at that point. It cannot vanish. Hence H is polynomial.

If n/m is not an integer, its degree cannot exceed one: for degree d>1,
the leading coefficient in (1) is multiplied by d-n/m, which is nonzero.
A constant is also impossible because A'/A tends to zero at infinity.
Writing H=u*(y-rho), comparison in (1) gives

    A'/A=n/(y-rho), A=(y-rho)^n.

Depression makes rho=0. In particular, at the source parameters
m=alpha*p, n=beta*p, gcd(alpha,beta)=1, alpha>1 implies

    [x^(alpha*p)]P=y^(beta*p).                        (2)

The highest x Jacobian row then forces [x^(alpha*q)]Q=y^(beta*q), using
the normalized common corner. This is the opposite-edge version of the
one-sided leading-coefficient argument in the front-end proof, not a claim
that the entire P or Q is a power.

For m=p and n=beta*p with integer beta>=2, let C=(a)_+. Depression and
(H/a)'=1/a instead give

    H=tau*C-y/(beta-1).                              (3)

Indeed H/a has constant term tau and next term
-y^(1-beta)/(beta-1); all subsequent terms, after multiplication by a,
have negative y degree, since the y^(beta-1) coefficient of a vanishes.
If tau=0, (1) forces A=y^(beta*p). Otherwise H has degree beta and every
root is simple, with residues of (H'-1)/H equal to nonnegative rational
multiplicities of A divided by p, including zero.

## 2. Comparing the two expansions in one coefficient ring

Now alpha=1. Assume the actual source rectangle, pure leading-y coefficient
x^p, and the complete pre-scalar window

    Y=P^(1/p), Y~x*y^beta,
    Q=sum_(r=1-p)^q a_r*Y^r+O(y^(1-beta*p)), a_r in C.

Put t=1/x, w=1/y and write

    P=t^(-p)*w^(-beta*p)*F(t,w),
    Q=t^(-q)*w^(-beta*q)*B(t,w),
    F,B in C[t,w], F(t,0)=1,
    G=F^(1/p) in C[[t,w]], G(t,0)=1.

At each fixed w order the root coefficients are polynomials in t, because
F(t,0)=1. Thus Y=t^(-1)*w^(-beta)*G defines the original vertical root.
The same G defines the horizontal root with its selected monic branch at
w=0; no root-cover or plane-field membership is inferred.

Multiplying the exact vertical remainder by t^q*w^(beta*q) gives

    E=B-sum_(r=1-p)^q a_r*t^(q-r)*w^(beta*(q-r))*G^r,
    E in w^J*C[[t,w]], J=beta*(p+q)-1.                (4)

The displayed terms have nonnegative t and w powers. The vertical remainder
bound implies w divisibility coefficientwise in C((t))[[w]], and the
injection of C[[t,w]] into that ring preserves those coefficients.

For the horizontal inverse set eta=t/G. Since G(0,w) is a unit, it has a
unique inverse t=T(eta,w) in eta*C[[eta,w]], with T/eta a unit. Substitution
preserves the w^J ideal in (4). Since X=w^(-beta)*eta^(-1), it follows that

    Q-sum_(r=1-p)^q a_r*X^r
      in eta^(-q)*w^(beta*p-1)*C[[eta,w]].            (5)

Comparison of each eta coefficient gives the quantified contact

    b_r-a_r in w^(beta*(p+r)-1)*C[[w]]
       for 1-p<=r<=q.                               (6)

For r>=2-p, b_r is constant by the horizontal Keller equation; the
exponent in (6) is positive, so

    b_r=a_r for 2-p<=r<=q.                           (7)

For the first scalar r=1-p, (3) instead gives

    b_(1-p)=(kappa/p)*H/a,
    a_(1-p)=kappa*tau/p.                             (8)

No later row has been set to zero. The proof compares expansions through
an explicit common ring and substitution, rather than exchanging arbitrary
iterated Laurent completions.

## 3. Consequences for actual source modes

The actual source is depressed because its proved zero center gives
[y^(beta*p-1)]P=0, so taking the highest-x coefficient also depresses A.

Let h=[C(y,a):C(y)] for alpha=1. Each nonzero constant b_r in (7) is fixed
by Kummer automorphisms, so h divides r. Consequently

    h divides p and every active r in [2-p,q].         (9)

In particular h|gcd(p,q), and p not dividing q implies h<p. The sole
possible active index outside h*Z in the full vertical window is 1-p.
If C is not y^beta, (3) forces tau!=0, so (8) forces that last mode to be
nonzero. Then the actual active gcd g equals one.

Equivalently, if alpha=1 and g>1, a_(1-p)=0, hence tau=0 and
[x^p]P=y^(beta*p). Together with (2), this gives

    alpha>1 or g>1
      => [x^(alpha*p)]P=y^(beta*p),
         [x^(alpha*q)]Q=y^(beta*q).                 (10)

For the surviving squarefree cubic, (8) requires a_(1-p)!=0 and (9)
puts every other active index in h*Z. The h=1 stratum is retained:
its character condition is vacuous and does not force tau=0.
This does not supply a polynomial mate for the source root or eliminate
that cubic family.

## 4. Exact differential does not bound Kummer genus

For p=2M, M>=1, set

    A=y^(p+2)*(y^2-1)^(p-1),
    H=(p/2)*y*(y^2-1).

Direct differentiation proves H'-(A'/pA)*H=1 for every p, while
a_+=y^3-(1-1/p)*y is squarefree. The Kummer degree is p, because a root
of A at y=1 has multiplicity p-1. There are two fully ramified roots at
y=+/-1, two points of index p/2 over y=0, and no ramification at infinity.
For the smooth projective normalization, the characteristic-zero
[Riemann-Hurwitz formula](https://stacks.math.columbia.edu/tag/0C1B) gives

    2 genus-2 = -2p + 2(p-1)+(p-2) = p-4,
    genus=M-1.

Thus the genus is unbounded despite the exact reciprocal differential.
The rational-only pair P=A*x^p, Q=H/(p*A*x^(p-1)) has J(P,Q)=1, but Q
has affine poles and P has repeated fibers. It is not a Keller counterexample.
Raising A and p by the same integer factor retains the same a and produces
the same obstruction with proper Kummer degree h<p. These controls cannot
refute a statement that genuinely uses both original polynomial coordinates.

The symbolic identity was checked before numerical specializations; direct
Jacobian controls at p=2,4,6,10 reproduce it. No full-root field descent,
new Keller degree reduction, or unrestricted exclusion is claimed.

## 5. Independent controls and review

`check_horizontal_corner_comparison.py` checks both inverse identities
for G=1+w^2+t*w^3 and realizes 24 sharp coefficient-contact exponents
using explicit coefficient-ring errors. These are not claimed to be
original residual Keller pairs. It also checks translated noninteger
slopes, the rational-only genus family, proper Kummer degree, and
arbitrary tau in the h=1 monomial stratum.

The frozen candidate has SHA256
`f7f57fca0a27b8fbe26ec46a3751e2e9807206ce28c21c46b52750936d94c2a3`.
Its independent review passed with SHA256
`81fdcec483e4b3f7faf1e73a58841b88eda0c5b89f3d790b1d6b673a9a1a38fd`.
The review reconstructed both formal embeddings, the exact contact
exponent, source depression, the opposite Q coefficient, zero strata
and the genus calculation. These finite controls supplement the proof;
they do not establish an unrestricted exclusion.
