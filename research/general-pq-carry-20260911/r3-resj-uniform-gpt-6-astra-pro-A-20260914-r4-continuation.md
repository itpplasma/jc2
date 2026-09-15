# Route A R4 continuation: global contact and cyclic-support exclusions

15 September 2026. GPT-5.6 Sol. **AUTHOR PROOF, unreviewed.** Connector-pushed checkpoint; no edit to main/chris/max and no status promotion.

Hypotheses are those of the reviewed normalized GGV/chart dictionary and the existing Route-A construction, with both leading roots and every zero stratum retained. Write d=j+1, q monic of degree d, m=mu3, b=mu2, c=[y^2]A. The terminal (Res_j)/(C_d) theorem remains open.

## Theorem A3: arbitrary-support all-contact sector is empty

For d>=3, b!=0 and c=0, a normalized polynomial solution must have a nonzero root alpha of q at which A does not have order 2 ord_alpha(q). Thus the sector in which every nonzero q-root is a contact is empty for every degree, arbitrary support, and arbitrary multiplicities.

If m!=0, all q-roots are nonzero. If all are contacts, q^2 divides A and degree equality gives A=a q^2. The contact equation forces A/q^2=3/4 at every root, while A(0)=-m^2/4 gives a=-1/4, contradiction.

If m=0, write q=y^k H, k>=2, H(0)!=0, D=deg H. The reviewed contact principal parts give a proper rational T=N/H^2 with deg N<=2D-1 and ord_0 N>=2k-2. Assuming every nonzero root is a contact, the full principal parts reconstruct T globally. Combining the first sourced coefficient with the coefficient at infinity yields

    theta = -2D + 2a/3 + 1/(2(4k-3)),

where theta^2=d/3 and a is the leading coefficient of A. On the positive leading root the right side is negative; on the negative root its correction terms are less than one, forcing |theta|>2D-1, incompatible with theta^2=d/3<=2D/3. This uses the two real leading roots only, not signs of lower complex coefficients.

## Theorem A4: cyclic three-term profiles are empty uniformly

No solution with m=c=0 and b!=0 has

    q = y^k ( y^(2r) + p y^r + h ),   k>=2, r>=1,

including p=0 and h=0 strata. Consequently, for arbitrary m and r>=3, every normalized profile y^d+p y^(d-r)+h y^(d-2r)+m with d-2r>=2 has b=0.

The support weights reduce the nonzero p,h case to odd r and s=(2k-1)/r in {1,3}. For s=3, the pole budget and Theorem A3 leave one simple A-root and one contact. Exact residue and full-principal-part equations reduce to

    49 w^2 - 22 w + 9 = 0,   w=theta/r,

whose discriminant is -1280, impossible because theta is real at both leading roots.

For s=1, set r=(6 theta^2-1)/5 and reduce the original square equation exactly to a degree-five polynomial U(z), z=y^r. Descending scalar pivots solve its high rows and the source row. Let P be the remaining row-one factor and R3,R4 two residual rows. Exact univariate elimination over Q(theta) gives

    gcd(num Res_h(P,R3), num Res_h(P,R4))
      = (2 theta-1)(6 theta^2-1)^6

up to nonzero constant. All denominator pivots are nonzero for |theta|>1. Hence P=R3=R4=0 is impossible. The checker independently reconstructs the original square, both 5x5 Sylvester determinants, and the Euclidean gcd certificate; no rational Groebner basis is used.

## First gap

General (Res_j) is not proved. Arbitrary mixed-contact profiles outside the three-term family and the bc!=0 locus remain. In the c=0 sector, combining the reviewed separated-sector theorem with A3 means any remaining b!=0 solution must contain both a contact and a noncontact among its nonzero q-roots.

## Validation

The complete appended Route-A checker layers passed with the previously delivered baseline under the 58-second cap. They retain the d=3 family, degree-zero arbitrary-b control, Abhyankar nonconstant-source pair, zero-Jacobian compositions, genuine triangular automorphisms, both leading roots, and coefficient-zero strata. No repository-wide gate or independent referee was run.

Claude-Session: https://claude.ai/code/session_01VfzLkUZF391YGr3T9pj2VD
