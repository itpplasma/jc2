# Pure-beta source intersections: proportional outer hulls and two-ended descent

26 September 2026. AUTHOR PROOF; fresh independent mathematical review required.
Read base: `728676fc729d583ae4e88cf0de81158ab55df9c6`; concurrent main refreshed at `d0d626f9f1ed9c18d1887fb1d5792b7524787104` before publication.
Consumer: W16_SCOPE_ASSEMBLY. Existing owner:
W16_BRIDGES/global-constant-field-adapters/q2-pure-beta-field-transfer.

## 1. Claim and exact scope

For n>=2 set z=XY^n, B=X(z-1), and

    I_n = C[Y,z,B] = C[X,Y] intersect C[X-Y^(-n),Y]
        = C[Y,z,B]/(Y^n B-z(z-1)),       w=(n,-1).

Consider ONE finite polynomial pair P,Q in I_n with J_(X,Y)(P,Q)=kappa!=0.
Subtract its values at (0,0), a legal target translation. Write

    l(F)=min w(supp F),     u(F)=max w(supp F).

Theorems proved below:

1. l(P),l(Q)<0<u(P),u(Q).
2. The two extreme degree ratios agree:

       l(Q)/l(P) = u(Q)/u(P) = theta > 0.              (T)

   More strongly, d_v(Q)=theta*d_v(P) for every real weight
   v=(r,s) in the half-plane r+n*s>0, and at both boundary rays.
3. If theta=k is a positive integer, a legal shear Q<-Q-c P^k
   simultaneously increases l(Q) AND decreases u(Q). If 1/theta is an
   integer, interchange the roles. All source membership and literal
   C[P,Q] are preserved, and the Jacobian stays nonzero constant.
4. Such shears terminate by the positive integer

       W=(u(P)-l(P))+(u(Q)-l(Q)).

   At the terminal pair theta=k/h in lowest terms with coprime h,k>=2.
   BOTH ends have those SAME power exponents, with common roots in I_n:

       P_+=a_+ H_+^h, Q_+=b_+ H_+^k,
       P_-=a_- H_-^h, Q_-=b_- H_-^k.

This closes the previously unspecified common-root/ring-membership and
opposite-end-control steps for divisible extreme powers. It does NOT
exclude the terminal nondividing pair. It is not a W16 or JC2 proof.

The Newton-polygon principle is classical, not a novelty claim: see
J. Lang, "Newton polygons of Jacobian pairs", J. Pure Appl. Algebra 72
(1991), 39-51, DOI 10.1016/0022-4049(91)90128-O. The publisher abstract
was checked; no uninspected theorem from that paper is used. The complete
source-ring adapter and two-ended conclusion are proved here.

## 2. Normal form and normality, without a finite-support cutoff

For nu in Z put a_nu=max(0,ceil(nu/n)), b_nu=n*a_nu-nu. Every element
of I_n has the unique finite decomposition

    F=sum_nu X^a_nu Y^b_nu (z-1)^a_nu f_nu(z),
    f_nu in C[z].                                      (NF)

Here is a direct proof of the intersection assertion as well. Any source
polynomial has weight-nu part X^a Y^b R(z). In X'=X-Y^(-n), Y coordinates
it becomes Y^(-nu) z^a R(z), z=1+X'Y^n. Polynomiality requires the Taylor
coefficients of z^a R(z) at z=1 to vanish through order ceil(nu/n)-1
when nu>0. Different nu cannot cancel: a monomial X'^j Y^k has the unique
nu=n*j-k. Since z^a is a unit at z=1, this is exactly divisibility of R
by (z-1)^a_nu. For nu<=0 there is no restriction. Conversely each (NF)
term is B^a_nu Y^b_nu f_nu(z), so is in the displayed generated ring.
The relation and its injective presentation follow by solving X=z/Y^n
on Y!=0 and taking the domain closure.

I_n is integrally closed in C(X,Y), being the intersection of two
integrally closed polynomial rings with that fraction field. Thus if
H in C[X,Y] and H^m in I_n with m>=1, then H in I_n: the equation is
monic and H belongs to Frac(I_n)=C(X,Y). This explicitly solves the
common-root membership issue, without claiming the native ring is a UFD.

For the ACTUAL pure-beta chart x=u^(-n), y=u^(n+1)c-u, take
X=(-1)^n x, Y=y. Then z=(-1)^n(-1+u^n c)^n=1+unit*u^n*c+O(u^(2n)).
The leading u-order of a weight-nu term is -nu+n*ord_(z=1)R.
Different terms at a common lowest u-order have different powers of the
transcendental c and cannot cancel. Therefore exactly (NF) characterizes
C[X,Y] intersect C[u,c] in this source/cover embedding as well.
This extends the algebraic adapter to the pure-beta e=1 charts at all n;
it is NOT an assertion that every actual chart is pure beta or has e=1.

## 3. No homogeneous constant-bracket pair; signs of the two ends

If two w-homogeneous nonconstant polynomials have nonzero constant
Jacobian, their weights sum to n-1. Evaluating the Jacobian at (0,0)
forces one to have an X-linear term and the other a Y-linear term.
Their weights must therefore be n and -1. By (NF) write the pair,
up to orientation, as F=Y f(z), G=B g(z). Direct differentiation gives

    {F,G}=(1-2z)fg-z(z-1)(f g'+n f'g).                  (H)

For deg f=a, deg g=b its coefficient at degree a+b+1 is
-(2+b+n*a)lc(f)lc(g), which is nonzero in characteristic zero. Hence (H)
is not a nonzero constant. This proves the homogeneous exclusion for
all n without enumerating weights.

Let alpha=l(P), beta=l(Q). Necessarily alpha+beta<=n-1; otherwise no
constant-weight Jacobian term could occur. Equality would make the
unique lowest Jacobian contribution a forbidden homogeneous pair, so
alpha+beta<n-1 and {P_alpha,Q_beta}=0. Likewise u(P)+u(Q)>n-1 and the
top components commute.

For homogeneous nonconstant F,G of weights nu,mu, contraction of
 dF wedge dG=0 with E=nX*d/dX-Y*d/dY gives

    nu F dG = mu G dF.                                 (C)

If just one weight is zero, (C) forces the polynomial of weight zero
to be constant. Opposite nonzero signs force a positive product
F^a G^b to be constant, impossible. Thus commuting nonconstant components
have weights of the same sign, or both zero. Centering P,Q removed their
constant monomials, so every nonzero extreme component is nonconstant.
The nonzero source Jacobian at the origin forces a weight -1 component
in one output and a weight n component in the other. Applying the sign
observation to both pairs of extremes proves assertion 1.

For nonzero weights of the same sign, write (|nu|,|mu|)=g(h,k), gcd(h,k)=1.
Equation (C) gives F^k=cG^h. Unique factorization in the SOURCE polynomial
ring then gives F=aH^h, G=bH^k with H a source polynomial. H is homogeneous
(compare its maximum and minimum weights in H^h), and normality from
section 2 places H in I_n when F,G are there. No factorization property
of the abstract I_n ring is assumed.

## 4. Proportionality on the entire outer half-circle

For v=(r,s) write d_v(F)=max_(i,j in supp F)(ri+sj) and suppose r+n*s>0.

First, d_v(P) and d_v(Q) are positive. Each output has w-positive and
w-negative support by section 3. If r,s>=0 the claim is immediate
(including the axes, since each output has positive X and Y degree).
If s<0, a w-positive monomial has weight
(r+n*s)i-s(ni-j)>0. If r<0, use a w-negative monomial and
(r+n*s)i+s(j-ni)>0.

Second,

    d_v(P)+d_v(Q)>r+s.                                 (S)

Indeed one of the two nonzero cross-products of source linear
coefficients at (0,0) selects an X-linear term in one output and a
Y-linear term in the other. The weight-n component of an output with
an X-linear term is X R(z), with R divisible by z-1 and R(0)!=0.
It therefore contains X^(j+1)Y^(nj) for some j>=1. Its v-degree is
r+j(r+n*s)>r, while the other output has v-degree at least s. This
proves (S) throughout the open half-plane, not only for positive weights.

It follows from the FULL constant Jacobian that the v-leading parts
commute. Away from the finitely many support-tie rays each leading part
is a monomial. Their exponent vectors have zero determinant, hence are
positive rational multiples of one another (their v-degrees are positive).
On each such interval d_v(Q)/d_v(P) is consequently a constant rational
number. This ratio is continuous on the whole half-circle, its denominator
never vanishes, and there are only finitely many intervals. The constants
agree at every separating ray. There is thus ONE constant theta throughout.

Continuity at v=w and v=-w is legitimate because the endpoint degrees
are positive by section 3. Since d_(-w)(F)=-l(F), assertion 2 follows.
This is the missing opposite-end relation; it was not a consequence of
looking at a single homogeneous bracket in isolation.

## 5. Legal simultaneous descent and its terminal remainder

If theta=k in Z_{>=1}, the top homogeneous relation from (C) is
Q_+=c P_+^k. Set Q'=Q-cP^k. This is a triangular TARGET automorphism,
so I_n-membership, literal C[P,Q], centering, and the nonzero Jacobian
are preserved. We have

    u(Q')<u(Q),       l(Q')>=min(l(Q),k*l(P))=l(Q).

The new pair also satisfies (T). If its lower endpoint had stayed equal,
its lower ratio would still be k while its upper ratio is strictly smaller,
a contradiction. Thus l(Q')>l(Q) as well. Q' is not constant, since its
Jacobian with P is kappa. Both endpoints remain of opposite signs by
section 3, so W is a positive integer and strictly decreases. The case
1/theta in Z_{>=1} follows with P,Q interchanged; an output swap is optional.

Repeating this rule must terminate. At termination neither theta nor its
reciprocal is an integer, hence theta=k/h with coprime h,k>=2. Apply the
common-root result separately at the two ends to obtain assertion 4.
The two roots H_+,H_- need not be equal, and the two constants
b_+^h/a_+^k and b_-^h/a_-^k have NOT been proved equal. No further shear
is licensed by fractional exponent k/h. This is the exact surviving gap.

For reference, if u(P)=h*a,u(Q)=k*a and
T=Q^h-(b_+^h/a_+^k)P^k, the unchanged Jacobian gives

    {P,T}=h*kappa*Q^(h-1),
    u(T)>=a*(hk-h-k)+(n-1),
    u(T)<h*k*a.

With l(P)=-h*b,l(Q)=-k*b it similarly gives
l(T)<=-b*(hk-h-k)+(n-1). These are exact necessary bounds, not a new
contradiction; they retain both ends for the existing convolution owner.
The pure-q2 Euler barrier must be recomputed on the terminal same-source
pair with its actual eigenweights; an old value of ell is not transported
through the shears by assumption.

## 6. Countercontrols and review boundary

* P=Y, Q=B belongs to I_n and has J=1-2z, not a constant: membership alone
  must not pass the theorem. It has one-sided support.
* P=Y+B, Q=B^2 lies in I_n. Cancelling its top via Q-P^2 lowers the
  bottom from 2n to -2. Its Jacobian is not constant. Thus membership
  alone does not protect the other endpoint; the FULL Jacobian is essential.
* P=X,Q=Y is a positive Keller control outside I_n and does not have the
  two-sided sign property. The actual source membership is essential.
* P=H^2,Q=H^3 with H=Y+B gives J=0 and theta=3/2. It supplies two-ended
  common powers but is NOT an admissible nonzero-J pair. The argument must
  not declare the nondividing case excluded merely from its exponents.

The accompanying exact checks corroborate the normal form, bracket,
centralizer power identities, weights and mutated controls. They do not
replace the finite-support/continuity proof in sections 3-5, and are not
independent review. All parent graph nodes remain OPEN.
