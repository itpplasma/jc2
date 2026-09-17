# A whole-cluster norm theorem: arbitrary polynomial blocks

Status: AUTHOR-PROOF, independent review required. This is an unbounded extension of U2's repeated-block theorem, not unrestricted JC2. It does not assume cluster decoupling or a simple root of a Newton polynomial.

## Theorem MC

Let `L in C[z]` be nonconstant with `L(0)!=0`, let `F in C[h]` be nonconstant, and let `D in C[x]` be arbitrary. Then

    P(x,y)=y F(y L(xy))+D(x)

has no polynomial mate with nonzero constant Jacobian. More precisely:

* If D is nonconstant, P has an actual affine critical point.
* If D is constant, a polynomial mate is excluded by a source-line/lowest-weight argument; P need not have a critical point.

F can have any number of distinct repeated roots, any multiplicities, zero roots, and vanishing intermediate coefficients. Degrees of L, F, D and of the hypothetical mate are unrestricted. In particular `F(h)=product_i (h-c_i)^r_i` is handled as ONE algebra, not as independent copies of U2 RB.

U2 RB is the special case `F=(h-1)^r`. The new statement also covers mixed multiplicities, square-free blocks, and `F(0)=0`. There is no claim that an arbitrary Keller component admits this form.

## 1. Native equations and the determinant

Write `z=xy`, `h=y L(z)`, `r=deg F`, `d=deg L`, and

    E(z)=L+z L',        A_r(z)=(r+1)L+r z L'.

For L*h nonzero the parametrization of points is

    y=h/L(z),          x=z L(z)/h.

This is NOT a polynomial source automorphism. Native differentiation gives

    P_y=F(h)+h F'(h) E/L,
    P_x=D'(zL/h)+h^3 L' F'(h)/L^3.                 (1)

Let `G=gcd(F,F')`, `a=F/G`, `b=F'/G`. If F(0)!=0, put

    C(z,h)=L a(h)+E h b(h).                        (2)

It has h-degree k, the number of distinct roots of F. Its h-leading coefficient is a nonzero constant times A_r, and its h-constant coefficient is `L a(0)`.

In the finite C(z)-algebra defined by C, let

    M=D'(zL/h)+h^3 L' F'(h)/L^3,
    N(z)=det(multiplication by M).                 (3)

The determinant is the product over ALL roots of C in an algebraic closure, with multiplicity. No separability of a specialized polynomial, generic simplicity, or chosen cluster is assumed. It is a rational function of z. If M vanishes identically on a component, that component immediately supplies affine critical points on its nonempty L*h!=0 open set. Otherwise N is nonzero.

We show that assuming there is no affine critical point forces N to have a pole, but no zero anywhere on P1. This is impossible for a nonzero rational function.

## 2. A pole which cannot disappear

Every root alpha of L is nonzero. If its multiplicity is ell, A_r has order ell-1 there. Also `deg A_r=d`, with nonzero leading coefficient `(r(d+1)+1)*lc(L)`. Thus A_r has a root gamma outside L: its roots outside L have total multiplicity equal to the number of distinct roots of L, which is positive. At gamma,

    L(gamma)!=0,  L'(gamma)!=0,  gamma!=0.

In case F(0)!=0, the product of the roots h of C is a nonzero constant times `L/A_r`. Consequently some h diverges at gamma; no h tends to zero. Along a divergent branch, x tends to zero and

    M ~ r*lc(F)*L'(gamma)/L(gamma)^3 * h^(r+2).

The D' term is bounded and cannot cancel this pole. Finite nonzero h branches represent finite original points; under the no-critical-point assumption their M-values are units. If A_r has order e at gamma, (3) therefore has pole order exactly `(r+2)e` there. Root collisions do not change this product calculation.

## 3. Every other finite place, including repeated roots of L

At a finite z outside the roots of L and A_r, every h is finite and nonzero, hence represents a finite original point. M cannot vanish under the no-critical-point assumption.

Let alpha be a root of L of multiplicity ell and use t=z-alpha with valuation v(t)=1 (rational valuations on Puiseux branches are allowed). Then E has order ell-1 and E/L has a simple pole. Equation (2) forces h to approach a root of `h b(h)`; no h diverges.

At a nonzero such limit beta, `b(beta)=0`, `a(beta)!=0`, so F(beta)!=0. On C=0 the exact identity

    h F'=-L F/E

rewrites the second term of M as

    -h^2 L' F/(L^2 E).                              (4)

It has valuation -2ell and cannot cancel with the bounded D' term (x tends to zero).

At h=0 let `m=ord_0(h b(h))`. Since a(0)!=0, (2) gives `v(h)=1/m`. Formula (4) has valuation

    -2ell+2/m <= 0.                                 (5)

If this is negative, it is an uncancellable pole, and x still tends to zero. Equality occurs only for ell=m=1. Then x and y have finite nonzero limits; a zero of M would be an actual affine critical point. Thus N has no finite zero under the stated assumption, even at a repeated root of L.

## 4. Infinity

As z tends to infinity, E/L tends to d+1. The limiting critical polynomial is

    a(h)+(d+1)h b(h).

Its leading and constant coefficients are nonzero. Thus every h has a finite nonzero limit, whether or not these roots repeat. The second term of M is `O(z^(-2d-1))`. If `n=deg D'>=0`, the first term has nonzero leading order `z^((d+1)n)`. Therefore N has no zero at infinity. Together with section 2 and section 3 this is impossible. The theorem for nonconstant D and F(0)!=0 follows.

## 5. The complete zero-root stratum

Suppose `F(h)=h^a F0(h)`, a>=1 and F0(0)!=0. At y=0 one has `P_y=0`, `P_x=D'(x)`. If D' is nonconstant or zero there is an affine critical point immediately. The only remaining case is `D'=lambda in C*`.

First suppose F is not a monomial. With the same G,a(h),b(h) as above, divide (2) by h and use

    C0(z,h)=L*(a(h)/h)+E b(h).

Its rank is k-1>=1; its leading coefficient is a nonzero constant times A_r. Its constant coefficient is a nonzero constant times

    A_a(z)=(a+1)L+a z L'.

At a root gamma of A_r outside L, `A_a(gamma)=(1-a/r)L(gamma)!=0`. Thus no root h tends to zero there, and the divergent-root pole of section 2 still exists. At other places outside L, roots h tending to zero give `M=lambda+o(1)`, not a zero; finite nonzero h give actual finite points. At a root of L, h tends to a root of b; b(0)!=0 and coprimality show that these limits are nonzero with F nonzero. Formula (4) gives a pole of order 2ell on each branch. At infinity the limiting polynomial has nonzero leading and constant coefficients, and M tends to lambda. The same norm contradiction applies.

If F is the monomial `c h^r`, choose gamma, a root of A_r outside L, as above. Then

    P_y=c y^r L^(r-1) A_r,
    P_x=lambda+c r y^(r+2) L^(r-1)L'.

At z=gamma the coefficient of y^(r+2) is nonzero. Choose a nonzero complex root of `lambda+c r y^(r+2)L(gamma)^(r-1)L'(gamma)=0` and set x=gamma/y. This is an actual affine critical point. This completes every F(0)=0 case.

## 6. Constant D: retain the submersion stratum correctly

If F(0)=0, y=0 is a critical line. Suppose F(0)!=0 and a mate existed. On y=0 the exact unit Jacobian gives

    Q(x,0)=lambda*x+mu, lambda!=0.

Let `M0=rd`, `N0=rd+r+1`, `g=gcd(M0,N0)`, and assign weights

    wt(x)=-N0/g,       wt(y)=M0/g.

After subtracting the constant D from P, its unique lowest-weight term is a nonzero multiple of `x^M0 y^N0`, of weight zero. Indeed a term from `y*(y L(xy))^i` with z-exponent j has weight `(M0*(i+1)-(r+1)*j)/g`, positive except at i=r,j=rd.

Subtract mu from Q. Its lowest weight ell is at most -N0/g by the affine restriction, and its lowest part q_ell is nonzero. Weighted Euler gives

    J(x^M0 y^N0,q_ell)
       =g*ell*x^(M0-1)y^(N0-1)q_ell !=0.

Its weight is `ell+(r+1)/g <= -M0/g <0`, and it is the unique lowest Jacobian weight. This contradicts a nonzero constant Jacobian. This is the literal source-line mechanism from U2 continuation 02, here applied to the entire arbitrary F-block family.

Do not strengthen this conclusion to criticality: `L=z-1,F=h-1,D=0` gives `P=xy^3-y^2-y`, whose gradient never vanishes. The no-mate conclusion remains valid.

## 7. Exact evidence, example, and remaining coupling

E4 was recorded before execution. The initial `verify.py` run passed 607 exact assertions under Python 3.13.5 / SymPy 1.14.0, including seven full norm resultants, repeated L-roots, multi-cluster F, F(0)=0, monomials, and the constant-D submersion control. The final checker may add further independently recorded experiments; `verification.json` records its actual hash/count.

For `F=(h^2-1)^2,L=z-1,D=x`, the rank-two whole-cluster norm is exactly

    (729z^4-1944z^3+1890z^2-832z+141)^2
    / ((z-1)^2 (9z-5)^6).

The numerator has a root away from the exceptional denominators, yielding a native affine critical point. The theorem is proved by the all-degree divisor argument, not extrapolated from this example.

Nonconstancy of L is necessary: with L=ell in C*, D=ax+b, a!=0,

    P=y F(ell*y)+ax+b, Q=y

is an automorphism. Its inverse is `A=(U-b-V F(ell V))/a`, `B=V`; all four identities are checked separately.

The next unsupported extension would replace D(x) by arbitrary R(x,xy), or F(h) by F(z,h). These introduce respectively `x R_z` and `z F_z` into P_y. They change the residual critical algebra and its infinity divisor. No proof here removes these terms or makes their norm nonvanishing at infinity. There is also no legal all-input normalization into Theorem MC. The unrestricted terminal verdict remains OPEN.
