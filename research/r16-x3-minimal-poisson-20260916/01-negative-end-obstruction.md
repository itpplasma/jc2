# R16-X3: the first source coefficient at the negative end

Status: AUTHOR-PROOF, independent review pending. 16 September 2026.
Terminal producer: OPEN. No bracket-one pair and no JC2 counterexample is claimed.

## Theorem: negative extrema cannot be coprime

Let B2=C[q,w,r]/(q^2 r-w(w-1)), with {q,w}=q^2, and let F,G be actual finite elements with {F,G}=kappa != 0. Suppose their minimum q-weights are -a,-b, where a,b>0. Then

    gcd(a,b)>1.                                      (1)

There is no bound on either maximum weight, on the number of intervening rows, or on any coefficient's degree in w. This excludes every coprime pair of NEGATIVE extrema, including (-2,-3). It does NOT exclude actual POSITIVE maxima (2,3) with noncoprime negative extrema. Dividing the weights by their gcd is not a permitted normalization.

## 1. Literal membership and the lowest row

Put T=w(w-1). A weight-i term is q^i f_i(w), and membership in B2 is equivalent to

    T^max(0,ceil(-i/2)) | f_i.

For an actual pair all rows are

    sum_(i+j=k-1) [i f_i g_j' - j f_i' g_j] = kappa*[k=0].  (2)

In particular the unique weight 1-a-b is negative. Its equation is

    -a f_-a g_-b' + b f_-a' g_-b = 0.

Write d=gcd(a,b). Factorization in C[w], including the constant-coefficient strata, gives

    f_-a=c h^(a/d), g_-b=c' h^(b/d), c,c' != 0,
    T^ceil(d/2) | h.                                 (3)

For example, if ord_0(h)=m, then (a/d)m >= ceil(a/2), hence the integer m is at least ceil(d/2). The same argument applies at 1. Constant rescaling of F removes c; its effect on kappa is harmless. This is a reconstruction of U1's regular-root lemma, not an assumption of equivariance.

## 2. The exact first inhomogeneous coefficient

Let K=C(w), choose y with y^d=h, and put E=K(y). Work FORMALLY at q=0, setting

    H=F^(1/a)=y/q+O(1).

The formal inversion q=y/H+O(H^-2) exists over E. Neither y nor H is asserted to belong to B2. Substitution of the finite Laurent polynomial G produces

    Ghat(H,w)=sum_j c_j(w) H^j, c_j in E,

bounded above in H-degree. On the fixed-F, equivalently fixed-H, formal fibre, the full bracket says

    partial_w Ghat|H = kappa/(q^2 F_q)
                    = -kappa/(a y) H^(1-a)+O(H^-a).   (4)

Here F_q=-a y^a q^(-a-1)(1+O(q)), which gives the displayed coefficient without suppressing a possible cancellation. In particular

    c_(1-a)' = -kappa/(a y).                         (5)

All coefficients above this one have derivative zero. Equation (5) is a consequence of an ACTUAL pair and the complete bracket identity; it does not replace decomposability by the linear equation beta(xi)=1.

## 3. Why d=1 is impossible

When d=1, y=h and c_(1-a) belongs to C(w). Thus 1/h would have a rational primitive.

Lemma. If a nonconstant polynomial h has at least two distinct roots, 1/h has no rational primitive.

Proof. A simple root already gives a nonzero residue. Otherwise write the multiplicities of the k distinct roots as m_i>=2 and M=sum m_i. Any rational primitive has precisely a pole of order m_i-1 at each such root and no other finite poles. Its derivative is O(w^-M), so after subtracting its value at infinity the primitive has a zero there of order exactly M-1. Its total finite pole degree is only sum(m_i-1)=M-k. The zero degree cannot exceed the pole degree. Therefore M-1<=M-k, forcing k<=1, a contradiction. This also covers an arbitrary mixture of simple and multiple roots, by the initial residue observation.

Since (3) makes both 0 and 1 roots of h, (5) proves (1).

## 4. A stronger necessary equation for every gcd

For arbitrary d, (5) implies existence of a POLYNOMIAL v(w) satisfying

    d h v' - h' v = d h.                            (6)

Proof. Normalize J=-a*c_(1-a)/kappa, so J'=1/y. Let e=[E:K] and define

    v=Tr_(E/K)(y J)/e in K.

The derivation extends uniquely to the separable extension E and commutes with trace. Since y'/y=h'/(d h), differentiation gives

    v' - h'v/(d h) = 1.

No irreducibility of Z^d-h is required. A pole of v of order s>0 at a root of h of multiplicity m would have leading multiplier -s-m/d, which cannot vanish. A pole away from h's roots is equally impossible. Thus v is a polynomial.

At every root alpha of h of multiplicity m:

    v(alpha)=0, m!=d, v'(alpha)=d/(d-m).             (7)

Every zero of v is simple; zeros not belonging to h satisfy v'=1. Because v vanishes at 0 and 1, N=deg v>=2. Comparing highest degrees in (6) then yields

    deg h=d N >=2d.                                (8)

These are necessary conditions, NOT a converse to existence of a Poisson pair. In particular the rational-primitive obstruction genuinely changes when d>1: for d=2, h=w^3(w-1), v=2w(w-1) satisfies (6). This is a control against falsely extending (1) to every gcd.

## 5. Minimal angular degree before the endpoint-image guard

If deg h=2d, (6) forces v=A T. Consequently

    h=c w^m (w-1)^(2d-m),
    v=d T/(m-d),
    ceil(d/2)<=m<=2d-ceil(d/2), m!=d.               (9)

Indeed v has only the two zeros 0,1, so h has no other roots; the two equations in (7) determine its multiplicities. These formulas give all possibilities at this angular degree, not just tested examples. For d=2, only h=c w^3(w-1) or its reflected version survives (6). Note 02 excludes these as actual pairs when the minima are (-4,-6), using the original-plane endpoint image.

## Provenance and verification boundary

Read at startup: main 9da00616268507be84b6c548bdf1ef222c43dde5; X1 777467962092a1060b9a8e94de28f9f89c12368c; HC2 5f3e63293b7c8fababd4f3609978ca9780dfba6b; U1 522ed2acfebb32e5758d2e306d1b3defc82b6b78; one-shot Pluecker/Newton 7574fda5ad0636b89e988bd2ee53bc2959aa42d2. The R14-X2 native producer was read on its actual worker branch because its 04 file was absent from the integrated main directory.

The replay independently checks the literal bracket, the symbolic source coefficient for (-2,-3), the all-parameter identities behind (6)/(9), and the endpoint/minimal-root calculations in note 02. These tests supplement the proofs, not a finite-degree inference. No universal quadratic Pluecker separator was sought.
