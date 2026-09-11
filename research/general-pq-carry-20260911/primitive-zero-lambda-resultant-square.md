# Resultant-square invariant for the primitive lambda=0 square system

11 September 2026. AUTHOR PROOF; independent review pending. This is an
independent global invariant of the finite square-reduction system

    A=H^2+N,
    N^2=HQ+R,

in the primitive lambda=0 branch, after `primitive-zero-lambda-intermediate-band.md`
has proved R in C[t^beta]. It is not a sector exclusion by itself.

## 1. Exact square identity

Since

    N^2-R=HQ,

we have the congruence

    N^2 == R  (mod H).                                    (1)

Taking the resultant with the monic polynomial H gives

    Res_t(H,R)=Res_t(H,N^2).                              (2)

The resultant is multiplicative in its second entry, hence

    **Res_t(H,R)=Res_t(H,N)^2.**                          (3)

This holds identically in the coefficient field and does not assume that any
of the resultants is nonzero.

If gcd(H,R)=1, both sides are nonzero and (3) says that the fixed-polynomial
resultant Res(H,R) is an exact square in the coefficient field.

## 2. The square root lies in the source-invariant field

The actual source-root symmetry gives

    H(zeta z,zeta^alpha t)=H(z,t),
    N(zeta z,zeta^alpha t)=N(z,t),
    zeta^beta=1.                                         (4)

Write

    g=deg_t H=beta*d,
    s=deg_t N.

Set

    U(z)=Res_t(H(z,t),N(z,t)).                            (5)

From (4),

    H(zeta z,t)=H(z,zeta^(-alpha)t),
    N(zeta z,t)=N(z,zeta^(-alpha)t).

For polynomials of t-degrees g,s,

    Res(f(c t),g(c t))=c^(g*s)Res(f,g).

Therefore

    U(zeta z)=zeta^(-alpha*g*s)U(z)=U(z),                 (6)

because beta divides g. Hence

    **U in C(x),  x=z^beta.**                             (7)

Combining (3),(7),

    **Res_t(H,R) is a square in C(x).**                   (8)

This is stronger than merely being a square in C(z).

## 3. Valuation parity

For every discrete valuation v of C(x), equation (8) gives

    **v(Res_t(H,R)) is even**                             (9)

whenever the resultant is nonzero. In particular the x=0 order and the pole
order at x=infinity are both even.

Thus any endpoint computation which determines either valuation to be odd
eliminates the corresponding non-descent branch immediately.

The statement is independent of the earlier derivative-resultant squeeze: that
closed lane used Res(A_t,B_t), whereas (8) concerns the fixed Euclidean
remainder R and the approximate square root H.

## 4. Fixed-factor form

Factor the constant polynomial R over C as

    R=c prod_i f_i(t)^(m_i).                              (10)

Then

    Res(H,R)=c^g prod_i Res(H,f_i)^(m_i).                 (11)

Consequently (8) imposes a parity constraint on the combined zero/pole divisor
of the finitely many functions Res(H,f_i) in C(x). If one irreducible factor
f_i occurs with odd multiplicity and its endpoint valuation is isolated from
the others, that valuation must itself be even.

This converts the remaining constant coefficients of R into explicit global
valuation data on the same x-line which already carries the two proper-power
endpoints.

## 5. Zero-resultant branch

If Res(H,R)=0 identically, then H and the fixed polynomial R have a nonconstant
common factor over C(z)[t]. Because R has constant coefficients, every such
factor is algebraic over C and divides R after passing to an algebraic closure.
This is a separate, highly special branch: H contains a fixed t-factor from R.
It must not be silently included in the nonzero-resultant parity argument.

A future attack may split accordingly:

1. Res(H,R)!=0: use the even-valuation condition (9) against the two endpoint
   symbols;
2. Res(H,R)=0: exploit the fixed common factor to force composition or reduce
   the effective square-root degree.

## 6. Scope

No endpoint valuation of Res(H,R) is computed here, so no contradiction is yet
claimed. The theorem supplies a new exact two-ended invariant for the finite
lambda=0 core, distinct from the already-refuted derivative-resultant interval
squeeze.
