# Complete edge substitution and the first nonlinear row obstruction

Status: AUTHOR-PROOF; independent review pending. This is preprocessing of
the full RNS system, not a universal exclusion or a new Newton-fan reduction.
The predictions were frozen in note 07 before the checker was run.

Write A=ru, B=su, and expand in x:

    P=x^A p0(y)+x^(A-1) p1(y)+x^(A-2) p2(y)+...,
    Q=x^B q0(y)+x^(B-1) q1(y)+x^(B-2) q2(y)+....

All coefficients are actual polynomials. In particular p0 is monic of degree
rv, and q0 has degree sv and leading coefficient beta!=0.

## 1. Complete shared-edge parametrization

The coefficient of x^(A+B-1) in the native Jacobian is

    A p0 q0' - B p0' q0=0.

Thus `(q0/beta)^r=p0^s`. One can see this by logarithmic differentiation
in C(y); both sides are nonzero monic polynomials, so the integration
constant is one. At every root alpha, unique factorization gives
`r ord_alpha(q0/beta)=s ord_alpha(p0)`. Since gcd(r,s)=1, there is a UNIQUE
monic a(y), of degree v, with

    p0=a^r, q0=beta*a^s.                            (1)

No root is assumed simple, and a(0) may vanish. Exchanging x,y gives a unique
monic b(x), of degree u, for the highest-y coefficients. Consequently the
complete edge substitution is

    P=x^(ru)*a(y)^r+y^(rv)*b(x)^r-x^(ru)*y^(rv)+P_int,
    Q=beta*(x^(su)*a(y)^s+y^(sv)*b(x)^s-x^(su)*y^(sv))+Q_int. (2)

Here P_int contains EVERY exponent with i<ru,j<rv except its constant,
and Q_int contains EVERY exponent with i<su,j<sv except its constant.
Independent target translations remove the constants. Formula (2) neither
discards nor duplicates any other coefficient: the subtracted corner corrects
the overlap of the two edges. Every RNS solution has exactly this form before
the optional centering below. Conversely retain ALL remaining native
Jacobian equations after (2); the resulting system is sufficient as well.

Write `a=y^v+a_(v-1)y^(v-1)+...` and similarly b. The invertible source
translation `y_old=y-a_(v-1)/v`, `x_old=x-b_(u-1)/u` centers both roots.
It preserves the closed rectangles and the leading coefficients, and its
Jacobian is one. Remove the new constants by target translations. Thus for
existence searching both next-to-leading root coefficients may be set to
zero. No nonconstant polynomial has been divided out. Over C, these monic
root coefficients retain all possible multiplicities and zero values.

If C0=(ru+1)(rv+1)+(su+1)(sv+1) is the original count after constants and
with beta,kappa and their inverse variables, the centered count is exactly

    C0-(r+s-1)(u+v)-2.                              (3)

The tradeoff is higher coefficient-equation degree, which the census reports.
This count is not a Krull-dimension or feasibility assertion.

## 2. First lower row and its complete kernel

Put `d1=r*q1-beta*s*a^(s-r)*p1`. Direct expansion of the coefficient
of x^(A+B-2), using (1), gives precisely

    a^(r-1) * (u*a*d1'-(su-1)*a'*d1)=0.             (4)

Since a is nonzero, the second factor is zero as a polynomial identity.
If d1 is nonzero, its root multiplicity at a root of a of multiplicity m is
`m*(su-1)/u`. This is integral iff u divides m. There are no other roots or
poles, as follows directly from the logarithmic derivative. Hence

    d1=0; or a=t^u and d1=c*t^(su-1), c in C*.       (5)

The monic t is unique when it exists; allowing c=0 includes the zero kernel.
In particular u not dividing v forces d1=0. When u=1 all monic a are
allowed and the displayed kernel must always be retained. Exchange u,v and
x,y for the other first edge row. These are literal rank-drop strata, not
genericity exclusions.

Equation (4) does NOT force divisibility of p1 by a^(r-1): with d1=0 one
can choose any p1 of degree <=rv and set `q1=(beta*s/r)*a^(s-r)*p1`.
The next nonlinear row must be used.

## 3. Second lower row, including the nonzero first kernel

Use rational functions only for the following exact identities, and keep
track of the eventual polynomial conclusion. Put

    R1=q1-(beta*s/r)*a^(s-r)*p1,
    R2=q2-(beta*s/r)*a^(s-r)*p2
          -beta*s*(s-r)/(2*r^2)*a^(s-2r)*p1^2,
    T2=R2-(su-1)/(ru)*a^(-r)*p1*R1.                 (6)

Equations (4) and the coefficient of x^(A+B-3) imply

    u*a*T2'-(su-2)*a'*T2=0.                        (7)

To verify it without a formal-source substitution, the latter coefficient,
after subtracting the exact expansion of the formal commuting term, is

    r*a^(r-1)*(u*a*R2'-(su-2)*a'*R2)
      +(ru-1)*p1*R1'-(su-1)*p1'*R1=0.

Substitute (6) and `u*a*R1'=(su-1)*a'*R1`; the terms involving R1 cancel.
All expressions initially belong to C(y); no Laurent expression is silently
declared a polynomial.

A nonzero rational solution of (7) has at a root of a of multiplicity m
the order `m*(s-2/u)`. This is NONNEGATIVE since s>=3 and u>=1. It has no
other poles, so T2 is polynomial. Its nonzero kernel exists exactly when
`u/gcd(u,2)` divides every root multiplicity of a. If a=t^(u/g), g=gcd(u,2),
then T2 is a constant multiple of `t^((su-2)/g)`. This includes every zero
and power stratum.

The other possibly problematic term in (6) is actually polynomial as well.
If R1=0 this is immediate. Otherwise (5) gives

    a^(-r)*R1 = constant * t^(u(s-r)-1),

whose exponent is nonnegative because s>r. Therefore (6), with q2,p2 and
T2 polynomial and beta*s*(s-r)/(2*r^2)!=0, proves the uniform constraint

    a^(2r-s) divides p1^2, whenever r<s<2r.          (8)

At a root of multiplicity m this says
`ord_alpha(p1)>=ceil((2r-s)*m/2)`. The repeated-root ceiling is essential.
For s>=2r this particular row gives no denominator divisibility; it is not
silently continued outside its scope. The exchanged equation gives the
analogous constraint on the first row below the highest-y edge.

## 4. Exact limit of the U2 implication

For r=2,s=3 and square-free a, (8) implies a divides p1. For a repeated
root it need not. Take u=2,v=4, a(y)=(y^2+1)^2, beta=1, and

    p1=y^2+1, p2=0,
    q1=(3/2)*a*p1, q2=3/8.

Then the three highest x-Jacobian rows vanish exactly, while a does NOT
divide p1. The two highest-y edges are also compatible, with b(x)=x^2.
Arbitrary terms of x-degree <=1 in P and <=3 in Q do not affect those three
highest x rows; one may in particular add a nonzero constant Jacobian seed
at the origin without repairing the remaining rows. This is a hostile partial
system, not a Keller pair. It refutes promotion of the first nonlinear
constraint to full U2 divisibility.

Consequently the reduction removes complete edge variables and supplies a
real uniform nonlinear valuation condition, but it has NOT made arbitrary
mixed rows saturated. Lower row coupling and the repeated-root case remain
the first load-bearing gap.
