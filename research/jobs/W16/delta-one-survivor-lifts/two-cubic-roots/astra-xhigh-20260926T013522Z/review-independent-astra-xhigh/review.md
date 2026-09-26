VERDICT: PASS

REVIEWED SCOPE: The frozen full two-cubic exclusion for h=2, k=5,
d=2n>=4 in the literal intersection C[s,t] intersect C[u,c], with
u=1/s and c=s^3*t+s. The pair is polynomial, has constant nonzero
J_(s,t)(P,Q)=kappa, and has exactly the leading data and finite degrees
specified in the frozen result. This is a conditional profile exclusion.

FIRST BAD BRIDGE: none found.

This review is written for the controller integrating the profile result.
It reconstructs the argument from the frozen hypotheses and checks the
original scripts. No previous review was used as mathematical evidence.
Prior-review files were hashed for provenance only; their contents were not
used to choose or support this verdict.

EVIDENCE:

1. Frozen input and scope.

The base is 8d79d4c75b1371c08145689836c485408e20c8ab. All four files in
review-freeze.json have the recorded SHA-256 hashes. Every dependency named
by freeze.json matches its recorded bytes, and every dependency marked
present at the base matches git show at that exact base. The ordered additive
patch digest was independently regenerated and equals
7c643ab6923d1ecfcb94a2fed7655ba882a3371231734a4093fe4d63ab830db2.
The local primary PDF is absent from the base but has its recorded hash.
That explicitly frozen local dependency is reproducible; its untracked
status is not a mathematical objection.

Write R=(s-a)^3(s-b)^3, a!=b, p=4n, q=10n, w=6n+2 and D=14n-2.
The hypotheses supply complete polynomial P,Q,W, where W=Q^2-lambda*P^5,
with A0=alpha*R^(2n), B0=beta*R^(5n), G0=gamma*R^(3n+1), and
alpha*beta*gamma*kappa!=0. No prefix of these arrays is substituted for
the complete polynomials below.

2. Full termination and the first correction.

For M=2P*Q_t-5Q*P_t, direct expansion gives
Q*M=P*W_t-5P_t*W. The right side has degree p+w-1=q+1 with nonzero
leading coefficient (w-5p)A0G0=-D*A0G0. Thus degree_t(M)=1 exactly;
there is no cancellation of this leading coefficient. Setting M=Ut+V gives
U=-D*A0G0/B0=-D*(alpha*gamma/beta)*R.

The t^(2q-1) coefficient of W gives B1/B0=(5/2)A1/A0, since D>1.
Put a1=A1/A0, g1=G1/G0, and Z=g1-(w/p)a1. Independently normalizing
the coefficient J1 of J(P,W)=2*kappa*Q by A0G0 gives

    -p*(Z'+R'*Z/(2R)) = 2*kappa*beta/(alpha*gamma*R).

Hence 2RZ'+R'Z=2eta, with eta=-kappa*beta/(2n*alpha*gamma).
Substitution verifies

    Z=-4eta*(s-(a+b)/2)/((b-a)^2*(s-a)^2*(s-b)^2).

Uniqueness in C(s) is rigorous: a nonzero rational homogeneous solution
would have R*Z_h^2 constant. Its order at either cubic root would be odd,
whereas the order of a nonzero constant is zero. Thus no integration
parameter has been omitted. In particular Y=RZ is polynomial of degree 3.

Comparing the next coefficient of Q*M=P*W_t-5P_t*W now gives

    V=-(alpha*gamma/beta)*(D+1)*Y
      -(D*gamma/(p*beta))*A1/R^(2n-1).

The multiplier of the last quotient is nonzero and V,Y are polynomials.
Therefore R^(2n-1) divides A1 in C[s], at both roots simultaneously.

3. The marked cap and sharp divisor.

The coefficient of c^(p-1) after the literal substitution
t=(c-s)/s^3 is (s^2*A1-p*A0)/s^(3p-1). Membership in C[u,c] says
deg_s(s^2*A1-p*A0)<=3p-1. Since A0 has degree 3p and leading coefficient
alpha, this forces deg(A1)=3p-2=12n-2 and lc(A1)=p*alpha.
Combined with the divisor above, it gives

    A1=alpha*R^(2n-1)*T, deg(T)=4, lc(T)=p.

This proves the claimed lower orders 6n-3 at a and b. It also gives
deg(V)=4 and v4=u6=-D*alpha*gamma/beta; the Y term has smaller degree.
The proof needs only this necessary marked cap here. It does not claim
that the cap alone suffices for full membership.

4. The other chart fixes the actual bottom coefficient.

Let N=5Q*P_s-2P*Q_s. Product differentiation gives M_s+N_t=7kappa,
L(P)=2kappa*P, and L(Q)=5kappa*Q for L=M*d_s+N*d_t. Consequently

    N=-U'/2*t^2+(7kappa-V')t+C(s).

The actual polynomial endpoint is C=5B_q*A_p'-2A_p*B_q'. The determinant
of (s,t) with respect to (u,c) is -u, so J_(u,c)(P,Q)=-kappa*u.
Solving the two Euler equations in this chart gives

    L(u)=-(2P*Q_c-5Q*P_c)/u,
    L(c)=-(5Q*P_u-2P*Q_u)/u.

Full membership makes both numerators polynomials in u,c. Thus each
c coefficient of either expression has s-degree at most 1. Direct
substitution gives the c^0 coefficient of L(c) as

    2U/s^2-U'/(2s)-2V+sV'-7kappa*s+s^3*C.

The part before s^3*C has degree at most 4; hence deg(C)<=1. Its s^4
and s^3 coefficients are u6+[s]C and -u5/2+v3+[1]C, respectively.
Their vanishing forces C=-u6*s+u5/2-v3 exactly. The s^2 coefficient is
identically zero. This uses a consequence of full membership of the same
P,Q, not a new chart imposed on free coefficients.

As a cross-check, the c^1 coefficient is
-5U/s^3+U'/s^2+3V/s+7kappa-V'. Its s^3 and s^2 coefficients vanish
using v4=u6. The c^2 coefficient is 3U/s^4-U'/(2s^3), whose s^2
coefficient vanishes. Also L(u)=-U*c/s^5+U/s^4-V/s^2 has the required
pole bound. All remaining powers are at most 1. Mutating C by 1 or s
introduces the forbidden s^3 or s^4 term, respectively.

5. A common root produces an injective original source line.

If U(r)=V(r)=0, then M(r,t)=0. Put F=P(r,t), G=Q(r,t). If both are
nonzero polynomials, 2F*G'-5G*F'=0 implies G^2/F^5 is a nonzero
constant. Orders at every root give F=c1*H^2 and G=c2*H^5 with H in
C[t]. A nonconstant H has a root at which F'=G'=0; a constant H makes
both derivatives zero everywhere. Either contradicts the nonzero source
Jacobian. If both F,G are zero polynomials, their t derivatives vanish
identically and yield the same contradiction.

If exactly one is zero, specialization of the Jacobian is a product of
two polynomials equal to a nonzero constant. In the case F=0 it is
P_s(r,t)*G'(t)=kappa; in the case G=0 it is -F'(t)*Q_s(r,t)=kappa.
The nonzero restricted output therefore has constant nonzero derivative.
The map restricted to the actual affine line s=r is injective.

The exact local PDF, Gwozdziewicz, arXiv:alg-geom/9305008v1 (19 May 1993),
Theorem 1.1 on page 1, states the needed implication for polynomial maps
of k^2 over an algebraically closed characteristic-zero field, with
nonzero constant Jacobian and injectivity on a line. All hypotheses hold
over C here. I read the theorem and its proof in Section 2, pages 1-2.
It makes the original P,Q an automorphism. Then s belongs to C[P,Q],
which is contained in C[u,c]; this contradicts s=1/u. The argument also
applies when r=0; it never requires that the source line lie inside the
overlap with the u-chart. Thus V(a)*V(b)!=0 is established.

6. Affine source conjugacy preserves the established consequences.

Set m=(a+b)/2, ell=(b-a)/2 and substitute s=m+ell*x, t=y/ell^2.
This is an invertible affine map with determinant 1/ell. The substituted
P,Q retain constant nonzero Jacobian kappa/ell. Conjugating L/kappa
preserves their Euler eigenvalues 2 and 5. It does not assert membership
in the original chart after changing source coordinates.

Since U=u6*((s-m)^2-ell^2)^3 and u5=-6m*u6, define
rho=u6*ell^3/kappa and Vhat=V(m+ell*x)/(kappa*ell). Then rho!=0,
Vhat=rho*x^4+b*x^3+c2*x^2+d*x+e, and Vhat(1)*Vhat(-1)!=0.
Here the new coefficient b is unrelated to the original marked root.
In particular b=ell^2*(4m*u6+v3)/kappa, so
ell^2*C(m+ell*x)/kappa=-rho*x-b. This verifies the endpoint as well
as the first component of the conjugated field:

    Lhat=(rho*(x^2-1)^3*y+Vhat)*d_x
      +(-3rho*x*(x^2-1)^2*y^2+(7-Vhat')y-rho*x-b)*d_y.

Every subsequent step uses only these transported polynomial identities
and the transported nonzero Jacobian. No membership hypothesis is reused
in an untransformed chart.
