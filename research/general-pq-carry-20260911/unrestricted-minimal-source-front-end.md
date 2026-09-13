# Unrestricted minimal counterexamples enter the literal source chart

13 September 2026. PROVED HERE at the stated existential scope;
independently audited. Original unrestricted JC2 remains OPEN.
Review source base: ac0e98056e782a35b36ec6c7e045ff5173bf9703.

## 1. Exact claim and packet

If a polynomial Keller counterexample over C exists, choose one minimizing
deg(P)+deg(Q) among ALL polynomial Keller counterexamples, with nonzero
constant Jacobian allowed. Then invertible polynomial source and target
transformations, with their exact effects specified below, produce a
counterexample with

    0<alpha<beta, gcd(alpha,beta)=1, beta>=2,
    Delta=beta-alpha,
    q>p>=2, p does not divide q,
    n=beta*p, m=beta*q,

where gcd(p,q) is unrestricted, such that

    top(P)=(x^alpha*y^beta)^p,
    top(Q)=(x^alpha*y^beta)^q,
    supp(P) subset [0,alpha*p] times [0,beta*p],
    supp(Q) subset [0,alpha*q] times [0,beta*q],
    [y^n]P=x^(alpha*p), [y^m]Q=x^(alpha*q),
    j-i<=p*Delta on supp(P), j-i<=q*Delta on supp(Q).

After a further constant source translation of y, there is a constant
kappa0 such that the LITERAL pullbacks

    x=z^beta, y=z^(-alpha)*t-kappa0*z^(-beta),
    A(z,t)=P(x,y), B(z,t)=Q(x,y)

have A monic depressed of t degree n and B monic of t degree m. If
J(P,Q)=kappa!=0, their full Jacobian is

    J_(z,t)(A,B)=kappa*beta*z^(Delta-1).

The source-character and marked two-ended polynomial support conditions
in section 6 hold. Thus these are precisely the literal chart and source
rectangle hypotheses used by the recent source endpoint, characteristic,
contact and finite reconstruction theorems. Their additional gcd(p,q)=1
hypotheses, when present, are NOT produced by this front-end.

Using the separately audited actual-source residue theorem then gives
kappa0=0 and the monomial zero endpoints. That last invocation is stated
separately; it is not used circularly to construct the chart.

TERMINAL CLAIM: unrestricted original JC2 with all four polynomial inverse
identities, or a genuine polynomial Keller counterexample.

ESTABLISHED PREMISES: the positive-weight rational-slice/pole-removal
theorem, its quadratic eigenform argument, and the rectangle theorem at
their independently reviewed scopes; the direct one-sided alignment and
signed-strip proofs whose exact uses are reconstructed below.

FIRST GAP CLOSED BY THIS PACKET: existential unrestricted minimal-
counterexample coverage of the literal source chart, without assuming a
GGV standard pair, a fixed degree pair, or a generic coefficient stratum.

FALSIFIER: a degree-increasing normalization, a lost common power or zero
stratum, a missing Q weighted-degree bound, or any source multiplication
mistaken for a polynomial coordinate transformation.

CHECK: complete degree accounting and explicit invertible transformations.
This does not prove emptiness of the resulting arbitrary-parameter chart.

## 2. Minimality and affine normalization

A counterexample means a pair with nonzero constant Jacobian that is not
a polynomial automorphism. Invertible polynomial source and target maps
preserve this property in both directions by composition of their
polynomial inverses. The possible degree sums are positive integers, so
a globally minimal counterexample exists if any counterexample exists.

Order its target components so N=deg(P)<=M=deg(Q). Neither degree is one:
a linear component can be made a source coordinate by an affine change,
after which the constant Jacobian makes the other component affine in the
remaining variable, with a polynomial inverse. Thus N>=2.

Ordinary leading commutation gives, when N divides M,

    Q_M=c*P_N^(M/N), c!=0.

Indeed the leading bracket vanishes and Euler plus factorization makes
the irreducible multiplicities proportional. The displayed conclusion
follows when M/N is integral. The TARGET shear

    (P,Q) -> (P,Q-c*P^(M/N))

has polynomial inverse (S,T)->(S,T+c*S^(M/N)), leaves the first degree N
unchanged and strictly lowers the second degree M. This contradicts
minimality. It includes the equal-degree case. Consequently

    2<=N<M, N does not divide M.                         (1)

Choose a source direction at which both nonzero top forms are nonzero;
only finitely many directions are excluded. An invertible linear SOURCE
map makes this the x direction. Constant nonzero TARGET scalings then
make the x^N and x^M coefficients equal to one. The x^(N-1) coefficient
of P is affine in y. A SOURCE affine substitution x->x-a(y)/N removes
it, where a(y) is that coefficient. Its inverse is x->x+a(y)/N because
y is fixed. All these changes preserve both ordinary degrees exactly.
We now have

    P=x^N+sum_(j=2)^N p_j(y)*x^(N-j), deg_y p_j<=j,       (2)
    Q=x^M+lower x powers, deg(Q)=M.

Not every p_j is constant: otherwise P is a univariate polynomial in x,
and P'(x)*Q_y=kappa would force P' to be a unit, contradicting N>=2.

## 3. The complete positive-weight split

Put

    delta=max_(p_j nonconstant) deg_y(p_j)/j=u/v,

in lowest positive terms. Then 1/N<=delta<=1. Use weights
wt(x)=u, wt(y)=v. The weighted top of P has degree D=N*u, contains
the pure monomial x^N and at least one monomial involving y.

Here is the Q bound that must not be assumed from P alone. Let M_w be
the weighted degree of Q. Since Q contains x^M, M_w>=M*u. Also v<=N*u,
so

    D+M_w-u-v >= (M-1)*u >0.

The highest weighted bracket therefore vanishes. Weighted Euler and
unique factorization give a common primitive weighted homogeneous H and
positive integers a,b with P_D=c1*H^a and Q_(M_w)=c2*H^b. Primitive
means gcd of the irreducible-factor multiplicities is one. Since P_D
has a pure x term, H has a pure x term. Its power in Q_(M_w) is a
nonzero pure x term whose exponent is M_w/u. Ordinary degree(Q)=M
implies M_w/u<=M. Therefore

    M_w=M*u.                                             (3)

No coefficient of Q was deleted in this argument.

The reviewed positive-weight rational-slice/pole-removal theorem supplies
a POLYNOMIAL S of weight u+v with

    [S,H]=lambda*H, lambda!=0.                           (4)

Its hypotheses are precisely the actual Keller pair, positive coprime
weights and the primitive common top H just established.

If u,v>1, the only monomial of weight u+v is xy. At a fixed positive
weight, distinct monomials have distinct eigenvalues for [xy,-]. Thus
(4) forces H to be a monomial. This contradicts the two different
monomials in P_D. Since u<=v, the remaining cases are u=v=1 and
u=1,v>=2.

For u=1,v>=2 the nonmonomial weighted homogeneous H, which has a pure
x term, factors into a power of x and factors x^v+c_j*y with c_j!=0.
Choose one factor x^v+c*y. The SOURCE map

    x -> x, y -> (Y-x^v)/c

is a polynomial automorphism with inverse Y=x^v+c*y and determinant
1/c. This factor changes from degree v to degree one. Every other top
factor has transformed ordinary degree at most its weight. Both P_D
and Q_(M_w) contain a positive power of the chosen factor, so their
transformed ordinary degrees are strictly below N and M respectively.
All lower weighted monomials have weights at most N-1 or M-1, by (3),
and their transformed ordinary degrees are at most those weights.
Hence the COMPLETE transformed pair satisfies

    deg(P_new)<=N-1, deg(Q_new)<=M-1.

Its determinant is still a nonzero constant, and counterexample status
is preserved by the displayed inverse. Global minimality rules it out.
Thus necessarily delta=1.

## 4. Why both primitive ordinary multiplicities are positive and unequal

With u=v=1, S in (4) is a homogeneous quadratic. Its Hamiltonian on
linear forms is a trace-zero 2-by-2 matrix. If that matrix is nilpotent,
its induced derivation on each homogeneous polynomial space is
nilpotent and cannot have the nonzero eigenvalue in (4). Otherwise its
two eigenvalues are distinct nonzero opposites. Choose independent
eigen-linear-forms L1,L2. Their monomials of one fixed total degree
have distinct eigenvalues, so

    H=c*L1^alpha0*L2^beta0,
    alpha0,beta0>=0, alpha0!=beta0.

If one exponent were zero, primitiveness would force the other to be
one. Because P_N has a pure x^N coefficient, this would make P_N a
normalized power (x+d*y)^N. Its x^(N-1)*y coefficient is N*d, whereas
(2) is depressed. Thus d=0 and P_N=x^N. This contradicts the nonconstant
extremal part at delta=1. Consequently BOTH exponents are positive.
Primitiveness now gives gcd(alpha0,beta0)=1.

An invertible linear SOURCE map aligns L1,L2 with coordinate variables;
constant TARGET scalings absorb the two nonzero leading coefficients.
Exchange SOURCE variables if necessary, setting

    alpha=min(alpha0,beta0), beta=max(alpha0,beta0).

These are positive, unequal and coprime, so beta>=2. The top forms are
(x^alpha*y^beta)^p and (x^alpha*y^beta)^q, with

    N=(alpha+beta)*p, M=(alpha+beta)*q.

Equation (1) gives q>p>=2 and p not dividing q. Nothing implies that
gcd(p,q)=1, and no such restriction has been made.

## 5. Rectangles, arbitrary-power alignment and the signed strip

Apply the reviewed rectangle theorem to these actual top forms. Its
positive primitive multiplicities hypothesis is now proved. It yields
the FULL source rectangles in section 1, without minimality, truncation
or a hypothesis on gcd(p,q).

For completeness, the noncoprime one-sided alignment used next works as
follows. Let U=[y^(beta*p)]P and V=[y^(beta*q)]Q and d=gcd(p,q).
The top Jacobian row gives qU'V-pUV'=0, hence U=h0^(p/d), V=h0^(q/d)
with h0 monic of degree alpha*d. Let r be the gcd of beta*d and all
root multiplicities of h0. Since r divides alpha*d and beta*d, r|d.
Set s=d/r and h0=f^r. Then f has degree alpha*s and

    H0=f(x)*y^(beta*s),
    U*y^(beta*p)=H0^(p/s), V*y^(beta*q)=H0^(q/s).

The gcd of beta*s and the root multiplicities of f is one, so the
rational y-homogeneous centralizer is exactly the constant integer
powers of H0. Full finite leading subtraction against Q therefore
gives A(x) in C(x) satisfying

    beta*s*A' - A*f'/f = lambda, lambda!=0.

At a finite pole of A with order k<0, the coefficient beta*s*k-e at
a root of f of multiplicity e>=0 cannot vanish. Thus A is polynomial.
A leading degree ell>1 could cancel only if beta*ell=alpha, impossible
because beta>alpha. A constant cannot solve the equation either, so
A is linear. All roots of f are roots of A and therefore coincide.
Primitiveness then forces s=1. A constant SOURCE translation of x
produces U=x^(alpha*p) and V=x^(alpha*q), preserving the rectangles
and ordinary top forms. This covers EVERY gcd(p,q).

Now apply the signed-strip theorem to the aligned actual pair. Its
first-transition argument concerns weights (-r,s) with s>r>0. At a
hypothetical transition above slope one the common primitive face has
largest-y corner (A,D) with D>A>=1. The rational-slice equation is

    N*a'-(s-r)*(f'/f)*a=nonzero constant,
    N=s*D-r*A, 0<(s-r)*D<N, f(0)=0.

Finite poles are impossible; the strict inequality forces polynomial
a to have degree one; every root of f must be its root. Thus f is a
monomial and the alleged nonmonomial transition is impossible. It
follows that j-i<=p*Delta and j-i<=q*Delta on the two full supports.
No new pair has been made from a truncated face.

## 6. Literal monic chart and exact source polynomiality

Put n=beta*p. The rectangle and strip give

    [y^(n-1)]P=a*x^(alpha*p-1)+b*x^(alpha*p).

The constant SOURCE translation y->y-b/n removes b. It preserves
ordinary degrees, both rectangles, both aligned top y coefficients and
the strip (which is closed under decreasing y exponents). Set
kappa0=a/n. Direct substitution now gives the monic depressed A and
monic B stated in section 1, with all coefficients Laurent polynomials
in z. No original component has been multiplied by x, z or any
source-dependent unit. The substitution has source Jacobian
beta*z^(Delta-1), giving the stated full bracket by the chain rule.

For every beta-th root of unity zeta,

    A(zeta*z,zeta^alpha*t)=A(z,t),
    B(zeta*z,zeta^alpha*t)=B(z,t).

These are the actual source invariances, not a Kummer-sheet assertion.
Set w=z^Delta*t=xy+kappa0. The AUXILIARY hatted polynomials are

    Ahat=x^(p*Delta)*P(x,(w-kappa0)/x),
    Bhat=x^(q*Delta)*Q(x,(w-kappa0)/x).

The signed strip makes them polynomial in x,w, monic of w degrees n,m;
Ahat is depressed. If Ahat=sum_r a_r(w)*x^r, then the original
rectangles give exactly

    deg_w(a_r)<=n-r,
    (w-kappa0)^max(p*Delta-r,0) divides a_r(w).             (5)

The analogous assertions hold for Bhat with q,m. In the monic indexing
Ahat=w^n+sum_j uhat_j(x)*w^(n-j), this implies

    uhat_j in C[x], deg_x(uhat_j)<=j.

Conversely (5) reconstructs original monomials
x^(r+j-p*Delta)*y^j in the required rectangle. Thus these are full
marked original-plane descent conditions, not only endpoint data.

The hatted pair is not a new Keller pair and is not used as one. The
only multiplicative normalization here defines auxiliary polynomials;
the chart theorem always uses A=P and B=Q literally.

The separately audited actual-source residue theorem now applies and
forces kappa0=0, Ahat(0,w)=w^n and Bhat(0,w)=w^m, uniformly in p,q.
This invocation strengthens the already constructed chart. In the
alpha>=2 part one may also align the opposite top row using the
symmetric boundary theorem; no such extra alignment is needed above.

## 7. Supporting files and exact review provenance

All hashes are SHA256 at the source base printed above.

- `research/tail-compatibility-20260910/positive-weight-reduction.md`,
  sections 1-2 (rational slice and polynomial pole removal), with
  sections 3-5 supplying the independently checked split/eigenform
  argument. Hash:
  da54ae34d407174f7f92748386c0ddc39834a50365877e6a112086020cb8fe3f.
  `positive-weight-principle-review.md` gives PASS on this exact hash,
  including the final section 5; review hash
  de78103d6f08d0911b690bcc6f4c8b1071fd5d843d61c220d2bf12c3e6962ea7.

- `research/two-line-compatibility-20260910/outer-face-elimination.md`,
  sections 1-2. Hash:
  fcf9045c55670265c8ae4a278ba3f61e63a96d910becc0599701ae5ded1e012e.
  `outer-face-independent-audit.md` gives PASS on this exact hash;
  review hash
  77cfe888fd0205aa78b4989b1cad4f01c23d719b6aa96d35995b84ace1f1f38e.

- `research/pole-local-resonance-20260910/boundary-and-ramification.md`,
  sections 1-2, hash
  eef30a9ec71d2095bd0ead0d0795ebc6963a5a9ae311e94f97589f0f30e7d932.
  The wider file retains its earlier AUTHOR PROOF scope. Section 5
  above reconstructs its needed one-sided arbitrary-power proof, now
  independently audited as part of this theorem. The older zero-weight
  audit covers only gcd(p,q)=1 and is NOT used as review of this extension.

- `research/signed-weight-resonance-20260910/README.md`, sections 1-3,
  hash
  3ee6313e25950e649b585a4881c9b070f3b118597ac03e207c558e93673b772b.
  The wider file retains its earlier AUTHOR PROOF scope. The complete
  sections 1-3 signed-strip argument and its application in sections 5-6
  above were independently reviewed for this theorem; its checker is
  supplementary exact computation, not that review.

- Only for the final strengthening kappa0=0 and monomial endpoints:
  `research/general-pq-carry-20260911/logarithmic-root-trace-primitive-elimination.md`,
  actual-source residue and endpoint theorem, hash
  71c3556ee8b6b900e23955c7ae102e6103001ae19c5213827109093b7923f07b.
  Current PLAN records the source theorem independently audited. It
  is not a premise of sections 2-6 before that final strengthening.

The GGV finite-tail equivalence, standard-pair reductions, complete-chain
enumerations and degree-adapter theorem are unnecessary for this proof.
No external literature theorem is newly imported.

The independent review of this complete front end returned PASS, including
the arbitrary-gcd extension and the complete signed-weight application.
Its frozen candidate SHA256 is
`a2476fc2e317b70783012b94a7671a40da851a3e3b4e5d3d70654b214d0fe78a`;
review SHA256 is
`9c609fe16bb9c87cd3be3459725f7407d8e6b89d705d59c03d017537ee23c904`.
The reviewer checked all seven supporting hashes, all transformations and
all zero/multiplicity strata, plus twenty genuine Keller shear controls
and an independently composed literal chain-rule control. The written
proof and hypothesis audit, not those finite controls, establish coverage.

## 8. Nonclaims

This is existential coverage of a globally minimal counterexample,
not a claim that every original input already has these coordinates,
nor a gcd-restricted induction. Reciprocal-slope branches admit a
displayed strict reduction and hence cannot be globally minimal; the
surviving changes preserve both ordinary degrees.

The chart remains an arbitrary-parameter residual problem. Polynomiality
of a subsequent approximate root is not by itself a polynomial source
automorphism, a target shear, a Keller mate, or a strict degree decrease.
No such final reduction is asserted by this front-end theorem.
