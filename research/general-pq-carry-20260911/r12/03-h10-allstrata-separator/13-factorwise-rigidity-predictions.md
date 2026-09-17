# Predictions before the factorwise invariant-field rigidity proof

Date: 2026-09-16.
Status: predictions only; Sol invariant-field input is explicit.

Assume the exact R12/Sol input

    L=C(x,y),
    V=mP partial_P+nQ partial_Q,
    zeta=Q^m/P^n,
    L^V=C(zeta).                                        (P1)

Let

    Delta=Q^m-Lambda P^n=prod_i delta_i

be its reduced factorization in C[x,y], and let D_i=(delta_i=0).  The Keller
identity gives, generically on every component,

    ord_(D_i)(zeta-Lambda)=1.                           (P2)

Prediction: if `A in C[x,y]` is a nonzero V-eigenpolynomial

    V(A)=lambda*A,

then the multiplicities

    r_i=ord_(D_i)(A)

are ALL EQUAL.                                           (P3)

Reason to be proved: the norm theorem gives lambda rational.  Choose p>0 and
q in Z with p*lambda=q*mn.  Then

    A^p/Delta^q in L^V=C(zeta).

A rational function of zeta has the same order at every D_i over
zeta=Lambda because (P2) is unramified.  Hence p*r_i-q is independent of i.

Consequently every V-eigenpolynomial which clears the terminal Yhat pole on
all D_i is divisible by Delta^s0 with

    s0=ceil(E*c/rho),  rho=(m+n)E-1.                    (P4)

Writing A=Delta^s0*B gives

    V(B)=(lambda-s0*mn)B.                               (P5)

Since B is polynomial, hence integral over C[P,Q], Sol's no-integral-negative-
eigenfunction theorem should force

    lambda-s0*mn >= 0.                                  (P6)

Combined with s0*mn>c, this recovers the strong no-go:

    lambda>c.                                           (P7)

Thus NO polynomial V-eigenmultiplier—not merely a power of Delta—can clear
all unavoidable mixed-fibre poles while preserving a negative corrected
Euler weight, under the explicit invariant-field hypothesis (P1).

The proof must not infer constant cofactors for individual delta_i.  The
uniform multiplicity comes only from the invariant rational ratio.
