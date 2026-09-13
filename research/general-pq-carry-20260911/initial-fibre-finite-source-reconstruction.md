# A finite initial-fibre test for the full source polynomial branch

13 September 2026. **PROVED HERE at the stated scope; independently audited.** This is an
exact reconstruction/reduction theorem for the stated signed-strip class,
not an exclusion of all its initial data or a proof of unrestricted JC2.
It provides an executable alternative to enumerating free moving-root jets.

## 1. Exact problem and coordinates

Fix integers 0<alpha<beta, gcd(alpha,beta)=1, beta>=2, p>=2 and q>p. Set

    Delta=beta-alpha,  n=beta*p,  m=beta*q,
    M=(p+q)*Delta,  eta=kappa/(p*Delta),  kappa!=0.

Retain every finite packet coefficient lambda_r for -p<=r<=q, including
zeros and composition coefficients. Let lambda_q!=0 if exact degree m for
the second coordinate is required. Fix a marked chart constant kappa0.
Work with monic depressed hatted polynomials

    Ahat(x,w)=w^n+sum_(k=0)^(n-2) u_k(x) w^k,
    Uhat=sum_(r=-p)^q lambda_r*x^((q-r)*Delta)*Ahat^(r/p),
    Bhat=[Uhat]_+ in w.                                  (1)

The selected roots are monic at w=infinity. Put

    F_j(x,u,lambda)=[w^(-j)]Uhat,  1<=j<=n-1.             (2)

Each F_j is a polynomial in x,u,lambda over Q: only finitely many binomial
terms contribute. Negative r are permitted. The r=-p mode starts at w^(-n),
so it does not enter (2) or Bhat; it remains a free rho-only parameter rather
than being incorrectly declared zero.

The full canonical shape required is the finite polynomial system

    F_j=0 (j<n-1),  F_(n-1)=eta*x^M.                    (3)

In addition impose the **actual source support**, not only an endpoint:

    deg_x u_k <= n-k,
    Ahat in (x,w-kappa0)^(p*Delta),
    Bhat in (x,w-kappa0)^(q*Delta).                      (4)

The degree bound is equivalent to total_degree(Ahat)<=n. The last two
conditions are finite linear coefficient tests on the reconstructed hatted
polynomials. In coordinates W=w-kappa0, delete every coefficient x^i W^j
with i+j below the displayed threshold. This is an ideal-membership test,
not coefficientwise divisibility of D-adic digits.

These are the literal upper/lower source bounds from the signed-strip chart
and the corrected `max` source-descent discussion at
`ad405fc3f6d85293508ba4702a10aa721a375b7c`, in
`signed-strip-keller-chart-application.md` and
`polynomial-chart-keller-endpoint-divisibility.md`. No withdrawn unmarked
root gluing or overstated degree bound is imported.

## 2. Why passing these tests constructs an actual polynomial Keller pair

If Ahat satisfies its degree bounds, expansion of a term Ahat^(r/p) shows

    deg_x [w^(-j)]Ahat^(r/p) <= beta*r+j                 (5)

whenever that coefficient is nonzero. Indeed each contributing product of
u_k has total deficit sum(n-k)=beta*r+j, and each u_k has at most that
individual x-degree. Multiplying by x^((q-r)*Delta) gives

    deg_x F_j <= q*Delta+alpha*r+j <= m+j.               (6)

The same argument for nonnegative w-powers shows total_degree(Bhat)<=m.
This remains valid when coefficients cancel or vanish.

Define, literally,

    P(X,Y)=X^(-p*Delta)*Ahat(X,X*Y+kappa0),
    Q(X,Y)=X^(-q*Delta)*Bhat(X,X*Y+kappa0).               (7)

The marked ideals in (4) make these polynomials: x^i W^j becomes
X^(i+j-p*Delta)Y^j, and likewise for Q. Conversely polynomiality of (7)
is exactly those marked-ideal conditions. Distinct (i,j) do not collide
under this substitution.

With X=z^beta and w=z^Delta*t, scale back by

    A(z,t)=x^(-p*Delta)*Ahat(x,w),
    B(z,t)=x^(-q*Delta)*Bhat(x,w).

Then A=P(X,Y), B=Q(X,Y) for the literal chart
Y=z^(-alpha)t-kappa0*z^(-beta). The packet is now the finite constant-
coefficient function U(A)=sum lambda_r A^(r/p). Equation (3) is exactly

    U-B=eta*z^Delta*t^(1-n)+O(t^(-n)).                   (8)

Since J_zt(A,U)=0 and J_zt(A,B) is polynomial in t, the tail order in (8)
forces

    J_zt(A,B)=n*eta*Delta*z^(Delta-1)
             =kappa*beta*z^(Delta-1).                  (9)

To check the sign and absence of missing rows, write S=U-B. Then
J(A,B)=A_t*S_z-A_z*S_t; its constant term is n*(eta*z^Delta)'.
All other terms have strictly negative t-degree, so they cannot occur in
this polynomial. No arbitrary post-scalar coefficient was set to zero.
The source Jacobian of the chart is beta*z^(Delta-1); hence (9) gives
J_XY(P,Q)=kappa as a polynomial identity.

This is the full finite-canonical converse already underlying the `max`
chart application and the canonical-system literature, now with all source
support tests made explicit. It does not assert that a solution of (3),(4)
exists. Additional restrictions of a particular residual reduction must
still be checked; unrestricted front-end coverage is not proved here.

## 3. Initial fibre and the exact local inverse

Take x=1, which is away from the two marked source boundaries, and choose

    A0(w)=w^n+sum_(k=0)^(n-2) u_(k,0) w^k.

Require (3) at x=1. Let B0=[sum lambda_r A0^(r/p)]_+. By
`full-carry-residue-pairing.md`, the coefficient Jacobian H0 of (2) is

    (H0)_jk=[w^(-j-k)] B0'/A0',
    det H0=(-1)^((n-1)*(n-2)/2)
            *Res_w(A0',B0')/n^(n+m_actual-2).          (10)

Here m_actual=deg_w B0. Only this resultant normalization uses the actual
degree on a degree-drop stratum; every source-degree bound and the cutoff
below retain the declared cap m=beta*q. The matrix and reconstruction are
defined directly and do not divide by a top packet coefficient.

A true branch from (7),(9) necessarily has det H0!=0. Indeed the hatted
Keller identity at x=1 is

    (x*Ahat_x-p*Delta*Ahat)*Bhat_w
      -Ahat_w*(x*Bhat_x-q*Delta*Bhat)=kappa*x^M,          (11)

so A0' and B0' generate the unit ideal. Thus imposing an inverse variable
v*det(H0)-1=0 excludes **no actual Keller branch** in this chart. It is not
an unjustified deletion of digit zeros, root collisions, or resultant-zero
auxiliary states. Repeated roots of A0' are allowed when B0' is coprime to it.

For any initial point satisfying these equations, polynomial formal
implicit inversion gives one and only one series

    u_k(1+h)=sum_(ell>=0) u_(k,ell) h^ell.               (12)

At each order the new coefficient vector is obtained from the same inverse:

    u_ell=-H0^(-1)*[h^ell](F(1+h,u_<ell)-target(1+h)).    (13)

The x-dependence of every lambda_r*x^((q-r)*Delta) is retained on the right.
Only lambda_r itself is fixed. There is no extra free D-jet at a later order.
If lambda_r are symbolic, use H0^(-1)=v*adj(H0); all constructed coefficients
are polynomials in initial data, lambda and v over Q. The declared relation
v*det(H0)=1 is the only nonconstant inverse required.

For fixed lambda, the regular initial-fibre system has only finitely many
points: its n-1 by n-1 Jacobian is invertible at every retained point, so
the localized finite-type algebra is zero-dimensional. This is the same
kind of finiteness already present in Guccione--Guccione--Valqui,
arXiv:1406.0886v3, Theorem 2.3 and its corollary; no priority is claimed.

## 4. Finite globality theorem: a proved cutoff, not more guessed rows

Put

    L=n+m-1=beta*(p+q)-1.                                (14)

**This is source Taylor order at x=1, not endpoint bracket depth or
Laurent-tail truncation order.** Compute (12) only through ell=L. The unique formal branch satisfies the
polynomial degree bounds deg_x u_k<=n-k **if and only if**

    u_(k,ell)=0 for every n-k<ell<=L.                    (15)

**Necessity** is immediate for a polynomial of the stated degree.

**Sufficiency.** Under (15), form the candidate

    u_k^*(x)=sum_(ell=0)^(n-k) u_(k,ell)*(x-1)^ell.       (16)

It agrees with the formal branch through h^L. Therefore every residual in
(3), evaluated on (16), vanishes modulo (x-1)^(L+1). But by (6) each is a
polynomial of degree at most m+j<=L; the target eta*x^M also has degree at
most L, since alpha>0 gives M<n+m. Thus every residual is identically zero.
The polynomial candidate solves the *entire* system (3), not merely its
first L Taylor coefficients. Uniqueness from (13) identifies it with the
full formal branch. This proves sufficiency.

Finally test the two marked ideals (4) on (16) and its exact Bhat. By section
2 the result is a genuine polynomial pair with the full Keller identity if
and only if those tests pass. The tests also preserve the source action and
both ends of the global polynomials; no auxiliary Kummer fixed-field premise
is assumed.

In particular, a single nonzero coefficient in (15) is an exact rejection
certificate and permits an early exit. Passing a smaller number of rows is
not acceptance. Acceptance requires the proved L cutoff and the marked
support tests, or direct exact verification of the reconstructed polynomial
identities. This is why the earlier arbitrary-formal-tail controls do not
contradict the theorem: they do not satisfy this finite Magnus polynomial
system with a proved global degree bound.

## 5. Finite symbolic system for other agents

For fixed alpha,beta,p,q, the following is an exact, source-faithful algebraic
system. Its unknowns are the n-1 coefficients of A0, all lambda_r, and v:

1. F(1,u_0,lambda)=(0,...,0,eta).
2. v*det(H0)=1, justified by (11).
3. The recursively computed polynomial equations (15), to L=n+m-1.
4. The two marked-ideal coefficient equations on (16) and Bhat.
5. Any explicitly required leading-coefficient or additional residual
   hypotheses, with nonzero premises separately recorded rather than hidden
   in a saturation. lambda_q!=0 is justified when exact degree m is required.

An actual branch gives a solution. A solution reconstructs the complete
original-plane polynomial Keller pair by (7). This is an equivalence for the
stated chart/support class. It does not prove emptiness of this symbolic
system for all integer parameters.

The reduction removes the polynomial-in-x coefficient functions as
independent unknowns. A general monic depressed total-degree-n Ahat has
(n-1)*(n+4)/2 coefficient slots before lower support restrictions; the new
initial A0 has only n-1. Packet constants remain parameters and have not been
sampled, declared generic, or silently set to zero. Polynomial degrees of
the resulting equations can be large; reduced variable count is not a
promise of inexpensive Groebner elimination.

Practical execution: first reject via a nonzero forbidden jet; then compute
only the remaining required jets; finally verify reconstructed polynomials
exactly. For a universal exclusion, seek a symbolic ideal certificate using
these equations or a structural identity proving such a certificate. Do not
mistake another numerical initial point for that universal step.

## 6. Executed calibration and evidence

`check_initial_fibre_reconstruction.py` implements the recurrence with exact
rational bivariate truncated arithmetic. It reconstructs four genuine
polynomial Keller controls in generic monic coordinates, including a moving
nonlinear source coefficient; these controls are not claimed to satisfy the
residual signed-strip hypotheses.

It then uses the source-weighted nondividing tuple p=3,q=5,beta=2,alpha=1,
with all-active initial polynomial

    A0=(w^2+1)^3+w*(w^2+1)+w.

The full initial canonical equations fix rational packet coefficients with
lambda_5=1 and scalar eta=1/3. The reconstructed coefficient of w^4 has a
nonzero third Taylor coefficient, although its allowed x-degree is two.
The checker prints the exact rational witness and independently replays all
canonical equations through that order. Hence this *initial packet* has no
polynomial branch with the required global support. The complete acceptance
cutoff for the tuple would be L=15; the negative witness allows exit at 3.

This is a regression/calibration of the universal constructor, not a new
exclusion of the tuple, not a claim beyond its existing degree literature,
and not an exhaustive search. It verifies the key distinction: a regular
all-active local branch can be uniquely constructed and then rejected by an
actual global support requirement, without inventing a new auxiliary cover.

## 7. What is and is not discharged

Discharged here: exact full moving-root coefficient inverse; a unique source
trajectory from one fibre; an explicit finite cutoff for its polynomiality;
and finite, necessary-and-sufficient original-plane descent tests in the
stated signed-strip class.

Still open: a uniform symbolic proof excluding all admissible initial data
(or an actual surviving polynomial counterexample), the original unrestricted
front-end audit, and therefore unrestricted JC2. The independent primitive
scalar-invariant theorems on main are preserved, not promoted by this result.
This construction does not assert transverse regularity of the integral
Magnus packet and does not confuse local rigidity with global inversion.
