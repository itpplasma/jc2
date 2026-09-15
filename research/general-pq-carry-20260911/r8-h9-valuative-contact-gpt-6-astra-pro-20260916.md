# R8-5 continuation: arbitrary rational contact pullbacks

**Hypotheses and status.** Let k be algebraically closed of characteristic zero. Let H(z,T), K(z,T) be polynomials homogeneous of positive weights mD,nD for wt(z,T)=(-a,b), with a,b,D positive integers, gcd(a,b)=1, 1<m<n, gcd(m,n)=1. Their highest z (equivalently T) monomials are nonzero multiples of z^(mE)T^(mW), z^(nE)T^(nW), with E,W positive integers and D=bW-aE. Assume the COMPLETE identity J_zT(H,K)=C T^p, C in k*, p>=0. Every normal is allowed, including b=1 and a>=b. The results below are **AUTHOR PROOF, unreviewed**. They exclude all rational pullbacks on the original plane, not all marked completions of a contact initial form.

## Packet and provenance

TERMINAL CLAIM: exclude actual marked contact completions on the H6 atlas.
ESTABLISHED: the preceding R8 notes exclude rational-triangular pullbacks; the present proof removes that restriction entirely over k(x,y).
FIRST GAP: initial-form equality does not assert rational factorization of the WHOLE pair through (H,K).
FALSIFIER: a polynomial Keller pair P=H(U,V), Q=K(U,V), with U,V rational; or a simultaneous cancellation overlooked in the pole argument.
FORBIDDEN: identify a face with a whole pair; treat algebraic coordinates as rational; drop a zero component or the unit normal; infer a uniform statement from the test box.
CHECK: check_r8_h9_valuative_contact_gpt_6_astra_pro.py, directly differentiated contacts, poles and ramified-cover controls.

Continuation of worker HEAD 4f1d80925291783fd10fc539007bad037ed9f813. Main refreshed at 1910a598bc8958cb9edd6c4c0e58aab9cd73dca2. Read AGENTS, PLAN, preamble and the new reviews r7-h9-lanes-opus.md and r7-jc2-universal-bridge-opus.md. The latter supplies translated endpoint DATA, not AS(c;E_-). The former additionally preserves the b<=a and subcritical-state gaps in universal H9. No conclusion in this note depends on promoting an R7 author claim: the contact identities needed below are proved here directly.

## 1. A stronger contact budget and a cancellation certificate

Write Z=(p+1)E-W. Let r_H,r_K be the least z exponents in H,K.

**Lemma V1.** At least one of r_H,r_K is zero. If that component has weight lD, l=m or n, its z^0 coefficient is gamma T^j with gamma!=0 and positive integer j=lD/b. Then

    b Z = D((m+n)E-1),       Z > j E >= E,       p>=1.     (1)

In addition H and K have no simultaneous zero with T!=0 over ANY extension field of k.

*Proof.* If both components were divisible by z, their Jacobian would be divisible by z, contrary to the source. More precisely r_H+r_K<=1. Homogeneity gives the stated unique z^0 monomial and j>0. Comparing weights of the nonzero Jacobian gives (m+n)D=(p+1)b-a. Eliminate a using D=bW-aE to obtain (1)'s equality. Since the other index is at least two and E>=1,

    Z/j=((m+n)E-1)/l > E.

As W>0, Z>E also implies p>=1. Weighted Euler and direct elimination give the polynomial identities

    mD H K_T - nD K H_T = -a C z T^p,
    nD K H_z - mD H K_z =  b C T^(p+1).                 (2)

The second identity rules out a common zero with T!=0, without taking a generic root or dividing by H or K. QED.

The inequality Z>jE is stronger than the earlier Z>E and records which component has angular order zero. Both choices are retained. A zero coefficient after a later angular translation is handled by choosing the OTHER nonzero order-zero component; (2) ensures one exists.

## 2. Pole exclusion without a prescribed radial coordinate

**Lemma V2 (no radial poles).** Let v be any discrete valuation trivial on k on a field containing rational functions U,V, with U,V nonzero. If H(U,V) and K(U,V) both have nonnegative valuation, then v(V)>=0.

*Proof.* Suppose s=v(V)<0; put r=v(U) and L=br+as. A monomial z^k T^l in the component of weight qD has

    v(U^k V^l) = s qD/b + L k/b.                        (3)

If L<0, the unique largest z exponent gives the minimum, which is negative. If L>0, use the component of Lemma V1 with smallest z exponent zero: its unique minimum has value s j<0. These cases cannot cancel.

If L=0, primitivity gives r=a ell, s=-b ell for an integer ell>0. For a uniformizer pi, put U=pi^(a ell)u0 and V=pi^(-b ell)v0 with units u0,v0. Homogeneity gives

    H(U,V)=pi^(-mD ell) H(u0,v0),
    K(U,V)=pi^(-nD ell) K(u0,v0).

Nonnegative valuations would make both residue evaluations zero. The residue of v0 is nonzero, contradicting (2). This argument remains valid when either evaluated component is identically zero: the OTHER must have a pole. QED.

**Lemma V3 (regularity on an etale source surface).** Let A=k[x,y] or A=k[x,s,s^-1]. Suppose U,V in Frac(A) and P=H(U,V), Q=K(U,V) belong to A, with J(P,Q) a UNIT of A in its displayed coordinates. Then U,V belong to A and V is a unit of A.

*Proof.* The source implies U,V are nonzero and algebraically independent. At every irreducible divisor f of A, let r=ord_f U, s0=ord_f V. Lemma V2 gives s0>=0, hence V in A, since A is a UFD. Writing U=f^r u, V=f^s0 v with units in A_(f), direct differentiation yields

 dU wedge dV = f^(r+s0-1)
   (r u df wedge dv - s0 v df wedge du + f du wedge dv).

Derivatives of the localized units are regular there. Consequently ord_f J(U,V)>=r+s0-1. The exact chain rule and unit source give

    r+(p+1)s0 <= 1.                                    (4)

If U has a pole, write r=-k, k>=1. For s0=0 the largest z exponent in H is uniquely most polar. For s0>=1, (4) gives k>=(p+1)s0-1, whence

    s0 W-k E <= E-s0 Z < 0.                            (5)

Equation (3), now with s0>=0, shows that (5) makes L negative, so again the largest z term is the unique minimum and H(U,V) has a pole. This contradiction proves U in A. Finally

    J(P,Q)=C V^p J(U,V)

is a unit and p>=1; both factors on the right are in A. Therefore V is a unit. QED.

The UFD implication is elementary here: a reduced fraction with no pole at any irreducible has a unit denominator. The general normal-domain counterpart is Stacks Project, Lemma 10.157.6, tag 031T; that generalization is not needed by this proof.

## 3. All rational pullbacks on the original plane are excluded

**Theorem V4.** There are NO P,Q in k[x,y] with J(P,Q)=kappa in k* and U,V in k(x,y) such that

    P=H(U,V),       Q=K(U,V).                            (6)

There is no restriction on mixed x,y dependence, poles before evaluation, or the top degrees of P,Q. No triangularity, separated variables or rational invertibility of (U,V) is assumed.

*Proof.* Apply Lemma V3 to A=k[x,y]. Its units are nonzero constants, so V is constant. This gives J(U,V)=0, contradicting the nonzero source. QED.

A polynomial automorphism of the target does not evade the theorem: apply its polynomial inverse to a hypothetical descended Keller pair first. Its Jacobian is a nonzero constant (differentiate its inverse identity), so V4 still applies.

For h=1 this directly covers arbitrary rational contact coordinates in the H6 chart, because x=u t^rho, y=t^-1 is birational. The h>1 cover is NOT silently identified with k(x,y). A separate continuation addresses it.

## First gap

Theorem V4 closes the arbitrary-rational-pullback class, not the global marked-contact problem. R7 gives H and K as INITIAL FORMS. It does not give (6) for the complete P,Q. Algebraic contact coordinates may ramify along source divisors, invalidating the unit-source use of (4) on their normalization; in a general algebraic extension the right hand side of (4) is not automatically one. No claim about CI_d, MR_d, B16 or an additional H5 family is made. Every leading-root and mu_3 stratum remains untouched.

## Controls

The companion checker verifies (2) from definitions and the three cases of (3), including exact component-zero resonances and both R7 quadratic contact roots. A cyclic-cover example P=H(2x,s), Q=K(2x,s), with p=1 and y=s^2, is polynomial in x,s and has J_xs=2s but is not deck invariant: it is retained, not called a polynomial pair in x,y. A rational pair with unit Jacobian but poles is also retained, testing the distinction between the source identity and polynomiality.

The previously delivered three-checker chain reruns the completion f+alpha*w, Max finite-row, (32,48), extreme-row, composition, automorphism and Abhyankar controls from their defining inputs. V4 does not claim to exclude automorphisms; it forbids their contact factorization (6). Compositions fail the nonzero source; near-Keller and Abhyankar fail the constant-Jacobian hypothesis; completion and finite-prefix fixtures are not assigned an unproved representation (6). Independent referee and repository integration gate remain pending.
