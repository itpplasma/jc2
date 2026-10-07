# Minimal-source multiplicity gap at an actual Keller missing prime

2026-10-07. AUTHOR PROOF; independent reconstruction NOT RUN.
Read base: 36865a4f0b0f098f57dd7537ef8ee08257852726, itpplasma/jc2.
The unrestricted Jacobian Conjecture remains open in this packet. This result
strictly strengthens the current missing-prime degree constraint after a lawful
source normalization; it is not a new inverse criterion.

## 1. Carrier and previous bound

Keep one actual hypothetical noninvertible Keller pair

    S=C[x,y], R=C[P,Q] subset A subset S, L=C(x,y),
    J(P,Q)=kappa in C*,

with A the full integral closure of R in L, and fix an actual missing height-one
prime E of Spec A. Write v=v_E and e=e_E for its normal ramification index.

For any polynomial source coordinates X,Y put

    M=max(0,-v(X),-v(Y)).

Every coordinate pair has M>0 at a missing prime. Polynomial source
automorphisms preserve the literal plane, constant units, polynomiality of the
outputs after substitution, and the nonzero constant Jacobian up to a nonzero
constant. Hence the positive integers M obtained from all polynomial source
coordinate systems have a minimum. Fix a coordinate system minimizing M.

A constant linear change, which does not change M, can then arrange

    v(X)=-M,  v(Y)=-n,  n<M.                              (1)

Put delta=M-n>0.

Let G be P, Q, or a constant target linear combination which has nonconstant
residue at E. Put d=deg G in these fixed minimal-M source coordinates. Its
complementary constant target linear combination is a polynomial Keller mate.

The current coupled-mate packet proves that the highest homogeneous part G_d
has an exact factor

    G_d=Y^r H,     Y does not divide H,     r>=2,          (2)

and proves

    e <= M(d-2)-min{M,(r-1)delta}.                        (3)

The new point is that regularity of G at E and minimality of M force a new
lower bound on the correction term in (3).

## 2. Regularity forces r delta >= M

Because H is homogeneous of degree d-r and is not divisible by Y, its
X^(d-r) coefficient is nonzero. Thus G_d contains

    c X^(d-r) Y^r,   c!=0.                                (4)

Among degree-d monomials of G this is the unique one with the largest pole
order: every additional Y replaces one pole M by n and lowers pole order by
delta. Its pole order is

    W_top=M(d-r)+nr=Md-r delta.                            (5)

Every monomial of total degree at most d-1 has pole order at most M(d-1),
because both source coordinate pole orders are at most M.

If r delta<M, then (5) gives W_top>M(d-1). The term (4) would be strictly more
polar than every other term of G, so it could not cancel. Hence v(G)<0,
contradicting that G belongs to A and has finite nonconstant residue at E.

Therefore every varying G satisfies

    r delta >= M.                                         (6)

This argument uses the entire global polynomial G, not only a completed local
normal form. No mate is needed for (6); the mate is what supplies r>=2.

## 3. The borderline r=2 profile contradicts minimal source pole order

Assume r=2 and equality holds in (6). Then

    2 delta=M,       n=M/2>0.                             (7)

Write the generic leading expansions

    X=A(z)t^(-M)+higher,
    Y=B(z)t^(-n)+higher,

with A,B nonzero in the residue function field.

By (5), the term c X^(d-2)Y^2 has pole order M(d-1). Among all lower-degree
monomials, only X^(d-1) can have this pole order: a Y factor lowers it because
n<M, and degree at most d-2 lowers it by at least M.

Since v(G)=0, the coefficient of X^(d-1) in G must therefore be nonzero, say a,
and the two leading coefficients must cancel:

    c A^(d-2) B^2 + a A^(d-1)=0.

Hence

    A=lambda B^2                                         (8)

for the nonzero constant lambda=-c/a.

Now perform the polynomial triangular source automorphism

    X'=X-lambda Y^2,     Y'=Y.                            (9)

Equation (8) cancels the t^(-M) term of X', so v(X')>-M. By (7),
-v(Y')=M/2<M. Therefore the new coordinate pair has

    max(0,-v(X'),-v(Y')) < M,

contradicting the choice of M as minimal over polynomial source coordinates.

Thus in minimal-M source coordinates

    r=2  ==>  2 delta > M.                               (10)

No inverse of the Keller map is used. The only inverse in (9) is the explicit
source automorphism X=X'+lambda Y'^2.

## 4. Uniform improvement of the missing-prime bound

If r>=3, (6) gives

    (r-1)delta >= ((r-1)/r) M >= (2/3)M > M/2.

If r=2, (10) gives (r-1)delta=delta>M/2. In every case the integer
(r-1)delta is at least

    floor(M/2)+1.                                        (11)

Insert (11) into (3):

    e <= M(d-2)-floor(M/2)-1.                            (12)

This holds for every varying constant target linear combination G, measured in
one source coordinate system minimizing M at the fixed actual missing prime.

Equation (12) is strictly stronger than the current universal strict bound

    e <= M(d-2)-1

whenever M>=2. It also records more than the coarse inequality: (6) excludes
every profile with r(M-n)<M, while (10) excludes the remaining borderline
r=2, n=M/2 profile after source minimization.

Examples of newly removed numerical profiles include M=5,n=4,r=2,3,4, all of
which violate (6), and every even-M profile n=M/2,r=2, which violates (10).
No assertion is made that these numerical profiles had known Keller
realizations; the statement is an unconditional restriction on any hypothetical
realization.

## 5. Controls and scope

The sharp non-Keller host G=x^a+x^(2a)y from the earlier degree-bound packet
has a simple Y factor in its highest form, r=1. It therefore fails exactly the
global polynomial-mate input that supplies r>=2 and does not test (12).

Genuine polynomial Keller automorphisms such as

    P=x+y^m,   Q=y+(x+y^m)^k

have no missing prime, so the theorem's premise is absent. Their unrestricted
degrees therefore do not falsify the missing-prime statement.

The local exact-J punctured controls can realize deep determinant cancellation,
but they do not provide the literal polynomial plane and the global polynomial
G used in the unique-most-polar-term argument of section 2.

The result still does not exclude all missing primes: for sufficiently large d
the right side of (12) is positive. It is a genuine shrinking of the
hypothetical counterexample class, not a proof of JC2.

## 6. Next hard step

The remaining profiles have, in minimal-M source coordinates, a varying output
whose proper-power top has enough Y multiplicity to satisfy (6), and the
ramification index satisfies (12). A useful continuation must remove some of
those profiles by another same-source theorem. Merely deriving a criterion
whose premise is properness, inverse termination, finite Lie closure or
normalizer stability does not consume this residual class.
