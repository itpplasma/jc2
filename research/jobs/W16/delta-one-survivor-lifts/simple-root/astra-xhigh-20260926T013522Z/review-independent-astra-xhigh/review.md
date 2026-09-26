VERDICT: PASS

REVIEWED SCOPE: The frozen candidate's conditional local theorem (lines 18–38),
its application to the assigned simple-root delta-one profile, and the elementary
extension obstruction. Reviewer configuration: gpt-6-astra, reasoning xhigh,
as explicitly requested. This is an independent reconstruction, not a vote based
on prior reviews.

FIRST BAD BRIDGE: none.

Frozen base: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Candidate SHA-256:
`37f87684d0fd629396da7876f4379ef0ba160d11947938f2f2317bb2e70e2470`.
Only the immutable candidate copy was reviewed. The original strict-membership
source was read from that exact Git base; its SHA-256 is
`7c80b8270331c9b4573b4feb77665400b50f4b26564fa9b39ce0f3c2c27ccc39`.

EVIDENCE:

1. **Source and finite identities.** The premises are actual polynomials
   P,Q in C[s,t], J(P,Q)=kappa nonzero, and their same-pair W=Q^h-lambda P^k.
   Their finite arrays A,B,G lie in C[x,z], with initial z-degree bounds
   p,q,w and the stated nonzero leading coefficients. The pinned source gives
   precisely these arrays and the complete R and E identities. Independently,
   J(P,W)=t^(p+w-1) times the left side of E, while
   q(h-1)-(p+w-1)=-1, giving exactly h*kappa*z*B^(h-1).
   Also hk(2m)-w=D. No finite-row truncation enters.

   For the assigned ODE profile S=s-a and d=2m, the source formula
   S=product(s-a_i)^(2m_i/d) gives r_source=c*(s-a)^m, c nonzero.
   Thus A_0=alpha*x^(mh), B_0=beta*x^(mk), and
   G_0=c0*r_source^L*S=gamma*x^(mL+1), after absorbing scalar factors.
   This absorption preserves lambda=beta^h/alpha^k. Original membership in
   I implies polynomiality in s,t; no membership row is translated or waived.
   Source admission and the stipulated profile remain conditional inputs.

2. **Newton maximum and initial forms.** Finiteness makes r an attained
   rational maximum when positive. Every monomial has weight at least its
   respective e=nu,mu,rho; at z=0 the higher O-terms have strictly larger
   weight. Consequently F,V,H have the asserted weights and constant leading
   x-coefficients alpha,beta,gamma. For r>1/2, at least one form has another
   monomial. The identities
   D*r+rho-h*mu=D*(r-1/2)>0 and nu+rho-1=(h-1)*mu
   put the R right side and E forcing strictly above the relevant weights.
   Weighted Euler substitution gives exactly
   (2-1/r)*(rho*F_x*H-nu*F*H_x)=0.
   Hence F^rho/H^nu belongs to C(z). Its leading x-coefficient ratio fixes it
   as alpha^rho/gamma^nu. This justifies both displayed power equalities.

3. **The UFD step really gives one linear factor.** Put f=F/alpha,
   v=V/beta, g=H/gamma. All are monic in x. For any irreducible factor,
   h*ord(v)=k*ord(f) gives ord(f)=h*c, ord(v)=k*c. Then
   rho*c=m*ord(g); gcd(m,rho)=1 gives c=m*l and ord(g)=rho*l.
   Thus f=T^nu, v=T^mu, g=T^rho. Monicity removes all unit and
   root-of-unity ambiguities; it also excludes nonconstant z-only factors.
   Since deg_x(f)=nu, T is monic of x-degree one. Writing T=x+f0(z),
   the coefficient nu*f0(z) has weight one. It follows that
   f0=b*z^n, nr=1. The extra initial monomial forces b nonzero;
   r>1/2 forces n=1 and r=1. No assumption gcd(nu,rho)=1 is used.

4. **Exact shift and termination.** For A'(y,z)=A(y-bz,z),
   A'_z=A_z-b*A_x, and likewise for G'. In E the added terms
   b*z*A_x*G_x cancel exactly; R and its right side also transform exactly.
   At r=1 the lowest ordinary homogeneous parts become pure y-powers.
   Every other term has total degree greater than its e, including the
   translated O-terms. Therefore every new ratio with i>0 is strictly below
   one, and finiteness makes their maximum strictly below one. If it exceeded
   1/2 the preceding argument would force it to equal one. This proves
   termination after one shift, with no iteration or endpoint assumption
   about the translated z-degrees. If the original r<=1/2, b=0 suffices.

5. **Support, extension, and Jacobian.** Substitution y=Y*z^2 turns a
   term y^v*z^i of A' into Y^v*z^(2v+i-p) in Ptilde. The support bound
   makes every exponent nonnegative; likewise for Qtilde (and Wtilde).
   These are finite polynomials. The inverse on z!=0 is exactly
   z=1/t, Y=(s-a)*t^2+b*t. Direct differentiation gives
   ds wedge dt=-dY wedge dz, so J(Ptilde,Qtilde)=-kappa on that open
   set and, by polynomial identity, everywhere. This is transport of the
   same functions; it does not assert admission of a new source chart.

6. **Primitive and residue.** In the original polynomial ring,
   theta=(P*Q_s)ds+(P*Q_t-kappa*s)dt is closed. An explicit primitive is
   obtained by setting K0=integral(P*Q_s ds); then
   P*Q_t-kappa*s-(K0)_t is independent of s and polynomial in t.
   Its polynomial t-antiderivative completes K. Restricting the pullback
   dK=theta to Y=0 is legitimate in C[z,z^(-1)]. The derivative of a
   finite Laurent polynomial has zero residue, as does
   Ptilde(0,z)*dQtilde(0,z). Since s*dt=-a*z^(-2)dz+b*z^(-1)dz,
   the remaining residue is -kappa*b; hence b=0. Now both P(a,1/z)
   and Q(a,1/z) belong to C[z] intersect C[z^(-1)]=C.
   Thus P_t(a,t)=Q_t(a,t)=0 and J(P,Q) vanishes on s=a, a contradiction.

7. **Fibres and edge cases.** No value or nonvanishing assumption on either
   fibre restriction P(a,t),Q(a,t), or either bottom coefficient, was used.
   Both assigned fibre alternatives are covered by the same argument, with
   no division by fibre values. Likewise the A_1 valuation and A_1=0
   play no role. Coprime h,k>=2 imply L>=1 and D>=8 for m>=1;
   all exponents used above are positive. The argument works in either
   ordering of h,k and for m=1,2 as well as the assigned m>=3.
   For example h=2,k=3,m=1 has gcd(nu,rho)=2, which the actual UFD
   argument permits. The boundary r=1/2 is handled by the direct support
   inequality, not division by 2-1/r. Empty positive-z support, r=0,
   b=0, arbitrary a, and the higher z=0 O-terms cause no exception.

8. **Independent exact control.** With U=(s-a)*t^2+b*t,
   P=U^2+1 and Q=U^3+(3/2)*U give
   W=Q^2-P^3=-(3/4)*U^2-1 and J(P,Q)=0.
   They realize the m=1,h=2,k=3 leading data and the claimed shifted
   polynomial extension, for every b. This checks that the mechanism
   preserves a genuine zero-J control and that kappa!=0 is essential.
   Exact symbolic checks also verified the exponent identities and chart
   determinant. These checks supplement, rather than replace, the proof.

REPLACEMENT ARGUMENT: none required; the expanded arguments above justify
the candidate's compressed steps under its stated hypotheses.

CONDITIONAL SUFFIX THAT SURVIVES: the full conditional theorem and its
simple-root application. The elementary extension obstruction also stands
independently for arbitrary polynomial pairs with nonzero constant Jacobian.

UNNECESSARY DEPENDENCIES: Prior row calculations, A_1 bounds, the fibre split,
and the membership rows beyond original polynomiality are not needed for this
contradiction. The Newton lemma needs finite arrays but not their original
z-degree bounds after translation. Original polynomiality of both outputs
is essential to the primitive and final intersection argument.

NON-CLAIMS: No chart admission, universal profile coverage, literal-ring
integrality, W16 closure, JC2 closure, or promotion of authoritative state.
No author consensus or prior review verdict is used as mathematical evidence.

REOPENING CONDITION: None for this frozen conditional theorem. Any broader
source claim requires its own exact source-to-hypotheses adapter and review.
