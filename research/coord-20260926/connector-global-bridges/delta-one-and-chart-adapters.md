# Immediate W16 bridges: simple-root transfer, cubic exclusion, and the all-q Euler adapter

26 September 2026. Author proofs from the user-requested connector pass.
Read base `4970f70f6c44002429cad39d71c1309b511f94cd`.
**No graph promotion. Fresh independent review is required.**
The first result is a scope-matched corollary of an independently reviewed
local theorem. The cubic argument is a new proof supplied here, not an
independently reviewed theorem. The all-q calculation is an adapter, not an
obstruction. None proves unrestricted W16 or JC2.

## 1. The simple-root theorem already reaches two expensive residual jobs

Keep ONE selected q_chart=1,n=3,beta=s source pair P,Q in
I=C[s,t] intersect C[u,chi], u=1/s, chi=s^3*t+s,
with J(P,Q)=kappa!=0, coprime h,k>=2 and d>0. Let

    L=hk-h-k, p=dh, q=dk, w=dL+2, D=dhk-w=d(h+k)-2,
    P=t^p A(s,z), Q=t^q B(s,z), W=Q^h-lambda*P^k=t^w G(s,z), z=1/t.

Use the COMPLETE actual finite arrays, with

    A0=alpha*r^h, B0=beta*r^k, G0=c0*r^L*S,
    lambda=beta^h/alpha^k, ord_a(S)=2*ord_a(r)/d,

and the exact R and E identities of the reviewed strict-membership packet.
All nonzero scalar and endpoint hypotheses in that packet are retained.

**Corollary.** If S has ANY simple finite root a, this same pair cannot exist.

Proof. At a simple root, 2*ord_a(r)=d, so d=2m with integer m>=1.
Put x=s-a, r=x^m*r_unit(x), S=x*S_unit(x), where both units have nonzero
constant terms. The actual leading arrays then have

    ord_x A0=mh=nu, ord_x B0=mk=mu,
    ord_x G0=mL+1=rho,
    p=2nu, q=2mu, w=2rho, D=2m(h+k)-2.

Their leading constants are alpha0=alpha*r_unit(0)^h,
beta0=beta*r_unit(0)^k and gamma0=c0*r_unit(0)^L*S_unit(0), all nonzero.
Crucially beta0^h/alpha0^k=beta^h/alpha^k=lambda. Thus EVERY hypothesis of
the stronger local theorem in the frozen simple-root result is satisfied.
Its proof allows arbitrary higher O(x^(order+1)) terms, not just pure powers.
Translation s=a+x merely expresses the SAME finite polynomials locally;
we neither normalize the marked chart globally nor discard any H row.
The full R/E identities are unchanged and P,Q remain source polynomials.
The reviewed Newton-support/residue theorem gives the contradiction.

This does not depend on A1, c2, epsilon, G2 or G3 being zero, nor on a
finite prefix. The complete polynomial identities are the indispensable
hypothesis. There is no claim that an arbitrary compatible prefix extends.

### Explicit transfers

* S=sigma*(s-a)^3*(s-b), a!=b: apply the corollary at b, NOT at the triple
  root a. Its local units contain all dependence on a,b. This covers the
  complete [3,1] family, including the nonzero-c2 branch.
* S=sigma*(s-a)^4*(s-b)*(s-c), with the declared distinct roots: apply it at
  b or c. The ODE's symmetry relation is retained but is not needed by this
  stronger corollary. This covers [4,1,1], including corrected nonzero-epsilon
  first layers and every possible later coefficient.
* S=sigma*(s-a)^5*(s-b): the same argument at b covers [5,1]. It supplies a
  common adapter, not permission to export its coefficients to another profile.
* S of degree one is the already-assigned special case.

**Review owner and first falsifier.** Independently check the local unit
version of the frozen theorem and the G0 formula, especially the exponent
mL+1 and cancellation of the local units in lambda. If accepted, the existing
[3,1] and [4,1,1] synthesis jobs should consume this corollary before any more
R/J/H prefix extension. If rejected, identify the exact missing hypothesis;
retain the old calculations without treating them as full-pair witnesses.

Reviewed inputs:
- research/jobs/W16/strict-delta-one/strict-membership/result.md
- research/jobs/W16/delta-one-survivor-lifts/simple-root/astra-xhigh-20260926T013522Z/result.md
- research/jobs/W16/delta-one-survivor-lifts/simple-root/children/independent-newton-audit-20260926/result.md
- research/jobs/W16/delta-one-survivor-lifts/simple-root/children/independent-newton-audit-20260926/review.md

## 2. Uniform cubic-root exclusion, without G2=G3=0

The queue's existing cubic-root DONE task excludes only the fixed d=6,h=2,k=3,
G2=G3=0 slice. It is NOT a full cubic-root theorem. Here is an all-degree
argument for the selected S=sigma*(s-a)^3 profile, retaining all lower rows.

### 2.1 Exact same-source Euler compression

For the same pair define

    V=U*d/ds+Z*d/dt,
    U=(h*P*Q_t-k*Q*P_t)/kappa,
    Z=(k*Q*P_s-h*P*Q_s)/kappa.

Then V(P)=hP, V(Q)=kQ and div(V)=tau=h+k. From the FULL polynomial identity

    Q^(h-1)*(h*P*Q_t-k*Q*P_t)=P*W_t-k*W*P_t

and the exact leading terms above,

    deg_t U=1,
    U=A(s)*t+b(s), A(s)=-(D*alpha*c0/(kappa*beta^(h-1)))*S(s).

The t-degree follows from p+w-1-(h-1)q=1; its leading coefficient is nonzero
because w-kp=-D!=0. Thus in the cubic case A=alpha1*(s-a)^3, alpha1!=0.
Divergence gives

    Z=-(A'/2)*t^2+(tau-b')*t+c(s).                              (C1)

These are consequences of the actual P,Q, not freely chosen surrogate fields.

### 2.2 Exact chart restrictions

In the chi chart J_(u,chi)(P,Q)=-kappa*u. The chart coefficients V(u),V(chi)
therefore lie in u^(-1)C[u,chi]. Since V(u)=-u^2 U, u^3 U is polynomial in
the chart. Also t=u^3 chi-u^2 implies V(t) is polynomial there, so Z lies in I.
For cubic A, substitution gives

    deg b<=3, c(s)=constant.

Indeed u^3 U=u^6 A(1/u)*chi-u^5 A(1/u)+u^3 b(1/u), and the first two
terms have no negative u powers. In Z, the constant-in-chi coefficient is
-u^4 A'(1/u)/2-tau*u^2+u^2 b'(1/u)+c(1/u); all terms except c have no
negative powers, forcing c constant.

The constant-in-chi coefficient of V(chi) is, in s notation,

    2A/s^2-A'/(2s)-2b+s*b'-tau*s+s^3*c.

Its powers above s^1 must vanish. For cubic A the first two terms have
largest power s^1, so the s^3 coefficient gives c=-b3. Put x=s-a and write

    b=B3*x^3+B2*x^2+B1*x+B0, c=-B3.

The original marked a has not been assumed zero; this is only the variable
used to analyze the polynomial vector field.

### 2.3 Exhaustive equilibrium argument

Set sigma=hk>0 and

    F=alpha1*c*x^4+x*b*b'-tau*x*b-(3/2)*b^2.

Off x=0, equilibria have t=-b/A and F(x)=0. At such a root r,

    det(DV)=-F'(r)/r=sigma.                                   (C2)

The equality to sigma is forced by differentiating V(P)=hP,V(Q)=kQ at an
equilibrium: the invertible Jacobian of (P,Q) conjugates DV to diag(h,k).
F cannot vanish identically, because that would give an equilibrium curve
with zero determinant.

If B0!=0, every root of F is nonzero and simple, and F divides F'+sigma*x.
Thus deg F<=2. The possibilities are precisely

    N0: F=d0,
    N1: F=ell*x+d0, ell^2=sigma*d0,
    N2: F=-(sigma/2)*x^2+d0,
    d0=-(3/2)*B0^2.

If B0=0, the field on x=0 is ((tau-B1)t+c)*d/dt. If B1!=tau it has one
equilibrium, forcing B1 in {h,k}. If B1=tau,c!=0 it has no equilibrium;
if B1=tau,c=0 an equilibrium line is impossible. In both allowed cases
F=x^2 G, G(0)=-(B1^2/2)-tau*B1<0. If n=deg G>0, every root of G is nonzero
and simple, and (C2) gives G | xG'+sigma. Comparing leading coefficients gives
xG'+sigma=nG; at zero this implies sigma=nG(0)<0, contradiction. Hence again
deg F<=2. This includes the absent-equilibrium stratum.

The x^6 coefficient of F is (3/2)B3^2, forcing B3=0 and c=0. Its remaining
x^4 coefficient is B2^2/2, forcing B2=0. Consequently

    F=-(B1^2/2+tau*B1)*x^2-B0*(2B1+tau)*x-(3/2)*B0^2.         (C3)

For B0!=0, N0 and N2 require B1=-tau/2, but the quadratic coefficient is
3*tau^2/8>0, neither zero nor -sigma/2. In N1, vanishing of the quadratic
coefficient gives B1=0 or -2tau; the spectral condition requires respectively
tau^2+(3/2)sigma=0 or 9tau^2+(3/2)sigma=0, impossible. Thus B0=0.
The no-equilibrium stratum now has c=0 and is impossible. The remaining field is

    V=beta*x*d/dx+gamma*t*d/dt
      +alpha1*x^2*t*(x*d/dx-(3/2)*t*d/dt),
    {beta,gamma}={h,k}, beta,gamma>0.                           (C4)

### 2.4 Polynomial termination contradiction

At the origin the eigenfunction with weight beta must have nonzero x-linear
coefficient: the two distinct eigenvalues are h,k, and the Jacobian of P,Q
is invertible. Denote the coefficients of x^(1+2n)*t^n in that eigenfunction
by c_n. Then c_0!=0 and the FULL eigenfunction equation gives for every n>=1

    n*(2beta+gamma)*c_n + alpha1*(n+1)/2*c_(n-1)=0.

There is exactly one predecessor monomial in the nonlinear term of (C4).
Every multiplier is nonzero, so c_n!=0 for all n. This contradicts polynomial
termination. No degree bound, vanished G2/G3, or selected higher coefficient
was assumed. This proves the cubic-profile exclusion at the stated source scope.

## 3. Honest selected-delta-one coverage ledger

The reviewed ODE classification lists degree 0, [1], [3], [4], [3,1], [5],
[6], [5,1], [3,3], and [4,1,1], subject to its divisibility conditions.
It does NOT justify omitting the cubic [3] family or treating a queue DONE
state for one fixed slice as a full-family theorem.

Sections 1-2 supply pending-review exclusions for every simple-root shape
and for [3]. The square constant/quartic/sextic and quintic-root reviews
must still be matched at exact source/weight scope. In particular the inspected
`two-cubic-roots/independent-two-cubic-audit-20260926/review.md` explicitly
covers h=2,k=5, d=2n>=4. It does NOT by itself exclude [3,3] for all other
coprime h,k. A theorem restricting those weights, or a uniform extension of
the two-cubic proof, is still required unless another exact reviewed input
supplies it. Do not promote full delta-one closure from this note.

Existing proof inputs for the coverage audit:
- research/lane-depth/W16/strict-delta-one/inhomogeneous-z/rational-shape-classification.md
- research/jobs/W16/strict-delta-one/ode-shapes-independent-review/review.md
- research/jobs/W16/delta-one-survivor-lifts/two-cubic-roots/independent-two-cubic-audit-20260926/review.md

## 4. An all-q polynomial Euler adapter for the next global tests

For ANY actually admitted W16 chart

    x=u^(-q), y=u^(q+e)*(chi-beta(1/u)),
    A=P(x,y), B=Q(x,y) in C[u,chi],
    Jc=J_(u,chi)(A,B)=-q*kappa*u^(e-1),

the source Euler field lifts uniquely to its Kummer function field. Define

    Dhat=(h*A*B_chi-k*B*A_chi)*d/du
         +(k*B*A_u-h*A*B_u)*d/dchi.

It is a polynomial derivation of the ACTUAL chart ring, and exact chain rule gives

    Dhat=Jc*V_lift,
    Dhat(A)=h*Jc*A, Dhat(B)=k*Jc*B,
    div(Dhat)=(h+k)*Jc,
    Dhat(A^k/B^h)=0.

For e>1 the displayed cofactors are not constant; do not carry source
weights or equilibrium spectra across this time rescaling unchanged.
The rational first integral is unchanged, which is exactly what the new
rational-slice/finite-cover theorem in proofs.md needs. The original source
field is injected into C(u,chi); q>1 never makes u a source coordinate.

This fills the elementary construction of a polynomial chart derivation for
all actual q,e. What remains is a NEW exact field model or no-slice argument
for that derivation, uniformly on a source-complete set of charts. Its
existence, divergence and first integral alone are not a contradiction.
The original beta-dependent coefficient arrays, every endpoint and all
exceptional parameter strata remain part of each application.
