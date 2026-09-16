# R16-HC3 — the surviving (4,5) residual and an exact bounded certificate

Status: EXACT-COMPUTATION / algebraic equivalence; no unbounded consistency verdict.
Output contract for unrestricted bottom depths (4,5): **exact smaller residual system**.

## Full top-(2,3) / bottom-(-4,-5) system

Use the polynomial prefix of one-shot note 03, with its exact provenance in 00-provenance.json:

    F=q^2 R^2+2qRA+A^2+C+q^-1 D1+q^-2 D2+q^-3 D3+q^-4 H^4,
    G=q^3 R^3+3q^2 R^2 A+qR(3A^2+3C/2+lambda)
      +A^3+(3C/2+lambda)A+mu+(3/2)R D1
      +sum_(j=1)^5 q^-j E_j.

Here R,A,C,D1,D2,D3,H are arbitrary polynomials, lambda,mu,c1,...,c5 are constants, R,H are nonzero and c5!=0. Require T|H,D1,D2 and T^2|D3. The inherited prefix guard is R(0)R(1)!=0. No root multiplicity of H is discarded.

The exact lower-row elimination is

    E5=c5 H^5,
    E4=(5/4)c5 H D3+c4 H^4,
    E3=(5/4)c5 H D2+(5/32)c5 D3^2/H^3+c4 D3+c3 H^3,
    E2=(5/4)c5 H D1+(5/16)c5 D2 D3/H^3
         -(5/128)c5 D3^3/H^7+c4 D2+(3/4)c3 D3/H+c2 H^2,
    E1=(5/4)c5 H(A^2+C)+(5/16)c5 D1 D3/H^3
         +(5/32)c5 D2^2/H^3-(15/128)c5 D2 D3^2/H^7
         +(35/2048)c5 D3^4/H^11+c4 D1
         +(3/4)c3 D2/H-(3/32)c3 D3^2/H^5
         +(1/2)c2 D3/H^2+c1 H.

For EACH j require E_j to be a polynomial divisible by T^ceil(j/2). In particular clearing powers of H from an equation does NOT dispense with these divisibility conditions. They are explicit residual constraints, not invertibility assumptions about H in B2.

All bracket rows -8,-7,-6,-5,-4 and 3,4,5,6 vanish identically after this substitution. Exactly the SIX rows

    sum_(i+j+1=k)(i*f_i*g_j'-j*f_i'*g_j)=[k=0],
    k=-3,-2,-1,0,1,2

remain, together with the stated polynomial divisibilities and nonvanishing constraints. Each numerator and denominator is explicitly generated and stored in result-4-5.json. Thus 15 weight rows are reduced to six; no intermediate row is skipped. The equivalence is within the displayed prefix. Its coverage of arbitrary actual top-(2,3) pairs uses the upstream prefix theorem, not a new claim here.

Decomposability is enforced by the coefficient parametrization p_ab=F_a G_b-F_b G_a in any finite monomial basis. The universal four-index Pluecker identity is identically zero. This imposes all Pluecker equations, rather than keeping only the linear sum-of-brackets equations.

## A real resonance, not a rationality assumption

At a marked point with ord H=2, ord D3=5, ord D2=2, the pole coefficient of E1 is proportional to

    64*tau^2-48*tau+7,
    tau=leading(D2)*leading(H)^4/leading(D3)^2.

Its exact roots are tau=(3+sqrt(2))/8 and tau=(3-sqrt(2))/8. The leading coefficient of E2 is proportional to 8*tau-1=2+/-sqrt(2), which is nonzero. The previous unique-pole proof therefore does not eliminate this stratum. Both algebraic embeddings are retained in the bounded computation below.

## Complete bounded system and explicit unit certificate

box45.py constructs the following named specialization, not an unrestricted normalization:

    t^2=2, H=T^2, D3=T^5, D2=(3+t)T^2/8,
    c5=64(2-t)/5, A=w-1/2, R=1,
    C=C0+C1*w+C2*w^2,
    D1=T*(-3*c3*(3+2*t)/128+T*z), mu=0.

All intermediate q-weight rows are retained. E_j are the regular polynomial coefficients obtained from the displayed recurrence. The input has ten scalar variables and 80 distinct primitive coefficient equations (including t^2-2); none of the two algebraic branches is discarded.

The exact coefficient identity is

    [q^0 w^15]({F,G}-1)=-48.

Consequently the explicit characteristic-zero unit certificate is

    (-1/48)*[q^0 w^15]({F,G}-1)=1.

No Groebner nontermination, floating-point failure, or modular failure is used as evidence. The input, certificate and all coefficients are in box-4-5-input.json and box-4-5-certificate.json. This certificate excludes ONLY that bounded specialization. Higher-degree intermediate coefficients in the unrestricted six-row residual remain available.
