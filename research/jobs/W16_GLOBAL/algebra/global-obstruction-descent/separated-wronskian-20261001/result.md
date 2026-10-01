# An all-degree inverse theorem for separated source Wronskians

1 October 2026. Author proof packet. **Fresh independent review pending.**
Base read: `319eb1a89ded725db16ae78127fda23600f65b91`.
Owner/consumer: `W16_GLOBAL/algebra/global-obstruction-descent`,
`W16_SCOPE_ASSEMBLY`, universal target U3.

## 0. Exact claim, gain, and unresolved obligation

Let the actual source be S=C[x,y], with P,Q monic in x, positive
x-degrees n,m, and J(P,Q)=kappa in C*. Set

    R=C[P,Q] subset S, K_source=Frac(R), L_source=Frac(S),
    W=n P Q_x-m P_x Q.

**Theorem.** If W=A(x)+c(y) and r=deg A>=2, then (P,Q) is a
polynomial automorphism. Moreover min(n,m)<=r. There is no bound on
r,n,m, their gcd, the y-coefficient degrees of either output, or any
Laurent tail. All the constant middle coefficients of A are retained.

For r<=1 the already reviewed autonomous/linear-W exclusion handles
n,m>=2. If one x-degree is one, that monic output is a coordinate and
the constant-J mate is triangular in that coordinate. Thus, combining
these inputs, **every additively separated W is an inverse case**.
The proof for r>=2 below is self-contained and does not import the
quadratic coefficient-degree classification or a literature theorem.
The small-degree input is the reviewed `linear-wronskian.md` (including
its recorded equal-degree repair) and `result.md` in the sibling
`weighted-wronskian-rigidity-20261001/` packet at the pinned base.

The new mechanism is not a degree-three, degree-four, ... calculation.
It replaces the leading monomial first integral by the EXACT Hamiltonian

    G=(r+1) integral_[v^k,x] (A(t)-A(v^k)) dt.

This absorbs every constant middle coefficient and proves a single
all-degree cofactor obstruction. It strengthens the previous quadratic
closure to an entire arbitrary-degree source family, and gives an actual
inverse rather than only exclusion under n,m>r.

**Unresolved:** an arbitrary source W has y-dependent middle x-coefficients.
Neither Kellerness, monicity, nor source primitivity has been shown to
force W_xy=0 or a lawful reduction to that condition. The mixed W sector,
primitive higher-degree R/B, U3, and unrestricted JC2 remain OPEN.
This is a conditional source consumer, not the missing universal producer.
No graph node is promoted by this author packet.

## 1. The full Euler field and lawful normalizations

Define, from the same complete pair,

    V=n P Q_y-m P_y Q,
    E=V partial_x-W partial_y,
    rho=n kappa, sigma=m kappa, lambda=rho+sigma,
    Delta=rho sigma.

Direct differentiation gives

    V_x-W_y=lambda, E(P)=rho P, E(Q)=sigma Q.             (1)

Separation therefore implies

    E=(alpha(y)x+d(y)) partial_x-(A(x)+c(y)) partial_y,
    alpha=c'+lambda.                                    (2)

We may make A monic, remove its x^(r-1) term by a CONSTANT translation
of x, and absorb its constant into c. These are actual affine source
maps and nonzero scalar normalizations, not localization or formal
monicity. Under conjugacy, retain E and its original cofactors rho,sigma;
the transformed Jacobian is a nonzero constant, not necessarily kappa.
The relations div E=lambda and (1) remain valid, and x-degrees remain n,m.
Rescale output leading constants when needed; this does not change their
cofactors. Below A=x^r+sum_(i=1)^(r-2) a_i x^i with a_i in C.

At every equilibrium E=0, (1) implies P=Q=0. Differentiating (1) there
and using the invertible source Jacobian gives

    d(P,Q) dE=diag(rho,sigma) d(P,Q).                    (3)

In particular every equilibrium is nondegenerate, with determinant Delta.
This treats actual source points; no surjectivity or preimage of the
origin is assumed. Notice the exact scalar restrictions

    rho/lambda=n/(n+m), sigma/lambda=m/(n+m) in (0,1),
    Delta/lambda^2=nm/(n+m)^2 in (0,1/4].                 (4)

They are positive rational numbers even when kappa is complex.

## 2. The all-root resultant, including exceptional fibres

First assume alpha is not identically zero, and put

    H=alpha^r [ A(-d/alpha)+c ] in C[y].                 (5)

If H=0 identically, x=-d/alpha gives a curve of equilibria over
alpha!=0, contradicting (3). Hence H is nonzero, including the
possibility that it is a nonzero constant.

At a zero beta of H with alpha(beta)!=0, the unique equilibrium has
x=-d/alpha. Direct differentiation of (5) gives the identity

    alpha H'+alpha^r det(dE)(-d/alpha,y)-r alpha' H=0.

Consequently H'(beta)=-Delta alpha(beta)^(r-1); every such zero is simple.

If alpha(beta)=0 at a zero of H, then d(beta)=0. All r roots of
p(x)=A(x)+c(beta) are equilibria. They must be distinct: a multiple
root would have W_x=0 and determinant zero. At each root,

    p'(x) [alpha'(beta)x+d'(beta)]=Delta.

Subtracting r alpha'(beta) p gives a polynomial of degree at most r-1
which equals Delta at r distinct roots. Thus the polynomial identity is

    (a x+b)p'-r a p=Delta, a=alpha'(beta), b=d'(beta).    (6)

If a=0, this would make p' a nonzero constant, impossible for r>=2.
For a!=0, solving (6) gives

    p(x)=(x+b/a)^r-Delta/(r a).

Because A was depressed, b=0. In particular an exceptional fibre can
occur only when A=x^r. It then has

    c(beta)!=0, alpha'(beta)!=0, d'(beta)=0,
    -r c(beta) alpha'(beta)=Delta.                       (7)

Here alpha has order one, d has order at least two, and H has order r.
Equation (7) cancels the term of order r-1 in H'+Delta alpha^(r-1).
The latter polynomial therefore vanishes to order at least r there.
Together with the regular zeros, this proves

    H divides H'+Delta alpha^(r-1),
    deg H <= (r-1) deg alpha+1.                          (8)

The degree bound follows by comparing the leading terms if the bound
were violated; H' would be a nonzero polynomial of degree deg H-1
which could not be cancelled by Delta alpha^(r-1).

No root or exceptional vertical fibre has been discarded. Equivalently,
alpha^(r-1)/H has residue -1/Delta at each regular zero and -r/Delta
at each exceptional zero. For nonconstant H, the residue at infinity
is deg(H)/Delta. Constant H is covered by (8) without inventing roots.

## 3. Arbitrary nonlinear c forces one controlled formal branch

Suppose s=deg c>=2. Then deg alpha=s-1. If deg d<=s-1, the term
c alpha^r in (5) is uniquely highest and violates (8). Otherwise the
highest term of alpha^r A(-d/alpha) is (-d)^r; cancellation requires

    r deg d=(r+1)s-r,
    s=r k, deg d=(r+1)k-1, k>=1.                         (9)

This uses every middle term of A: their degrees are strictly lower
than r deg d, since deg d>deg alpha. It imposes no coefficient cutoff.

Actual affine changes y_old=a y+b, x_old=a^(1/r) x preserve the form
(2), monicity and depression of A, and give c_new=c(a y+b)/a.
Choose them so that c=-y^(r k)+O(y^(r k-2)). Then the equation
A(u)+c=0 has a formal root

    u=y^k+O(y^(k-2)) in C((y^-1)).

An r-th-root-of-unity scaling of x selects the root whose leading term
agrees with z=-d/alpha. Let epsilon=d+alpha u. Factoring (5) gives

    H=-epsilon alpha^(r-1) (A(z)-A(u))/(z-u).

The last quotient has nonzero leading term r y^((r-1)k), including
its coincident-root interpretation A'(u). Hence (8) implies

    epsilon=O(y^(1-(r-1)k)).                             (10)

Set v=u^(1/k)=y+O(y^-1), whose formal inverse is y=v+O(v^-1),
and write b=dv/dy=1+O(v^-2) in this field. These are injective formal
embeddings of identities on the SAME polynomial source, not new
polynomial coordinates or an integrality assertion. They preserve
x-degree and constant leading x-coefficients.

The exact conjugated field, divided by the unit b, is

    D=D0+(lambda/b)D1+(epsilon/b) partial_x,
    D0=-k v^(k-1) A'(v^k)(x-v^k) partial_x
       -(A(x)-A(v^k)) partial_v,
    D1=(x-v^k) partial_x.                               (11)

For the embedded monic F=P(x,y(v)), D F=(rho/b)F.

## 4. Use the exact Hamiltonian, not a coefficient-degree ladder

Give x weight k and v weight one. Let delta=r k-1>0. The leading part
of D0 raises weight by delta; its other terms lower that shift by at
least 2k. Define the EXACT monic polynomial

    G=(r+1) integral_[v^k,x] (A(t)-A(v^k)) dt.

Direct differentiation proves D0 G=0. Its top weighted form is

    G_top=v^(k(r+1)) T(t), t=x/v^k,
    T(t)=t^(r+1)-(r+1)t+r.                              (12)

Every constant middle coefficient of A remains in G. This exact
cancellation is the extra step needed to pass from a binomial to a
general separated W. Substituting y-dependent coefficients in A
would invalidate it.

For a homogeneous Laurent polynomial v^w R(t), the leading operator is

    L_w R=k T R'+w(1-t^r)R.

Since T'=(r+1)(t^r-1), its nonzero polynomial kernel consists of
R=constant*T^j, with w=k(r+1)j and j a nonnegative integer.
Indeed T has one double root at 1 and r-1 simple roots, so the
logarithmic derivative equation requires an integral exponent.

The largest weight of F exists and is at least kn by monicity. The
kernel classification and deg_x F=n force it to be exactly kn, with

    n=(r+1)ell, ell>=1, F_top=G_top^ell.                 (13)

Subtract the exact first integral: S=F-G^ell. In the equation for
D0 S the right side has weight at most kn. If S had a highest weight
strictly between kn-delta and kn, its top would lie in the leading
kernel, impossible: that interval is shorter than k(r+1). Therefore

    highest_weight(S)<=B=kn-delta=k(n-r)+1.              (14)

This argument absorbs all lower coefficients of G at once. It works
with the complete infinite Laurent tails; each fixed weight has only
finitely many x-monomials. No finite expansion is used as a producer.

At weight kn, only the leading operator acting on S_B remains. With
S_B=v^B R(t), U(t)=(t-1)(t^r-1), the exact cofactor equation is

    k T R'+B(1-t^r)R
        =n [kappa T-lambda U] T^(ell-1).                (15)

For k>=2 a highest-degree comparison gives deg R<=n-r: the coefficient
at degree h+r is kh-B, nonzero whenever h>n-r. For k=1 the only
additional possible degree is h=n-r+1, where that coefficient cancels.

At t=1 a zero of R of order j<=2ell-2 would give order j+1 on the
left, with coefficient r[k(r+1)j/2-B]!=0, while the right has order
at least 2ell. Thus ord_1 R>=2ell-1. At each other root zeta of T,
its right-hand order is exactly ell-1 because lambda!=0. The coefficient
( zeta^r-1 )[k(r+1)j-B] cannot vanish for j<=ell-2. Thus

    (t-1) T^(ell-1) divides R.                          (16)

The sum of these required root orders is n-r. The two limiting
coefficient bounds used here are -k-1 and -k(r+2)-1, respectively.

For k>=2, (16) and the degree bound give R=C(t-1)T^(ell-1). Substitution
into (15), retaining both independent polynomials T and U, gives

    C[k T-(k+1)U]=n[kappa T-lambda U],
    Ck=n kappa, C(k+1)=n lambda,
    lambda/kappa=(k+1)/k<2.

This contradicts lambda/kappa=n+m>=2, and excludes ALL k>=2 and r>=2.

For k=1 and r>=3, R=(t-1)T^(ell-1)(a t+b). The identity
 t(T-U)=T-r(t-1)^2 reduces (15) to

    (a+b)T-2b U-2ar(t-1)^2=n[kappa T-lambda U].

T,U,(t-1)^2 are independent for r>=3: compare the coefficients of
t^(r+1), t^r and then the quadratic. Hence a=0, b=n kappa and
lambda=2 kappa. But (13) gives n>=r+1>=4, so n+m>2. This is again
impossible. Thus every nonlinear c is excluded for every r>=3.

## 5. The genuine r=2, k=1 exception

Independence in the preceding paragraph FAILS for r=2. The first
cofactor equation alone is compatible there. Do not suppress this case.
Because A was depressed, A=x^2. Normalize c=-y^2+tau. Up to reflection
of x, the cancellation demanded by (8) forces

    alpha=-2y+lambda, d=-2y^2+lambda y+e,
    H=4(tau-e)y^2+(2lambda e-4lambda tau)y+lambda^2 tau+e^2.

If deg H=2, divisibility in (8) forces H'+Delta alpha=0, giving
 tau=Delta/4 and e=0. But then H=Delta(y-lambda/2)^2, and its
exceptional root has d'=-lambda!=0, contradicting (7).
If deg H=1, e=tau!=0, and comparing constants in
 H'+Delta alpha=(Delta/(lambda tau))H forces Delta=-2lambda^2,
contradicting (4). If H is constant, the two highest coefficients
force tau=e=0, hence H=0, also impossible. This closes the exception.
Therefore, for ALL r>=2, deg c>=2 is impossible.

## 6. Low-degree c: obtain an actual polynomial inverse

If alpha=0 identically, c=-lambda y+c0. The choice d=0 would give a
curve of equilibria. If d is nonconstant, at any zero beta of d the
r distinct roots of A(x)+c(beta) satisfy A'(x)d'(beta)=Delta. A
polynomial of degree r-1 cannot equal that same nonzero value at
r distinct roots unless it is constant, impossible for r>=2. Thus
d=d0 is a nonzero constant. A polynomial shear eta=y+h(x), solving
 d0 h'-lambda h=A(x)+c0, gives
 E=d0 partial_x+lambda eta partial_eta.
A polynomial eigenfunction of cofactor rho would require rho/lambda
to be a nonnegative integer (compare coefficients in eta and solve the
polynomial first-order equations in x), contrary to (4).

Now alpha is a nonzero constant and deg c<=1. Bound (8) forces d to
be constant: if it were nonconstant, d^r would contribute uncancelled
degree at least two to H. If c is constant, alpha=lambda, a constant
x-translation followed by a polynomial y-shear gives
 E=lambda X partial_X+gamma partial_eta.
Its polynomial eigenfunctions likewise require rho/lambda to be a
nonnegative integer (expand in X). No such P exists. A possible
curve of equilibria when gamma=0 also contradicts (3).

It remains that c=c1 y+c0 with c1!=0 and alpha=c1+lambda!=0.
There is exactly one equilibrium. Translate it to the origin. The
field is

    E=alpha X partial_X+(beta Y-g(X)) partial_Y,
    beta=-c1, g(0)=0, deg g=r,
    {alpha,beta}={rho,sigma}.                            (17)

The last assertion is (3), not an assumption about target surjectivity.
A polynomial shear Y->eta=Y+h(X) removes every coefficient g_j whose
j alpha-beta is nonzero. If beta=j alpha for an integer j>=2, the
cofactor-beta output has a nonzero linear eta coefficient, by its
invertible differential at the equilibrium. The X^j coefficient of
(E-beta) applied to that output is minus g_j times this linear eta
coefficient; no other monomial contributes. Hence g_j=0. If alpha=beta,
similarity to a scalar matrix already forces g_1=0. These arguments
remove ALL resonances, leaving an actual polynomial conjugacy to

    E=alpha X partial_X+beta eta partial_eta.            (18)

After exchanging names when necessary, let n<=m and use eigenaxes
U,V of weights n,m relative to the original kappa. For n<m the full
polynomial eigenfunction equations force

    P=a U,
    Q=b V+c U^(m/n) if n divides m, otherwise Q=b V,
    a b !=0.

For n=m both outputs are independent linear forms in U,V. Thus the
actual inverse is triangular (or linear); for instance in the former
case it is U=P/a, V=(Q-c(P/a)^(m/n))/b. Compose it with the explicit
affine and polynomial-shear inverse coordinate maps used above. This
proves both inverse compositions and all four coordinate identities.
There is no formal-to-polynomial inverse inference.

The smaller-weight output is linear in the eigenaxes. Before the last
shear those axes have x-degree at most r, and the preceding affine
maps preserved x-degree. Consequently min(n,m)<=r, as claimed.

For completeness, if an original output has x-degree one, write
P=x+p(y) after a scalar normalization. In coordinates (P,y), the
Jacobian equation gives Q=kappa y+f(P), with f polynomial, so the
inverse is immediate. Together with the existing r<=1 exclusions,
this establishes the separated-W inverse corollary in every degree.

## 7. Source contract, falsifiers, and review boundary

All actual coordinate changes above are affine or polynomial shears,
with explicit polynomial inverses. They carry S and the same literal
R=C[P,Q] by isomorphism, and carry K_source subset L_source with them.
No missing or retained prime is deleted, no quotient source is substituted,
and no cover-field element is asserted to be in S. The formal y-to-v
embedding in sections 3-4 is used only to contradict polynomial identities
when deg c>=2; all inverse construction occurs in section 6 on the actual
source. There is no branchwise gluing or finite-jet assumption.

The example P=x^r+y, Q=P^h+x, r>=2, h>=1, has J=-1 and

    W=r y+r(1-rh)x^r.

It attains the degree bound, and its inverse is x=Q-P^h, y=P-x^r.
The result is an inverse theorem, not an exclusion of every separated pair.
Replacing y by y^s, s>=2, gives the same separated shape with nonlinear
c but J=-s y^(s-1), illustrating exactly why the everywhere nonzero
source Jacobian in the exceptional-fibre argument is indispensable.

Conversely z=x+y^2, P=z^r+y, Q=P^h+z is an actual monic Keller
pair with W=r y+r(1-rh)z^r and W_xy!=0 for r>=2. Thus the separated
hypothesis is not automatic in a preselected source frame. This control
is not a counterexample to any eventual lawful source-selection theorem.

The first distinct remaining implication is to handle the y-dependent
middle x-coefficients of W, or to derive a noncircular, terminating,
actual-source reduction controlling them. The exact-Hamiltonian identity
used here cannot simply be reused with A=A(x,y); its additional parameter
derivatives must be accounted for. No proof of deg_x W>=min(n,m) for
GENERAL W is claimed, and no universal separated-frame selector is claimed.

`verify.py` checks the universal symbolic identities and bounded independent
linear-algebra controls, including a deliberately surviving r=2,k=1 cofactor
system, the false scalar exceptional-fibre control, actual inverse examples,
non-Keller examples, and mixed-W Keller examples. These executions are not
an independent mathematical review and do not prove the unbounded theorem.
The proof is the argument above. Reviewer must reconstruct (8), the complete
Laurent filtration argument (14), root orders (16), and all resonances in
(17); any failure reopens precisely that scope. Review verdict: PENDING.
