# Primitive-H actual cancellations with arbitrary source degree factor

Controller handoff from /root/w16_evidence; author candidate, not promoted.
Base d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa.
Consumer B0_NEW_GLOBAL_INPUT. Scope p>q>=2, not q=1 or N>1.

For an actual polynomial Keller source retain d=rg,e=sg,g>=3,
1<r<s,gcd(r,s)=1,p>q>=2,gcd(p,q)=1,M=x^p*y^q,D=p+q.
The reviewed primitive-H identity is

    P=rho^d, Q=beta*rho^e+c*rho^(1-d)-delta,
    delta=C*xy*rho^-d*(1+XY*h),
    C=-kappa/[d*(p-q)], c!=0, beta!=0,
    rho=M*f^(1/d), f in 1+XY*C[X,Y].

All operations occur in C[[X,Y]][X^-1,Y^-1], X=1/x,Y=1/y.
The formal rho is never assumed in L. The exact polynomial E satisfies
E(rho)=kappa*rho and div E=(d+e)*kappa.

## Two actual source cancellations

Set n=g*(rs-r-s)+1, alpha=r*beta^(r-1)*c,
gamma=r*beta^(r-1)*C. Actual U=Q^r-beta^r*P^s belongs to R.
Since er=ds, its leading terms are

    U=alpha*rho^n-gamma*xy*rho^(n-1)
      +terms of degree < (n-1)*D+2.

The single c correction has exponent e*(r-1)+1-d=n.
The single delta correction has exponent e*(r-1)-d=n-1.
The unit correction XY*h lowers its degree by at least two.
Terms with two lower factors have smaller degree than the delta term.
The degree gap D-2 is positive. Actual V=U^d-alpha^d*P^n then has

    V_top=-d*alpha^(d-1)*gamma*xy*M^(d*n-1),

with nonzero coefficient. The leading rho^(dn) cancels exactly.
Two first corrections have another positive degree drop D-2.

Because gcd(d,e)=g and n is 1 modulo g, gcd(d,e,n)=1.
Integer combinations of initial P,Q,U give M in Frac(gr R).
Dividing the initial V by the appropriate power of M gives xy there.
Thus C(M,xy) is contained in Frac(gr R), only an inclusion.

For the ordinary total-degree infinity valuation on L=C(x,y), let
G=gcd(D,2). Its restricted value group on K contains -D and -2,
so the ramification index e0 divides G. Degree-zero rational combinations
have residue M^(2/G)/(xy)^(D/G)=(x/y)^((p-q)/G).
The restricted residue field therefore contains C((x/y)^((p-q)/G)),
and is a subfield of C(x/y). The ambient power-map extension is cyclic,
so residue degree f0 divides (p-q)/G. Consequently e0*f0<=p-q.

No upper bound on mu follows: other extensions remain. Also
J(P,U)=r*kappa*Q^(r-1), so no Keller replacement is supplied.
The degree nD is not uniformly below both original output degrees.

## Formal residue condition

Let Res extract x^-1*y^-1. For the polynomial field E, formal
coefficientwise integration by parts gives Res(E f)=-Res((div E)*f).
For every integer k this implies

    (k+d+e)*Res(rho^k)=0.

The exceptional k=-(d+e) has no residue by its strictly negative
leading support, so Res(rho^k)=0 for all integer k.
This is necessary compatibility, not a polynomiality contradiction.

For the leading Hamiltonian operator

    X_M(x^i*y^j)=(q*i-p*j)*x^(p+i-1)*y^(q+j-1),

the first nonconstant kernel in the negative quadrant is M^-1.
Its corresponding missing image slot is x^-1*y^-1. The residue
condition does not force the M^-1 kernel coefficient to vanish.

## Required independent audit and first gap

Audit every cancellation, scope, initial-field inclusion, valuation index
and residue implication against the exact reviewed primitive-H source.
Do not substitute the old g=1 exact initial-ring theorem or W,A,B system.
The remaining bridge is a mixed-coefficient source contradiction or
source-preserving degree decrease. Neither displayed necessary condition
supplies that bridge or closes the terminal target.
