# A projectable Keller Euler lift has an explicit inverse

2 October 2026. AUTHOR PROOF; INDEPENDENT REVIEW NOT RUN.
Read base: 2730c71426958e809f44467015611518fec35fbc.
Consumer: B0_NEW_GLOBAL_INPUT. Existing package: B0/q1-whole-source-sol-20261002/coupled-adapter.
No canonical graph, queue or unrestricted inverse status is promoted.

## 0. Full-source statement, actual gain, and dependency accounting

Keep ONE polynomial Keller pair P,Q in S=C[x,y], J(P,Q)=kappa in C*,
R=C[P,Q], K=Frac R, L=Frac S. Let alpha,beta be positive integers and define

    D_P=(Q_y partial_x-Q_x partial_y)/kappa,
    D_Q=(-P_y partial_x+P_x partial_y)/kappa,
    E=alpha*P*D_P+beta*Q*D_Q.

Thus EP=alpha P, EQ=beta Q, div(E)=lambda=alpha+beta.

**Theorem A.** If E(x) belongs to C[x], then P,Q have a polynomial inverse.
More generally the same holds if E preserves C[u] for a KNOWN polynomial
source coordinate u. The inverse is constructed by affine changes and one
polynomial source shear, then triangular or linear target inversion.
No completeness, normalizer stability, genericity, bound on degree or mu,
or field-changing replacement is assumed.

**Theorem B.** If n=deg_y P>=2 and m=deg_y Q>=2, then

    n*P*Q_y-m*Q*P_y NOT IN C[x].

This removes the monicity assumption from the zero-y-degree weighted-
Wronskian exclusion. It is not a lower bound on higher Wronskian degrees.

**Application C.** The whole admitted q=1 class with

    d=rg, e=sg, p>=2, 1<r<s, gcd(r,s)=1,
    Phi(T)=beta0*T^e+c*T^(1-d)

has NO actual polynomial Keller source. In particular the entire q=1,
canonical two-term-Phi N=1 sector is excluded, for ALL g>=3 and arbitrary edge A(x)
and lower source coefficients. The case c=0 is excluded too. No roots of
A are required to coalesce. This is a full-pair exclusion, not a condition
on its residue passport. General canonical N>=2 and q>=2 remain open.

Relation to prior work: the repository already proves that an actual
invariant affine line of a positive weighted Keller Euler lift implies an
inverse (source-constraints-20261002/invariant-lines.md). Theorem A is a
constructive strengthening of the projectable case of that mechanism, not
a claimed new general inverse criterion in the literature. The new frontier
application is C: the q=1 N=1 gap forces projectability on the ACTUAL source.
The proof below does not invoke the line-injectivity theorem, and constructs
both inverse compositions explicitly. No priority or novelty claim is made.

## 1. Projectability is a polynomial triangular field, not assumed flow

Write E(x)=a(x). Constant divergence forces

    E=a(x) partial_x + ((lambda-a'(x))*y+c0(x)) partial_y.       (1)

First a is not constant, including zero. If a=A is a constant, choose a
polynomial f(x) solving

    A f'-lambda f=-c0.

The operator A partial_x-lambda is invertible on each finite polynomial
degree space because lambda!=0; the solution is polynomial. In coordinates
v=y+f(x), E=A partial_x+lambda v partial_v. An eigenpolynomial of weight
alpha has expansion sum f_j(x) v^j. Its nonzero coefficient of highest x
power in f_j forces j*lambda=alpha. No integer j>=0 satisfies this because
0<alpha/lambda<1. This contradicts P nonconstant; likewise for Q.
This argument includes A=0. It asserts nothing about analytic flow.

## 2. Every base zero is a retained source point

Let z be ANY root of a. Set b_z=lambda-a'(z). Restrict (1) to x=z.
If b_z=0, its restriction is c0(z) partial_y. The two polynomial equations

    c0(z) P(z,y)'=alpha P(z,y),
    c0(z) Q(z,y)'=beta Q(z,y)

force both restrictions to vanish, also when c0(z)=0. Then P_y and Q_y
vanish along the line, contradicting J=kappa. Thus b_z!=0.
The point (z,-c0(z)/b_z) is an ACTUAL zero of E in the polynomial plane.
At that point P=Q=0. Differentiation of the two eigen-equations gives

    DF * DE = diag(alpha,beta) * DF.

DF is invertible, and the triangular matrix DE has eigenvalues a'(z),b_z.
Consequently

    a'(z) in {alpha,beta},   b_z in {alpha,beta}.                (2)

In particular every root of a is simple. Polynomiality on the whole plane
is essential here: a root at a pole of P or Q cannot be used in this step.

If deg a>=2, partial fractions of 1/a and its zero x^-1 coefficient at
infinity imply

    sum_(a(z)=0) 1/a'(z)=0.

By (2) the same sum is n_alpha/alpha+n_beta/beta>0. Contradiction. Therefore

    a=gamma*(x-z0),  gamma in {alpha,beta},
    eta=lambda-gamma in {alpha,beta}, eta>0.                    (3)

All roots were counted; none were selected by a branch or a generic center.
The positivity is of the integer weights, not of arbitrary complex residues.

## 3. Polynomial normal form, including every resonance

Put u=x-z0 and C(u)=c0(u+z0). Let

    f(u)=sum_(j>=0, gamma*j!=eta) -C_j/(gamma*j-eta) * u^j,
    v=y+f(u).

This is a FINITE polynomial. Then

    E=gamma*u partial_u + (eta*v+R(u)) partial_v,
    R=0 unless k=eta/gamma is a positive integer,
    R=c*u^k in that resonant case.                              (4)

We show c=0, rather than ignoring the resonant term. Let
E_s=gamma*u partial_u+eta*v partial_v and N=c*u^k partial_v.
When the resonance is present, N preserves E_s weight and is nilpotent
on every finite-dimensional weighted polynomial space. On weight w,
(E-rho)=(w-rho)Id+N is invertible unless w=rho. Thus every polynomial
eigenfunction of E with eigenvalue rho lies in its E_s weight-rho space
and is killed by N.

If k>=2, the weight-gamma output is A*u, and the weight-eta output is
B*v+D*u^k. Their nonzero constant Jacobian forces A*B!=0. Its eigen-equation
then forces B*c=0, hence c=0. If k=1, alpha=beta=gamma=eta; both outputs
are linear in u,v. For c!=0 the kernel of N in this linear space has
dimension one, incompatible with their independent gradients. Thus c=0
also at the repeated-eigenvalue resonance. If k is not an integer there
was no residual term to begin with. We have proved

    E=gamma*u partial_u+eta*v partial_v.                       (5)

No local finiteness or algebraic group action was used as a premise.

## 4. All four polynomial inverse identities

If gamma=eta, write the two outputs as (P,Q)^t=M0*(u,v)^t, where M0
is a constant invertible matrix. Its inverse followed by

    x=u+z0,  y=v-f(u)

gives g1,g2 in C[R_target,S_target]. Both compositions are identities.

Otherwise let (s,t)=(u,v) when gamma<eta, and (s,t)=(v,u) when eta<gamma.
Let a<b be their positive weights and reorder the two outputs by cofactor.
Their complete expressions are

    F_small=A*s,
    F_large=B*t+D*s^k,

where A*B!=0 and the D term is present only if k=b/a is an integer.
Thus, with target coordinates ordered in the same way,

    s=F_small/A,
    t=(F_large-D*(F_small/A)^k)/B.                            (6)

The absent resonant term means simply t=F_large/B. Undo the ordering,
then use x=u+z0 and y=v-f(u). These are explicit polynomials. Substitution
of (6) into the displayed forward forms proves P(g1,g2)=R_target and
Q(g1,g2)=S_target; substitution of the original P,Q in (6) proves
g1(P,Q)=x and g2(P,Q)=y. This proves Theorem A.

For a known polynomial coordinate u, use its known partner v to transport
the field. A polynomial source automorphism has constant nonzero determinant,
so divergence relative to du wedge dv is still lambda. The preceding proof
then applies. Neither existence nor coordinate status of u is assumed for
an arbitrary Keller map.

## 5. Monicity-free scalar-Wronskian exclusion

Set alpha=n=deg_y P and beta=m=deg_y Q. If
W=n P Q_y-m Q P_y belongs to C[x], Theorem A's steps 1-3 give (3)-(5),
using only x translation and a y shear. Such changes preserve each positive
y degree. There is also a direct contradiction without using the inverse.
Write A_n(x)=[y^n]P, which is nonzero. Its top-y coefficient in EP=nP is

    a*A_n' + n*(n+m-a')*A_n = n*A_n,
    a*A_n'/A_n = n*(a'-(n+m-1)).                             (7)

At the sole simple root z0 of a, let k0=ord_(z0) A_n>=0. From (3),
gamma=a' is n or m, and (7) gives

    gamma*k0=n*(gamma-(n+m-1)).                              (8)

For n,m>=2 the right side is strictly negative whereas the left side
is nonnegative. Contradiction. This proves Theorem B. The leading coefficient
A_n was arbitrary; it was not made constant or replaced by a formal unit.
The requirement n,m>=2 is sharp for this argument: P=y,Q=x+y^k have
J=-1, degrees (1,k), and W=-k*x, and are genuine automorphisms.

## 6. Consume the COMPLETE q=1 source gap

Use the reviewed q=1 source adapter at the pinned source; no new source
normalization or target recentering is made. In its actual common coefficient
carrier, P=rho^d with deg_y rho=1 and

    Q=Phi(rho)-delta,
    deg_y(delta)<=1-d,
    Phi(T)=beta0*T^e+c*T^(1-d).                              (9)

The root rho and delta are formal coefficient carriers, not elements of L
or polynomial coordinates. The bound in (9) is exactly the reviewed weaker
q=1 support, including its nonconstant S0(X). No strict-double-gap assumption
is added. Every algebraic leading-edge branch remains unchanged.

Differentiate (9) formally and cancel ONLY the exact beta0 terms:

    d P Q_y-e Q P_y
      =d*c*(1-d-e)*rho_y
       +d*e*rho^(d-1)*rho_y*delta-d*rho^d*delta_y.             (10)

Every right-hand term has y degree at most zero:

    deg_y rho_y<=0,
    deg_y(rho^(d-1)*rho_y*delta)<=d-1+0+1-d=0,
    deg_y(rho^d*delta_y)<=d-d=0.

The LEFT side of (10) is an actual polynomial in C[x,y]. Its image in the
injective coefficient field Laurent carrier has no positive y powers, so
it belongs to C[x]. This is coefficient extraction from an actual polynomial,
NOT evaluation on a missing valuation. Since d,e>=2, Theorem B gives a
contradiction. This proves Application C, including c=0.

Define the canonical source exponent

    N=d+max{j<e:c_j!=0}.

The admitted cutoff is j>=1-d. If the set is empty, (9) holds with c=0;
if N=1, (9) is exactly the whole finite Phi. Both are excluded. Therefore
EVERY remaining q=1 source in this framework must have N>=2. This does
not identify N with g, the edge stabilizer, or the extension degree mu.

For comparison, in the q>=2 domain the same calculation allows
rho_y to have degree q-1>0. It does NOT imply projectability there.
When q=1 and N>=2, an additional term c_j*rho^j contributes

    d*(j-e)*c_j*rho^(d+j-1)*rho_y

to W, with y degree d+j-1=N-1 for the largest such j. Neither term may
be deleted. Thus the proof does not extend by saying that N is finite.

## 7. Falsifiers, honest gain, and remaining global obligation

A rational full-J control shows why (10) alone, or polynomiality of E alone,
is insufficient. For integers p>=2,d,e>=2 set M=x^p*y and

    P0=M^d,
    Q0=beta0*M^e+c*M^(1-d)+kappa/[d*(p-1)]*xy*M^(-d).

Then J(P0,Q0)=kappa exactly and the weighted W lies in C[x]. Its positive
weighted Euler field is polynomial, yet Q0 has a genuine pole. The source
zero step in Section 2 is invalid at that omitted affine locus. For the
fixed P0 no polynomial mate can exist, since every J(P0,T) is divisible
by M^(d-1). This control never realizes an actual polynomial Keller pair.

Conversely many genuine polynomial automorphisms have nonprojectable
weighted lifts in a selected coordinate, so projectability is not automatic.
The verifier contains both types of controls and retains resonant cases.

Before this application, q=1 N=1 was retained in the unbounded source
framework after the g=1,2 filter. After this proof, that complete source
sector is excluded for every remaining g; no new ladder of edge cases is
required inside it. The established invariant-line mechanism is reused
with its missing source premise supplied by (10), not renamed as a new
unrestricted inverse producer.

Still missing: a source argument covering q=1 N>=2 and q>=2, or another
unrestricted contradiction forcing the complete normalizer boundary defect
to vanish. No theorem here bounds Delta_high, identifies a residue cover
with the full source cover, or proves the marked conductor upper allocation.
The canonical target and all parent statuses remain OPEN.

The tests corroborate identities, normal-form inversion and failure controls.
They do not certify this universal proof or its external source adapter.
No independent reviewer, remote agent, repository-wide gate or literature
priority is claimed. Source provenance is recorded in freeze.json.
