# Whole-edge divisibility from the retained fifth-remainder forcing

DISCOVER: exact actual-source narrowing. Fresh Luna review pending.
2 October 2026. Scratch only; controller owns integration and promotion.

## Quantified input, including the edge hypotheses

Retain ONE actual Keller pair in S=C[x,y], with J(P,Q)=kappa!=0,
and the reviewed primitive r=2,s=3,g=1 endpoint:

    p>q>=2, gcd(p,q)=1, M=x^p*y^q, D=p+q,
    a*beta*kappa!=0,
    P=W^2+A, Q=beta*W^3+(3*beta/2)*W*A+B.

Use the committed endpoint under
research/jobs/B0/rns-polynomial-extension/coefficient-coupling/
coupled-gap-primitive-root-20261002/.
Its source rectangles say W,A,B have x degree<=p and y degree<=q;
M is the unique northeast corner of W, and that corner is absent from A,B.
In particular

    [x^p]W=y^q, [y^q]W=x^p,
    A_p(y):=[x^p]A has degree<=q-1,
    A^q(x):=[y^q]A has degree<=p-1.                 (1)

Use its SAME formal root and gap, in the injective coefficient carrier
C[[X,Y]][X^-1,Y^-1], X=1/x,Y=1/y:

    rho=W+epsilon,
    epsilon in (X,Y)*C[[X,Y]],
    delta=beta*rho^3+a/rho-Q
         =Cgap*xy*M^-2*(1+XY*G),
    Cgap=-kappa/[2*(p-q)], G in C[[X,Y]].           (2)

No root membership in Frac(S), branch evaluation, monicity of the source
map, generic-center transfer, or target-coordinate status of W is assumed.
q=1 is outside the input and is not imported.

## Exact fifth remainder and separate coordinate caps

Set c=3*beta/8, d=9*beta/4 and define actual source polynomials

    Z3=W*B-c*A^2-a,
    Z5=B^2+d*A*Z3.

For the following edge theorem, nonconstancy of Z3 or Z5 is unnecessary.
Direct expansion of the actual definitions gives

    A=2W*epsilon+epsilon^2,
    B0=(3*beta/2)*W*epsilon^2+beta*epsilon^3,
    r=a/rho-delta, B=B0+r,
    Z5=(3*beta^2/16)*W*epsilon^5+(5*beta^2/32)*epsilon^6
       +2*B0*r+r^2+d*A*a*(W/rho-1)-d*A*W*delta.   (3)

Here deg_x means the largest source x exponent, and deg_y similarly.
They are well-defined upper bounds in this completion even though a
coefficient may be an infinite Laurent series in the OTHER variable.
The support in (1),(2), not merely ordinary degree, gives

    deg_x epsilon<=0, deg_y epsilon<=0,
    deg_x rho^-1=-p, deg_y rho^-1=-q,
    deg_x delta=1-2p, deg_y delta=1-2q.

Thus the nonleading terms in (3) have the following coordinate bounds:

    term                           x degree <=    y degree <=
    epsilon^6                           0              0
    B0                                  p              q
    r                                  -p             -q
    2*B0*r                              0              0
    r^2                                -2p            -2q
    A*a*(W/rho-1)                       0              0
    A*W*delta                           1              1

For the penultimate row, W/rho-1=-epsilon/rho. These bounds keep EVERY
a and delta forcing term. Since p>=3 and q>=2, none can reach x^p or y^q.

## Theorem: whole edge coefficients, not just ordinary top forms

Taking [x^p] in A=2W*epsilon+epsilon^2 gives

    [x^0]epsilon=A_p(y)/(2*y^q).                   (4)

Indeed epsilon^2 has x degree<=0<p, and the only x^p contribution to
W*epsilon uses [x^p]W and [x^0]epsilon. The latter lies in Y*C[[Y]],
consistent with degree A_p<=q-1. Using the termwise caps above in (3),

    [x^p]Z5=(3*beta^2/512)*A_p(y)^5/y^(4q).       (5)

The left side belongs to C[y], because Z5 is an actual polynomial.
Consequently y^(4q) divides A_p(y)^5 in C[y]. Likewise, taking [y^q],

    [y^q]Z5=(3*beta^2/512)*A^q(x)^5/x^(4p),
    x^(4p) divides A^q(x)^5 in C[x].              (6)

Unique factorization yields the exact whole-edge restrictions

    y^ceil(4q/5) divides [x^p]A,
    x^ceil(4p/5) divides [y^q]A.                  (7)

Zero edge coefficients satisfy (7); no division by a potentially zero
coefficient was used. This constrains ALL coefficients along the two
outer edges, not just a single exposed positive-weight face.

## Uniform consequences, including the former D=5 exception

If 2<=q<=4, then ceil(4q/5)=q. Together with degree A_p<=q-1,
this forces A_p=0, hence deg_x A<=p-1. If 3<=p<=4, the symmetric
edge vanishes and deg_y A<=q-1. These are uniform strip consequences;
they do not exclude the complete q=2 family or larger p classes.

For D=5, p>q>=2 and gcd(p,q)=1 force p=3,q=2. Both edges vanish,
so A has x degree<=2 and y degree<=1, hence deg A<=3. The independently
checked Z3 theorem gives deg A>2D/3=10/3, hence deg A>=4. Contradiction.
Thus this entire D=5 endpoint is excluded without coefficient enumeration.

There is no allowed p>q>=2 coprime pair with D=6. Combined with the
frozen odd-remainder theorem for D>=7, the surviving primitive r2s3g1
source therefore has D>=7 and deg A>4D/5, with M^4 dividing A_top^5.
The only other allowed p<5 case is p=4,q=3. Both edges again vanish,
so deg A<=(p-1)+(q-1)=5, contrary to deg A>4D/5=28/5. Consequently
every surviving endpoint has p>=5. This combination still leaves the
high-degree sources open.

The proof does not extend the odd Padé prefix, discard forcing, produce
an invariant line, replace the original target pair, or settle general
r,s,g endpoints. Its first remaining implication is to use the complete
lower-coefficient source system to obtain an invariant line, another
lawful reduction, or an independent contradiction.
