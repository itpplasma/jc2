# Quartic/sextic local square-face checkpoint

AUTHOR-PROOF checkpoint; full odd-Magnus (4,6) Keller exclusion OPEN.
Base: 61429badcff86f435f563947530f8a8eb6d02574. No authority edits.

## Carrier and implication

Retain the ORIGINAL ring S=C[f,u], P,Q in S, J_(f,u)(P,Q)=k nonzero,
deg_u(P,Q)=(4,6). After constant normalization assume leading coefficients
h^2,h^3, with h=a^2 a nonconstant square. Write

    v=a u+b, b=P_3/(4a^3),
    P=v^4+p v^2+q v+r,
    H=v^2+p/2.

All coefficients here are rational functions of f; v is only a field variable.
The proposed consumer is a legal polynomial inverse or an exclusion of this
source class. Neither root extraction nor H in S would alone establish
H in the literal target ring C[P,Q]. The existing packet
research/autonomous-20260922/a1-approximate-root-descent-low/result.md
already proves that a target automorphism cannot reduce the sorted
nondividing u-degrees (4,6). No novelty is claimed for that obstruction.

At each root f=r0 of a, write x=f-r0 and e=ord_x(a)>0. Then:

**Local necessary condition.** Let
mu=max(-ord_x(p)/2,-ord_x(q)/3,-ord_x(r)/4).
One necessarily has an INTEGER 1<=mu<=e, and the leading quartic is

    g(W)=(W^2+c)^2, c nonzero.

In particular ord(p)=-2mu, ord(q)>-3mu and the coefficient of
x^(-4mu) in r equals one quarter the square of that in p.
Moreover every positive-u coefficient of H belongs to C[f]; its only
possible finite poles occur in its u-independent coefficient.

This removes neither the full square-leading odd sector nor any row-8c cell.
It sharpens the first root-divisibility checkpoint to one scalar rational
coefficient of the quadratic approximate root.

## Proof

The C3 Faber derivation works for degree four without the prime-degree
noncancellation step. For t=P, tau^4=t, differentiation at fixed tau gives

    delta Q=-(k/a)/P_v=O(tau^-3).

Thus the nonnegative Laurent coefficients are constants and polynomial
part extraction gives Q=sum_{m=0}^6 kappa_m Phi_m, kappa_6=1. This follows
by subtracting the nonnegative terms: a polynomial in v cannot be strictly
negative at infinity. If p,q,r were regular at x=0, this expression would
make J_(x,v)(P,Q) regular, contradicting k/a. Hence mu>0.

Set W=x^mu v. The top forms are x^(-4mu)g(W) and
x^(-6mu)psi(W), psi=Phi_6(W;p0,q0,r0), because every lower Faber
index has strictly lower pole weight. Suppose their bracket is nonzero.
The exact constant-Jacobian identity forces

    6g'psi-4g psi'=K, K nonzero.

At every root of g this forces both g' and psi nonzero. But the ORIGINAL
section u=0 has v=b, and regularity of P(f,0) bounds the pole of b by mu
and makes its scaled leading value b0 a root of g. Regularity of Q(f,0)
then forces psi(b0)=0, contradiction. This is the same source-specific
section argument as C3, valid also if mu is fractional.

Consequently the top bracket vanishes: psi^4=constant*g^6. Unique
factorization gives that every root multiplicity of g is even. Since g
is monic depressed quartic, g=(W^2+c)^2. The case c=0 would give
p0=q0=r0=0, contrary to the definition of mu, so c!=0.
The section root b0 obeys b0^2=-c, so it is nonzero; therefore b has
pole EXACTLY mu, and mu is an integer. The u^2 coefficient of P is

    a^2(6b^2+p).

Its leading scalar is a0^2(6b0^2+2c)=-4a0^2 c, nonzero. Polynomiality
therefore gives 2e-2mu>=0. Finally

    H=a^2 u^2+2ab u+(b^2+p/2).

At every zero of a, ord(ab)=e-mu>=0. Away from those zeros all
coefficients were regular already. Thus a^2 and 2ab are polynomials.
The cancellation b0^2+c=0 only lowers the pole of H's constant term;
it does not yet prove that this term is regular. QED at stated scope.

## Cheapest falsifiers and surviving gap

The actual automorphism T=u^2+f, P=T^2+u, Q=T has J=-1 and inverse
u=P-Q^2, f=Q-(P-Q^2)^2. Its leading composite face repeats; hence
repeated faces cannot themselves contradict the Keller condition.
It does not have mate degree six or nonconstant leading coefficient and
is not a counterexample to the assigned (4,6) implication.

A root-local P-only control realizes the remaining scalar pole exactly:

    P=f^4 u^4+4f^2 u^3+(4+f)u^2+u,
    a=f, b=1/f,
    p=-2/f^2+1/f, q=-2/f^2+1/f,
    r=1/f^4+1/f^3-1/f^2,
    H=f^2 u^2+2u+1/(2f).

It has mu=e=1 and g=(W^2-1)^2, satisfying every local conclusion above,
but H has a pole. It is a submersion ALONG THE ENTIRE divisor f=0:
there P_f=u^2 and P_u=8u+1, which have no common zero. Thus polynomiality,
the required square-leading local face and nonsingularity along that
divisor do not force the scalar approximate-root coefficient regular.
This is not a Keller pair: no polynomial Q is supplied. No inference
against the full coupled Jacobian equations is made.

FIRST GAP: use the full odd-Magnus coefficients (indices 5,3,1) and
J=k to rule out the scalar principal part of b^2+p/2, or obtain a
monic elimination directly in the literal target ring. Even success at
regularity needs a separate consumer: replacing an output by H is not
a legal target automorphism merely because H is polynomial.

The AR46 nonsquare/even-support theorems remain intact. Their monic
linear-odd theorem has polynomial depressed coefficients, not merely
regular positive-u coefficients of H, so it cannot be imported here.

The dimension-two input is the scalar Faber differential identity and the
original polynomial section. The three-dimensional control in
docs/control-normalization.md has neither this two-output identity nor
this scalar fibre equation; nothing here predicts its invertibility.

Suggested next distinct action: analyze the residual scalar pole in H
using the full coefficients of Phi_5 and Phi_3 before attempting any
all-orders descent. This packet is a restart checkpoint, not a new
unrestricted mechanism or a route retirement.
