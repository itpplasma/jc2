# R16-HC3 — exact coprime bottom-row eliminations

Status: AUTHOR-PROOF with exact symbolic replay; independent review pending.
Output contract for each of (b,d)=(2,3),(3,4),(3,5): **exact recurrence eliminating an unbounded class**.
Here b,d are the positive depths of the MINIMUM weights (-b,-d), not the positive top weights. The target top weights (2,3) are included, but these exclusions allow arbitrary finite positive tails and arbitrary polynomial coefficient degrees.

## Ring, rows, and marked-point test

Work over C in B2=C[q,w,r]/(q^2 r-T), T=w(w-1). In its faithful Laurent embedding,

    F=sum f_i(w)q^i, G=sum g_j(w)q^j,
    {F,G}=sum q^(i+j+1)(i*f_i*g_j'-j*f_i'*g_j).

The coefficient of q^-j in an element of B2 is a POLYNOMIAL divisible by T^ceil(j/2). At p_sigma=(q,w,r)=(0,sigma,0), sigma=0,1, only weight 1 can contribute the q derivative, and only weight -2 can contribute the r derivative. In particular

    F_r(p_sigma)=(f_-2/T)(sigma),
    G_r(p_sigma)=(g_-2/T)(sigma).

The native bracket at this point is (2*sigma-1)(F_q G_r-F_r G_q). Thus f_-2,g_-2 both divisible by T^2 contradict {F,G}=kappa!=0. No bracket is invented on the quotient by (q,w-sigma).

## Exact triangular recurrence, including its completeness

Suppose gcd(b,d)=1. The lowest bracket row gives

    d*f_-b'*g_-d-b*f_-b*g_-d'=0.

Unique factorization and constant rescaling of H give f_-b=H^b, g_-d=c_d H^d with c_d!=0. The regularity of both coefficients implies T|H.

As FORMAL bookkeeping only, expand at q=0

    Z=F^(1/b)=H/q*(1+sum_(i>-b) f_i q^(i+b)/H^b)^(1/b).

There are constants c_1,...,c_d such that every negative coefficient of G is exactly

    g_-j=[q^-j] sum_(k=1)^d c_k F^(k/b), j=1,...,d.       (R)

This is a finite binomial formula for each coefficient, over C(w). It does NOT assert that Z or the individual fractional powers belong to B2. Their denominators must subsequently pass the polynomial regularity tests.

Completeness is triangular: after subtracting the known formal commuting terms, a residual leading term q^-k V(w) satisfies (V/H^k)'=0 in C(w). Its coefficient is c_k H^k, with c_k a scalar. Iterate k=d,...,1. Terms of weight >=0 cannot affect these determining rows. Thus this is not an ansatz or an omitted-rows relaxation.

## 1. Bottom depths (2,3)

Put U=f_-1. Formula (R) gives

    f_-2=H^2,
    g_-2=(3/2)c_3 H U+c_2 H^2.

Both H and U are divisible by T. Consequently both weight -2 coefficients are divisible by T^2. The marked-point test contradicts any nonzero constant bracket.

## 2. Bottom depths (3,4)

Put V=f_-2 and U=f_-1. Formula (R) gives

    g_-2=c_4*((4/3)H U+(2/9)V^2/H^2)+c_3 V+c_2 H^2.     (34)

All terms other than V^2/H^2 are polynomial. Since c_4!=0 and g_-2 is polynomial, V^2/H^2 is polynomial. Valuations at every irreducible factor then show W=V/H is polynomial. Modulo the squarefree polynomial T, equation (34), together with T|g_-2,V,H,U, gives W^2=0. Hence T|W and T^2|V. Substitution in (34) yields T^2|g_-2. The marked-point test again contradicts a nonzero constant bracket.

## 3. Bottom depths (3,5)

Put V=f_-2, U=f_-1, and f0=f_0, f1=f_1. The required coefficients are

    g_-3=(5/3)c_5 H^2 U+(5/9)c_5 V^2/H+(4/3)c_4 H V+c_3 H^3,

    g_-2=c_5*((5/3)H^2 f0+(10/9)V U/H-(5/81)V^3/H^4)
           +c_4*((4/3)H U+(2/9)V^2/H^2)+c_3 V+c_2 H^2,

    g_-1=c_5*((5/3)H^2 f1+(10/9)f0 V/H+(5/9)U^2/H
                    -(5/27)U V^2/H^4+(5/243)V^4/H^7)
           +c_4*((4/3)H f0+(4/9)U V/H^2-(4/81)V^3/H^5)
           +c_3 U+(2/3)c_2 V/H+c_1 H.

These are exactly verified by the script, not guessed coefficient patterns.

Fix either sigma=0 or 1 and write ord_sigma H=h>=1, ord_sigma V=v, ord_sigma U=u>=1. Zero polynomials have infinite order and only remove terms from the argument.

Since T^2|g_-3, and every term of g_-3 other than (5/9)c_5 V^2/H already has order >=2, regularity forces 2v-h>=2. In particular v>=2, so F_r(p_sigma)=0. If V=0, g_-2 has order >=2 immediately and the marked-point test is already a contradiction. Otherwise the nonzero bracket forces G_r(p_sigma)!=0, equivalently ord_sigma g_-2=1.

If v<=h, the term -(5/81)c_5 V^3/H^4 is the UNIQUE lowest-order term of g_-2 and has negative order. This is impossible. Hence v>=h+1. Now every other term of g_-2 has order >=2. Therefore

    3v-4h=1,
    h=3m+2, v=4m+3, m>=0.                              (35a)

But in g_-1 the fourth-power term (5/243)c_5 V^4/H^7 has order

    L=4v-7h=-5m-2<0.

The only other possibly low terms exceed this order by, respectively,

    U V^2/H^4: u+m >=1,
    U^2/H:     2u+2m >=2,
    V^3/H^5:   2m+1 >=1,
    U V/H^2:   u+3m+1 >=2.

Every remaining term has nonnegative order. Thus the displayed fourth-power term is a UNIQUE pole, with nonzero coefficient c_5. This contradicts even polynomiality of g_-1, before its stronger T-divisibility is used. All m are eliminated symbolically; no finite m census is being extrapolated.

## Scope

These three infinite families are excluded. This does not cover all bottom depths or all top-(2,3) pairs. In particular the (4,5) recurrence has a genuine quadratic resonance, recorded separately. No unrestricted JC2 conclusion and no counterexample is claimed.
