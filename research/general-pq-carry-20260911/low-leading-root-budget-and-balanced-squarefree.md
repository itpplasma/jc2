# Low leading roots and the balanced squarefree cubic

13 September 2026. PROVED HERE at the local and squarefree-family scopes
below; independent Astra/max audit PASS. Frozen mathematical base:
`1f414a95d157b598a5f718825de0e6132bea8f3e`; see
`source-reduction-wave-independent-review.md`. Unrestricted JC2 remains OPEN.

## Frozen packet

TERMINAL CLAIM: original unrestricted plane JC2 over C. The theorem in this
packet is an actual-source necessary condition, not the terminal claim and
not a Keller quotient for the remaining cuspidal family.

ESTABLISHED: literal polynomial P,Q with J_xy(P,Q)=kappa in C*, positive
x degrees p,q; the squarefree-cubic application uses the exact source and
horizontal scalar hypotheses of `nonmonic-immersed-squarefree-keller-reduction.md`.
No immersion or proper coefficient field is assumed.

FIRST GAP ADDRESSED: produce useful regularity at a low-multiplicity root
of the original leading x coefficient before a proper coefficient field
exists. The subsequent local characteristic and degree budget are proved
here directly; no horizontal finite-packet theorem is assumed.

FALSIFIER: a maximal rational Puiseux pole slope not aligned between the
two actual polynomials; a surviving slope exactly one despite a monic
logarithmic root trace; a local characteristic coefficient with an
uncancelled u pole; or specialization that changes the leading q/p ratio.

FORBIDDEN INFERENCES: p/q degrees are not target-sheet degrees; the horizontal
Kummer degree h is not d=gcd(p,q); a proper field is not assumed; a half-size
root cluster is not a strict majority; n is a rational Puiseux slope, not
an integer. Only a rational centroid's pole order is an integer.

CHECK: complete proofs below. The independent symbolic controls are only
behavioral oracles for their identities, Newton slopes, and specialization.
No control is represented as a JC2 counterexample.

## 1. The local theorem

Write

    P(x,y)=sum_(j=0)^p A_j(y)x^j,
    Q(x,y)=sum_(j=0)^q B_j(y)x^j,
    d=gcd(p,q), A=A_p, B=B_q.

At any finite rho put u=y-rho and suppose

    ord_rho A=p*lambda, ord_rho B=q*lambda,
    0<=lambda<1.                                      (1)

The equality of these ratios is automatic for a Keller pair: its highest
x Jacobian coefficient is p*A*B'-q*A'*B=0, so B^p/A^q is constant.
If p=1 or q=1, integrality of the corresponding order and lambda<1 give
lambda=0 immediately; this is the no-pole case below. In particular the
centroid statements involving generic constant terms cause no degree-one
exception.

For a generic fibre P=s, let n_P be the largest x-pole order at u=0,
measured with v(u)=1 and counted in an algebraic Puiseux field over C(s).
Use n_P=0 if there is no pole, and define n_Q similarly on Q=t. Then:

1. If max(n_P,n_Q)>=1, the maxima coincide, and

       n_P=n_Q<=d*lambda.                            (2)

2. The original residue-free centroids -A_(p-1)/(p*A) and
   -B_(q-1)/(q*B) are regular at rho whenever d*lambda<2.

3. If d*lambda<=1, all generic roots in both fibres have pole order
   strictly less than one. Both local characteristic norms are integral
   at rho. If lambda>0, there are positive integers ell_0, ell_E and
   positive integer valuation orders e_E>h_E satisfying

       d=ell_0+sum_E e_E*ell_E,
       d*lambda=sum_E h_E*ell_E.                    (3)

   In particular d*(1-lambda)>=2. Thus for d=2 no leading coefficient
   root with lambda=1/2 can occur.

No assertion in part 3 is made for d*lambda>1. Lambda=0 is retained:
then every generic x root has valuation zero, there are no escaping E,
and the second budget in (3) is zero; its strict conclusion requires
lambda>0.

### 1.1 Exact original root budget

No generic root x_j of P(x,rho+u)=s has positive u valuation. Such a root
would give s=P(0,rho), impossible for the transcendental generic s. The
constant coefficient A_0(rho+u)-s has valuation zero. The product formula
therefore gives

    sum_(j=1)^p max(0,-v_u(x_j))=p*lambda.           (4)

This includes fractional slopes and every root multiplicity. The same
formula holds with q and Q. If lambda=0, it already proves the assertions
about absence of poles and regular centroids.

### 1.2 The first Newton faces align

Suppose max(n_P,n_Q)=n>=1. At slope n use the minimum weight with

    wt(x)=-n, wt(u)=1.

The largest pole slope is exactly the first slope at which the term
A_p(u)x^p ceases to be the unique initial term when n is decreased from
infinity. This follows either directly from the Newton polygon of P-s,
or from

    n_P=max_(0<=j<p) (p*lambda-ord_u(A_j-delta_(j0)*s))/(p-j).

Only positive maxima matter. Since n>=1>lambda, the initial weight is
negative and the generic constant s is absent from this face.

At slope n both components' top-corner weights are

    mu=p*(lambda-n), nu=q*(lambda-n).

The initial Jacobian would have weight

    W=mu+nu+n-1
     =(p+q)*(lambda-n)+n-1<0.                       (5)

The last strict inequality follows from lambda<1 and n>=1. Since the
complete Jacobian is the nonzero constant kappa, the two initial forms
must have zero Jacobian.

If, for example, n_Q>n_P, the P initial form is the monomial a*u^(p*lambda)*x^p
and the Q initial form is nonmonomial. A monomial x^j*u^k commuting with
the first form must satisfy p*k-p*lambda*j=0. Its prescribed weight
k-n*j=q*(lambda-n), with lambda!=n, then forces j=q and k=q*lambda.
Thus the Q initial form could only contain its top monomial, a
contradiction. Interchanging P,Q gives the other case. Hence n_P=n_Q=n.

Let F,G be their now nonmonomial first initial forms. Their nonzero
weights satisfy nu/mu=q/p. The weighted Euler identities and J(F,G)=0
give d(G^p/F^q)=0. Thus G^p/F^q is a nonzero complex constant. Unique
factorization in C[x,u], with all monomial factors included, gives

    F=alpha*H^(p/d), G=beta*H^(q/d), H in C[x,u].    (6)

At u=1 the nonzero root levels of F have multiplicity divisible by p/d.
There is at least one such level: the first face contains the top x term
and a lower x term, so after removing a power of x its remaining factor
is nonconstant with nonzero constant coefficient. Consequently at least
p/d of the actual P=s roots have slope n. Applying (4) proves
n*p/d<=p*lambda, which is (2).

The monomial argument in this paragraph is over rational weights; it
does not restrict n to an integer.

### 1.3 Centroid regularity and removal of slope one

The centroid is the average of the actual x roots, so its pole order is
at most their largest pole order. If d*lambda<2, (2) excludes any root
pole order >=2. The centroid, being rational in y, can then have only a
simple pole. The original-source exactness theorem forces its finite
residue to vanish, excluding that simple pole. This proves part 2.

For part 3, (2) first shows that all roots in both fibres have pole order
at most one. To make the inequality strict, introduce the literal
rational coordinate

    T=u*x.

On P=s, consider the complete polynomials over C(s)((u))

    Ahat(u,T)=P(T/u,rho+u)-s,
    Bhat(u,T)=Q(T/u,rho+u).

Their exact orientation is

    J_(u,T)(Ahat,Bhat)=-kappa/u.                    (7)

All roots T=u*x_j are integral. Dividing Ahat by its leading T
coefficient A_p(rho+u)/u^p makes it monic and integral. Because the total
x-pole budget is p*lambda<p, at least one T root reduces to zero.

Apply the proved logarithmic root-trace theorem from section 1 of
`logarithmic-root-trace-primitive-elimination.md`, over an algebraic
closure of C(s) as the constant field. It forces the monic reduction to
have only one distinct root. That root must be zero, hence EVERY T root
has positive valuation. Therefore every x root has pole order <1.
The same argument applies to Q=t. No shift involving H, no approximate
Jacobian, and no omitted tail is involved in (7).

For completeness, the trace theorem needs only the following exact
calculation. Choose an antiderivative I_T=Bhat*Ahat_T. The constant
Jacobian (7) gives (I_u-Bhat*Ahat_u)_T=kappa/u. On an Ahat root, I' is
(kappa/u)T+k(u). Differences of normalized Hensel-cluster traces satisfy
(I_i-I_j)'=(kappa/u)(M_i-M_j). A Laurent derivative has zero residue,
so the constant cluster centers agree. This works over any algebraically
closed characteristic-zero constant field and retains repeated roots.

## 2. The local characteristic and both degree budgets

Assume all roots on P=s have x-pole order <1 at u=0. At fixed P=s,
the complete Keller identity gives, with the original orientation,

    d_u Q(x(u,s),rho+u)=kappa*partial_s x(u,s).       (8)

The right side has u order greater than -1: differentiation of the
Puiseux coefficients in the independent s parameter does not decrease
u valuation. A negative-order term of Q would have derivative of order
less than -1. Hence Q is regular on EVERY actual root of P=s.

Put R0=C[u]_(u). The actual characteristic norm is

    C(u,s,L)=product_(P(x,rho+u)=s)(L-Q(x,rho+u)).

The ordinary resultant formula first puts its coefficients in
C(u)[s,L], with only powers of A_p(rho+u) as possible local denominators.
All root values are u-integral by (8). Thus each coefficient has
nonnegative u valuation and

    C in R0[s,L], monic of L degree p.               (9)

This argument does not infer coefficientwise regularity of the separate
infinite root expansions. It uses a finite norm with polynomial s
coefficients.

The identity C(u,P,Q)=0 shows P(x,rho) is nonconstant. Otherwise (9)
would make Q(x,rho) satisfy a monic complex polynomial equation, hence
constant as well; then P_x and Q_x would both vanish on the original
line y=rho, contrary to the Keller identity.

### 2.1 Leading contact survives specialization

Choose a=A_p^(1/p) over the generic coefficient field and write B_q=gamma*a^q
with gamma in C*. For x roots at s=infinity, the original leading
coefficients give

    x=eta*a^(-1)*s^(1/p)+lower terms,
    Q=gamma*eta^q*s^(q/p)+lower terms, eta^p=1.

With z=s^(-1/p) and V=z^q L define

    Ctilde(u,z,V)=z^(pq)*C(u,z^(-p),z^(-q)*V).

The displayed generic root order bounds each elementary coefficient,
so Ctilde belongs to R0[z,V]. Its initial polynomial is exactly

    Ctilde(u,0,V)=(V^(p/d)-gamma^(p/d))^d.            (10)

It is independent of u and has nonzero constant term. Consequently (10)
persists at u=0. Every Puiseux root q0(s) of C(0,s,L) has a nonzero
leading term of exponent q/p. This is a monic specialization argument;
no interchange of two uncontrolled Laurent limits is used.

At any place over s=infinity of an actual residue field F containing
s,q0, write s=t^(-e). The leading q0 exponent makes e*q/p integral, so
p/d divides e. Since C is algebraically closed, summing these indices
over all places gives

    [F:C(s)] is a positive multiple of p/d.          (11)

Only the leading ratio is needed here. No full finite-packet equality,
negative-mode deletion, or identification of d with a Kummer degree is
being made.

### 2.2 Original local divisors

Let E run over the escaping places of the original extension
C(x,u)/C(P,u) above u=0. Use integer-normalized valuations

    e_E=v_E(u), h_E=-v_E(x),
    F_E=residue field, e_E>h_E>=1.

The strict inequality is exactly the pole bound already proved.
Their finite target Q values are among the roots of C(0,s,L), so (11)
gives [F_E:C(s)]=(p/d)*ell_E, ell_E>=1.

The finite line contributes degree n0=deg_x P(x,rho)>0 and is unramified
over u=0 at its generic points. Applying (10) to its parametrization
(P(x,rho),Q(x,rho)) gives n0=(p/d)*ell_0, ell_0>=1. This conclusion also
follows directly by comparing their ordinary univariate degrees.

The complete degree-p fibre above u=0 gives

    p=n0+sum_E e_E*[F_E:C(s)].                       (12)

The norm of x, equivalently (4), gives independently

    p*lambda=sum_E h_E*[F_E:C(s)].                  (13)

After division by p/d these are exactly (3). If lambda>0, some E occurs;
subtracting and using ell_0>=1 gives

    d*(1-lambda)=ell_0+sum_E(e_E-h_E)*ell_E>=2.       (14)

For d=2,lambda=1/2, (14) reads 1>=2, a contradiction.

## 3. Consequence for every squarefree cubic with gcd(p,q)=2

Now impose precisely the actual squarefree source hypotheses in
`nonmonic-immersed-squarefree-keller-reduction.md`:

    R=x*C(y)-c*y+d0, C=y^3+A*y+B squarefree, c!=0,
    H=tau*C-y/2, H'-(a'/a)*H=1,
    a=A_p^(1/p), a_+=C,
    1/H'(rho_i)=1-lambda_i,
    lambda_i=ord_(rho_i) A_p/p >=0, lambda_i!=1,
    sum lambda_i=3.

Here tau!=0, H has three distinct simple roots, and every A_p root is
one of them. These are existing proved actual-source inputs; lambda=1
is excluded by that scalar equation, not by an unproved genericity claim.
Allow every zero lambda_i and every c,d0 and Magnus parameter.

Assume d=gcd(p,q)=2. The minimal horizontal Kummer degree h divides d.
If h=1, then a is rational and a^p is a polynomial, so a itself is a
monic polynomial of degree three. The lambda_i are then nonnegative
integers different from one summing to three. Only (3,0,0) is possible.
Thus a is a cube of one linear factor; its depression makes C=y^3,
contrary to squarefreeness. Therefore h=2.

Every lambda_i is consequently a half-integer. At least two are odd
half-integers, and their sum is integral. Up to permutation the complete
list, before any exclusion, is

    (0,1/2,5/2), (1/2,1/2,2), (0,3/2,3/2).         (15)

The local theorem excludes any lambda=1/2 root of A_p. Hence only

    (lambda_0,lambda_+,lambda_-)=(0,3/2,3/2)         (16)

remains. Let rho_0 be the zero-multiplicity H root. The scalar residues
give H'(rho_0)=1 and H'(rho_+)=H'(rho_-)=-2. The equality of the latter
two cubic derivatives gives rho_++rho_-=2*rho_0. Depression of H then
gives rho_0=0 and rho_+=a0, rho_-=-a0 with a0!=0. Comparing H'(0)
and then H=tau*C-y/2 yields

    tau=-1/a0^2,
    H=-(1/a0^2)*y*(y^2-a0^2),
    C=y^3-(3/2)*a0^2*y,
    A_p=(y^2-a0^2)^(3p/2),
    B_q=gamma*(y^2-a0^2)^(3q/2), gamma!=0.           (17)

This is an actual-source theorem for arbitrary p,q with gcd(p,q)=2;
it makes no assumption on any cusp multiplicity or on immersion. It
eliminates all asymmetric squarefree leading-data strata in that family.

## 4. Exact remaining gap

The balanced stratum (17), including every cusp and every later
coefficient, remains. No proper original coefficient subfield has been
produced there. Its coefficient Kummer curve is rational, while Z=H/a
has degree two on that curve; that does not make its coefficients
invariant under the local reflection at an escaping cusp.

The previously proved majority-pole/factor/quadratic-Keller suffix still
applies if a proper ORIGINAL coefficient field is produced. This packet
neither assumes that field nor supplies a replacement quotient. The
cases d>2 and the general g*Delta>2 frontier remain outside its cubic
conclusion. No unrestricted JC2 or whole squarefree-cusp closure is claimed.

## 5. Behavioral oracle declared before execution

The companion checker independently differentiates complete polynomial
and rational controls. It predicts: exact generic degree/resultant
reciprocity for a genuine automorphism and for a rational Keller pair;
ordinary and higher Jac=t cusps with gradient resultant valuation equal
to the full derivative-gcd degree; the rational Newton slope 3/2 with
its exact root budget; a nonzero negative-weight Jacobian for deliberately
misaligned faces; monic characteristic specialization with the predicted
leading ratio; and direct verification of (17)'s scalar equation.

The Newton face and Jac=t controls are not full original Keller pairs.
The rational Keller control has an explicit source pole. The genuine
automorphism has lambda=0. Thus no finite sample substitutes for the
proof of the positive low-lambda exclusion.
