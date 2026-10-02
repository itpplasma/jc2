# Independent reconstruction: primitive pencil and necessary saturation divisor

2 October 2026. ACCEPT exact narrowing, not all-positive uniqueness.
Fresh algebraic reconstruction; no checker execution or source promotion.

## Frozen review input

Author artifact: sol-20261002-all-positive-falsifier.md, final SHA-256
`7cac8dabefec7742b7331cb5d8185a0c077ab3cd349545f90784737878bc2a35`.
The earlier author hash `741494271e3dfaaee3307a75ae5c265a141a8103c284d2187756538965858467`
was superseded by the actual-source model addition; the final hash was
independently measured before this review was written.
Base commit: `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`.
Full `git diff --binary HEAD` SHA-256 measured at review start, including
staged changes: `3e22c72aedc2a206dc029a0cb01c060215256b090ff3b1d64ce9238b6d088229`.

Quantifiers: EVERY E=A partial_x+B partial_y on C[x,y] with nonconstant
rational first integral H, constant divergence c=r+s, finite nonempty
zero set, and EVERY zero nondegenerate with identical coprime integer
eigenvalues 1<r<s. No source degree bound, inverse assumption, primitive
first-integral assumption, or additional source genericity is used.

## 1. Reconstruct the polynomial generator

Write H=F/G with coprime F,G in S=C[x,y], G!=0. Since H is nonconstant
in characteristic zero, its gradient is nonzero over L=C(x,y). Put

    W_x=G F_y-F G_y, W_y=F G_x-G F_x,
    d=gcd(W_x,W_y), V=(W_x/d,W_y/d).

At least one component of W is nonzero. Set gcd(0,f)=f up to a unit;
thus the exceptional one-component case is included. The identity
E(H)=0 says E is L-collinear with W and hence E=t V for t in L*.
To prove t polynomial, write t=a/b in lowest terms. Since both components
of tV belong to S, each irreducible factor of b divides both components
of V, unless it divides a. The latter is excluded by coprimality; the
former is excluded by primitivity. Therefore b is a unit and t belongs
to S. This proves polynomial extension of the scalar on the WHOLE source.

If t is nonconstant, its zero locus contains an affine curve over C,
and that complete curve lies in Z(E). Finiteness excludes it. Thus

    E=lambda V=lambda W/d, lambda in C*.               (P)

This step uses finiteness, not merely nondegeneracy at a selected subset.
No zero divisor is deleted. Dividing W by d is essential: W itself
can have entire divisors of zeros that the actual E does not have.

## 2. Independently verify the divergence certificate

Direct product differentiation gives

    div W = 2(G_x F_y-F_x G_y)=-2 J(F,G).

Differentiate W/d in the fraction field, then clear its denominator:

    div E=lambda*(d divW-W(d))/d^2=c,
    d divW-W(d)=(c/lambda)d^2.                         (C)

This is an exact polynomial identity; no localization is retained in
its conclusion. Normalizing d by a constant changes lambda accordingly
and leaves the assertion invariant.

## 3. Constant d yields equal eigenvalues, without a global inverse

If d=delta in C*, (C) gives

    J(F,G)=-c*delta/(2lambda) in C*.

Direct differentiation of F,G along W gives

    W(F)=-J(F,G)F, W(G)=-J(F,G)G.

Consequently E(F)=(c/2)F and E(G)=(c/2)G. More strongly,

    (W_x,W_y)^t=[[-G_y,F_y],[G_x,-F_x]](F,G)^t.

The displayed matrix has determinant J(F,G) in C*, so it is invertible
over S. The EXACT affine zero ideal of E is therefore (F,G).
At any of its zeros the derivative of (F,G) is invertible, and its
eigen-equations conjugate dE to diag(c/2,c/2). The required nonempty
zero set supplies such a point. This contradicts r<s.

Therefore d MUST be nonconstant. No polynomial inverse of (F,G) was
assumed, and no assertion that its fibers contain one point was used.

## 4. First-integral choice and exceptional presentations

The primitive polynomial generator V is intrinsic up to C*. For any
other nonconstant rational first integral H', its derivative also
annihilates the nonzero E. The two primitive polynomial generators are
L-collinear. Applying the denominator argument in both directions shows
that their multiplier and its inverse lie in S, hence the multiplier
is a constant. A primitive first integral is not required.

The raw divisor d is NOT invariant under arbitrary reparametrization.
For H'=H^k, k>=2, the coprime presentation F'=F^k,G'=G^k gives

    W'=k F^(k-1)G^(k-1) W,
    d' ~ F^(k-1)G^(k-1)d,

where ~ means up to a nonzero constant. Möbius reparametrizations change
W and d only by units. The necessity of nonconstant d nevertheless
holds for EVERY chosen coprime presentation under the hypotheses,
because the preceding equal-eigenvalue contradiction applies to each.
One must not treat the degree or multiplicities of d as intrinsic.

If H is polynomial, it is a polynomial invariant; at a positive node
its completed Taylor series has only its weight-zero constant term.
The nonresonant formal diagonalization is valid because 1<r<s are
coprime. Hence that polynomial is globally constant, a contradiction.
The same argument excludes reciprocal-polynomial H. Thus presentations
with constant F or constant G cannot occur under ALL requested hypotheses,
although the algebraic generator argument itself includes them.

## 5. Same-source weighted Euler calibration and surviving block

For an actual centered polynomial Keller pair P,Q, J(P,Q)=kappa,
H=Q^r/P^s has F=Q^r,G=P^s coprime. Exact expansion gives

    W=kappa P^(s-1)Q^(r-1) E.

The complete finite zero set of E implies its two coefficient polynomials
are coprime, so d~P^(s-1)Q^(r-1). Choose d=P^(s-1)Q^(r-1) and
lambda=1/kappa. Then

    E(d)=(2rs-r-s)d,
    J(F,G)=-kappa*r*s*d,
    divW=2*kappa*r*s*d,
    W(d)=kappa*(2rs-c)*d^2.

Thus (C) reads kappa*c*d^2=kappa*c*d^2 and is satisfied exactly.
The required nonconstant d is already present. This is a positive
calibration of the certificate, not an exclusion of Keller sources.

Review conclusion: ACCEPT (P),(C), exact constant-d zero ideal and
unequal-eigenvalue contradiction. The new necessary saturation-divisor
condition is universal but supplies neither a bound on |Z(E)| nor an
exclusion of finite-time boundary escape. The first remaining bridge
must use the nonconstant divisor d and complete source embedding to
control the actual unsaturated time field or every affine zero.
