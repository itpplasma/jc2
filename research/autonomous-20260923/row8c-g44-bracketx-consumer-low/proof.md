# G44: the missing successor and a repaired column reduction

23 September 2026. AUTHOR-PROOF, conditional on the reviewed G44 edges and
polynomial reduction. Owner: row8c_g44_bracketx_consumer_astra_low.
This packet changes no authoritative state. Reader: the independent reviewer
and the controller selecting the next G44 consumer.

## Claim

On the exact admitted d=22,G44 chart of the two input packets, the reduced
polynomial pair can be subjected to the linear shear y -> y+alpha*x and,
if necessary, a constant translation of y. The resulting polynomials P,Q
satisfy

    [P,Q] = -kappa*x,
    deg(P,Q) = (22,33),
    P_top = c*y^16*(y+alpha*x)^6,
    Q_top = d*y^24*(y+alpha*x)^9,
    deg_x(P,Q) = (6,9),
    [x^6]P = c*alpha^6*y^16, [x^9]Q = d*alpha^9*y^24.

Here c,d,alpha,kappa are nonzero, and the same c,d,alpha occur in both top
and column formulas. Moreover their (3,-1) faces are

    p = x*y*a(z), q = x*b(z), z=x*y^3,
    deg a=5, deg b=8, a(0)b(0) != 0,
    2z*a*b' - 3z*a'*b - a*b = -kappa.                 (F)

This is a necessary column-and-face reduction, not a G44 exclusion. In
particular it does not meet GGHV22 Theorem 5.1's two-term leading-column
hypothesis. The original common-chart admission remains an input.

## Pinned inputs and source passages

The source packets are ../row8c-g44-original-frame-low/proof.md and
../row8c-g44-polynomial-consumer-low/proof.md, with their existing Luna
reviews. Use their exact source frame, chart assumptions, constants, and
Laurent automorphisms. GGV arXiv:1401.1784v3 Theorem 2.6 (printed p8) and
Proposition 8.2 (pp52--54) are read directly. GGHV arXiv:2204.14178v1
Proposition 4.1 (pp5--7) motivates the calculation, but its different
initial direction is not silently substituted. The freeze manifest pins
all these inputs. The proof uses two-variable Newton support and the plane
Jacobian; it makes no dimension-free claim.

## 1. Correct entrance after the lower-root shear

Write H,K for the Laurent Keller pair phi(P_original),phi(Q_original)
in the reviewed reduction, and retain (X,Y). Their (-1,4) forms are

    c X^2 Y^6 (YX^4-alpha)^16,
    d X^3 Y^9 (YX^4-alpha)^24.

Apply chi(Y)=Y+alpha*X^-4, chi(X)=X. This automorphism preserves the
constant bracket and nonnegative Y-exponents. The (-1,4) forms become

    c X^42 Y^16 (YX^4+alpha)^6,
    d X^63 Y^24 (YX^4+alpha)^9.

Their ends are (42,16),(63,24), with common normalized end A=(21,8),
and their starts remain (66,22),(99,33). Thus every hypothesis of
Proposition 8.2 is satisfied at rho1=(-1,4), m=2,n=3: a>b>0,
coprime unequal positive m,n, constant bracket, and carrier L(1).
Under the reviewed reciprocal substitution psi, chi is exactly the
polynomial linear shear y -> y+alpha*x. Polynomiality and the bracket
-x*kappa therefore persist, and the displayed ordinary top forms follow.

## 2. The extra aligned successor cannot be discarded

Let theta be the minimum next direction of chi(H),chi(K). If its ends
are aligned, Proposition 8.2(1) gives a common integral normalized end
A'=(a',b'), with

    0 <= b' < 8, 4b'-a' < 11, D=21b'-8a' > 0.       (1)

Theorem 2.6 supplies a theta-homogeneous Laurent polynomial F with
[F,ell_theta(chi(H))]=ell_theta(chi(H)), weight rho+sigma, and each end
of F either (1,1) or aligned with the respective end of chi(H).
The theorem applies because the proof of Proposition 8.2 gives
rho<0, rho+sigma>0 and positive face valuations.

There are two distinct auxiliary cases. If st(F) is aligned with A,
its integral position on the weight line through (1,1) gives

    D divides 13*gcd(21-a',8-b').                     (2)

Indeed the primitive step along that line is
(21-a',8-b')/g, and applying (-8,21) to
(1,1)+j(21-a',8-b')/g proportional to (21,8) yields
13*g-j*D=0. The finite bounds (1), (2), and a'!=b' leave exactly
(5,2),(13,5). The diagonal prohibition is Theorem 2.6(4).
The checker enumerates this complete finite interval exactly.

If st(F)=(1,1), F is not a monomial: a monomial proportional to XY
cannot have a genuine theta-edge as eigenvector unless theta=(-1,1),
which is outside this interval. Since rho<0 and F has nonnegative
Y-exponents, its other end has Y-coordinate zero. The primitive step
therefore has Y-step one: rho=-1. Consequently

    F=u*XY+v*X^(1-sigma), uv!=0,
    en(F)=(1-sigma,0).

Theorem 2.6(3) forces b'=0. The edge through (21,8) and (a',0) then
has sigma=(21-a')/8, an integer strictly between 21/8 and 4. Thus
sigma=3 and A'=(-3,0). This additional possibility is absent from
the published D18 calculation because its initial normal is (-1,3),
not (-1,4). Applying (2) to this case would be invalid.

For an explicit calibration put t=X^3Y and r=X^-6(t-c0)^16, c0!=0.
Then F=-(1/26)*X^-2(t-c0) has st(F)=(1,1) and [F,r]=r. The paired
face X^-9(t-c0)^24 has the same normalized ends. These are auxiliary
controls, not a claimed Laurent Keller pair. They refute the auxiliary
argument for simply deleting A'=(-3,0).

## 3. The extra successor is removable

In the A'=(-3,0) case write the P-face as X^-6 p(t), deg p=16,
p(0)!=0, t=X^3Y. The preceding auxiliary is X^-2(ut+v).
Direct differentiation of its eigenvector equation gives

    -2(ut+v)*p' + 6u*p = p.

The coefficient of t^16 forces u=-1/26. Thus
(t+v/u)p'=16p, so p is a nonzero scalar times (t-c0)^16,
with c0=-v/u !=0. The leading bracket between P and Q vanishes:
the two face weights are 6 and 9, with derivative loss 2, so it cannot
contribute to their constant bracket. The coprime ratio 2:3 then forces
the Q-face to be a nonzero scalar times X^-9(t-c0)^24.

Apply tau(Y)=Y+c0*X^-3, tau(X)=X. The faces become the single points
(42,16),(63,24). At (-1,4) this is a lower-weight shear and preserves
both earlier forms. It preserves the constant Laurent bracket and
nonnegative Y-exponents. Under psi it is the constant polynomial
translation y -> y+c0, which preserves polynomiality, bracket, and
ordinary top forms. Proposition 8.2 now applies at (-1,3) and A=(21,8);
it does not require its initial normal to be a genuine edge.
Its strict bound 3b'-a'<3 excludes (-3,0). The same auxiliary dichotomy
leaves only (5,2),(13,5) as possible aligned successors.

## 4. Aligned successors (5,2),(13,5) are impossible

Either such successor has direction (-3,8). Apply Proposition 8.2
again at that direction and the corresponding A. A further aligned
successor would have integral b''<b and

    8b''-3a'' < 1, a*b''-b*a'' > 0.

For A=(5,2) and A=(13,5) these inequalities admit no integral pair;
the checker enumerates the finite b'' intervals, including b''=0.
Thus the next successor must be nonaligned. Proposition 8.2(2) forces
ends {(-k,0),(k+1,1)} and (k+1)b<a, hence k=1.
But these ends and the respective normalized starts 2A,3A force the
same direction (-3,8), contradicting strict succession. This is the
published nonaligned-endpoint argument with every numerical entrance
verified for the current frame.

Therefore, after at most the one tau in section 3, the first successor
of (21,8) is nonaligned. Again k=1, and the assignments are

    en(P)=(2,1), en(Q)=(-1,0), theta=(-3,8).

These follow by comparing the two edge differences from (42,16) and
(63,24); the reversed assignment gives different directions. The
(-3,8) support values are respectively 2 and 3.

## 5. Polynomial columns and the exact face equation

Under psi, X^aY^b maps to x^(3b-a)y^b. Thus (-3,8)-weight becomes
(3,-1)-weight. The polynomial outputs have bounds

    i+j<=22, 3i-j<=2 for P;
    i+j<=33, 3i-j<=3 for Q.

Adding bounds gives i<=6 and i<=9. Equality forces j=16 and j=24,
respectively, and the known top forms give the nonzero column
coefficients in the claim. The nonaligned ends map to (1,1),(1,0).
Enumerating the lattice points on the (3,-1) faces now gives exactly
p=xy*a(xy^3), q=x*b(xy^3) with degrees 5,8 and nonzero constant terms.
The (3,-1) weight of their bracket is 2+3-(3-1)=3, equal to that of
-kappa*x; hence the full bracket identity forces the face bracket.
Independent direct differentiation gives

    [xy*a(xy^3),x*b(xy^3)]
      = x*(2z*a*b'-3z*a'*b-a*b),

proving (F).

## Remaining task

The necessary shape now has a monomial highest x-column, and its
(3,-1) face obeys (F). Neither statement alone gives the required
G44 contradiction. Any face-only exclusion must first test exact
solutions of (F); any full polynomial exclusion must retain the
ordinary top forms and the same retained bracket divisor x=0.
No arbitrary row-8c admission, full original Newton polygon, or
unrestricted JC2 conclusion is asserted.

## 6. Exact polynomial control kills a face-only exclusion

Equation (F) has exact degree-(5,8) solutions. Let r be either root of

    1291756832812537*r^2 - 314828451840*r + 150994944 = 0,

and set a(z)=sum a_i z^i with

    a0=1, a1=1,
    a2=(7084757953*r+21585920)/61274752,
    a3=(3334979739*r+2945024)/45956064,
    a4=(23873143*r+6144)/1436127,
    a5=r.

Set b0=1, and for n=1,...,8 define

    b_n = - sum_{i=1}^{min(n,5)}
                (2(n-i)-3i-1)*a_i*b_(n-i) / (2n-1).

Then b(z)=sum b_i z^i satisfies

    2z*a*b' -3z*a'*b -a*b = -1.

The coefficient field is the explicit quadratic number field Q[r]/(h).
The discriminant of h is negative, hence h is irreducible over Q, and
h(0)!=0. Direct exact reduction verifies b8!=0; its gcd with h is one.
The complete coefficient list is in control.json. The executable check.py
independently differentiates the actual bivariate polynomials

    p=xy*a(xy^3), q=x*b(xy^3)

and reduces every coefficient of [p,q]+x modulo h. Every coefficient is
zero. It also rejects the opposite sign and the deliberately changed
mate q+x. This verification does not trust the discovery Groebner basis.
Thus these are actual polynomial pairs with bracket -x, total degrees
(22,33), x-degrees (6,9), and precisely the required nonaligned face.

Their ordinary top forms are r*x^6*y^16 and b8*x^9*y^24. They do NOT
have the required G44 forms c*y^16*(y+alpha*x)^6 and its cube counterpart
with alpha!=0. The control therefore retires exactly the proposed
face-equation-only contradiction, even if polynomiality, exact bracket,
and both degree pairs are included. It does not refute a consumer using
the full ordinary top forms, or the original Laurent-source constraints.
A source shear changing the retained bracket divisor cannot repair this
missing hypothesis without changing the problem.

Discovery provenance: normalize a0=b0=a1=1, derive b1,...,b8 from the
coefficients of (F), and solve the remaining coefficients z^9,...,z^12
over Q with a5 saturated nonzero. Singular's degree-reverse-lexicographic
basis followed by FGLM produces the displayed quadratic and three linear
relations. The direct-lex attempt hit its 120-second limit (exit 124);
the later degree-reverse-lex/FGLM run completed. No classification of all
solutions, no a1=0 exclusion, and no universality is inferred from this
normalization. One exact surviving solution suffices for this route-kill.
