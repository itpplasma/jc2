# Exclusion of the beta=5,s=12,r=10 zero-root normalized Cantor e=0 branch

11 September 2026. AUTHOR PROOF with an exact characteristic-zero polynomial
gcd certificate; independent review pending. Original unrestricted JC2 remains
OPEN.

This continues
`primitive-zero-lambda-beta5-r10-singular-normalization.md` and treats its
trivial reduced Cantor class.

## 1. Singular normalization and the e=0 identity

Keep

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    beta=5, d=4, g=20, s=12,
    R=t^5(c10 t^5+c5),
    c10*c5!=0.

Put

    u=lc_t(N),
    U=Q/u^2,
    deg U=4.

The preceding singular-normalization theorem proves `U(0)!=0` and constructs a
polynomial `V0`, deg V0<4, such that

    t^2 V0 == N mod U,
    U | V0^2-f,
    f=t(c10 t^5+c5).

In the normalized Cantor e=0 class,

    **f-V0^2=lambda U, lambda in C(z)^*.**               (1)

Degree comparison gives `deg V0=3`.  Write

    V0=a t^3+b t+c.                                      (2)

The t^6 and t^5 coefficients of (1) give

    a^2=c10,
    [t^2]V0=0,

and the t^4 coefficient gives

    lambda=-2ab.                                         (3)

Thus b!=0.  Since U(0)!=0, the constant term in (1) also gives c!=0.
Explicitly,

    U=t^4+(c/b)t^3+(b/(2a))t^2
      +((2bc-c5)/(2ab))t+c^2/(2ab).                      (4)

The relation `t^2 V0 == N mod U` lets us absorb the quotient into a degree-eight
polynomial K, with leading coefficient u, so that

    N=K U+t^2 V0.                                        (5)

Using `R=t^4 f` and (1), the Euclidean square identity becomes

    **u^2 H=K^2 U+2K t^2 V0-lambda t^4.**                (6)

## 2. Constant normalizations

First divide the coefficient variables in (2),(5) by the nonzero constant a:
write

    V0=a(t^3+b t+c),
    K=a Kbar,
    u=a ubar,
    c5=a^2 m.

Equation (6) is then independent of a. This is only a change of constant
coordinates; it does not alter source characters.

There is also the standard monic-preserving constant t-rescaling

    Hs(T)=s^-20 H(sT),
    Ns(T)=s^-40 N(sT),
    Qs(T)=s^-60 Q(sT),
    Rs(T)=s^-80 R(sT).                                   (7)

It preserves `N^2=HQ+R` and multiplies both terms of the scalar bracket by the
same nonzero factor `s^-99`.  Under (7), the nonzero spectral ratio m transforms
as

    m -> m s^-5.                                         (8)

Because C is algebraically closed, choose s with `s^5=m`.  After the harmless
constant coordinate renaming above, it is therefore sufficient to prove the
case

    **a=1, c5=1.**                                       (9)

No branch is lost and source characters are unchanged.

## 3. The four forbidden high coefficients are a linear 4x2 system

Write

    K=u t^8+k7 t^7+...+k0.                               (10)

The degree-collapse theorem gives

    H=t^20+p15 t^15+p10 t^10+terms of degree <=6,        (11)

with p15,p10 in C.  In (6), the eight rows at degrees

    19,18,17,16,15,14,13,12

solve successively and monically for `k7,...,k0`; at degree 15 the target is
p15 and all other listed targets are zero. No coefficient parameter is
inverted.

The next forbidden high coefficients are

    [t^11]H=[t^9]H=[t^8]H=[t^7]H=0.                     (12)

Source covariance of V0 is

    V0(zeta z,zeta^alpha t)=zeta^(-2alpha)V0(z,t),
    zeta^5=1.

Hence b,c and u have characters respectively

    -3alpha, -2alpha, -2alpha  (mod 5).                  (13)

Because b,c,u are nonzero, introduce the source-invariant coordinates

    X=c/b^4,
    Y=u/b^4,
    Z=b^5.                                                (14)

After substituting the monic solutions from (10)-(11), replacing `b^5` by Z,
and removing the common nonzero source-character monomial from each row, every
row in (12) has exactly the affine-linear form

    D_i(X,Z)+A_i(X,Z)Y+C_i(X,Z)(Y p15)=0.                (15)

Thus the four equations are a linear system in the two auxiliary quantities

    Y,  W:=Y p15.                                        (16)

No division by a rank minor is used.

## 4. Exact gcd certificate

Every actual solution of the four equations (15) makes every 3x3 augmented
minor vanish.  Let F0 and F1 be the primitive factors, after removing the known
nonzero rational and Z-powers, of the minors from row triples

    (t^11,t^9,t^8),
    (t^11,t^9,t^7),                                      (17)

respectively.  The exact construction is frozen in
`check_beta5_s12_r10_e0_certificate.py`.

The two polynomials satisfy

    deg_X F0=20, deg_Z F0=13,
    deg_X F1=21, deg_Z F1=14,                            (18)

and exact characteristic-zero polynomial gcd gives

    **gcd_Q[X,Z](F0,F1)=1.**                             (19)

Therefore F0 and F1 have no common irreducible curve component over C. Their
common zero set in A^2 is finite.

Any rational coefficient-field branch z -> (X(z),Z(z)) satisfying the square
system has image in this finite set. Since P^1 is irreducible,

    X,Z in C.                                             (20)

But Z=b^5 is nonzero, so b itself is a nonzero complex constant.  This
contradicts its actual source character from (13):

    b(zeta z)=zeta^(-3alpha)b(z),
    gcd(alpha,5)=1.                                      (21)

Hence no e=0 branch exists.

## 5. Conclusion

**The beta=5,d=4,g=20,s=12,deg R=10 zero-root singular normalized Cantor e=0
branch is empty.**

The only remaining normalized zero-root Cantor class is e=1.  The two
perfect-square overlaps remain separate.

The gcd computation is an exact self-check of the author proof, not independent
review and not a terminal JC2 result.
