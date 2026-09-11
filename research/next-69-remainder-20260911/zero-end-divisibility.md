# Zero-end divisibility for the beta=9, degree-16 remainder state

11 September 2026. AUTHOR PROOF using the recorded signed-strip leading-locus
theorem; independent review pending. This note treats only the x=0 end. It does
NOT assert a symmetric infinity statement.

## 1. Leading locus and the small t-remainder

Work in the signed-strip coordinates

    Delta=beta-alpha,
    x=z^beta,
    w=z^Delta t=xy+kappa,

for p=6,q=9,beta=9. Put d=gcd(6,9)=3. The existing descent theorem gives at
x=0

    Ahat(0,w)=G(w)^(p/d)=G(w)^2,                          (1)

where G is monic of degree beta*d=27 and has the recorded marked
(w-kappa)^(3Delta) factor.

Let D be the monic approximate sixth root of A, degree beta=9, and

    Dhat=x^Delta D(z,w/z^Delta).

The signed-strip filtered-division argument gives Dhat in C[x,w]. Let

    H(w)=Dhat(0,w),        deg H=9.                       (2)

At the current frontier

    A=D^6+R,        deg_t R=beta+s=16.                   (3)

After the hatted scaling, deg_w Rhat is still at most 16. Evaluating at x=0,

    Rhat(0,w)=G(w)^2-H(w)^6.                              (4)

Factor

    G^2-H^6=(G-H^3)(G+H^3).                              (5)

The second factor has degree 27 with leading coefficient 2. If the first
factor were nonzero, the product would have degree at least 27, contradicting
(3). Hence

    G=H^3,
    Rhat(0,w)=0.                                         (6)

Thus the x=0 leading polynomial is an exact sixth power at this frontier.

## 2. Divisibility down the Euclidean quotient chain

Write

    Rhat=Lhat Dhat+Ehat

with Dhat monic in w. Equation (6) and uniqueness of monic Euclidean division
at x=0 imply

    Lhat(0,w)=Ehat(0,w)=0.

Therefore

    x | Lhat,       x | Ehat.                            (7)

The polynomial-part quotient operation is C[x]-linear because Dhat is monic.
Hence the hatted quotient chain satisfies successively

    x^2 | Pihat,
    x^3 | Nhat,
    x^4 | Qhat.                                          (8)

For

    R3hat=Lhat*Nhat-Dhat*Qhat

both terms in the right side are divisible by x^4, so

    x^4 | R3hat.                                         (9)

No cancellation assumption is used.

## 3. Improved lower Laurent support of r0

From `signed-strip-r3-support.md`,

    R3hat=x^(18Delta) R3(z,w/z^Delta)

and the w^0 coefficient is

    x^(18Delta) r0(x).                                   (10)

Equation (9) therefore gives

    x^(18Delta) r0(x) in x^4 C[x].                       (11)

Equivalently the lowest possible x-exponent of the invariant Laurent
polynomial r0 improves from -18Delta to

    ord_x(r0) >= -18Delta+4.                             (12)

The previous upper support bound remains

    deg_x^+(r0) <= 18alpha.                              (13)

Thus

    supp_x(r0) subset [-18Delta+4, 18alpha].             (14)

For beta=9 this removes the four most singular Laurent coefficients from the
remaining scalar carry before any use of the forced-scalar constant rho.

## 4. Boundary of the statement

The dominant infinity analysis in the current repository gives a common-power
initial system, but not in this note the exact sixth-power factorization needed
to repeat (5). Therefore no upper-support improvement symmetric to (12) is
claimed here.

The next useful step is to combine (14), rho in C, and the constant-in-t
triangular R3 equation with the marked x=0 endpoint equations. A proof that the
remaining negative coefficients vanish would move r0 toward C[x] and could
make the two-end comparison substantially sharper.
