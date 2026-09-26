# Full vertical Taylor chain: exact elimination and remaining global block

Disposition: **precise block with an exact all-order parametrization**. The
constant-Jacobian equation has no local Taylor obstruction at a one-output-zero
fibre. It uniquely determines the vanishing output from the transverse Taylor
coefficients of the affine output. Polynomial termination, leading forms, strict
power cancellation, and literal membership remain coupled conditions on those
coefficients. No solution or contradiction for the residual G>=3 family is
established here. This is a first-pass packet, not independently reviewed.

## Scope

Retain the reviewed selected carrier I=C[t,st,s^2*t,s^3*t+s], literal source
coordinates (s,t), p=dh, q=dk, h,k>=2 coprime, and leading coefficients
alpha*rho^h, beta*rho^k. Require G=gcd(d,deg rho)>=3. At a root a of the
squarefree Wronskian content, the reviewed vertical-content theorem gives
exactly one zero output. If its orientation is P(a,t)=0, then
Q(a,t)=c*t+e and P_s(a,t)=kappa/c, c*kappa!=0. Write x=s-a. This is only
an expansion variable: the chart and membership test still use s, not x.
All denominators below are nonzero scalars; no division by rho(a) occurs.

## Entire chain, including the transverse derivative

Use ordinary Taylor coefficients, without factorials:

    P=sum_(i>=0) U_i(t)*x^i,    Q=sum_(j>=0) V_j(t)*x^j,
    U_0=0, V_0=c*t+e.

Primes in this section mean d/dt. For EVERY n>=0 the coefficient of x^n
in J_(x,t)(P,Q)=kappa is

    sum_(i+j=n+1) (i*U_i*V_j' - j*U_i'*V_j)=kappa*[n=0].    (T_n)

The i=0 term is zero. Isolating j=0 gives the exact triangular recurrence

    U_(n+1) = {kappa*[n=0]
      - sum_(i=1)^n [i*U_i*V_(n+1-i)'-(n+1-i)*U_i'*V_(n+1-i)]}
      /((n+1)*c).                                          (R_n)

Consequently any sequence V_1,V_2,... in C[t] gives a unique solution
P in x*C[t][[x]], for Q in C[t][[x]]. The proof is induction using (R_n);
every coefficient is a polynomial in t, and all rows T_n hold, not merely a
prefix. Conversely every formal solution with the displayed fibre data is
obtained this way. The first terms, useful for fixing signs, are

    U_1=kappa/c,
    U_2=-kappa*V_1'/(2*c^2),
    U_3=-kappa*V_2'/(3*c^2)
        +kappa*((V_1')^2 - V_1*V_1''/2)/(3*c^3).

Thus the first free local datum is V_1(t)=Q_s(a,t). The transverse law fixes
P_s(a,t), not Q_s(a,t). In particular one cannot set V_1 to zero by a
source or target change while retaining the given literal membership rows
without separately proving that change preserves the carrier.

An equivalent all-order description also checks the recurrence. Formally
invert v=Q(x,t) as t=T(x,v); this is possible in C[v][[x]] because
Q_t(0,t)=c. For F(x,v)=P(x,T(x,v)), the chain rule gives

    F_x=kappa*T_v,  F(0,v)=0,
    F=kappa*partial_v(integral_0^x T(y,v)dy).

This description asserts formal existence only. Neither inverse T nor P is
claimed polynomial in x.

## Both orientations and leading multiplicities

For Q(a,t)=0, apply exactly (T_n)--(R_n) to the ordered pair (Q,P), replace
kappa by -kappa, and interchange (p,h,alpha) with (q,k,beta). Then
U_1=-kappa/c, while V_1=P_s(a,t) is the first free datum. This covers the
second orientation without a sign assumption on kappa.

For the first orientation let m=ord_a(rho), and write
rho(a+x)=r_m*x^m+..., r_m!=0. The full leading-form conditions are

    [t^p]U_n=alpha*[x^n]rho(a+x)^h for every n,
    [t^q]V_n=beta *[x^n]rho(a+x)^k for every n.               (L)

In particular V_1 has no t^q term since km>=2. At the next row,

    [t^(p+1)]V_1 = -2*c^2*alpha*r_m^h/(kappa*(p+1))
                       if hm=2,
                    0  if hm>2.                            (L_2)

This follows by taking [t^p] of U_2; the derivative factor (p+1) is
essential. When hm=2, h=2,m=1 and k>=3, so q=dk>=p+2 for residual d>=3:
this nonzero coefficient is not excluded by deg V_1<=q-1. The symmetric
statement follows by the replacements above. These checks do not solve the
later leading rows L. The reviewed restrictions w>h (or w>k),
d | m*(epsilon+1), and m*(epsilon+1)>=2d remain in force.

## Polynomial termination and every membership row

There is an exact finite version of this all-order parametrization for EACH
fixed (p,q); it is not a uniform degree cutoff on the unbounded family.
Membership implies deg_s([t^ell]P)<=p+2*ell and similarly <=q+2*ell for Q.
Indeed descend from j=p in the reviewed H_j row: if the higher a_ell have
degree <=p+2*ell, their contributions u^(2*ell+j)*a_ell(1/u) have lowest
exponent >=j-p. Cancellation forces 3*j-deg a_j>=j-p. The base j=p
is the top membership row. Thus deg_s P<=M=3p, deg_s Q<=L=3q.

Choose polynomials V_1,...,V_L of t degree <=q, with V_j=0 for j>L.
Compute U_1,...,U_(M+L) by R_n. Impose

    U_(M+1)=...=U_(M+L)=0,  deg_t U_i<=p (1<=i<=M).          (END)

These are necessary and sufficient for this recurrence's P to terminate
with the stated bounds. Once END holds, induction gives every U_i=0 for
i>M: in any further recurrence a nonzero V_j has j<=L, and its paired
U_i has i>M. Equivalently all determinant coefficients through maximal
possible degree M+L-1 have been imposed. END is an exact global condition,
not something formal solvability supplies.

Here is the complete membership condition directly on these same arrays.
Let U_(n,ell)=[t^ell]U_n. For every 0<=j<=p and integer r>=1 require

    sum_(ell=j)^p (-1)^(ell-j)*binom(ell,j)
      *sum_(n=2*ell+j+r)^M binom(n,2*ell+j+r)
          *(-a)^(n-2*ell-j-r)*U_(n,ell) = 0.                (H_U)

Use V,L,q instead of U,M,p for H_V. These are precisely the coefficients
of u^(-r) in every reviewed H_j after substituting
[t^ell]P(s,t)=sum_n U_(n,ell)*(s-a)^n. Only finitely many r occur.
In particular these equations preserve the marked chart when a!=0; simply
replacing s by x in the original H_j would be incorrect.

Finally compute W=Q^h-(beta^h/alpha^k)*P^k from these SAME finite arrays.
Impose all coefficients above its prescribed t degree w to vanish and its
coefficient at w to be nonzero, with d(hk-h-k)+2<=w<dhk. This is the full
power identity, and W membership follows because I is a ring. Impose L,
H_U,H_V,END and the power cancellation together; none may be dropped.

## Exact first unresolved bridge

The recurrence eliminates the U variables lawfully, leaving V_1,...,V_L
subject to explicit END, L, H and power equations. V_1 is free for the full
formal Jacobian chain; it is NOT proved free after the global equations.
No full polynomial control satisfying those equations is offered. In
particular local existence at every order is not a same-pair existence claim
in the residual G>=3 family. The unresolved step is termination and these
same-array constraints, even though every Jacobian row can now be eliminated
without integrations or rational poles.

Nothing is inferred from Xi zeros alone, chart transport, or a finite
prefix. The corrected Xi transport is consistent with this source calculation
but supplies no extra regularity. No chart admission, q>1 transfer,
integrality, automorphism, W16 exclusion, or JC2 conclusion follows.

## Analytic control for the formal/polynomial distinction

For c=kappa=1,e=0 take Q=(1+x)*t. The recurrence gives
P=log(1+x)=sum_(n>=1)(-1)^(n-1)*x^n/n, and the exact formal
Jacobian is P_x*Q_t=1. For the truncation P_N at order N, the exact
Jacobian is 1+(-1)^(N-1)*x^N. This independent closed-form calculation
checks the recurrence signs and demonstrates why arbitrarily many correct
Taylor rows do not prove END. This control does not have the prescribed
leading profile or membership, and is not offered as a source pair.
