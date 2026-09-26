# Multiple vertical fibres: global divisibility and the missing extension

Disposition: **precise block**, with an exact simultaneous divisibility
reduction and a finite-local-data no-go. First pass; not independently reviewed.
These equations do not supply a new obstruction beyond the full Jacobian.

## Frozen scope

Use the squarefree-content theorem and the reviewed vertical Taylor chain.
One unchanged pair P,Q in C[s,t] has J(P,Q)=kappa!=0, belongs to
I=C[t,st,s^2*t,s^3*t+s], has t degrees p=dh,q=dk, coprime h,k>=2,
and leading coefficients alpha*rho^h,beta*rho^k. Retain
G=gcd(d,deg rho)>=3 and the strict range w>=d(hk-h-k)+2 for
W=Q^h-(beta^h/alpha^k)P^k. All positions are in the original s coordinate.
Write epsilon=w-d(hk-h-k)-1 and Xi for the reviewed strict factor.

Let F be the monic product of content roots at which P vanishes identically,
and H the monic product at which Q vanishes identically. The theorem gives
coprime squarefree F,H, chi=FH, and both polynomials may equal 1.
Each root a retains its original multiplicity m in rho and the conditions
 d | m(epsilon+1), m(epsilon+1)>=2d.
No root is identified with an actual missing prime.

## A simultaneous divisibility system

Write P=sum P_j(s)t^j, Q=sum Q_j(s)t^j. Put
 a=P_0, b=Q_0, c=P_1, e=Q_1.
Then, for the SAME coefficients,

    F | a,             F^2 | P_j for every j>=1,
    H | b,             H^2 | Q_j for every j>=1,              (1)
    a'e-cb'=kappa.                                           (2)

Proof: at a root u of F, the theorem says P(u,t)=0 and
P_s(u,t)=kappa/c_u, where Q(u,t)=c_u*t+e_u and c_u!=0.
Thus P_j and P_j' vanish at u for j>=1. Distinct linear factors
are coprime, so their squares multiply. The Q orientation gives the
second line with Q_s=-kappa/c_u. Equation (2) is the t^0 coefficient
of the global Jacobian; it is an identity in C[s], not separate evaluations.

In particular, writing a=F A,b=H B,c=F^2 C,e=H^2 E gives

    H^2 (F A)' E - F^2 (H B)' C = kappa.                    (3)

Consequently gcd(H^2 a',F^2 b')=1. For fixed a,b,F,H this gcd
condition is also sufficient for polynomial C,E solving (3), by Bezout.
This sufficiency concerns ONLY the constant t row; it does not construct P,Q.
It shows exactly where arbitrary separately chosen fibre slopes meet one
global polynomial condition. It is a consequence of full J, not an extra law.

The affine restrictions additionally require F | Q_j and H | P_j for
j>=2. Hence

    F^2 H | P_j,   F H^2 | Q_j,                  j>=2.      (4)

This retains both orientations in one product. Each root is simple in F,H;
its leading multiplicity in rho is not replaced by one. In particular
(4) applied at p,q remains compatible with rho^h,rho^k since h,k>=2.

Membership supplies deg P_j<=p+2j and deg Q_j<=q+2j, but all original
membership equations must still hold. For example if H!=1 then c!=0,
so (1) gives 2 deg F<=p+2; if F!=1 then e!=0, giving 2 deg H<=q+2.
Nonempty F also implies a!=0 and deg F<=p; nonempty H similarly gives
deg H<=q. These elementary budgets do not close the unbounded family.

## The combined Xi congruence has no hidden residue condition

Write Xi=sum_(j=0)^epsilon xi_j(s) z^j. Let R be the unique polynomial
of degree <deg chi with R(u)=h*kappa at F roots and R(u)=k*kappa
at H roots. For chi=1 take R=0. The reviewed derivative law is equivalent to

    chi^2 | xi_j for j<epsilon,
    xi_epsilon=chi*L+chi^2*T,
    chi'*L == R (mod chi),       deg L<deg chi.             (5)

Since chi is squarefree, chi' is invertible modulo chi; there is always
exactly one such L. Thus arbitrary root locations and either orientation
create no additional compatibility obstruction in (5). A residue sum
obtained from L/chi is just Lagrange interpolation, unless a separately
proved degree or infinity restriction removes its polynomial freedom.
The xi_0 leading identity xi_0^d=C*rho^(epsilon+1) is still imposed.
No regularity of Xi in the reciprocal chart is asserted.

## Why local chains at all roots do not solve the extension

For any fixed positive M and any finite set of distinct roots, take at each
root an exact formal Taylor solution from the reviewed recurrence, using
its assigned orientation and arbitrary polynomial free Taylor data.
Truncate both outputs through order M. The polynomial Chinese remainder
theorem in C[t][s] glues these finite jets modulo (s-u)^(M+1) into ONE
polynomial pair P_M,Q_M. Differentiation in s loses at most one order;
therefore J(P_M,Q_M)-kappa is divisible by product_u(s-u)^M=chi^M.
This is a simultaneous polynomial realization of finite local Jacobian
data. It proves no exact-J existence: the determinant may have a nonzero
chi^M multiple, degrees grow with M, and neither leading profiles nor
literal membership are guaranteed. The no-go applies only to deductions
using those finite local conditions alone, not to the full carrier system.

## First exact missing relation

What remains is to force the residual multiple in
J(P_M,Q_M)-kappa=chi^M K_M(s,t) to vanish for ONE bounded-degree pair
while simultaneously retaining prescribed rho^h,rho^k, full strict power
cancellation, and every membership row. Polynomial CRT at increasing M
cannot do this within the fixed membership degree bounds.
Equivalently, choose one fibre's full Taylor parametrization, impose its
reviewed END, leading and membership rows, and require the SAME resulting
polynomials to satisfy (1), (4), and affine restrictions at every other root.
No proof of inconsistency or full realization of this system is established.
When chi=1 all fibre products and congruences are vacuous, and the original
full-pair system remains; this boundary is not excluded or reduced further.
No chart admission, actual-prime count, q>1 transfer, W16 or JC2 claim follows.
