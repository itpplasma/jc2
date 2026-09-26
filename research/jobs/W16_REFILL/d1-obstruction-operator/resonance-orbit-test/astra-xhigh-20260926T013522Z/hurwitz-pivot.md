# Moving Hurwitz cover of a full delta-one source

26 September 2026. Discovery child of lead7; consumer W16_INTEGRALITY.
AUTHOR-LEVEL necessary reduction, pending independent review. Base
`8d79d4c75b1371c08145689836c485408e20c8ab`. Parent owns integration.

The full source forces a nonconstant map from the rational s-line to an
automorphism-free genus-zero Hurwitz component. More strongly, cusps incompatible
with the four source collision types below have preimages only in a set of at
most seven points. This supplies a finite, exact discriminator for each passport.
It does not exclude every passport: an explicit degree-12 Nielsen-class control
has an automorphism-free rational component with only two incompatible cusps.

## Same-source hypotheses

Keep the unchanged pair P,Q in I=C[s,t] intersect C[u,v], u=1/s,
v=s^3*t+s, with J=P_s Q_t-P_t Q_s=kappa in C*. Write

    p=dh, q=dk, gcd(h,k)=1, h,k>=2, d>=1,
    A0=alpha*r^h, B0=beta*r^k, lambda=beta^h/alpha^k,
    W=Q^h-lambda*P^k, deg_t W=w=d(hk-h-k)+2,
    n=dhk, D=n-w=d(h+k)-2, H=h+k.

Here alpha,beta are nonzero constants and r is a nonzero polynomial.
Every polynomial coefficient, termination condition, lower endpoint and literal
membership row remains imposed on these same P,Q. We deduce necessary cover
conditions; we do not reconstruct a source from an abstract cover or change its
marked t coordinate. The field K=C(s) below is only the ruling's coefficient
field, not the target function field in the mathematical contract.

## Exact rational cover and moving branch value

P,Q are coprime in K[t]. A common irreducible curve would divide their Jacobian.
They are also squarefree in K[t]: a repeated factor of either polynomial would
divide both its s and t derivatives, again contradicting J=kappa. Thus

    f=Q^h/(lambda*P^k): P1_K -> P1_K

has degree n, zero partition h^q and pole partition k^p. Its marked source
infinity maps to 1 with multiplicity exactly D; D>=3 and w>=3.

Put X=(hP Q_t-kQ P_t)/kappa and Y=(kQ P_s-hP Q_s)/kappa.
Direct cofactor multiplication gives

    E=X*d_s+Y*d_t, E(P)=hP, E(Q)=kQ, div E=H,
    f_t/f=kappa*X/(P Q), f_s/f=-kappa*Y/(P Q).          (1)

At t infinity, f-1 has order D. Hence f_t/f has order D+1, so
`deg_t X=p+q-D-1=1`, with nonzero leading coefficient. Consequently

    X=a(s)*t+b(s), a!=0,
    Y=-a'(s)*t^2/2+(H-b'(s))*t+c(s).                   (2)

These are polynomial coefficients. Define

    t*=-b/a,
    N=a^2*c+a*b*b'-H*a*b-a'*b^2/2,
    P*=P(s,t*), Q*=Q(s,t*), Lambda=f(s,t*).             (3)

P*,Q* are nonzero in K: if P*=0, (1) implies P_t(s,t*)=0 unless
Q*=0, violating respectively squarefreeness or coprimality; similarly for Q*.
At t*, Y=N/a^2 and the eigenfunction equations give

    (N/a^2)*P_t(s,t*)=hP*,
    (N/a^2)*Q_t(s,t*)=kQ*.                             (4)

Thus N is not identically zero, and both displayed t derivatives are nonzero
in K. The chain rule, including the moving t*, now gives the exact formula

    Lambda'/Lambda = -kappa*N/(a^2*P*Q*) != 0.          (5)

There is no missing t*' term: f_t(s,t*)=0. In characteristic zero Lambda is
nonconstant, so it is generically distinct from 0,1,infinity. The simple zero
of X at t* gives ramification index two there. Every finite zero of W is
simple generically, since any repeated zero would force Lambda=1 identically.
The complete generic passport, with the fourth value ordered and moving, is

    0: h^q; infinity: k^p; 1: (D,1^w); Lambda: (2,1^(n-2)).  (6)

All source roots are retained. Its indices sum to
(n-q)+(n-p)+(D-1)+1=2n-2. There is no other ramification.

A denominator-free form useful for a future coefficient-to-cover adapter is

    U=a^p*P(s,-b/a), V=a^q*Q(s,-b/a) in C[s],
    Lambda=V^h/(lambda*U^k),
    h*U*V'-k*V*U'=-kappa*N*a^(p+q-2).                 (7)

Common factors of U,V have not been canceled in this identity.

## The exceptional set and an independent residue check

The top t coefficient of E(P)=hP gives a'/a=2r'/(d*r).
Thus a and r have exactly the same finite roots, including the case that
both are constant. The second chart has J_(u,v)=-kappa*u, so its cofactor
formula implies uE(u) is polynomial. The exact substitution gives

    uE(u)=-u^6*a(1/u)*v+u^5*a(1/u)-u^3*b(1/u).

In particular deg a<=6. No classification of r or profile-specific exclusion
is used. Retain B={finite roots of a} union {s=infinity}; write R for the
number of distinct finite roots of a, so |B|=R+1<=7.

For use in counting common-zero collisions, the provisional residue conclusion
can be proved directly from the full source. Every affine zero z of E satisfies
P(z)=Q(z)=0. Differentiating its eigenfunction identities gives

    d(P,Q)(z)*dE(z)=diag(h,k)*d(P,Q)(z).

Thus each zero is isolated and simple, with determinant hk. If a(s0)!=0,
zeros of E are exactly zeros of N, and differentiation along t=-b/a gives
`det dE=-N'(s0)/a(s0)`. Such roots of N are simple, with

    N'(s0)=-hk*a(s0), Res_(s0)(a/N ds)=-1/(hk).         (8)

The fibers over roots of a require all of the following cases. Let their
multiplicity in a be m.

* If b(s0)!=0, ord_(s0) N=m-1, including order zero when m=1;
  the form a/N ds is regular there.
* If b(s0)=0 and m=1, Y on the fiber is a quadratic. A repeated root
  contradicts determinant hk. At its two distinct roots the eigenvalues
  X_s=a'*t+b' each belong to {h,k}, whereas their sum is 2H. This is
  impossible because h,k>0. This case cannot occur.
* If b(s0)=0 and m>=2, Y on the fiber is (H-b'(s0))*t+c(s0).
  When b'(s0)=H,c(s0)=0 there is a curve of zeros. When b'(s0)=H and
  c(s0)!=0, restriction of the eigenfunction equations gives
  c(s0)*P_t=hP and c(s0)*Q_t=kQ on the whole fiber. A polynomial
  solution to either constant-translation equation is zero. Both outputs
  would vanish on that fiber, contradicting J=kappa. Thus the zero-free
  exceptional operator fiber retained in the provisional packet is
  excluded once the full polynomial eigenfunctions are required.
* In the remaining case put beta0=b'(s0). The single fiber zero and its
  spectrum force beta0 in {h,k}; in particular b has a simple root.
  Expanding N gives

      ord_(s0) N=m+1,
      Res_(s0)(a/N ds)=1/[beta0*((1-m/2)*beta0-H)]<0.   (9)

These exhaust the finite poles. If deg N>=deg a+2, the residue at infinity
is zero. There must be a finite pole: otherwise there is no shared a,b root,
and all roots of N lie on a with total multiplicity at most deg a-R.
The nonempty sum of negative rational residues cannot be zero. Therefore

    N!=0, deg N<=deg a+1<=7.                           (10)

If C counts the distinct shared roots of a,b, the exact root multiplicities
above give, for M the number of roots of N off a,

    M=deg N-deg a+R-2C <= R+1-2C <=7.                 (11)

This reconstructs the part of the provisional theorem used here. It does not
promote that packet or claim a source exists for any admissible operator.
