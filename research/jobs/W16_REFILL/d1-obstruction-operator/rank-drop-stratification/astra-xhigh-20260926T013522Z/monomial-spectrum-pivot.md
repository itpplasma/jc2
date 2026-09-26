# Monomial Euler spectrum obstruction and the single-cubic corollary

26 September 2026. **AUTHOR-LEVEL; pending fresh independent review.**
Consumer: W16_INTEGRALITY only. Mode/result: common subclass obstruction
and exact exclusion of the unassigned single-cubic operator profile.
Base: `8d79d4c75b1371c08145689836c485408e20c8ab`.

## Frontier and dependencies

TERMINAL CLAIM: over C, the monomial operators below cannot carry the two
eigenpolynomials of weights h,k with nonzero constant Jacobian. The reviewed
marked-chart hypotheses reduce every operator with a=C(s-r0)^3 to this class.
ESTABLISHED INPUT: `lead-euler-residue.md` and its independent PASS review in
the sibling `prefix-lift-boundary/astra-xhigh-20260926T013522Z/` packet.
CHECK: exact formal uniqueness, nontermination, lawful coordinate translation,
and every degree of the off-a polynomial q; no finite degree cutoff is used.
FORBIDDEN INFERENCES: arbitrary eigenvalues from specified ones; existence of
zeros without proof; a new marked chart from an analysis-only translation.

## 1. Common theorem and the precise Jacobian quantifier

Let m>=2 be an integer, C in C nonzero, h,k>=2 coprime integers,
H=h+k, beta in {h,k}, and gamma=H-beta. On C[x,t] put

    E = beta*x*d_x + gamma*t*d_t
        + C*x^(m-1)*t*(x*d_x - (m/2)*t*d_t).             (1)

Then the formal eigenspaces of weights beta and gamma in C[[x,t]] are
one-dimensional, with bases X and T given below. X is never polynomial.
Consequently the polynomial eigenspace of weight beta is zero. In particular:

* There is no pair of nonzero polynomial eigenfunctions of weights h,k;
  a fortiori none whose Jacobian is a nonzero polynomial.
* There is no polynomial eigenfunction pair of any weights with Jacobian
  equal to a nonzero constant.

The second claim does NOT exclude a nonconstant nonzero Jacobian for other
weights. An explicit such control is given below.

### Exact formal solutions

Set z=x^(m-1)*t and A=H+(m-2)*beta=(m-1)*beta+gamma>0. Directly from (1),

    E(z)=A*z+B*z^2,                B=(m-2)*C/2.

For m>2, with W=1+(B/A)*z, formal binomial series give

    X=x*W^(-2/(m-2)),              T=t*W^(m/(m-2)).      (2)

For m=2 they give instead

    X=x*exp(-C*x*t/H),             T=t*exp(C*x*t/H).      (3)

Indeed E(x)=x*(beta+C*z) and E(t)=t*(gamma-m*C*z/2).
For X=x*f(z), E(X)=beta*X is exactly
`(A+B*z)*f'=-C*f`; for T=t*g(z), the other equation is
`(A+B*z)*g'=(m*C/2)*g`. The constant terms f(0)=g(0)=1 determine
(2), and with A=H,B=0 determine (3). Thus E(X)=beta*X, E(T)=gamma*T.
Both coordinates have their indicated linear terms and higher total degree
at least m+1. Direct differentiation also gives J(X,T)=1 as a formal series:
for m>2, f*g=W and
`1+z*((m-1)*f'/f+g'/g)=1/W`; for m=2 both factors are 1.

### Uniqueness and possible mixtures

Write E=L+D with L=beta*x*d_x+gamma*t*d_t. D sends a homogeneous
polynomial of total degree n to one of degree n+m (or to zero).
If F is a formal eigenfunction of weight nu in {beta,gamma}, its constant
term vanishes. Its lowest nonzero homogeneous term therefore satisfies
`L(F_n)=nu*F_n`, so each monomial x^i*t^j in it has

    i*beta+j*gamma=nu,              i,j>=0.               (4)

Because beta,gamma>0, beta!=gamma, and neither divides the other, the only
solution for nu=beta is (i,j)=(1,0), and for nu=gamma it is (0,1).
For example, in the first case any i>=1 forces i=1,j=0; with i=0 the
equation would assert gamma divides beta. Thus every nonzero eigenfunction
of either weight has its forced, nonzero linear term. Subtracting its scalar
multiple of X or T leaves an eigenfunction without a linear term, which the
same argument forces to be zero. This proves uniqueness for all formal
series, including possible mixtures and series vanishing to higher order.
It does not assume polynomial completeness or convergence. Coprimality and
h,k>=2 are used here only to guarantee the displayed nondivisibility.

For clarity, X,T also form formal coordinates: their linear part is the
identity, so recursive inversion in total degree exists. In these coordinates
E is beta*X*d_X+gamma*T*d_T, and all formal weight-nu eigenfunctions are
finite sums of X^i*T^j satisfying (4). Positivity makes this set finite.
For nu=beta,gamma the same computation rules out every additional mixture.

### Nontermination and the two Jacobian conclusions

For m>2 put rho=2/(m-2)>0. The coefficient of x*z^n in X is

    (-1)^n * rho*(rho+1)*...*(rho+n-1)/n! * (B/A)^n,

with the empty product 1. It is nonzero for every n>=0, since B/A!=0.
These are distinct monomials x^(1+(m-1)*n)*t^n. For m=2 their coefficients
are (-C/H)^n/n!, again all nonzero. Therefore X is not polynomial.
The first conclusion follows from the formal uniqueness just proved.
T does terminate for m=3,4; no nontermination claim for T is needed.

For the second conclusion, suppose E(F)=lambda*F, E(G)=mu*G and
J(F,G)=kappa in C nonzero. Since E(0)=0, differentiation at the origin gives

    d(F,G)(0)*diag(beta,gamma)=diag(lambda,mu)*d(F,G)(0).

The derivative matrix is invertible, so {lambda,mu}={beta,gamma}.
This returns to the first conclusion, without assuming the eigenweights.
In fact J(F,G)(0)!=0 alone suffices for this reduction.

Here is why “nonzero J” cannot be unrestricted shorthand. For every m>2,

    U=x^m*t^2=X^m*T^2,
    V=t^(m-2)*W^m=T^(m-2)

are polynomial eigenfunctions of weights m*beta+2*gamma and (m-2)*gamma.
Their Jacobian is
`m*(m-2)*x^(m-1)*t^(m-1)*W^(m-1)`, nonzero but vanishing at the origin.
Thus the broad arbitrary-weight/nonconstant-J claim would be false.

## 2. Exact single-cubic corollary

Assume the unchanged same-pair hypotheses of the reviewed input: P,Q belong
to `C[s,t] intersect C[u,v]`, where u=1/s, v=s^3*t+s; J(P,Q)=kappa!=0
is constant; p=dh,q=dk with integer d>=1 and h,k>=2 coprime; their top t-forms
are alpha1*r^h*t^p, alpha2*r^k*t^q with nonzero scalars alpha1,alpha2;
and `deg_t(Q^h-lambda*P^k)=d*(hk-h-k)+2` for the leading cancellation
scalar lambda. Impose the additional profile condition that its associated
Euler operator has `a(s)=C*(s-r0)^3`, C!=0. Then no such pair exists.

The reviewed theorem supplies E(P)=hP, E(Q)=kQ, and

    E=(a*t+b)*d_s+(-a'*t^2/2+(H-b')*t+c)*d_t,
    N=a^2*c+a*b*b'-H*a*b-a'*b^2/2 != 0,
    deg N<=deg a+1=4,                                    (5)

with determinant hk at every affine zero of E. Its ORIGINAL marked-chart
bounds are `deg b<=4`, b_4=a_6 and c=-a_6*s+a_5/2-b_3.
Since a is cubic, they give deg b<=3 and c=-b_3 constant.

### Analysis-only recentering and the high coefficients

Now set x=s-r0, leaving t untouched. This polynomial translation has
Jacobian 1 and preserves eigenfunction equations, polynomiality and the
constant Jacobian. The marked chart is still
`u=1/(x+r0), v=(x+r0)^3*t+(x+r0)`; it is NOT reset to the chart with x.
The cubic leading coefficient of b is unchanged by this translation, and
c is constant. Thus, writing the translated coefficients afresh,

    a=C*x^3, b=b3*x^3+b2*x^2+b1*x+b0, c=-b3,
    N=C*x^2*(C*x^4*c+x*b*b'-H*x*b-3*b^2/2).              (6)

The coefficient of x^8 in N is (3/2)*C*b3^2. By deg N<=4 it vanishes,
so b3=0 and hence c=0. With b3=c=0, the coefficient of x^6 in N is
(1/2)*C*b2^2, so b2=0. No chart law is reapplied after recentering.
We obtain exactly

    b=b1*x+b0, c=0, N=C*x^2*q(x),
    q2=-b1^2/2-H*b1,
    q1=-(2*b1+H)*b0, q0=-3*b0^2/2.                      (7)

### Complete b0!=0 split, without an attainment assumption

Here q0!=0, so q is nonzero and all its roots are off x=0. For EVERY
root r of q, a(r)!=0 and the explicit point (r,-b(r)/a(r)) is a zero
of E: substitution gives E(t)=N(r)/a(r)^2=0. This construction, not a
surjectivity assumption for (P,Q), supplies the affine zero. The reviewed
determinant identity then gives

    hk=-N'(r)/a(r)=-q'(r)/r, hence q'(r)+hk*r=0.         (8)

In particular q'(r)!=0, so all roots of q are simple.

* Degree 2: its two distinct roots force the polynomial q'+hk*x, of
  degree at most 1, to vanish identically. Therefore q1=0 and
  2*q2+hk=0. Since b0!=0, q1=0 gives b1=-H/2 and q2=3*H^2/8.
  This contradicts 2*q2+hk=3*H^2/4+hk>0.
* Degree 1: q2=0 forces b1=0 or b1=-2*H. Its unique root is -q0/q1.
  Equation (8) gives q1^2-hk*q0=0. After division by b0^2!=0 this is
  `(2*b1+H)^2+3*hk/2=0`, respectively H^2+3*hk/2=0 or
  9*H^2+3*hk/2=0, both impossible.
* Degree 0: q1=q2=0 would give b1=-H/2 and q2=3*H^2/8!=0.
  Thus even the zero-free constant-q case is absent.

These cases exhaust q; no generic degree or root-attainment hypothesis
has been used. Consequently b0=0.

### Common-root fibre and the zero-free exception

With b=b1*x, the restriction of E to x=0 is `(H-b1)*t*d_t`.
Before using c=0, the general common-root alternatives must be retained:
if b1=H and c!=0 the restriction is c*d_t and has no zero; if b1=H
and c=0 the whole fibre is zeros. Here (6) has PROVED c=0, so the
zero-free alternative is unavailable. The zero line in the second case
contradicts the reviewed necessary simple-zero spectrum. Hence b1!=H.
There is then a zero at (0,0), whose linearization is
diag(b1,H-b1). Its spectrum must be {h,k}, so b1=beta in {h,k}.
The entire operator is now precisely (1) with m=3. The common theorem
excludes its required eigenpair P,Q and proves the corollary.

## 3. Evidence, scope and remaining gap

The proofs above are over C, use exact identities, and keep C and the
Jacobian constant nonzero. Formal denominators are the nonzero scalars
A,H and units with constant term 1. In the cubic split division by r or
q1 occurs only where its nonvanishing was proved; b0^2 is divided out only
inside b0!=0. No generic localization loses an exceptional stratum.

Exact raw-operator checks passed for both eigenfunction jets through six
nonlinear levels (m=2..8; weights (2,3),(3,2),(2,5),(5,2)), whole polynomial
controls, the symbolic cubic identities, and the zero-free exception.
Sign, C=0 and resonance mutations exercise the relevant hypothesis boundaries.
These are corroboration, not the universal proof. Script and output are in
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-7/monomial-spectrum-scratch/`.
Their hashes, exact input/result hashes and a reconstructing patch are recorded
in the adjacent `monomial-spectrum-freeze.json`; no shared state was changed.

This is a common operator-subclass theorem plus the single-cubic corollary.
It does not assert completeness, local finiteness, a polynomial group action,
a bound on arbitrary polynomial eigenweights, other-chart admission, global
integrality or JC2. No other operator profile is solved in this packet;
in particular the [4],[6] work and lead1's original profiles are untouched.

FIRST GAP: none in the stated author-level proofs. Fresh independent review
is still required before promotion. For the broader consumer, entrance of
other surviving operators into an obstructed subclass remains open, as does
the separate actual-source admission problem outside the specified chart.
