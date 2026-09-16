# R12-07.2: genuine dynamic centering, an exact base case, and its stopping set

Status: AUTHOR PROOF; independent review pending.
Checker: `check_key_newton_descent.py`.
The global identities used below are independently derivable by differentiation;
the H6/terminal interface retains its pinned upstream evidence status.

## 1. Full-source covariance under an actual polynomial transformation

Let P,Q in C[x,y], J(P,Q)=kappa!=0, c!=0, m,n>0, and put

    A=(mP Q_x-nQ P_x)/kappa, K=A/c-y,
    B=(mP Q_y-nQ P_y)/kappa, V=B d_x-A d_y.

For a,b in C make the actual invertible target transformation

    P'=P-a, Q'=Q-b.

It preserves polynomiality and every coefficient of J(P,Q)=kappa, with
inverse translation (a,b). The Euler field CHANGES. Precisely,

    K'=K-a U1+b U2,
    U1=m Q_x/(c*kappa), U2=n P_x/(c*kappa),                (1)
    V'=V-ma partial_P-nb partial_Q.

The full weighted one-form changes by a polynomial exact form:

    nQ' dP'-mP' dQ' = nQ dP-mP dQ + d(ma Q-nb P).         (2)

These equalities, rather than a formal recentering, define the operation.
They are polynomial identities over coefficient rings after the already
specified units c,kappa are inverted; no new denominators in x or y occur.

For the actual terminal chart, F'=F-a and G'=G-b. Thus the positive leading
t degrees mD,nD are unchanged, as is the ENTIRE raw Jacobian equation. Since
Q_x(X,Y)=t^(-R)G_z and P_x(X,Y)=t^(-R)F_z,

    maxdeg_t Q_x(X,Y) <= nD-R = -mD-H < -H,
    maxdeg_t P_x(X,Y) <= mD-R = -nD-H < -H.

Hence maxdeg_t K'(X,Y)<-H whenever this held for K. The top corner,
rectangle and strict-successor support constraints persist after constants
are added: the origin is inside the rectangle and strictly below its marked
top diagonal. Source polynomiality and all actual pullback coefficients are
retained. No Euler orbit p(V)y is being iterated.

IMPORTANT SCOPE. This proves an actual transformation of the complete
polynomial Keller equation and of the displayed terminal interface. It does
not declare numerically fixed U1 endpoint/moment labels unchanged. Formula
(2) gives the exact boundary primitive that must be transported; a fixed raw
U1 fibre can impose additional labels. A universal marked-state application
must reconstruct and verify those labels. Neither ordinary de Rham exactness
nor re-running a finite prefix suffices for that extra interface.

## 2. Exact degree-lowering criterion, including non-pure edges

Assume p=deg_x P, q=deg_x Q, 1<=p<q. Put r=p-1, s=q-1; let
l1(y)=[x^s]U1 and l2(y)=[x^r]U2. Both are nonzero polynomials.
For d=deg_x K>=1 a target translation lowers d if and only if one of these
mutually exclusive cases occurs:

* d=s and k_d/l1 belongs to C: choose a=k_d/l1. The value of b does not
  affect the degree-s coefficient; choose b=0 for a single pivot.
* d=r and k_d/l2 belongs to C: necessarily a=0, and choose b=-k_d/l2.

Here membership means equality k_d=lambda*l_i for a SCALAR lambda, not a
rational function in y. In every other case no target translation lowers d.

Proof. The two translation directions have distinct degrees s>r. If d>s,
neither changes the leading term. If d<s, any nonzero a raises the degree to
s, so a must be zero. With a=0 the same comparison with r proves the second
case and impossibility for d!=r. If d=s, its coefficient can vanish exactly
when k_d=a*l1; lower terms, including b U2, cannot affect it. QED.

This is also an exact test on the exceptional non-pure-edge sector; that
sector cannot replace the scalar proportionality test by pure-power rhetoric.

## 3. All-edge consequence and finite dynamic termination

Use the prepared leading-coefficient interface, without assuming a pure edge:

    p=mU, q=nU, U=alpha*dT, V0=beta*dT,
    [x^p]P=a0*Rx(y)^m, [x^q]Q=b0*Rx(y)^n, a0*b0!=0,
    deg Rx=V0, d=alpha*ell-1,
    Rx^(d+1)=gamma*k_d^U, gamma!=0.                      (3)

These are the general leading-key conclusions of core 01. At d=s=q-1,
(3) says k_d^U is a nonzero scalar times Rx^(nU). Unique factorization
therefore gives k_d=eta*Rx^n for eta in C*. The scalar-proportionality test
of section 2 is automatic, with the unique leading pivot

    a=c*kappa*eta/(m*q*b0), b=0.                         (4)

Similarly, at d=r=p-1 one has k_d=eta*Rx^m, and the pivot is

    a=0, b=-c*kappa*eta/(n*p*a0).                        (5)

The resonant degrees occur precisely at ell=n*dT and ell=m*dT. This proves
both pivots also in the exceptional alpha=1,g_active=1 sector; no pure-right-
edge theorem is being imported there. When the edge IS pure, Rx=y^V0 and
these formulas reduce to the advertised monomial top-key formulas.

At either pivot d strictly decreases; the target map is an invertible
translation and the terminal identities of section 1 persist. If the new
d>=1, the same general leading rigidity applies. Recompute the NEW K and NEW
V before another step. This is genuinely dynamic, not fixed-V iteration.

The process has at most TWO strict steps: first the degree s pivot, possibly
followed by the degree r pivot. After the first pivot the degree is below s,
so it cannot recur in a decreasing sequence; similarly for r. More generally,
strict descent of nonnegative polynomial degree is well-founded independently
of this two-pivot bound.

If the process stops with d>=1, it stops precisely at a degree not in {r,s}.
At that point NO total target translation can lower d, not merely no pivot
chosen by this algorithm. This follows directly from section 2, applied to
the unchanged derivative directions U1,U2. Thus the result is an exact
translation-degree normal form, not a claim of universal termination in an
impossible state.

## 4. Terminal x-independent key is impossible: a direct base theorem

Theorem. Let m,n,c be positive real numbers, P,Q in C[x,y] a polynomial
Keller pair, and K,A,B,V as in section 1. Assume K is independent of x and
in a chart y=t^(-H), H>0, it satisfies maxdeg_t K<-H (the zero polynomial
is permitted). Then no such pair exists.

Proof. Write K=k(y). The strict t-degree condition forces k(0)=k'(0)=0:
a constant or linear y term would have degree 0 or -H. Hence

    A(0)=0, A_y(0)=c.

Direct differentiation gives B_x-A_y=m+n. Since A depends only on y,

    B(x,0)=(m+n+c)*x+b0

for some b0 in C. Restrict V(P)=mP to y=0. With p0(x)=P(x,0),

    ((m+n+c)x+b0)*p0'(x)=m*p0(x).                       (6)

If p0 has degree j>=1, leading coefficients in (6) give
j*(m+n+c)=m, impossible because m+n+c>m. If p0 is constant, (6) gives
p0=0 since m>0. Thus P(x,0)=0. The identical argument with n gives
Q(x,0)=0. Consequently P_x(x,0)=Q_x(x,0)=0 and J(P,Q)(x,0)=0,
contradicting kappa!=0. QED.

This includes K=0 and avoids assuming a polynomial inverse or a rational
negative-weight eigenfunction. It uses the FULL original Keller frame, not
just a scalar vector field with constant divergence.

Therefore, whenever the legal centering of section 3 reaches x degree <=0,
it reaches an impossible base case. A hypothetical terminal pair must instead
stop at a nonresonant positive degree.

## 5. Why this does not produce universal A-DESC

Note 04 subsequently enlarges the legal group to low-weight polynomial target
shears and proves the corresponding exhaustive finite-orbit theorem. The
translation-only statements here retain their exact scope.

The known arithmetic does not force ell into {m*dT,n*dT}. For instance the
NUMERICAL tuple m=2,n=3,dT=3,alpha=2,beta=3,ell=1 satisfies

    U=6,V0=9,d=1,e=3,
    ell*(beta-alpha)+1=2 <= (m+n)*dT*(beta-alpha)=15,
    d+1=2 < (m+n)*U=30.

It is nonresonant: ell is neither 6 nor 9. Taking H=15,D=1,R=20 gives
R-H=5 and U*R-H*V0=-15<=D, so the recorded leading-radial consistency
inequalities are satisfied too. This is ONLY a consistent arithmetic record,
not an actual Keller pair or a complete marked U1 state. It proves that the
listed inequalities alone cannot close the remaining implication.

The missing producer is an actual non-translation transformation at such a
state, or a full-source exclusion of it. Independent review must also verify
fixed-U1 re-marking before using centering in that more restrictive category.
The theorem above proves the pivots, strict decrease, finite termination and
base contradiction at their exact scope; it does not falsely identify the
nonresonant stopping set with that base case.
