# Extra normal-parameter symmetry forces an actual unramified boundary orbit

1 October 2026. Controller candidate, fresh independent review pending.
Same W16_GLOBAL/algebra/global-obstruction-descent consumer / U3.
This is a global necessary constraint, not a JC2 proof.

## Contract and theorem

Let P,Q in S=C[x,y] have J_xy(P,Q)=kappa in C*. Put R=C[P,Q],
K=Frac(R), L=Frac(S), and N the finite normalization of R in L.
Use the actual open X=Spec(S) in Z=Spec(N). Let M be any actual missing
prime with an admitted COMPLETE chart in E=C(u,c):

    x=u^(-q), y=u^n*(c-beta(1/u)), n=q+e, q,e>=1,
    beta in w*C[w], A=P(x,y), B=Q(x,y) in C[u,c],
    J_uc(A,B)=-q*kappa*u^(e-1).

The frame is arbitrary; x need not have poles at the other missing primes.
Write v_u|L=s*v_M with v_M normalized, and retain the admission identity
e=s*e_M for the SAME M. The reviewed primitive-inertia adapter gives

    s=gcd(q,e,{j:beta_j!=0}).

This s is the normal cover index, not the tangential chart stabilizer.
Let h=[C(c)(u):C(c)(A,B)]. The reviewed monomial theorem gives h|e and
A,B in C[u^h,c]. Then s|h. Put t=h/s. The following hold:

1. t divides both e_M and mu=[L:K]. Also gcd(h,q)=s.
2. If t>1, there are t-1 DISTINCT actual missing primes M_1,...,M_(t-1)
   over the target curve D which is the image of the actual source line x=0.
   Each has intrinsic ramification e_i=1 and residue degree f_i=1.
   Together with the retained prime x=0 they form one free cyclic orbit of
   length t under an order-t automorphism of L fixing K pointwise.
3. Every M_i has v_i(x)=1 and v_i(y)<=-2. The original selected polar M
   is fixed by that cyclic group and distinct from this orbit. Thus the total
   number r of missing primes satisfies r>=t.
4. If the selected M also maps to D, then mu>=t+e_M*f_M. Without that
   extra incidence hypothesis the theorem asserts only the separate orbit
   and divisibility bounds, not this summed inequality.
5. t>1 forces q<e. Thus q>=e forces h=s in every admitted source frame,
   even without a common-pole assumption or a singleton boundary.

Consequently a singleton actual boundary forces h=s in EVERY admitted frame.
In a normalized pole-order chart s=1 this is generic normal birationality.
The previous common-pole theorem also forces t=1, but does not replace this
arbitrary-frame alternative. Missing unramified primes are kept explicitly.

## 1. The finite group and its exact kernel

The source deck action D_zeta, zeta^q=1, is

    u -> zeta*u,
    c -> zeta^(-n)*c+beta(zeta^(-1)/u)-zeta^(-n)*beta(1/u).

For eta^h=1, H_eta sends u to eta*u and fixes c. Both groups fix K.
As in the independently reviewed source-faithful descent lemma, Aut_K(E)
is finite and their commutator is a translation in c. Characteristic zero
forces them to commute, so every H_eta preserves L=E^(mu_q).

The source formulas themselves belong to C(u^s,c), so s|h by the tower
C(c)(A,B) subset C(c)(u^s) subset C(c)(u). The kernel of H on L consists
precisely of eta with eta^q=eta^e=1 and beta(eta^(-1)/u)=beta(1/u),
namely mu_s. Thus its restriction to L is cyclic of order t=h/s.
A generator sigma fixes K and N and has

    sigma(x)=a*x, sigma(y)=a^(-1)*y+r(x), r in C[x,x^(-1)],

where r is Laurent because the explicit difference is a finite Laurent
polynomial in u and deck invariance puts it in C(x). The multiplier
relation uses eta^e=1, so eta^n=eta^q=a^(-1).

If a power of sigma has x multiplier one, it is a rational translation
in y; finite order forces that translation to vanish. Therefore a itself
has order t. But its order from a=eta^(-q) is h/gcd(h,q), proving
gcd(h,q)=s. Artin's finite fixed-field theorem gives t|mu. The identities
h|e and e=s*e_M give t|e_M.

## 2. Every nonidentity power has a pole on the retained source line

For 1<=j<t write

    sigma^j(x)=a^j*x, sigma^j(y)=a^(-j)*y+r_j(x).

If r_j were polynomial, this would be a polynomial source automorphism.
Since a^j!=1, it fixes the actual source point
(0,r_j(0)/(1-a^(-j))). The identity (P,Q) composed with sigma^j=(P,Q)
and the invertible Keller differential there force Dsigma^j=Id,
contradicting the x multiplier. Hence every r_j has a pole at x=0.
There is no finite rational pole away from that line, since r_j is Laurent.

Let v_0 be the normalized source valuation of x=0. Transport it by

    v_j(F)=v_0(sigma^j(F)), F in L*.

Sigma preserves N, so v_j is the valuation of an actual height-one prime
of Z. Also v_j(x)=1 and v_j(y)<0, so this prime is missing from X.
If v_j=v_k, transport back by sigma^k to obtain v_(j-k)=v_0, impossible
because v_(j-k)(y)<0 whereas v_0(y)=0. The t valuations are distinct and
form the cyclic orbit. Their restrictions to K equal v_0|K, so all have
the same target divisor D and the same ramification and residue degree.

## 3. The retained line gives degree-one unramified data

The retained prime x=0 has intrinsic ramification one because F is etale
on the actual source. Its residue degree over D is also one. Indeed
P(0,y),Q(0,y) have derivatives with no common zero, by the Keller identity
on x=0. At least one line polynomial is nonconstant. Polynomial Luroth
writes their field as C(ell(y)) with ell a polynomial, both components
polynomials in ell. Then ell' divides both derivatives. Their gcd is one,
so ell' is constant and deg ell=1. Thus C(P(0,y),Q(0,y))=C(y).
This proves f_0=1 without claiming that the line map is everywhere injective.
Transport by sigma proves e_i=f_i=1 for every orbit prime.

H_eta preserves v_u, so sigma fixes the same normalized selected valuation
v_M. Its value of x is negative, whereas all orbit valuations have value
one. Thus M is not in the orbit; r>=1+(t-1)=t follows.
Finally finite N/R gives the usual complete divisor-degree sum mu over D.
The orbit contributes t. Only if M also lies over D may its distinct
contribution e_M*f_M be added. No other divisor is omitted from that sum.

## 4. Every orbit pole has order at least two

For eta^h=1 the Laurent difference on y is exactly

    H_eta(y)-eta^q*y
      = sum_j beta_j*(eta^q-eta^(n-j))*u^(n-j).

A pole term in r(x) therefore comes from an index 1<=j<n with n-j=k*q,
k>=1, by deck invariance. The k=1 coefficient is identically zero:
eta^q-eta^(n-j)=0. Hence any nonzero pole has order k>=2. This applies
to every nonidentity power and proves v_i(y)<=-2. It also forces
2*q<=n-j<n=q+e, so q<e. If q>=e, r is polynomial, contradicting
section 2 when t>1. No residue theorem or beta support cutoff is needed.

## Scope and next test

An arbitrary-frame nonprimitive parameter cannot be discarded as a local
cover artifact: it forces actual extra unramified boundary divisors with
specified incidence. Test this orbit against the complete same-source
boundary budget or use singleton/coprime-index consequences at their exact
scope. No bound r<t, no exclusion of t=1, and no target integrality are
supplied here. Primitive unrestricted-degree R/B terminals remain open.

Premises: result.md and its independent review in this directory; the
monomial-parametrization result/review in the sibling 20260930 packet; the
primitive-inertia proof in the pole-reduction Luna MAX review at
research/jobs/W16_GLOBAL/author-packet-reviews-20260927/pole-reduction/review-luna-max-20260930/review.md.
