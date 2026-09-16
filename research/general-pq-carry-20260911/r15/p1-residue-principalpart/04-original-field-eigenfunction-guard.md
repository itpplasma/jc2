# Original-field eigenfunction guard: an exact same-pair auxiliary control

2026-09-16. AUTHOR-PROOF / NEGATIVE CONTROL; independent review pending.
This note consumes the independently reviewed R12-05 theorem at its exact
same-pair scope. It does not strengthen its hypothesis to target-field descent.
No normalized eigenfunction in the original L has been constructed by this lane.

## 1. Exact consumer retained

Pin: `5145e27f1709dce3d523189c653d9203278d06d1`,
`r12/05-review-sol-no-global-eigenfunction/01-clean-theorem.md`, Theorem 4.1.
For a polynomial Keller pair, an injective original-field embedding into
C(z)((tau)), terminal angular h,k with

    deg h=mE, deg k=nE, n h' k-m h k'=C0!=0,
    1<m<n, gcd(m,n)=1,

and cofinite irreducible target translates P0,Q0, the theorem excludes Y in
L* satisfying BOTH

    (m P0 D_P+n Q0 D_Q)Y=-(H/D)Y,
    iota(Y)=c tau^H(1+O(tau)), c in C*.

Rationality in the ORIGINAL field L is enough. Rationality in a completion,
in an auxiliary finite cover, or of each finite jet is not the same premise.

## 2. An exact control with the complete angular/eigenfunction equations

Take the genuine polynomial automorphism P=x,Q=y. Its four-inverse system
is A(U,V)=U, B(U,V)=V. Let

    h=z^2+1,       k=z^3+(3/2)z,
    iota(x)=tau^-2 h,       iota(y)=tau^-3 k.                  (1)

Then

    3 h' k-2 h k'=-3,
    J_(z,tau)(iota(x),iota(y))=3 tau^-6!=0.                  (2)

Thus (1) is an injective embedding of the ORIGINAL C(x,y) into C(z)(tau),
and supplies the exact terminal angular data m=2,n=3,E=D=H=1. The original
Euler field V=2x partial_x+3y partial_y extends to -tau partial_tau.
Consequently the AUXILIARY element Y_aux=tau satisfies EXACTLY

    V(Y_aux)=-Y_aux,
    Y_aux=tau,

with every higher correction coefficient zero. This is stronger than
agreement to any fixed principal-part or finite-jet depth.

The extension is finite: direct elimination gives

    4(x^3-y^2) tau^6-3x tau^2-1=0,
    z=y tau^3/(x tau^2+1/2).                                (3)

The displayed degree-six polynomial is an annihilating polynomial; its
irreducibility/minimal degree is not assumed or needed.

## 3. Why the normalized auxiliary element is NOT in the original field

Put

    r=y/x,  zeta=y^2/x^3,  R0=k/h,  psi=k^2/h^3.

The original field is C(r,zeta), since x=r^2/zeta,y=r^3/zeta, and
V=r partial_r. Hence its invariant field is exactly C(zeta). An original
Y with VY=-Y would satisfy Yr=f(zeta) for some rational f. Under (1),

    iota(Y)=tau f(psi)/R0.

The normalized leading coefficient c!=0 would therefore require
f(psi)=c R0. But

    h^3-k^2=(3/4)z^2+1.                                    (4)

Over psi=1 there are two finite points, the simple roots of (4), where
hk!=0 and R0 is a unit. There is also z=infinity, where R0 has a pole of
order one. A rational function of psi has at every point above 1 the
pullback order e_v(psi) ord_1(f). The finite unit forces ord_1(f)=0;
the pole at infinity then contradicts that order formula. Thus R0 is not
in C(psi) and the normalized original Y cannot exist.

The same proof excludes every positive power R0^a from C(psi). This is
an explicit replay of the reviewed same-fibre pole/unit obstruction, not
an appeal to an unreviewed rationality assertion.

## 4. Decisive scope of the falsifier

The control has an actual polynomial Keller pair, a dominant original-field
embedding, the exact angular identity, the exact Euler equation, and exact
normalized expansion in a finite auxiliary field. It has NO normalized
original-field eigenfunction. Therefore those completed/local identities
alone cannot establish the original-field premise of R12-05.

It is not an actual prepared nonautomorphic state and is not presented as
one. A proof that the actual native endpoint equations construct a rational
Y would immediately activate the reviewed theorem; no stronger target
completion descent is required. The puncture calculations in notes 01-03
produce residue-field elements and local principal parts, not such a Y.
Conflating these fields is precisely the failed mechanism recorded here.

## 5. Evidence

`check_eigen_inverse.py` verifies (2), (3) by both substitution and an
independent resultant, the finite-fibre unit conditions and unbounded
formulae at representative powers. The same suite checks polynomial
four-inverse assembly controls, including nonunit numerical kappa. It has
221 exact assertions, Python 3.13.5 / SymPy 1.14.0. The proof above is
unbounded; the finite powers are calibrations only.
