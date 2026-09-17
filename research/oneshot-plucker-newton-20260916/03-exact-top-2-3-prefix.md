# An exact polynomial prefix for actual top weights (2,3)

16 September 2026. PROVED-HERE using note 02; independent review pending. This concerns actual maximal weights 2 and 3, not arbitrary (2g,3g). Dividing a pair of weights by their gcd is NOT a proved polynomial normalization.

## Theorem

Let F,G in B_2=C[q,w,r]/(q^2 r-w(w-1)) have {F,G}=kappa!=0 and maximal weights 2,3. After nonzero constant rescaling and a legal triangular target change G -> G-cF, there are polynomials R!=0,A,C,D_j,E_j in C[w] and constants lambda,mu such that, with S=qR+A,

    F=S^2+C+sum_(j>=1) q^-j D_j,
    G=S^3+(3C/2+lambda)S+mu+3R D_1/2+sum_(j>=1)q^-j E_j.    (1)

The two sums are finite and T^ceil(j/2) divides BOTH D_j and E_j, where T=w(w-1). Moreover

    R(0)R(1)!=0,
    3C(0)/2+lambda !=0, 3C(1)/2+lambda !=0.                  (2)

These conclusions keep arbitrary negative tails. They do not produce a mate or say the remaining rows are soluble.

## 1. Top row and the new coefficient-divisibility step

The top bracket row gives 2HK'-3H'K=0. Unique factorization gives H=alpha R^2, K=beta R^3. Nonzero scalar rescaling normalizes alpha=beta=1, merely changing kappa to another nonzero constant.

Write F=q^2R^2+qa+b+q^-1D_1+... . We claim R divides a. Otherwise take a root alpha of R of multiplicity ell and ord_alpha a=h<ell. In u=1/q the exact cleared fibre equation is

    R(w)^2+u a(w)+u^2(b(w)-p)+sum_(j>=1)u^(j+2)D_j(w)=0.

Write R=(w-alpha)^ell U and a=(w-alpha)^h V, with U(alpha)V(alpha)!=0. Set e=2ell-h, u=tau^e, w=alpha+tau Z and divide by tau^(2ell). The initial polynomial is

    Z^h[U(alpha)^2 Z^e+V(alpha)].

Every nonzero root is simple. All other rows, including p, have strictly larger order because 2e>2ell. Note 02 excludes this actual escaping branch. Thus a=2RA with A polynomial, including repeated roots of R. Put C=b-A^2.

## 2. Solving, not guessing, the remaining high rows

The weight-5 bracket row forces the weight-2 term of G to be 3R^2 A+cR^2. Remove cF by the polynomial triangular target automorphism. The next row gives its weight-1 term as

    R(3A^2+3C/2+lambda), lambda in C.

The weight-3 row gives its weight-0 term as

    A^3+(3C/2+lambda)A+mu+3R D_1/2, mu in C.

A direct way to check completeness is to substitute (1): all bracket weights 6,5,4,3 vanish identically for arbitrary R,A,C,D_1. At each stage the homogeneous ambiguity respectively solves

    (G_2/R^2)'=0, (G_1/R)'=0, G_0'=0

in C(w). These give exactly c,lambda,mu, since the constants of d/dw are C. Terms G_-1 and below cannot affect these rows. Every negative coefficient retains its original T^ceil(j/2) divisibility, because the only changes were constant rescaling and subtraction of cF, actual polynomial operations in B_2. This proves (1).

## 3. Finite-line immersion guard

The surface lines L_j={w=j,r=0}, j=0,1, have q as parameter. The negative coefficients vanish at w=j, so (1) restricts to

    (F,G)|L_j=(s^2+c_j, s^3+(3c_j/2+lambda)s+mu),
    s=qR(j)+A(j), c_j=C(j).

If R(j)=0, the line is contracted, impossible for an etale morphism. If 3c_j/2+lambda=0, both derivatives with respect to s vanish at s=0, again contradicting the invertible differential. This proves (2).

## 4. Actual boundary cubics at roots of R

At a root alpha of R choose generic constant s!=A(alpha), let w=alpha+tau, and q=(s-A(w))/R(w). Then q tends to infinity and S=s exactly. The finite negative tails tend to zero. Through the literal phi_2 lift of note 02 these give actual escaping plane points and target limit

    gamma_c(s)=(s^2+c, s^3+(3c/2+lambda)s+mu), c=C(alpha).

The closed image is the irreducible cubic

    (V-mu)^2=(U-c)(U+c/2+lambda)^2.                        (3)

It is a node if 3c/2+lambda!=0 and a cusp otherwise. Unlike a graph isomorphic to A1, neither conclusion by itself triggers Chau's line-component theorem. We have produced an actual boundary image here; this is not an identification of raw leading powers with a finite target curve.

## 5. Exact falsifier to a purely Laurent or leading-row proof of JD

In the faithful localization C[q,q^-1,w], take

    F*=q^2 w^2+q^-1,
    G*=-(2/3)q^3 w^3-w.

Then {F*,G*}=1 EXACTLY, including every bracket row. With u=1/q and s=qw,

    F*=s^2+u, G*=s^3/3-F*s,
    s^3-3F*s-3G*=0.

The extension C(q,w)/C(F*,G*) has degree three: q,w generate C(u,s)=C(F*,s), and G* is a degree-three polynomial in s over C(F*). The distinct points (s,u)=(0,1),(sqrt(3),-2),(-sqrt(3),-2) all map to (1,0). All have u!=0.

This is NOT a B_2 pair and NOT a plane polynomial counterexample. The negative coefficient of F* is 1, whereas regularity in B_2 requires T|D_1. Thus F* fails precisely the global lattice condition. Its first actual cleared fibre equation is

    w^2+u^3-pu^2=0,

whose substitution u=tau,w=tau Z gives Z^2-p+tau. The parameter enters on the initial face; the constant-unit pre-parameter hypothesis of note 02 fails. This explicitly falsifies any attempt to deduce JD from constant bracket plus finite Laurent support plus common-power extreme terms alone.

The original pair becomes one-sided in its second coordinate, which is possible in the localization precisely because X1's regularity hypothesis is absent. No regularity or endpoint claim is silently extended from B_2 to the localization.

## Evidence

verify_newton_prefix.py executes 245 exact assertions: all literal decoder brackets for n=2..6, complete sample polynomial blowups, derivative/gcd guards, symbolic arbitrary-function high rows, exact constant bracket and collision of the localized control, and cubic elimination. The all-degree proofs are the arguments above and in note 02, not the finite parameter ranges.
