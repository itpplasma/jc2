# Exclusion of the beta=5,s=12,r=10 zero-root normalized Cantor e=1 branch

11 September 2026. AUTHOR PROOF with an exact characteristic-zero polynomial
gcd certificate; independent review pending. Original unrestricted JC2 remains
OPEN.

This completes the two normalized Cantor classes left by
`primitive-zero-lambda-beta5-r10-singular-normalization.md`.

## 1. e=1 singular Cantor identity

Keep the primitive lambda=0 square core with

    beta=5, d=4, g=20, s=12,
    R=t^5(c10 t^5+c5),
    c10*c5!=0.

As in the singular-normalization theorem, put `U=Q/u^2`, deg U=4, and choose
`V0`, deg V0<4, with

    t^2 V0 == N mod U,
    f=t(c10 t^5+c5).

For normalized Cantor degree e=1,

    **f-V0^2=lambda t U, lambda in C(z)^*.**             (1)

Degree comparison forces `deg V0=3`. Write

    V0=a t^3+b t^2+c t.                                  (2)

The constant term vanishes because the right side of (1) is divisible by t.
The t^6 and t^5 rows give

    a^2=c10,
    lambda=-2ab,                                         (3)

so b!=0.  Explicitly,

    U=t^4+((b^2+2ac)/(2ab))t^3+(c/a)t^2
      +(c^2/(2ab))t-c5/(2ab).                            (4)

As before absorb the quotient in `t^2 V0 == N mod U` into a degree-eight K,
leading coefficient u:

    N=K U+t^2 V0.                                        (5)

Using `R=t^4 f`, equation (1) gives

    **u^2 H=K^2 U+2K t^2 V0-lambda t^5.**                (6)

## 2. Constant normalization

Divide b,c,u,K by the nonzero constant a and write `c5=a^2 m`; equation (6)
is independent of a. The monic-preserving constant t-rescaling

    Hs(T)=s^-20 H(sT),
    Ns(T)=s^-40 N(sT),
    Qs(T)=s^-60 Q(sT),
    Rs(T)=s^-80 R(sT)

preserves both square identities and scales the scalar bracket by `s^-99`.
The nonzero spectral ratio transforms as `m -> m s^-5`, so over C we may choose
`s^5=m`. It is therefore enough to work with

    **a=1, c5=1.**                                       (7)

Source characters are unchanged by these constant operations.

## 3. High-degree linear system

Write

    K=u t^8+k7 t^7+...+k0.

Degree collapse gives

    H=t^20+p15 t^15+p10 t^10+terms of degree <=6.        (8)

The rows at degrees 19,...,12 solve monically for k7,...,k0, with p15 as the
only nonzero target among those rows. The next forbidden rows are

    [t^11]H=[t^9]H=[t^8]H=[t^7]H=0.                     (9)

The normalized V0 covariance gives source characters

    b: +alpha,
    c: +2alpha,
    u: -2alpha == +3alpha  (mod 5).                      (10)

Since b,u are nonzero, introduce

    X=c/b^2,
    Y=u/b^3,
    Z=b^5.                                                (11)

These are source-invariant; X is allowed to vanish.

After substituting the monic high-row solutions and replacing b^5 by Z, each
row in (9), after removal of its common source-character monomial, has exactly

    D_i(X,Z)+A_i(X,Z)Y+C_i(X,Z)(Y p15)=0.                (12)

Thus no division by c or by a rank minor is used.

## 4. Exact consistency-minor certificate

Every solution of (12) makes all augmented 3x3 minors vanish. Let F0,F1 be the
primitive factors (after removing only rational content and the known nonzero
powers of Z) for row triples

    (t^11,t^9,t^8),
    (t^11,t^9,t^7).

The exact replay constructs them directly and gives

    deg_X F0=20, deg_Z F0=5,
    deg_X F1=21, deg_Z F1=5,                             (13)

with

    **gcd_Q[X,Z](F0,F1)=1.**                             (14)

Hence their common zero set has no curve component and is finite. A rational
coefficient-field branch must therefore have

    X,Z in C.                                             (15)

But Z=b^5 is nonzero, so b is itself a nonzero complex constant. This
contradicts its nontrivial actual source character

    b(zeta z)=zeta^(alpha)b(z),
    zeta^5=1,
    gcd(alpha,5)=1.                                      (16)

Therefore the e=1 class is empty.

## 5. Conclusion

**The beta=5,d=4,g=20,s=12,deg R=10 zero-root singular normalized Cantor e=1
branch is empty.**

Together with the e=0 theorem, the entire `c0=0,c5!=0` degree-ten singular
family is closed. Only the perfect-square overlaps remain in beta=5,s=12,r=10.

The polynomial gcd is exact self-check evidence for the author proof, not
independent review and not unrestricted JC2.
