# Uniform heavy-axis exclusion at ordinary-target infinity

DISCOVER / REPAIR: actual-source boundary-family exclusion. No JC2 claim.
2 October 2026. Scratch only; controller owns review and integration.
Base HEAD: `c1c29825dff433d08cee155457c924f756b33006`.

## Strongest actual-source theorem

Let P,Q in S=C[x,y] be ANY polynomial Keller pair, J(P,Q)=kappa!=0.
Keep R=C[P,Q], K=Frac(R), L=C(x,y), mu=[L:K]. Suppose ONE actual
component P has a strict rectangular northeast corner (m,n), where

    m>n>0, deg_x P=m, deg P=m+n,
    [x^m]P=lambda*y^n, lambda!=0.

The proof needs only these displayed properties; every lower coefficient
is arbitrary and retained. No primitive Hamiltonian, approximate root,
coprimality, degree ratio, or monicity in a changed frame is assumed.

Let v=-deg be normalized ordinary source infinity and w its normalized
restriction to K. Write e0=e(v/w), so w=v/e0 on K. Then NO normalized
extension nu of w to L has x a pole and y a zero.

This covers ALL literal RNS r,s,g degrees whenever the source x corner
is the heavier one. It also covers every principal/nonprincipal henselian
root case and both transition cancellations without evaluating Laurent
series on a mixed branch. Every extension remains separate.

## The exact Keller two-form order

The valuation w is divisorial: restriction across the finite characteristic-
zero field extension preserves its discrete rank and transcendental
residue degree one. All residue extensions are separable. For any extension
nu, put e=e(nu/w), c=e/e0. The tame divisorial pullback formula is

    ord_nu(omega)=e*ord_w(omega)+(e-1),
    omega=dP wedge dQ=kappa*dx wedge dy.

One can see the formula by a target uniformizer and a residue-transcendental
coordinate: the uniformizer pulls back to a unit times an e-th power,
and the residue differential is nonzero in characteristic zero.
At ordinary source infinity, write x=1/t,y=z/t. Then dx wedge dy has
order -3. Applying the formula first to v gives

    ord_w(omega)=-1-2/e0.

Applying it to nu, and separately restricting the value of P, gives

    ord_nu(dx wedge dy)=-1-2c,
    nu(P)=-(m+n)*c.                               (1)

Assume for contradiction nu(x)=-alpha<0 and nu(y)=b>0. It is centered
at the origin in the smooth chart (u,y), u=1/x, with nu(u)=alpha.

## Elementary valuative adjunction inequality

Let f in C[u,y] satisfy f(0,y)=y^N, N>0, and let nu be any divisorial
valuation centered at the origin. Put alpha=nu(u)>0 and

    A_nu=ord_nu(du wedge dy)+1.

Then the elementary inequality is

    nu(f)<=N*(A_nu-alpha).                        (2)

Proof. Choose a smooth birational model and local coordinates (t,z) near
the generic point of the divisor of nu, where t=0 cuts out that divisor.
The coordinate z has nonconstant residue on it. For any rational G,
write its pullback t^gamma times a unit, where gamma=nu(G). Thus

    nu(G_t)>=gamma-1, nu(G_z)>=gamma,
    nu(u_t)>=alpha-1, nu(u_z)>=alpha.

The Jacobian Jloc=partial(u,y)/partial(t,z) has order A_nu-1. The inverse
Jacobian chain rule gives

    partial_y G=(u_t*G_z-u_z*G_t)/Jloc,
    nu(partial_y G)>=nu(G)-(A_nu-alpha).           (3)

Cancellations in this formula can only improve the inequality. Iterate
(3) N times on the actual polynomial f. Since f=y^N+u*h with h in
C[u,y], partial_y^N f=N!+u*partial_y^N h is a nu-unit. Characteristic
zero makes N! nonzero, and u times a regular polynomial has positive
order. Therefore 0>=nu(f)-N*(A_nu-alpha), proving (2).

This proof covers nonreduced f, multiple Newton roots, and all subsequent
cancellation refinements. There is no imported singularity theorem.
A sharp independent cancellation calibration is

    u=t, y=t+t^k*z, f=(y-u)^N, k>=1:
    alpha=1, A_nu=k+1, nu(f)=k*N=N*(A_nu-alpha).

Thus the inequality allows arbitrarily deep cancellation and controls
its full discrepancy cost. It is not a generic-root argument.

## Apply the inequality to the actual cleared component

Define the ACTUAL chart polynomial

    f(u,y)=u^m*P(1/u,y) in C[u,y].

The exact leading x coefficient gives f(0,y)=lambda*y^n. The proof of
(2) is unchanged by lambda!=0: the n-th derivative is lambda*n! plus
u times a regular polynomial. Thus N=n in (2).
Since dx=-u^-2 du, equation (1) gives

    ord_nu(du wedge dy)=2alpha-1-2c,
    A_nu=2alpha-2c,
    nu(f)=m*alpha-(m+n)*c.

Substitute into (2):

    m*alpha-(m+n)*c <= n*(alpha-2c),
    (m-n)*alpha <= (m-n)*c,
    alpha<=c.                                    (3)

On the other hand, apply (3) to G=y. Since partial_y y=1,

    0>=b-(A_nu-alpha),
    alpha-b>=2c.

Since b>0 and c>0, this contradicts (3). Therefore NO extension of w
to L can have x a pole and y a zero.

## Scope, auxiliary ramification fact, and opposite corner

For the committed primitive 2:3 class, the earlier exact rectangle
classification now implies every extension other than ordinary v has
y a pole and x a zero. This conclusion uses that earlier classification;
it is not claimed for an arbitrary Keller pair merely from one rectangle.
The new theorem alone excludes the complete x-pole/y-zero family for
all m>n and all e,f. It bounds no aggregate remaining contribution.

The two-form calculation also yields the auxiliary universal fact e0|2:
ord_w(omega) is an integer, and it equals -1-2/e0. Thus ordinary degree
infinity has ramification index e0=1 or 2 over its normalized restriction
for ANY polynomial plane Keller pair. This auxiliary fact is not needed
in the contradiction, and no e(nu/w) upper bound is inferred from it.

For clarity the symmetric local calculation is retained, rather than
silently applied with the wrong inequality sign. If the full rectangle
also has [y^n]P=lambda*x^m, and nu(y)=-alpha<0, nu(x)=b>0, clear P
by t^n, t=1/y; its boundary restriction is lambda*x^m. The same lemma gives

    n*alpha-(m+n)*c <= m*(alpha-2c),
    alpha>=c,

because m>n. This agrees with the elementary stronger alpha-b>=2c and
gives no contradiction. The surviving y-pole/x-zero family, including
all principal-root transition ties and resonant L0 faces, remains open.

No inverse, target-coordinate status, integrality of W, generic-center
consumer, or new mathematical status is asserted by this worker packet.
The derivative lemma was independently checked by a bounded child, with
a separate local-coordinate audit. Fresh independent Luna review of the
COMPLETE source adapter and signs remains the controller's decision.
