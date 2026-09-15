Route (B), continuation C4: the mixed-contact modulus and its exact limit.

14 September 2026. GPT-6 Astra Pro. **AUTHOR PROOF, unreviewed**, of the
necessary modulus and bounds below. Full (Res_j)/(C_d): **OPEN**.
This continues C3 without setting its new residual factor to a constant.

```
TERMINAL CLAIM: b=0 for all corrected normalized polynomial solutions,
  d>=3, both leading roots. Here m=c=0, b!=0, and contact roots are simple;
  the noncontact roots and their multiplicities are unrestricted.
ESTABLISHED: C3 sections 1--3: original E, exact contact orders, origin
  recurrence, rational T and degree bounds. No pure-contact conclusion
  is applied to a mixed profile.
FIRST GAP: the nonconstant residual S in (2) is not excluded by (8);
  multiple-contact mixed profiles and bc!=0 remain separately open.
FALSIFIER: a full solution violating (6) or (8). The explicit profile
  control below is not a full solution and does not refute C_d.
FORBIDDEN INFERENCES: lambda'=0 when lambda=S/K^2; forgetting K';
  small noncontact degree => full exclusion; a necessary modulus => E=0.
CHECK: check_r3_resj_uniform_astra_c4.py, original square and independent
  derivative oracles; all new equations symbolic in N; no Groebner.
```

## 1. An exact polynomial residual survives the C3 saturation

Assume a full solution with m=c=0,b!=0. Write

    q=y^k H K, k>=2, H,K monic, H(0)K(0)!=0,
    gcd(H,K)=1, H squarefree, deg H=n>=1, deg K=t.

H contains exactly the contact roots. The roots of K are noncontacts,
including both regular A-values and simple A-roots. The hypothesis that
contacts are simple as roots of q is explicit; it is not asserted for
all mixed systems. Put N=2k-1 and d=k+n+t. C3's delta and Z give

    Z=(A-3q^2/4)/y=H^3 U,
    deg U=N-n+2t, U(0)=b/H(0)^3!=0.                      (1)

The degree is exact: the leading coefficient of A cannot be 3/4 by the
original leading equation. The origin and contact orders imply

    Z'=y^(N-1) H^2 S,
    3H'U+HU'=y^(N-1)S,
    deg S=2t, gcd(H,S)=gcd(H,U)=1.                       (2)

Unlike C3, S is a polynomial and need not be constant.

The first nonzero origin row determines S(0). Write F=A/y,
F=b+f_N y^N+..., g=q^2/y=g_N y^N+..., g_N=H(0)^2 K(0)^2.
The original equation E/y^2 is

    2F^2-4yFF'-2bF-3gF+3g^2/8+3bg/2=0.

Its degree-N row is (2-4N)b f_N-(3/2)b g_N=0. Hence

    S(0)/K(0)^2 = N(f_N/g_N-3/4)
                 = -3N^2/[2(2N-1)] !=0.                 (3)

No division by an unknown coefficient stratum occurs: b, H(0), K(0)
are nonzero hypotheses, and 2N-1!=0 for N>=3.

## 2. The differentiated modulus, with every derivative retained

Use the rational abbreviations

    z=y^N K^2, nu=N+2yK'/K, lambda=S/K^2.

Thus z'=nu z/y, but nu and lambda are generally NOT constants.
Put V=3z/4+HU, so A=yH^2V. The same direct square substitution as C3 gives
E=y^2 H^3 F0, where

    F0=H(2V^2-4yVV'-3zV+3z^2/8)-8yH'V^2-2bU.

Using (2), 4UF0=0 gives the expression (11) of C3 with N replaced by nu
and lambda retained as the rational function above. This manipulation is
an identity in C(y), and all evaluations below are at roots of H where
K, S, U and y are units. No root of K is evaluated through a denominator.

At a root alpha of H the residual equation gives

    4b U(alpha)^2+3lambda(alpha) z(alpha)^3=0.            (4)

Differentiate the residual polynomial identity BEFORE evaluating at alpha.
The derivative of its constant term -6lambda z^3 contributes
-6lambda' z^3 in addition to the C3 expression. Consequently

 42yU'-(63nu+20lambda+3+18y lambda'/lambda)U =0 mod H.

Substitute the definitions, including
lambda'/lambda=S'/S-2K'/K, and clear the units K^2 S. The result is

    H | L,
    L=42yK^2 S U'
       -[(63N+3)K^2 S+90yKK'S+18yK^2 S'+20S^2]U.        (5)

H is squarefree by hypothesis in this checkpoint, so vanishing at all
its roots is exactly this polynomial divisibility, not just radical
containment for an arbitrary multiple-root factor.

The coefficients 90 and 18 are important. Dropping lambda' would instead
leave the wrong coefficient 126 on yK'/K and omit S'/S completely.
The independent checker differentiates with lambda, nu and their jets
free, and only then makes these substitutions.

## 3. A nonzero low-degree obstruction, but not universal emptiness

Equation (3) makes L visibly nonzero. At zero,

 L(0)=-K(0)^2 S(0) U(0)
        *[63N+3+20S(0)/K(0)^2],
 63N+3+20S(0)/K(0)^2=3(32N^2-19N-1)/(2N-1) !=0.         (6)

For N>=3, the quadratic numerator is
230+173(N-3)+32(N-3)^2>0. All other factors are nonzero by (1)--(3).
On the other hand,

    deg L <= deg U+4t=N-n+6t.

Together with H|L this proves the uniform necessary inequality

    2n <= N+6t.                                        (7)

Let s be the number of nonzero roots of K at which A has a simple root
(each counted once, even when its multiplicity in q is larger). C2's pole
classification gives T's denominator degree 2n+s. Its nonzero theta/y
term at infinity and its zero of order at least N-1 at zero imply

    N-s <= 2n <= N+6t,             0<=s<=t.              (8)

At t=0, s=0 and N odd, (8) is impossible. ThhÈ[™\[™[H™XÛÝ™\œÂH\ÝÝYÙHÙˆÌÈ›ÜˆÚ[\HÛÛXÝÈ\Ú[™ÈHÜšYÚ[ˆ›ÝÈ[œÝXY›Ùˆ]Èš[˜[XY[™ÈÛÙY™šXÚY[\ÝˆÚ]LHH[\˜[\È›Ý[\NÂš]È›Û™[\[™\ÜÈ\È›Ý]šY[˜ÙHÙˆH[ÛÛ][ÛˆZ]\‹‚‘›Üˆ^[\KÚ[ˆLH]X]™\ÈÛ›B›ˆ[ˆÚËLKËÊÌKÊÌŸNÈHËLHØ\ÙH™\]Z\™\ÈÏLKˆ\ÙH\™HÜÜÚX›HYÜ™YB›X™[Ë›ÝÛÛœÝXÝYÛÛ][ÛœÈÜˆ™]ÛHXÚYYYÜ™\Ë‚‚‘›Üˆ][\HÛÛXÝ›ÛÝËÌÉÜÈÙ\\˜]HÛÝ[Œˆ—ØË\×ØÏYYÊKÞWšÊHÝ[ÛËˆ]Ù\È›ÝžH]Ù[ˆ™YXÙH[HÂHÚ[\KXÛÛXÝÙ][™ÈÙˆ\ÈÚXÚÜÚ[‚‚ˆÈÈˆHÛÛ›ÛYØZ[œÝ™\XÚ[™ÈÈžHHØØ[\‚‚•ZÙHÏL‹^WŒŠÌKÏ^KL‹[™‚ˆOLKLÞWŒŠÝHWŒËˆO^WŒˆËOLÜWŒ‹Í
ÞRŒÕKLKˆÏLÝKLJÎ]HWŒ‹‚‚’\™H
JKKJŠH[™H›Ü›X[^™YÜšYÚ[ˆ]HOXÏLIÊ
OLHÛšY[XØ[K[™È\È›ÝÛÛœÝ[ˆÚÛÜÚ[™ÈOXKLËÍÚ]Z]\ˆ›ÛÝB›Ùˆ—ÍHÚ]™\ÈHÛÜœ™XÝXY[™ÈÛÙY™šXÚY[\ÈÙ[ˆH\›ÛÝÈ\™B˜ÛÛXÝÈÚ[HHË\›ÛÝ\È›Ýˆ]H\È“Õ™\›Îˆ\È\È[ˆ^XÝœÝXÝ\˜[›Û‹\ÛÛ][Û‹›ÝHÛÝ[\™^[\HÈ×ÙÜˆÈ
JK‚’][[ÛœÝ˜]\ÈÚHH\š]˜]]™H˜XÝÜš^˜][Û‹ÛÛXÝÜ™\œÈ[™›XY[™È\]X][Ûˆ[Û™HØ[››Ý[]HÈÜˆ™\XÙH[›ÝÜÈžHÌË‚•HÚXÚÙ\ˆ]˜[X]\ÈHXÝX[Ü]X\™H™\ÚYX[›Ý\ÝH\Ü^YY™˜XÝÜš^˜][Û‹[™™\šYšY\È›ÝXY[™È›ÛÝÈÙ\\˜][K‚‚ˆÈÈKˆ™YXÝ[ÛœÈ[™ÚXÚÚ[™ÈØÛÜB‚”™YXÝ[ÛœÈÙ\™HH^˜HNH[X™IËÛ[X™H\›K]ÈÛX\™Y›Ü›H
JKHÜšYÚ[ˆ˜[YH
ÊK[™›Ûž™\›ÈÛÛœÝ[\›H
ŠKˆ[Þ[X›ÛXÂœ™YXÝ[ÛœÈX]ÚYˆHÝ[™[Û™HÚXÚÙ\ˆ™]\›™YŽHTÔËRS[‚ŒŒÌMÙXÛÛ™ËˆHZ^Y\›Ùš[HÛÛ›ÛØ\È™YXÝY“ÕÈÛÛ™B‘H[™Ù\È›Ýˆ›Èš^YYYÜ™YHÙX\˜ÚÜ›ÙX›™\ˆ˜\Ú\Ë[™\[™[™]šY]Ëœ™\ÜÚ]ÜžK]ÚYHØ]KÜˆÝ]\È›Û[Ý[Ûˆ\ÈÛZ[YY‚‚ˆÈÈš\œÝØ\‚•H]š\ÚXš[]HÚ]›Ûž™\›È^ÛY\ÈÛ›HHYÜ™YH˜[™ÙBŒ›“ŠÍÈ]X]™\È

Kˆ›Ýš[™È[\[™\ÜÈÙˆHÛÛ\]H™\ÚYX[\]X][ÛœÂ›Ûˆ]™[XZ[š[™È˜[™ÙH\È[œÝ\ÜYˆ[ˆ\XÝ[\‹H›Û˜ÛÛœÝ[Âš\È›Ý[[Z[˜]YžH
JK[™›È˜[Y\™Ý[Y[\™H™X]È˜ÈOL‚‘[
™\×ÚŠKÊ×Ù
H™[XZ[œÈÔSŽÈ›ÈÙ[Z[™HÛÛ][ÛˆÚ]ˆOL\ÈÛZ[YY‚‚ˆÈÈÛÛ›ÛÂ‚›ÝXY[™È›ÛÝÈ\™H™]Z[™YÈ›ÈH˜[œÛ][ÛˆÜˆ]š\Ú[ÛˆžHH\È\ÙY‚•HL˜[Z[Y\È[™HYÜ™YK^™\›È\˜š]˜\žKXˆ˜[Z[HÙY\Z\ˆÜšYÚ[˜[œØÛÜ\ËˆHÙ[™\šXÈ\š]˜]]™HØ[Ý[][Ûˆ™]Z[œÈÉËÉÈ[™]™\žH™\›ÂœÝ˜][H›Ý^XÚ]H^ÛYYžH
JKKJÊKˆHÌÈ\š]˜]]™K[Û›HÛÛ›ÛÂ˜[™H™]ÈZ^YÛÛ›Û˜Z[H[™\™H›Ý›Û[ÝYˆ›È™]È\™™XÝ\ÝÙ\‚›Üˆ]\˜[XÚ\˜[œÙ™\ˆ\È\ÙYÈHÜšYÚ[˜[XšX[šØ\‹™\›ËR˜XÛØšX[‹˜ÛÛ\][Û‹š[š]K\›ÝË™X\‹RÙ[\ˆ[™^™[YK\›ÝÈÛÛ›ÛÈ™]Z[ˆB\Ý™X[HÛÛ™][ÛœÈ™XÛÜ™Y[ˆHÜšYÚ[˜[›ÝH[™ÌË‚