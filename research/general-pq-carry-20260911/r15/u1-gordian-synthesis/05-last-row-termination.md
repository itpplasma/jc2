# An unbounded last-row theorem: quadratic plane components and the full affine-r sector

Status: AUTHOR-PROOF; independent hostile review requested. This is a complete scoped theorem with arbitrary polynomial mate degree. It is not unrestricted JC2. The proof is given here rather than imported from a low-degree citation.

## 1. Quadratic-coordinate theorem

Let

    P(x,y)=A(x)y^2+B(x)y+C(x), A nonzero,

with complex polynomial coefficients. If a polynomial Q satisfies J(P,Q)=kappa in C*, then necessarily

    A=a in C*, B^2-4aC=alpha*x+beta, alpha in C*.      (T1)

Conversely these conditions suffice. Every mate is

    Q=h(P)-(2*kappa/alpha)(2a*y+B(x)), h in C[P].     (T2)

Thus every Keller pair in this sector is a polynomial automorphism. The degree of Q is unrestricted.

## 2. First kill common roots of A and B using a literal last row

Suppose A(c)=B(c)=0. Translate c to x=0. On that actual affine line the full Jacobian equation is

    (A'(0)y^2+B'(0)y+C'(0))*Q_y(0,y)=kappa.

Units of C[y] are constants. Therefore A'(0)=B'(0)=0, C'(0)!=0, and

    Q(0,y)=lambda*y+mu, lambda!=0.                  (T3)

Write h=ord_0 A>=2 and l=ord_0 B>=2, allowing l=infinity if B=0. Subtract the scalar C(0) from P and mu from Q; this does not change the Jacobian.

If h<2l, give x,y weights 2,-h. The least-weight part of P is

    P_0=a_h*x^h*y^2

of weight zero; ALL other P terms have strictly positive weight. By (T3), Q has least weight k<=-h. For every weight-k homogeneous H one has the literal identity

    J(x^h*y^2,H)=-k*x^(h-1)*y*H.                  (T4)

The least bracket term therefore is nonzero, has weight k+h-2<=-2, and cannot cancel with another row. This contradicts a constant Jacobian.

If h>=2l, give x,y weights 1,-l and put z=x^l*y. The least part is P_0=f(z), with f=b_l z if h>2l, and f=a_h z^2+b_l z if h=2l. All other terms have positive weight. Again k=min wt(Q)<=-l and

    J(f(z),H)=-k*x^(l-1)*f'(z)*H.                  (T5)

Since k<0 and f' is a nonzero polynomial, the least bracket term is nonzero of weight k+l-1<=-1. Contradiction. These cases include B=0, every multiplicity, and every lower coefficient.

We conclude

    gcd(A,B)=1.                                    (T6)

The critical input to (T4)-(T5) is the actual affine restriction (T3), obtained from the constant unit source. Without that restriction a leading kernel argument would not be enough. This is an original-ring termination argument, not an associated-graded no-slice assertion by itself.

## 3. Generic discriminant and the rational primitive equation

Put p=P, K=C(p),

    D(x)=B(x)^2-4A(x)C(x),
    R(x,p)=4A(x)p+D(x), Z=2A(x)y+B(x).

Then Z^2=R(x,p). By (T6), gcd(A,D)=1. If d=deg_x R>=1, R is primitive and irreducible in C[x,p]: it is a primitive linear polynomial in p over C[x]. It remains irreducible in K[x], and is separable there in characteristic zero. In particular it is squarefree and is not a square in K(x). The original field is therefore exactly

    C(x,y)=K(x,Z), Z^2=R,

not an auxiliary extension.

If d=0, A is constant and D is constant. Completing the square gives P=a(y+B/(2a))^2+constant, with an affine critical curve. This is incompatible with the Keller equation. Hence d>=1.

Express the actual polynomial Q in the quadratic field as

    Q=u(x,p)+v(x,p) Z, u,v in K(x).

On the original generic P-fibre,

    dQ=-kappa*dx/Z.

Taking invariant and anti-invariant parts for Z -> -Z gives u_x=0, hence u in K, and

    2R v_x+R_x v=-2*kappa.                         (T7)

This equation has retained the unit source.

A rational v cannot have a pole at a finite point where R is nonzero: its derivative would create an uncancellable pole of one higher order. At a simple root of R, a pole of v of order m>=1 would have nonzero leading multiplier 1-2m, again impossible in (T7). Thus v is polynomial in x over K.

For m=deg_x v>=0 and d=deg_x R>=1, the leading coefficient on the left of (T7) has multiplier 2m+d, which is nonzero, and degree m+d-1. A nonzero constant right side forces

    d=1, m=0, v=-2*kappa/R_x.                      (T8)

This is the last-nonzero-row obstruction, with no bound on Q or on an intermediate cancellation chain.

## 4. The remaining degree-one discriminant: two branches forbid the denominator

By d=1 write A=a_1 x+a_0 and D=d_1 x+d_0. If a_1!=0 put

    p_0=-d_1/(4a_1), gamma=4a_0*p_0+d_0.

Coprimality (T6) implies gamma!=0; otherwise D=-4p_0 A has the nonconstant factor A in common with it. Equations (T8) give

    v=-kappa/[2a_1(p-p_0)].                        (T9)

Work only in the legitimate localization T=C[x,A^-1,y]. The involution

    sigma(y)=-y-B/A, sigma(x)=x

preserves T and P, and sends Z to -Z. Since Q is polynomial, Q-sigma(Q) belongs to T. But (T9) makes this difference

    -kappa*Z/[a_1(P-p_0)].                         (T10)

Modulo P-p_0, one has Z^2=gamma!=0. The quotient T/(P-p_0) is nonzero: choose any complex x with A(x)!=0 and solve the quadratic in y. Therefore Z is not divisible by P-p_0 in T, contradicting (T10).

Equivalently, the two nonempty branches Z=+sqrt(gamma) and Z=-sqrt(gamma) over p_0 give opposite nonzero pole numerators; a single rational function u(p) cannot cancel both. They are not traced or summed together.

Thus a_1=0, so A=a in C*, and d_1=alpha!=0. Formula (T8) gives (T2). Its remaining u(P) is polynomial: a rational function in P lying in C[x,y] has no denominator, by Bezout applied to coprime numerator/denominator in C[p]. This proves (T1)-(T2).

## 5. All four inverse identities in the surviving sector

For independent U,V define polynomials

    Z0=-(alpha/(2*kappa))*(V-h(U)),
    I1(U,V)=(Z0^2-4a*U-beta)/alpha,
    I2(U,V)=(Z0-B(I1(U,V)))/(2a).                   (T11)

Every denominator here is a nonzero constant. The identity Z^2=4aP+alpha*x+beta and (T2) give separately

    I1(P,Q)=x, I2(P,Q)=y.

Conversely 2a I2+B(I1)=Z0 and (T1) give

    P(I1,I2)=U,
    Q(I1,I2)=h(U)-(2*kappa/alpha)Z0=V.

No birational-to-polynomial descent is left implicit in this sector.

## 6. Consequence for the ACTUAL Poisson surface

For n>=2, take arbitrary a(q),b(q),c(q) in C[q] and

    F=a(q)r+b(q)w+c(q).

On chart U_0 the exact pullback is

    F_0=a(q)q^n v_0^2+(b(q)q^n-a(q))v_0+c(q).      (T12)

A global bracket-one mate would restrict to a polynomial plane mate on U_0. If a is nonzero, the quadratic coefficient a(q)q^n is a NONCONSTANT polynomial. The theorem contradicts existence of that chart mate, without ever dividing by a(q). If a=0, F belongs to C[q,w] and X1's unbounded halfspace theorem excludes a global mate. Hence

    NO F=a(q)r+b(q)w+c(q) has a mate in B_n.         (T13)

This strictly removes the constant-a guard from R15-X1 Theorem R. It is not merely a larger finite search.

The r/w normal form has chart-v degrees 2*deg_r(F0) and 2*deg_r(F1)+1 in its two channels, which cannot cancel at the highest degree because their parities differ. Thus (T13) excludes EVERY first coordinate of chart-v degree at most two. By antisymmetry it excludes either coordinate of such degree. A surviving pair must have degree at least three in the Ga-orbit/chart variable in both coordinates, i.e. genuine wr or higher-r involvement after the normal form is reduced.

## 7. Evidence, falsifiers, scope

check_quadratic.py passed 649 exact assertions, independently comparing native Jacobians with the generic discriminant ODE, checking (T4)-(T5), both special-fibre branches, both Poisson charts, and every inverse identity in (T11). An initial comparison oracle had an erroneous factor two; its failing assertion was retained in this audit, the oracle was corrected to J(P,vZ)=-R v_x-R_x v/2, and the full reduced-complexity calibration run passed. An unnecessarily large expanded inverse calibration timed out; it was replaced by smaller exact controls, not reported as a pass.

The proof above is symbolic and unbounded; the finite calibration range is not its justification. General components of degree three or higher in the chart variable are NOT covered. In particular the kernel of the arbitrary mixed terminal operator from note 02 is not asserted to vanish. No unrestricted JC2 theorem or actual counterexample has been supplied by (T13).
