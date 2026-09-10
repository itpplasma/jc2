# No plane Keller pair with y degrees 2 and an odd integer greater than 1

Status: author proof checked in this lane from the proposed (2,3) mechanism; adversarial review remains appropriate before promotion. No total-degree bound and no rectangle theorem is assumed. This is a degree-in-one-variable theorem, not unrestricted JC2. No novelty priority is claimed.

## Statement and normalization

Let P,Q belong to C[x,y], with deg_y P=2 and deg_y Q=2r+1, r>=1. Then [P,Q]=P_x Q_y-P_y Q_x cannot be a nonzero constant. The coefficients may have arbitrary x degree.

Write P=A(x)y^2+... and Q=B(x)y^(2r+1)+..., with A,B nonzero. The highest y coefficient of a constant bracket gives

    (2r+1) A' B - 2 A B'=0.

Hence B^2/A^(2r+1) is a nonzero constant in C(x). Valuations show A has even multiplicities and B has the corresponding multiples of 2r+1. Constant target scalings therefore arrange A=h^2 and B=h^(2r+1), where h is a nonzero polynomial. Such scalings preserve nonzero constant bracket.

Write P=h^2y^2+D(x)y+C(x), and define k=D/(2h), t=hy+k, u=C-k^2 in C(x)[y]. Then P=t^2+u and Q is monic of t degree 2r+1. Holding t fixed in the x derivative gives

    [P,Q]_(x,y)=h (u' Q_t - 2t Q_x).                  (1)

## Complete coefficient integration with all lower parameters

For j>=0 define

    R_j(t,u)=sum_(ell=0)^j binom(j+1/2,ell) u^ell t^(2j+1-2ell).

This is the polynomial part in t of (t^2+u)^(j+1/2). Direct cancellation gives

    (partial_t-2t partial_u)R_j=binom(j+1/2,j)u^j.      (2)

The same operator annihilates (t^2+u)^s. Every Q for which u'Q_t-2tQ_x is independent of t therefore has the unique form

    Q=A_0(t^2+u)+sum_(j=0)^r lambda_j R_j(t,u),         (3)

where A_0 is in C[z], every lambda_j is constant, and lambda_r=1.

Here is a direct proof of completeness, retaining all integration constants. If a current polynomial remainder in t has top degree d and leading rational coefficient q_d(x), the t^(d+1) coefficient of u'Q_t-2tQ_x is -2q_d'. Thus q_d is constant. For even d=2s subtract q_d(t^2+u)^s; for odd d=2j+1 subtract q_d R_j. The bracket of the remainder remains independent of t by (2). Descending induction ends in a constant scalar. The distinct leading t degrees prove uniqueness.

Combining (1)--(3) with constant bracket c !=0 yields

    h u' F(u)=c,
    F(z)=sum_(j=0)^r lambda_j binom(j+1/2,j)z^j.       (4)

F has degree exactly r with nonzero leading coefficient.

## Polynomial descent of the completed-square shift

At y=0, t=k and t^2+u=C, so polynomiality of Q implies

    Q(x,0)=A_0(C)+sum_(j=0)^r lambda_j R_j(k,C-k^2).   (5)

Suppose k has a finite pole of order e>0. C is regular there. The coefficient of the highest power k^(2j+1) in R_j(k,C-k^2) is

    c_j=sum_(ell=0)^j (-1)^ell binom(j+1/2,ell)
       =(-1)^j binom(j-1/2,j) !=0.                    (6)

Every term with a positive power of C has smaller pole order, and terms with j<r have pole order at most (2r-1)e. Since lambda_r=1, the unique term of order (2r+1)e in (5) has nonzero coefficient c_r. It cannot cancel against A_0(C), which is regular. This contradicts polynomiality.

Thus k has no finite poles, so k and u=C-k^2 belong to C[x]. This is polynomial descent, not an assumption that individual Laurent terms vanish.

## Final contradiction

If u is constant, the left side of (4) is zero. If deg u=d>=1, that side has degree

    deg h + (d-1) + r d = deg h + (r+1)d - 1 >= r >=1.

Its leading coefficient is nonzero. Hence (4) cannot be a nonzero constant, proving the theorem.

## The (2,3) specialization and application boundary

Here R_1=t^3+(3/2)ut and R_0=t. Formula (3) becomes

    Q=t^3+a t^2+(3u/2+beta)t+a u+gamma,
    h(3u/2+beta)u'=c.

At y=0 this is Q(x,0)=-k^3/2+(3C/2+beta)k+aC+gamma. The cubic term uniquely dominates at any pole of k, recovering the proposed proof with its signs and constants.

The theorem applies only after independently justified polynomial coordinates establish the stated degrees. Any rectangle/width theorem connecting a leading-factor pattern to those degrees is a separate premise; it is neither assumed nor proved here.

## Inversion corollary: a component quadratic in one variable

Let P,Q be any polynomials in C[x,y] with deg_y P=2 and [P,Q]=c_0 !=0. There is no restriction on deg_y Q or on the x degrees. Then (P,Q) has an explicit polynomial inverse.

Keep P fixed. Write its leading y coefficient as A(x). If the current mate has even y degree 2s>=2 and leading coefficient B(x), its highest bracket coefficient gives

    s A'B-A B'=0,

so B/A^s is a nonzero complex constant b. Replace the current mate by itself minus b P^s. This preserves the bracket and strictly decreases its y degree. Iterating these finite polynomial target shears produces

    R=Q-S(P),  S in C[z],

whose y degree is odd or zero. Degree zero is impossible: [P,R]=-P_y R'(x), and the coefficient of y is -2A R'; if this vanishes then R'=0 and the bracket is zero. Every odd degree greater than one is excluded by the theorem above. Therefore deg_y R=1.

Write R=B(x)y+E(x), with B nonzero. Its highest bracket coefficient gives A'B-2AB'=0. Thus

    kappa=A/B^2 is a nonzero complex constant.

Normalize only the first target coordinate: P_*=P/kappa. Set h=B and let D(x) be the coefficient of y in P. In C(x)[y] define

    k=D/(2 kappa h),  t=hy+k,
    u=P(x,0)/kappa-k^2.

Then P_*=t^2+u and R=t+a(x), where a=E-k is initially rational. The bracket identity gives

    c_0/kappa=h(u'-2a't).

Comparing t coefficients proves a'=0, so a is a complex constant, and h u'=c_0/kappa. Since R is polynomial, k=E-a is polynomial. Hence u is polynomial as well. A product of two nonzero polynomials h and u' is a nonzero constant, so

    h in C^*,  u=u_1 x+u_0,  u_1 in C^*,
    h u_1=c_0/kappa.

This gives the exact normal form, with all target shears and scalings recorded:

    P=kappa[(hy+k(x))^2+u_1 x+u_0],
    Q=hy+k(x)+a+S(P).

For original target variables (U,V), define

    r=V-S(U),
    X(U,V)=[U/kappa-(r-a)^2-u_0]/u_1,
    Y(U,V)=[r-a-k(X(U,V))]/h.                         (7)

All denominators in (7) are nonzero complex constants, so X,Y are polynomials. Substituting P,Q into (7) gives r=hy+k(x)+a, then X=x and Y=y. Conversely hY+k(X)=r-a, so the displayed normal form gives P(X,Y)=U and Q(X,Y)=r+S(U)=V. These calculations verify all four component inverse identities.

This corollary is frozen for independent audit together with the odd-degree theorem. It uses no total-degree bound and assumes no rectangle theorem. Any use of a geometric leading-factor condition to deduce deg_y P=2 still requires its own independently verified adapter.
