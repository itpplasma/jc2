# Integrality from an invariant inverse derivative

Author derivations, 9 September 2026; independently reviewed by Sol low.
The complete frozen packet has SHA-256
`f8e1d352e8bdefeedb04db0853e91024fc09bded792bb4d156bba2f8a668ecfe`.
Review checked both arguments and the distinction between integrality and
polynomial descent. These are direct algebraic derivations; no external
proof text or code is used. The setup comes from the project S9 screen.

 General setup: P,Q in C[t,z], J=P_t Q_z-P_z Q_t nonzero, a=P_z/J and b=Q_z/J polynomial, and C(t,P,Q)=C(t,z). Neither candidate requires unit coefficient ideal.

## A. Degree in z at most two

The degree-at-most-one case is the known ruled case. For genuinely quadratic degree, gcd(P_z,Q_z)=1 in C(t)[z]: otherwise both derivatives, which have degree at most one, are multiples of one linear polynomial, so P,Q are affine functions over C(t) of the same quadratic W. Then C(t,P,Q) is contained in C(t,W), contradicting primitiveness. Since J divides both derivatives, J belongs to C[t].

Write P=Az^2+Bz+C, Q=Dz^2+Ez+F, with coefficients in C[t]. The z^3 coefficient of J is 2(A'D-AD'), hence A,D are constant-proportional. A constant invertible target-linear change gives A nonzero and D=0; this preserves global polynomiality of inverse derivatives. Necessarily E is nonzero: otherwise J=-(2Az+B)F' is either zero or has positive z-degree. The z^2 and z coefficients yield

 EA'-2AE'=0,
 EB'-BE'-2AF'=0.

Therefore A=cE^2 with c in C*, and (B/E)'=2cF', so B/E=2cF+k with k in C. Consequently

 P=cQ^2+kQ+L(t),  L=C-cF^2-kF in C[t].

Now J=EL', and Q_z/J=1/L' polynomial implies L' in C*. Thus t is polynomial in P,Q. Primitiveness then gives extension degree one and constant leading coefficient of the primitive minimal equation.

For completeness the degree-at-most-one calculation: P=p+uz,Q=q+vz. Since J divides u,v, J has z-degree zero. Thus u'v-uv'=0, so u=Ah,v=Bh for constants A,B not both zero and h polynomial. Set c(t)=Bp-Aq. Then J=h c'; polynomiality of u/J=A/c',v/J=B/c' implies c' nonzero constant. Thus t is affine in BP-AQ.

## B. Invariant inverse derivative

Assume additionally J(b,Q)=0, where J(V,W)=V_t W_z-V_z W_t. Put U=t-bP. Then

 J(U,Q)=Q_z-bJ-PJ(b,Q)=0.

Hence b,Q and U,Q are algebraically dependent (the characteristic-zero two-variable Jacobian criterion). Q is nonconstant because J(P,Q) is nonzero.

Elementary integrality fact: if V,Q in C[t,z] are algebraically dependent and Q nonconstant, then V is integral over C[Q]. Choose an affine source line ell on which Q is nonconstant. Restriction of A=C[V,Q] to C[ell] has prime kernel. A has dimension one, while its image has transcendence degree one because Q|ell is nonconstant; thus the kernel is zero. Writing C[ell]=C[x], the nonconstant polynomial Q|ell makes x integral over C[Q|ell] (divide its defining equation by its nonzero constant leading coefficient). Thus V|ell is integral over C[Q|ell]. Lift that monic equation through the injective restriction to obtain a monic equation for V over C[Q].

Apply this fact to b and U. Both are integral over C[Q], so t=bP+U is integral over C[P,Q]. Symmetrically J(a,P)=0 suffices, using U=t+aQ. This includes constant b or a, and after constant target-linear change any affine-linear dependence among 1,a,b. No claim is made that the general hypotheses force these conditions or that integrality implies polynomial descent.

The cubic control P=t+z^3,Q=z^2 has J=2z,a=3z/2,b=1 and primitive monic equation (r-T)^2-s^3. It passes B and shows why polynomial descent is not the general conclusion.

## Scope

These are sufficient cases only. No general GI proof or counterexample is supplied. No missing normalization valuation has been removed: polynomial descent or integrality directly gives nonnegative t valuation at every prime of the full finite normalization over the target, including every residue degree and ramification index.
