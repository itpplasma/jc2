# Source delay-one barrier: e >= 2q, with an explicit equality descent

26 September 2026. AUTHOR PROOF CANDIDATE; fresh independent review required.
Initial read base: 4d967f008699ed1548b17e5db8da5bc41682c136. Before publication,
main advanced to ca22160ddf9ecf28cbe4b87ef0b8c38e0085e200; the new W16 review
packets are retained. This is primary proof evidence, not a second graph or
scheduler. No parent theorem is promoted.

Consumers: W16_INTEGRALITY and W16_SCOPE_ASSEMBLY. The result is conditional
on the exact ORIGINAL-SOURCE delay-one hypotheses below. It does not exclude
higher delay or assert that every counterexample has delay one. In particular,
q=2,e=1 and q=3,e=1 are excluded only on this source-degree stratum, not in full.

## 1. One unchanged source and its exact Euler compression

Let P,Q in C[x,y], J(P,Q)=kappa!=0. Suppose h,k>=2 are coprime integers,
d>=1, and the SAME finite polynomials satisfy

    deg_y P=p=dh,  deg_y Q=v=dk,
    lc_y P=alpha*r(x)^h,  lc_y Q=gamma*r(x)^k,
    alpha*gamma!=0, r!=0, lambda=gamma^h/alpha^k,
    W=Q^h-lambda*P^k,  deg_y W=w=dL+2,
    L=hk-h-k,  D=dhk-w=d(h+k)-2>0.

These common-leading-form hypotheses are not inferred just from two numerical
degrees. They are original-source statements, not degrees in a Kummer cover.
Write g0=lc_y W. The polynomial source Euler field is

    V=U partial_x+Z partial_y,
    U=(hP Q_y-kQ P_y)/kappa,
    Z=(kQ P_x-hP Q_x)/kappa.

Then V(P)=hP, V(Q)=kQ, V(W)=hkW, and div V=tau=h+k. The full power identity

    Q^(h-1)*(hP Q_y-kQ P_y)=P W_y-kW P_y

and the noncancelling leading coefficient w-kp=-D show

    U=a(x)y+b(x),  a=-D*alpha*g0/(kappa*gamma^(h-1)*r^L)!=0,
    Z=-(a'/2)y^2+(tau-b')y+c(x).                         (1)

The highest y coefficient of V(P)=hP gives

    2a r'=d a' r,  hence r^2=C*a^d for C!=0.             (2)

All divisions here are identities in C(x); a,b,c are actual source polynomials.
No local prefix or additional chart hypothesis was used.

For a polynomial eigenfunction F of V with y-degree M>0, eigenvalue lambda_F,
and leading coefficients F0,F1, put f=F1/F0. Its next coefficient equation is

    a f'+(a'/2)f=lambda_F-M*(tau-b'+b*a'/(2a)).           (3)

Apply (3) to W and P. The rational function

    H=(g1/g0)/w-(P1/P0)/p

satisfies

    2a H'+a'H=2*(hk/w-h/p)=2D/(dw)!=0.                 (4)

Zero next coefficients are allowed. This is a rational identity from the full
source polynomials, not an assertion that an arbitrarily chosen primitive is
polynomial.

## 2. Low-degree source slopes cannot occur

We prove the stronger uniform statement

    deg_x a >= 6, and a has no root of multiplicity one or two.             (5)

### 2.1 Simple roots: exact adapter to the reviewed local theorem

If a has a simple root x0, (2) gives d=2m and ord_x0(r)=m. Equation (1) gives
ord_x0(g0)=mL+1. The actual finite arrays of P,Q,W therefore have degrees
2mh,2mk,2(mL+1), leading orders mh,mk,mL+1, and the correct local scalar
lambda: the local units in r cancel in gamma^h/alpha^k. Their complete R/E
identities follow directly from W and J(P,W)=h*kappa*Q^(h-1).

These are precisely the stronger local, arbitrary-unit hypotheses of
research/jobs/W16/delta-one-survivor-lifts/simple-root/astra-xhigh-20260926T013522Z/result.md,
independently audited in
research/jobs/W16/delta-one-survivor-lifts/simple-root/children/independent-newton-audit-20260926/review.md.
Its Newton-support/residue contradiction applies in the ORIGINAL (x,y) plane.
This is a new source-to-local-order adapter; it does not import q=1 chart rows
or identify x with the cover coordinate. The companion
higher-delay-simple-root-chart.md also reconstructs the support argument and
specializes to this contradiction when ell=2.

### 2.2 Multiplicity two and quadratic degree

At a double root, let t=x-x0, a=t^2*A(t), A(0)!=0. If H has leading term
c*t^j, the leading coefficient of 2aH'+a'H is (2j+2)A(0)c*t^(j+1).
For j<=-2 this is a nonzero pole; for j>=0 it vanishes at t=0. For j=-1
the constant term cancels and the result is O(t). None equals the nonzero
constant in (4). Thus every multiplicity-two root is excluded.

For completeness, if deg a=2, a rational H~c*x^j at infinity gives leading
coefficient (2j+2)lc(a)c*x^(j+1). A nonnegative j gives a positive power;
j<=-2 tends to zero; at j=-1 the constant term cancels and the expression
again tends to zero. Thus no quadratic a satisfies (4).

### 2.3 Constant a, including an empty equilibrium scheme

Let a=a0!=0. The legal polynomial shear v=y+b/a0 changes (1) to

    V=a0*v partial_x+(tau*v+C(x)) partial_v,
    C=c+(b'-tau)b/a0.                                  (6)

At every equilibrium the invertible Jacobian of P,Q conjugates DV to
diag(h,k). Hence det DV=sigma=hk and both eigenvalues are positive.
For any root of C this gives -a0*C'=sigma. A nonconstant C is squarefree
and divides C'+sigma/a0, so it has degree one. C=0 would give an equilibrium
line. If C is a nonzero constant, set v'=v+C/tau and z=x-a0*v'/tau;
then V=-(a0*C/tau)partial_z+tau*v'partial_v'. A polynomial eigenfunction
of weight h or k cannot exist: each v'^j coefficient would satisfy
constant*f'=(weight-j*tau)f, while 0<h,k<tau.

If C is linear, translate its equilibrium and diagonalize (6). In coordinates
z1,z2 the field is h*z1 partial_z1+k*z2 partial_z2. Coprimality and h,k>=2
make the only monomial of weight h equal to z1, and of weight k equal to z2.
Thus P,Q are linear in (x,v), so each has y-degree at most one even when b
is nonlinear. This contradicts dh,dk>=2. No equilibrium-existence assumption
has been hidden.

### 2.4 A uniform pure-power reduction

For m=3,4,5 suppose a=alpha0*(x-x0)^m, alpha0!=0. Translate x0 to zero
and divide b by a. The legal source shear y'=y+quotient(b,a) replaces b
by its remainder of degree <m. It preserves J, all y-degrees and the same
P,Q,W after substitution; a is unchanged. Relabel y'. The bottom c remains
an unrestricted polynomial until constrained below.

Define

    F=alpha0*x^(m+1)*c+x*b*b'-tau*x*b-(m/2)*b^2.          (7)

For x!=0, equilibria have y=-b/a and F(x)=0. Direct differentiation gives

    det DV=-F'(x)/x=sigma at each such equilibrium.      (8)

If B0=b(0)!=0, F(0)=-(m/2)B0^2!=0. Every root of F is simple and nonzero,
so F divides F'+sigma*x and deg F<=2, including constant F with no roots.
The only strata, with f0=-(m/2)B0^2, are

    N0: F=f0;
    N1: F=f1*x+f0, f1!=0, f1^2=sigma*f0;
    N2: F=-(sigma/2)*x^2+f0.                            (9)

If B0=0, the line x=0 is invariant. At an equilibrium on it the two
eigenvalues are B1=b'(0) and tau-B1, so B1 is h or k. The only alternative
without an equilibrium is B1=tau,c(0)!=0; B1=tau,c(0)=0 is an impossible
line of equilibria. In every remaining case B1 is positive real and

    F=x^2 G, G(0)=-((m/2)-1)B1^2-tau*B1<0.

If deg G=N>0, (8) implies G divides xG'+sigma, hence xG'+sigma=N G.
At x=0 this says sigma=N G(0)<0, impossible. Therefore deg F<=2 also here.

In (7), the coefficient of x^m is exactly -tau*b_(m-1): the quadratic
b-terms at this exponent cancel, and the c-term starts at x^(m+1).
Thus b_(m-1)=0. This uses no selected-chart restriction on b or c.

### 2.5 Cubic and quartic cases

For m=3, b now has degree <=1, and (7) forces c=0.
For m=4, b=B2*x^2+B1*x+B0 and c=0. Its x^3 coefficient forces
B2*(B1+tau)=0. If B2!=0 then B1=-tau, impossible when B0=0 by the
preceding line analysis. When B0!=0 it gives f2=-2B2*B0!=0 and
f1=2tau*B0!=0, contradicting the quadratic stratum N2. Hence B2=0.

Both cases reduce to b=B1*x+B0,c=0. For B0!=0 the coefficients are

    f2=-((m/2-1)B1^2+tau*B1),
    f1=-B0*((m-1)B1+tau), f0=-(m/2)B0^2.

N0/N2 require B1=-tau/(m-1), giving
f2=m*tau^2/(2*(m-1)^2)>0, neither zero nor -sigma/2.
N1 requires B1=0 or -2tau/(m-2); f1^2=sigma*f0 is then a positive
real multiple of B0^2 equal to a negative one, impossible.
Thus B0=0. The no-equilibrium alternative is now lost because c=0;
B1 and tau-B1 must be h,k. Section 2.7 completes the contradiction.

### 2.6 Quintic, including its exceptional quadratic stratum

For m=5, write b=B3*x^3+B2*x^2+B1*x+B0. The high coefficients of (7) give

    c=-B3^2/(2alpha0),
    B3*(B1+tau)+B2^2/2=0,
    2B3*B0+B2*(2B1+tau)=0.                             (10)

The remaining coefficients are

    f2=-3B2*B0-(3/2)B1^2-tau*B1,
    f1=-B0*(4B1+tau), f0=-(5/2)B0^2.                   (11)

If B0=0, positivity of B1 in the line analysis forces B2=B3=c=0.
If B0!=0, N0/N2 force B1=-tau/4. Equations (10) give either B2=B3=0,
with f2=5tau^2/32>0, or

    B2=3tau^2/(8B0), B3=-3tau^3/(32B0^2),
    f2=-31tau^2/32.

The latter cannot be N0. For N2 it requires sigma/tau^2=31/16,
whereas sigma/tau^2=hk/(h+k)^2<=1/4. This exceptional branch is not discarded.

For N1 set z=B1/tau, v=B2*B0/tau^2, t=B3*B0^2/tau^3. Equations (10)
and f2=0 give

    t=-v*(2z+1)/2,
    v*(v-(2z+1)*(z+1))=0,
    v=-(3z^2+2z)/6.

If v=0, z=0 or -2/3. Otherwise 15z^2+20z+6=0, whose discriminant is 40.
Thus z is real in every branch. But the linear spectral equation requires
(4z+1)^2=-(5/2)*sigma/tau^2<0, impossible. Only the B0=0 case remains.

### 2.7 Polynomial termination, uniformly for m=3,4,5

The remaining field is

    V=beta*x partial_x+gamma*y partial_y
      +alpha0*x^(m-1)*y*(x partial_x-(m/2)y partial_y),
    {beta,gamma}={h,k}.

The eigenfunction of weight beta has a nonzero x-linear term because the
same source Jacobian is invertible at the equilibrium. If c_n is its
coefficient of x^(1+(m-1)n)y^n, the unique-predecessor recurrence is

    n*((m-1)beta+gamma)*c_n
      +alpha0*(1+(m/2-1)*(n-1))*c_(n-1)=0.

Both factors are nonzero for n>=1. Since c_0!=0, every c_n is nonzero,
contradicting polynomial termination. No original-pair degree cutoff occurs.

Together with Sections 2.1-2.3, this excludes every degree <=5: a polynomial
of degree 3,4,5 with no simple or double roots is respectively a pure cube,
a pure fourth power or a pure fifth power. This proves (5).

## 3. A beta-independent actual-chart barrier

Now take any actual W16 chart for this SAME source coordinate system:

    x=u^(-q), y=u^n*(chi-beta(1/u)), n=q+e,
    A=P(x,y), B=Q(x,y) in C[u,chi],
    J_(u,chi)(A,B)=-q*kappa*u^(e-1), q,e>=1.

The polynomial chart derivation Dhat from the all-q adapter is Jc times the
lift of V. Since V_lift(u)=-(1/q)u^(q+1)*U(x,y), its first component is

    Dhat(u)=kappa*u^n*U(x,y)
      =kappa*(u^(2n)*a(u^(-q))*chi
               +u^n*b(u^(-q))-u^(2n)*a(u^(-q))*beta(1/u)).       (12)

Polynomiality of the coefficient of chi gives the exact degree bound

    q*deg_x(a)<=2(q+e).

Combining with deg a>=6 yields

    e>=2q.                                                     (13)

This holds for every beta, without deleting any coefficient, normalizing
a cover coordinate, or transferring cover degrees to source degrees.
It excludes the complete source-delay-one subcase of every e=1 chart,
including the pure q=2 and mixed q=3 jobs. It does NOT exclude their
higher-delay source systems.

## 4. Equality e=2q explicitly descends to the selected q=1 chart

Suppose e=2q. Then n=3q and deg a=6. Put w_cover=1/u. The constant coefficient
in (12) is polynomial exactly when

    deg_w (w^(3q)*b(w^q)-a(w^q)*beta(w))<=6q.

Split beta by exponents modulo q. Every nonzero residue class j!=0 in beta
would give a nonzero product with a(w^q) of degree >6q, with no term of that
class in w^(3q)b(w^q). Hence beta(w)=beta0(w^q).

The FULL deck group now preserves C[u,chi] by (u,chi)->(zeta^(-1)u,chi).
Since A,B come from the original source, they lie in C[u^q,chi]. Set v=u^q.
This is descent to the ACTUAL source field, not an identification of u with x:

    x=v^(-1), y=v^3*(chi-beta0(v^(-1))),
    J_(v,chi)(A,B)=-kappa*v.

Write beta0(x)=x^3*T(x)+b2*x^2+b1*x. The legal source shear y'=y+T(x)
removes the x^3*T part and preserves all source y-degrees and the exact W degree.
The closed polynomial form P dQ-kappa*x dy has a polynomial primitive.
On chi=0, y'=-b2*v-b1*v^2, so x dy' has residue -b2. Both output
restrictions are polynomial in v and the primitive restriction is Laurent;
comparison gives b2=0. If b1=0, the restrictions on the original source line
y'=0 are both constant (they are simultaneously polynomial in x and 1/x),
contradicting J!=0. Thus b1!=0.

Finally set Y=y'/b1 and chi'=chi/b1. The transition becomes

    x=v^(-1), chi'=x^3*Y+x,

the selected q_chart=1,n=3,beta=x chart. This is an explicit source shear
and scaling; P,Q and W retain their original source y-degrees. Consequently
the selected DELTA-ONE hypotheses, not merely chart membership, survive.
Only the two degree-six shapes [6] and [3,3] remain by (5).

To exclude equality, consume the exact selected-sextic source/constant-field
reviews and the all-weight two-cubic theorem with its corrected coordinate
convention. The incoming review
research/jobs/W16_BRIDGES/delta-one-closure-bridges/two-cubic-all-weights/result.md
reports PASS WITH SCOPE, with a coordinate-notation repair. Write the map
unambiguously as (s_old,t_old)=(m+ell*x,T/ell^2); the new variables are (x,T)
and the normalized slope is A6*ell^3. This is the same affine map as the
review's t_new=ell^2*T_old, not its inverse.

**Conditional strengthened conclusion:** after both selected degree-six
inputs and this source descent pass at matching scope, e>2q. This file does
not itself promote that composed conclusion. The new independent review
must inspect those receipts, rather than infer acceptance from DONE.

## 5. Review, falsifiers, and residual work

Run check_source_slope_barrier.py for exact coefficient identities, the
quintic exceptional strata, source/chart chain rule, and deliberate controls.
The script does not certify Newton termination or independent mathematical
review. The affine Keller control P=x+y,Q=x-y has a constant source slope
but violates deg_y P=dh,deg_y Q=dk; the degree hypotheses cannot be dropped.
The zero-J Davenport controls in the companion satisfy the complete shape
and chart extension but fail the indispensable nonzero-J condition.

Review separately: (i) low-degree source slope exclusion, especially m=5;
(ii) the ORIGINAL-SOURCE simple-root adapter; (iii) (12)-(13); and
(iv) equality descent and its degree-six consumers. A failed part reopens
only that part; the elementary chart coefficient bound remains independent.

Existing global q=2/q=3 owners should derive the actual source ell first.
Under ell=2, the new barrier applies only after review. For ell>=3, use
higher-delay-simple-root-chart.md when its leading source slope has a simple
root; otherwise retain the repeated-root and higher-delay full-array tasks.
No universal delay bound, strict e>2q obstruction, reciprocal integrality,
or unrestricted W16/JC2 conclusion has been supplied.
