# Complete nonmonic cubic exclusion: the actual polynomial last row

Status: AUTHOR-PROOF, independent hostile review requested. This closes the nonconstant-leading-coefficient case left at the earlier checkpoint of notes 02 and 07. The degree of the actual polynomial mate is unrestricted. It is NOT unrestricted JC2.

Dependencies: the explicit original-field connection and trace-dual basis in note 01; the actual graph exclusions and repeated-face conclusion (L4)-(L5) in note 07. The latter uses exactly Nguyen Van Chau's no-affine-line-component theorem identified there. No H9/H10 assertion, bounded mate ansatz, rational source descent or formal-to-polynomial assumption is imported.

## Theorem N3

Let P=A(x)y^3+B(x)y^2+C(x)y+D(x), A!=0. If an actual polynomial Q satisfies J(P,Q)=kappa in C*, then A is a nonzero CONSTANT.

Combined with note 02, this proves the full cubic classification and explicit polynomial inverse for every degree_y P=3 pair, with arbitrary coefficients in C[x] and arbitrary mate degree. The proof below is the missing nonmonic part, not another conditional consumer.

## 1. The exact shape at every leading-coefficient root

Assume A nonconstant. Note 07 proves, without changing the source rationally, that there are polynomials H,b such that

    A=H^2, B=H b, H nonconstant, gcd(H,b)=1,
    C(c)=b(c)^2/4 !=0 for every root c of H.             (1)

A nonzero complex scalar has been absorbed into H. The proof of (1) is the actual escaping-arc graph contradiction in the nonrepeated Newton strata; neither the even multiplicities nor b(c)!=0 is an assumed genericity condition.

Put

    r=b/3, S=C-b^2/3, T=H D-r^3-Sr,
    W=H y+r.

The ORIGINAL field, with p=P, has the exact monic cubic equation

    f(W)=W^3+S(x)W+T(x)-pH(x)=0.                       (2)

Indeed f(Hy+r)=H(P-p), and f_W(Hy+r)=P_y. The map y=(W-r)/H is used only to describe that same field and its boundary. It is NOT a polynomial source automorphism.

Fix a root c of H, put t=x-c, and let l=ord_c H>=1. By (1), r(c)!=0, S(c)=-3r(c)^2/4 and T(c)=-r(c)^3/4. Thus the specialization of (2) is

    f_c(W)=(W-r(c))*(W+r(c)/2)^2.                      (3)

There is one affine branch and one quadratic boundary cluster; no branch is omitted.

## 2. The quadratic cluster has a produced all-multiplicity bound

Work over K=C(p) and, when specifying individual geometric branches, over its algebraic closure. The simple root W=r(c) in (3) lifts uniquely. It is precisely the original affine branch: the implicit equation P(x,y)=p has P_y(c,y)=C(c)!=0 and a regular solution y_0(t,p); its W-value is W_0=H y_0+r.

Factoring this simple branch leaves a monic quadratic. Complete its square, writing its two roots as

    W=m(t,p) +/- sqrt(rho(t,p)).

Let sigma=ord_t rho. This is also the order of the cubic discriminant, since the differences from the separated affine root are units. The discriminant of (2) is

    Delta=-4S^3-27(T-pH)^2.

Its coefficient linear in p is 54 T H. Since T(c)!=0, that coefficient has EXACT order l, whereas the p^2 coefficient has order 2l. Therefore, over the actual generic field C(p),

    1 <= sigma <= l.                                  (4)

This is an actual bound, produced from the linear parameter in (2). It does not follow merely from a finite number of punctures.

After geometric extension the ramification index of x on the quadratic branch is e=1 if sigma is even and e=2 if sigma is odd. In a local parameter tau with t=tau^e, factoring f gives

    ord_tau(P_y)=e*sigma/2,
    ord_tau(y)=-e*l.                                  (5)

The first equality follows by differentiating the factored cubic: at a quadratic root, f_W is a unit times the difference of the two quadratic roots. The second follows because W-r has nonzero boundary value -3r(c)/2.

Now apply the ACTUAL primitive identity dQ=-kappa dx/P_y.

If sigma=2, the differential has a simple pole with a nonzero residue at EACH geometric branch. It cannot be exact. This stratum is excluded individually; opposite residues are not summed.

If sigma=1, Q is regular at the boundary point. If sigma>=3, the differential has pole order greater than one and differentiation of a Laurent principal part gives

    ord_tau Q=e*(1-sigma/2).                           (6)

A single bound covering the possible cases is

    ord_tau Q >= min(0,e*(1-sigma/2)), sigma!=2.         (7)

No polynomial-support cap or conjectured finite-generation theorem was used.

## 3. The trace-dual basis removes EVERY A-denominator

Reduce the actual polynomial Q uniquely over K(x) as

    Q=v_0(x,p)+v_1(x,p)y+v_2(x,p)y^2.

Polynomial division initially gives only

    v_j in C[p,x,A^(-1)].                              (8)

The exact dual basis for f_original=P-p is

    theta_0=(A y^2+B y+C)/P_y=(p-D)/(y P_y),
    theta_1=(A y+B)/P_y,
    theta_2=A/P_y,
    v_j=Tr_(L/K(x))(Q theta_j).                        (9)

At the quadratic boundary cluster, (5) and (1) give

    ord_tau theta_0=ord_tau theta_1=e*(l-sigma/2),
    ord_tau theta_2=e*(2l-sigma/2).                     (10)

For theta_0, p-D(c) is a unit in the GENERIC field C(p). For theta_1, the numerator is H(W+2r), whose second factor has nonzero value 3r(c)/2. These equalities do not discard a zero-parameter stratum in a coefficient scheme; they are statements over the specified generic fibre.

If sigma>=3, adding (6) to (10) gives respectively

    e*(l-sigma+1)>=e,
    e*(2l-sigma+1)>=e*(l+1).

If sigma=1, all the products are regular as well. At the separated AFFINE branch, Q,y and 1/P_y are regular, so all three products in (9) are regular there too.

Thus Q theta_j is integral at EVERY place above x=c. Its trace belongs to K[[t]]. Consequently none of the v_j has an x-pole at c. The only possible x-denominators in (8) were factors of A, and c was an arbitrary root of A. They are all removed:

    v_0,v_1,v_2 in C[p,x].                             (11)

For completeness, the last ring descent is literal: if a polynomial numerator in C[p,x] divided by A(x)^n has nonnegative x-c valuation in C(p)[x] for every root c of A, its Taylor coefficients of the forbidden orders vanish as polynomials in p. The numerator is therefore divisible by A^n in C[p,x]. No p-denominator or unproved normality of the singular model is introduced.

This is the genuine producer missing from a naive rational-coefficient connection argument.

## 4. The trace is an actual polynomial in p

The original differential equation and the Lagrange identity give

    d/dx Tr(Q)=-kappa Tr(1/P_y)=0.

Newton sums give the exact expression

    Tr(Q)=3v_0-(B/A)v_1+(B^2/A^2-2C/A)v_2=h(p).        (12)

By (11), its left side is polynomial in p with coefficients in C(x). Being independent of x, it lies in C[p]. In particular the highest p-coefficient of (12) is a SCALAR constant in x.

## 5. Highest-p row: no hidden truncation

Let N be the largest p-degree of the three polynomials in (11), and let

    R_N(x,y)=u_0(x)+u_1(x)y+u_2(x)y^2

be the coefficient of p^N. All u_j are actual polynomials in x, and at least one is nonzero.

For a representative q(x,p,y), the cleared original-fibre equation is

    (3Ay^2+2By+C) q_x
      -(A'y^3+B'y^2+C'y+D') q_y=-kappa modulo P-p.      (13)

For R_N, denote the coefficients of y^4 and y^3 on the left by

    c4=3A u_2'-2A' u_2,
    c3=3A u_1'+2B u_2'-A' u_1-2B' u_2.

Reduction of y^3 and y^4 modulo P-p introduces at most ONE power of p. The coefficients of p^(N+1) in the y and constant rows are exactly

    c4/A, c3/A-B*c4/A^2.

They must vanish, including when N=0, since the source is constant. Hence

    c4=c3=0.                                         (14)

This is an exact highest row of a finite polynomial in p, not an arbitrarily truncated jet or a bound on deg Q.

## 6. The highest row cannot divide the nonunit

If u_2!=0, the first equation of (14) implies u_2^3/A^2 is a nonzero complex constant. Unique factorization forces A to be a cube. If u_2=0 but u_1!=0, the second equation similarly forces A to be a cube.

If A is not a cube, u_1=u_2=0 immediately. Suppose A is a cube. Since it is also the square in (1), absorb constants and write

    A=K^6, B=K^3 b, K nonconstant,
    b(c)!=0, C(c)=b(c)^2/4 at every root c of K.

Integration of (14), or direct differentiation, gives ALL solutions

    u_2=c K^4,
    u_1=(2c/3)K b+c_1 K^2, c,c_1 in C.                (15)

The formula remains valid with c=0. No integration constant has been discarded.

Taking the p^N coefficient of (12) and substituting (15) yields

    3u_0+c*(b^2/3-2C)/K^2-c_1*b/K=h_N in C.           (16)

Multiply by K^2 and evaluate at a root c0 of K. Since

    b(c0)^2/3-2C(c0)=-b(c0)^2/6 !=0,

one obtains c=0. Now multiply the remaining equation by K and evaluate at the same root; b(c0)!=0 gives c_1=0. Finally u_0=h_N/3 is a constant.

This is the literal forbidden-nonunit last row. The two possible pole orders in (16) cannot be hidden by a rational u_0, because (11) has already proved u_0 polynomial.

## 7. Legal finite termination

The entire highest p-row is therefore a scalar multiple of p^N. Replace the actual mate by

    Q <- Q-(h_N/3) P^N.

This is a polynomial target shear, it has a polynomial inverse, it preserves the constant Jacobian, and it strictly decreases the finite p-degree of the representation (11). Repeat. At N=0 the same argument makes Q constant, contradicting J(P,Q)=kappa!=0.

Thus A cannot be nonconstant. This proves Theorem N3. Together with note 02, ALL cubic Keller pairs have the constant-leading normal form and all four inverses recorded in note 09.

## 8. Evidence, falsifiers and remaining scope

`python scripts/check_nonmonic_cubic.py` passed 475 exact assertions under Python 3.13.5 / SymPy 1.14.0. It verifies the generic cubic remainder's highest-p rows against an independent polynomial-remainder calculation, the safe monic-model identity and discriminant coefficient, every local valuation stratum in a calibration range, the exact ODE solutions, both nonunit evaluations, and nonmonic norm/trace-dual formulas. It also calibrates the solved even-power sector of note 05.

The finite tests do not replace the all-l bound (4), integrality argument (9)-(11), finite descent, or the external no-graph theorem. Independent mathematical review remains required.

The proof does NOT say that the x-projection is unramified or has degree one. P=x+y^3,Q=y remains an exact control. The original field remains cubic over C(p,x) in that example, although the Keller degree is one.

The rank-three proof used a single quadratic missing cluster and a discriminant that is quadratic in p. In higher rank there can be several repeated clusters, their trace-dual pole bounds need not remove all coefficient denominators by this argument, and the final top-p trace has more channels. No arbitrary-rank version of those two producers is asserted here. The terminal unrestricted JC2 verdict remains OPEN.
