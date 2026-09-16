# Predictions before execution

2026-09-16. Base `4e547206fa4cb54efb3dbe521851959da1bd8575`.
No H10 status promotion. These are predictions for exact regression controls,
not evidence that arbitrary H9 data satisfy a new hypothesis.

1. For the complete raw translated map, direct source differentiation and
   the coefficient formula `(p*j-i*q)*f_(p,i)` agree at every target slot,
   including the source and both endpoint envelopes, for h=1,2,3.
2. Homogenizing `Tg=b` as `Tg-b*h0=0`, with h0 a NEW homogenizing variable,
   gives `Sym(coker([T|-b]^transpose))`. Affine inconsistency is equivalent
   to nilpotence of h0, not necessarily to a degree-one linear adjoint.
3. Over the reduced base C[a], take T=(a,0)^transpose and b=(1,a^q).
   Every field fibre is inconsistent, global adjoints have source values
   in (a^q), and the homogenized source h0 has EXACT nilpotence index q+1.
   Certificate, with L1=a*g-h0 and L2=-a^q*h0:
   h0^(q+1)=-h0*sum_(r=0)^(q-1)(h0^(q-1-r)*(a*g)^r)*L1-g^q*L2.
4. Over C[eps]/(eps^e), T=[eps], b=1, h0 has EXACT nilpotence index e.
   The geometric-series lift of an adjoint modulo (eps) gives the same
   certificate, without killing eps in the original coefficient ring.
5. An exact first-source norm relation Delta*N=kappa^d and a certificate
   Delta^a*kappa^b in the full incidence ideal combine to give
   kappa^(d*a+b) in that ideal by the difference-of-powers identity.
6. For z=x*y and any polynomial p(z) with nonconstant unit-leading term,
   the weight-zero adjoint of J(x*p(x*y),-) is obtained by applying
   H(z) -> sum H_j*z^j/(j+1), reducing modulo monic p, and taking the
   constant coefficient. It kills every polynomial Jacobian column and
   evaluates to 1 on the constant source, also for repeated roots and
   dual-number coefficients.
7. This adjoint extends recursively to every F=x*p(x*y)+sum_(j>=2)x^j*p_j(x*y).
   On input y^k*f(z), the weight-(1-k) principal operator is
   L_k(f)=z*p*f'+k*(p+z*p')*f. Its degree-i leading pivot is
   lc(p)*(i+k*(deg(p)+1)), a numerical/unit-leading pivot. Polynomial
   division defines a split left inverse. The triangular adjoint lift
   must annihilate every retained raw column, not merely the lowest face.
8. Positivity is indispensable. The exact automorphism
   P=x+(y+x^2)^2, Q=y+x^2 has J(P,Q)=1, although P's weight-one component
   is x*(1+2*x*y). Its y^2 term has weight -2. For the positive-weight
   part Pplus=x+2*x^2*y+x^4, the proposed adjoint must give
   lambda(1)=1, lambda(x*y)=-1/4, lambda(J(Pplus,Q))=0, and
   lambda(J(y^2,Q))=1. Thus a mixed-weight H9 source cannot be placed in
   the new positive-weight class by discarding a lower/opposite row.
9. For P=x*p(x*y), J(P,x*y)=P. Nevertheless the source class [1] in
   C[x,y]/J(P,C[x,y]) has annihilator EXACTLY (P) over C[P]. Thus passage
   to C(P) kills a genuine nonzero integral source class. This calibration
   is not an H9 realization and does not prove H10.
10. A nonlinear incidence constraint can exclude a linearly soluble map:
    T=[1],b=1 with the additional equation g^2=0 has no solution. Any
    certificate using that equation must be labelled a complete-incidence
    certificate, not falsely called a linear adjoint of T.

The source-support/corner interface is tested separately: the prepared H6
source has support on BOTH sides of x-degree minus y-degree zero. The
positive-weight theorem therefore does not by itself cover that class.
The next task after these checks is the exact arbitrary-H9 source-nilpotence
identity, retaining the actual H9 equations and the full source marks.
