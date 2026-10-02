# Odd polynomial remainders in the primitive r2s3 source

DISCOVER: exact source narrowing; no terminal JC2 conclusion.
2 October 2026. Scratch only. Root owns review and integration.

## Actual source retained

Use the reviewed endpoint in
research/jobs/B0/rns-polynomial-extension/coefficient-coupling/
coupled-gap-primitive-root-20261002/r2s3-endpoint-20261002.md.
All symbols below are its actual polynomials in S=C[x,y], not an abstract
replacement source. Write F=A_top, t=deg A, h=D-t, and c=3*beta/8.

    M=x^p*y^q, p>q>=2, gcd(p,q)=1, D=p+q,
    P=W^2+A, Q=beta*W^3+(3*beta/2)*W*A+B,
    J(P,Q)=kappa, a*beta*kappa!=0,
    W_top=M, ceil(p/2)+ceil(q/2)<=t<D,
    B_top=c*F^2/M, deg B=2t-D>=1,
    E W=kappa*W+C, E A=2*kappa*A-2*W*C,
    E B=3*kappa*B-(3*beta/2)*A*C.

The previously reconstructed first row gives deg C=t-2 and
C_top=-4*a*J(M,F)/M. In particular C!=0. Alternatively C=0 would make
A a polynomial E eigenfunction with nonconstant top of degree below D;
the top Hamiltonian X_M then forces that top to be a power of M,
impossible here. No lower resonant W terms are discarded.

Use the SAME formal root rho=W+epsilon, with

    deg epsilon=t-D=-h<0,
    epsilon_top=F/(2M),
    delta=(beta*rho^3+a/rho)-Q,
    delta_top=Cgap*xy*M^-2,
    Cgap=-kappa/[2*(p-q)], deg delta=2-2D.

These degree statements concern the original common completion, not a
mixed-pole branch evaluation. Exact expansions are

    A=2W*epsilon+epsilon^2,
    B=(3*beta/2)*W*epsilon^2+beta*epsilon^3+a/rho-delta.

## 1. Third remainder: uniform stronger divisibility

Define the actual source polynomial

    Z3=W*B-c*A^2-a.

Direct expansion gives

    Z3=-(beta/2)*W*epsilon^3-(3*beta/8)*epsilon^4
       +a*(W/rho-1)-W*delta.                         (A)

The first term has degree 3t-2D. Every other term has smaller degree:
epsilon^4 has degree -4h; W/rho-1 has degree -h-D;
W*delta has degree 2-D<0. In particular all but the first term have
strictly negative degree.

The source Euler equations imply, with all W*A*C terms canceling,

    E Z3=4*kappa*Z3+4*kappa*a+C*B.                   (B)

Z3 cannot be constant. Indeed if Z3=z, (B) makes C*B the constant
-4*kappa*(z+a). Since C!=0 and B is nonconstant, this is impossible in
the polynomial domain S. Thus (A) has positive degree and yields

    deg Z3=3t-2D>=1,
    (Z3)_top=-(beta/16)*F^3/M^2,
    M^2 divides F^3,
    t>=ceil(2p/3)+ceil(2q/3)>2D/3.                 (C)

The strict final inequality uses gcd(p,q)=1: p,q cannot both be divisible
by 3. This is not a generic-center statement.

Independent nonzero check: if Z3=0, differentiation of
W*B-c*A^2=a gives J(P,Q)=B*J(W,A)/W; hence
kappa*W=B*J(W,A). Since deg J(W,A)=D+t-2 exactly, degrees would force
D=3t-2, contradicting t>D/2 and D>=5.

## 2. Fifth remainder and its nonvanishing

Let d=9*beta/4 and define the actual source polynomial

    Z5=B^2+d*A*Z3.

Its expansion separates binomial, a, and Jacobian forcing terms:

    Z5=(3*beta^2/16)*W*epsilon^5+(5*beta^2/32)*epsilon^6
       +2*B0*r+(r)^2
       +d*A*a*(W/rho-1)-d*A*W*delta,               (D)

where B0=(3*beta/2)*W*epsilon^2+beta*epsilon^3 and
r=a/rho-delta. All a-dependent terms in (D) have strictly negative
degree. The delta-dependent terms have degree at most 2-h. This bound
is retained; no infinite iteration drops the source forcing.

Z5 cannot vanish identically. Suppose it did. Then

    B^2+d*A*(W*B-c*A^2-a)=0.                       (E)

For an irreducible factor f of A, (E) implies f|B; thus Z3 modulo f
equals -a and is a unit. Valuations in (E) give
ord_f A=2*ord_f B. Therefore A=alpha*V^2, B=V*Z for a nonzero scalar
alpha and nonconstant V. Dividing (E) by V^2 gives

    Z^2+d*alpha*(W*V*Z-c*alpha^2*V^4-a)=0.

Modulo V, Z^2=d*alpha*a!=0, so gcd(V,Z)=1. Also gcd(V,W)=1:
a common irreducible factor would make P=W^2+alpha V^2 have a square
factor, incompatible with J(P,Q)=kappa.

The actual equation E A=2*kappa*A-2*W*C then gives V|C. Write C=V*C1.
Dividing by 2*alpha*V gives

    E V=kappa*V-(W/alpha)*C1.

Next E B=3*kappa*B-(3*beta/2)*A*C gives

    V*(E Z-2*kappa*Z)
      =(W/alpha)*C1*Z-(3*beta/2)*alpha*V^3*C1.

Since gcd(V,W*Z)=1, this forces V|C1. Consequently A divides C,
contradicting deg C=t-2<t=deg A. This proves Z5!=0.

## 3. Fifth remainder is not any constant

The preceding factor argument covers Z5=0. Suppose instead Z5=k!=0.
For the abstract expression

    G(w,u,v)=v^2+d*u*(w*v-c*u^2-a),
    N=partial_w-2w*partial_u-(3*beta/2)*u*partial_v,

write n=(NG)(W,A,B). This notation does not descend N to S. Direct
evaluation and the actual Euler equations give

    n=-(3*beta/4)*A*B-(9*beta/2)*W*Z3,
    C*n=-kappa*(6k+9*beta*a*A).                    (G)

Since deg C=t-2 and deg A=t, (G) forces deg n=2. Differentiating the
actual constant relation G(W,A,B)=k, then using the actual Jacobian
expansion, gives the polynomial identity

    kappa*(2B+d*A*W)=J(W,A)*n.                     (H)

Take an irreducible factor f of the nonconstant polynomial n. In the
domain S/(f), equations (G),(H) force

    A=A0=-2k/(3*beta*a)!=0,
    B=-d*A0*W/2.

Substitution into G=k gives

    -(d^2*A0^2/4)*W^2-d*c*A0^3-d*a*A0=k.

Thus W^2 is a scalar in S/(f); over C this forces W itself to be a
scalar in that domain. Therefore A,B,P,Q are all scalar modulo f.
Both P and Q being constant on f=0 implies f divides J(P,Q), contrary
to J(P,Q)=kappa. This excludes k!=0, so Z5 is NONCONSTANT.

This uses N only as a polynomial differentiation formula; N is not
assumed to act on the actual source relation.

## 4. Further consequence with forcing kept

If h>=2, the delta terms in (D) have degree at most zero. Since Z5 is
nonconstant, its binomial term must have positive degree. Therefore
whenever h>=2,

    deg Z5=5t-4D>=1,
    (Z5)_top=(3*beta^2/512)*F^5/M^4,
    M^4 divides F^5,
    t>=ceil(4p/5)+ceil(4q/5)>4D/5.                 (F)

For D>=7, the remaining alternative h=1 has binomial degree D-5>=2,
strictly above the delta bound 1; hence (F) holds also here. Accordingly
(F) holds uniformly for all D>=7 in the reviewed endpoint. No bounded
degree search is used. There is no permitted p>q>=2 coprime pair with D=6.

For the one remaining D=5 endpoint p=3,q=2, (C) remains unconditional.
Delta forcing in (D) can have linear polynomial projection, so (F) is
not claimed merely from (D). No theorem that W is a coordinate, no
lawful degree decrease, and no unrestricted inverse are supplied.

The next meaningful question is whether further remainders, retaining
all delta forcing, produce an actual terminal restriction rather than
only successively stronger approximate-root divisibility.
