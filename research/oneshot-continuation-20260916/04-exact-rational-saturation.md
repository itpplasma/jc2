# The exact rational saturation of the polynomial collision producer

Date: 2026-09-16.
Status: self-contained algebraic theorem. No claim of literature priority is
made. This enlarges the exact counterexample producer, but supplies no bracket-one
pair and proves no unrestricted instance of JC2 beyond the previously proved
sectors.

## 1. Setup and theorem

For any integer n>=2, put

    S_n=Spec B_n, B_n=C[q,w,r]/(q^n r-w(w-1)),
    s=1+xy^n,
    phi_n(x,y)=(q,w,r),
    q=y*s, w=1-s^n,
    r=sum_(j=1)^n binom(n,j) x^j y^(n(j-1)).

These are literal polynomials. In C(S_n) set

    t=w/r=q^n/(w-1),
    C_1={w=1,r=0} in S_n.

THEOREM. The image of phi_n is EXACTLY S_n\C_1. This open surface is affine,
with the following explicit coordinate ring and polynomial Poisson bracket:

    C_n = C[q,r,t]/(q^n-r*t^2+t),
    {q,r}=2rt-1, {q,t}=-t^2, {t,r}=nq^(n-1).          (1)

The inclusion B_n -> C_n sends w to rt. Moreover,

    {H in C(S_n): H o phi_n belongs to C[x,y]} = C_n.   (2)

Thus (2) computes ALL rational output functions whose pullback is polynomial,
not just a bounded class of denominators. On the source,

    t o phi_n = -y^n.                                  (3)

Every F,G in C_n with {F,G}=1 would give literal polynomials

    P=F(q(x,y),r(x,y),-y^n),
    Q=G(q(x,y),r(x,y),-y^n)/n                          (4)

with J(P,Q)=1 and n distinct colliding points (-1,zeta), zeta^n=1.
Conversely, EVERY rational pair on S_n that becomes polynomial under this
fixed phi_n is a pair of elements of C_n. This is an exact saturation of the
producer, not a claim that arbitrary plane counterexamples factor this way.

## 2. Proof of image and the affine model

The relation y^n r=s^n-1 gives q^n r=w(w-1). If a point in the image has w=1,
then s=0 and consequently y!=0 and r=-y^(-n)!=0. Thus phi_n misses C_1.

Conversely, consider a point of S_n outside C_1.

* If q!=0, then w!=1. Choose a nonzero s with s^n=1-w and set
  y=q/s, x=(s-1)/y^n. These give the required preimage, including its r value
  by the defining relation.
* If q=0,w=0, take y=0,x=r/n.
* If q=0,w=1, necessarily r!=0; choose y with y^n=-1/r and put x=r.

These exhaust the surface. Hence the asserted image is exact.

The function t is regular on S_n\C_1: the open sets r!=0 and w-1!=0 cover
this complement, and w/r=q^n/(w-1) on their intersection. The relation gives
q^n=t(rt-1). Conversely the map

    Spec C_n -> S_n, (q,r,t) -> (q,rt,r)

never meets C_1. On r!=0 its inverse t-coordinate is w/r, and on w-1!=0 it
is q^n/(w-1). Thus these are inverse morphisms. This proves affineness and (1)'s
ring presentation, without taking an unspecified localization or assuming
that the omitted divisor is principal.

## 3. Exact proof of rational saturation

The surfaces S_n and Spec C_n are smooth. For S_n, either q!=0, when the
r-partial of its equation is nonzero, or q=0 and w is 0 or 1, when the
w-partial is nonzero. For C_n, the r-partial is -t^2, and when t=0 its
t-partial is 1.

The three source Jacobians are

    J(q,w)=nq^n,
    J(q,r)=n(2w-1),
    J(w,r)=n^2 q^(n-1)r.                              (5)

The first follows directly from ds wedge dq=y^n s dx wedge dy and
w=1-s^n. The other two follow by differentiating the surface relation on
q!=0, then by equality of polynomials everywhere. For q!=0 the first minor
is nonzero; for q=0 the second is +/-n. Thus phi_n is etale, and it is
surjective onto S_n\C_1 by Section 2.

Let H be rational on S_n and suppose H o phi_n is polynomial. If H had a
pole on the smooth affine surface U=S_n\C_1, normality would give a prime
divisor D in U on which its valuation is negative. Choose a general smooth
point p of D, away from other poles or zeros of its leading unit, and choose
a preimage z under the surjective etale map phi_n. A local equation of D
pulls back to a local parameter transverse to a divisor through z, with
multiplicity one. The leading unit remains a unit. Therefore H o phi_n
has a pole through z, a contradiction. Hence H has no codimension-one pole
on U, and normality gives H in Gamma(U,O_U)=C_n.

Conversely q,r,t all have polynomial pullbacks, the last because
w=-y^n r. Therefore every element of C_n has polynomial pullback. This
proves (2), including the points where the expression w/r is initially 0/0.

## 4. Poisson transport and collision

In the rational field of S_n, the quotient rule gives

    {q,w/r}=(q^n*r-w(2w-1))/r^2=-w^2/r^2=-t^2,
    {t,r}={w,r}/r=nq^(n-1).

Also {q,r}=2w-1=2rt-1. These brackets preserve q^n-rt^2+t; hence they define
the polynomial Poisson bracket (1). Equations (3) and (5) imply on generators,
and then on all polynomials by the derivation rule,

    J(F o phi_n,G o phi_n)=n*{F,G} o phi_n.

At each (-1,zeta), zeta^n=1, we have s=0 and

    (q,r,t)=(0,-1,-1).

Thus (4), if its bracket-one hypothesis is ever supplied, has the asserted
exact collision. Neither invertibility nor noninvertibility is inferred from
a merely rational output.

## 5. Precise comparison with the attached pole-rigidity theorem

The attached other-agent theorem concerns A=C[x,y], a polynomial submersion P
on that PLANE, and a rational R with J(P,R) in A. Its no-clearing assertion
must not be transferred to arbitrary smooth affine surfaces.

Here is an explicit falsifier to that transfer. On S_n take F=r and R=t=w/r.
The function r is a submersion: its Hamiltonian derivatives are

    {r,q}=-(2w-1), {r,w}=-nq^(n-1)r.

Their simultaneous vanishing would require w=1/2 and q^n r=-1/4, which makes
the second derivative n/(4q) nonzero. Furthermore,

    {r,R}=-nq^(n-1) belongs to B_n.

But R is NOT regular on S_n: at the generic point of C_1, w is a unit and
r has a simple zero. Despite this pole, R o phi_n=-y^n is a polynomial.
The omitted divisor C_1 is exactly what permits clearing. This does not
contradict the other-agent theorem, whose source-of-R is the polynomial
plane. The derivative here is polynomial but is not the constant 1.

This comparison distinguishes a valid transferred idea (track individual
polar divisors) from an invalid transferred conclusion (no dominant polynomial
substitution can clear a pole on this surface).

## 6. All universal linear Poisson traces vanish on the enlarged ring

For n>=2,

    C_n / span_C{{F,G}:F,G in C_n} = 0.                (6)

This is stronger than saying merely that 1 is in the linear bracket span.
It does not assert that every element, or 1, is a SINGLE bracket.

PROOF. Give q,r,t weights 1,-n,n; then w=rt has weight 0 and the bracket
has weight shift n-1. For the exceptional weight n-1, an element of B_n is
q^(n-1)H(w), H in C[w]. Put c=integral_0^1 H(w) dw. The polynomial
M(w)=integral_0^w(H(v)-c)dv vanishes at both 0 and 1, so M=w(w-1)L for a
polynomial L. The following exact identities place the entire exceptional
weight component in the bracket span of C_n:

    q^(n-1)H(w) = c*q^(n-1) + {q^n,rL(w)}/n,
    q^(n-1)={t,r}/n.

For other homogeneous elements of B_n the Euler identity below puts them in
the bracket span. Thus no unproved prior quotient theorem is needed.

Every monomial in q,r,t either reduces to B_n or is a monomial q^a t^b with
a>=0,b>=1. Indeed when r and t^2 both occur use rt^2=q^n+t, and when exactly
one t and a positive power of r remain use rt=w. The remaining new monomials
have weight k=a+nb>=n.

Let omega be the symplectic form inherited from S_n and
E=q partial_q - nr partial_r + nt partial_t. The regular one-form

    alpha=i_E omega
         =n(2w-1)r dq + q(2w-1)dr - 4qr dw

is already polynomial on S_n. For any homogeneous f of weight k,

    d(f alpha)=(k+1-n)f omega.

This identity follows from L_E omega=(1-n)omega and
 df wedge i_E omega=E(f)omega. Since k>=n, its scalar factor is nonzero.
The derivative of a polynomial one-form is a finite sum da wedge db;
dividing by omega makes this a finite sum of polynomial brackets. Thus all
new monomials, as well as B_n, are in the bracket span. QED.

## 7. Exact remaining condition and limitations

For n=2, the saturated producer is the single smooth hypersurface

    q^2-rt^2+t=0.

For literal polynomials f,g in q,r,t the bracket-one condition is

    (2rt-1)(f_q g_r-f_r g_q)
       -t^2(f_q g_t-f_t g_q)
       -2q(f_r g_t-f_t g_r) == 1 mod (q^2-rt^2+t).       (7)

A solution of (7) gives a characteristic-zero plane counterexample by (4),
with n=2. No solution or all-degree impossibility theorem for (7) is supplied
here. A negative answer to (7) would close every rational-output variant of
this FIXED producer, but not unrestricted JC2 without a separate coverage
argument. The quadratic-separator no-go in 03 also applies to C_2: B_2 embeds as a
Poisson subalgebra, so the exact exterior identity remains valid after the
injective map B_2/C -> C_2/C. Any alleged constant nonzero separator on the
larger affine fibre would restrict to the forbidden separator on the smaller
one. Thus enlarging the ring does not rescue that particular certificate
method.

The surface with equation u(1+uv)=w^n is studied in the pseudo-plane literature;
our affine model is that presentation after u=t, v=-r and a constant rescaling
of q (choose an n-th root of -1). This identification and the existing
literature on etale SELF-maps are not a theorem that it admits an etale map
to A^2. No result from that literature is used in the proofs above.

Prior related publication: A. Dubouloz and K. Palka, The Jacobian Conjecture
fails for pseudo-planes, Advances in Mathematics 339 (2018), 248-284,
doi:10.1016/j.aim.2018.09.020; arXiv:1701.01425.
