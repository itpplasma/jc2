# UFD parametrization of the saturated balanced endpoint

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

`balanced-leading-first-integral.md` proves that every primitive pre-scalar balance is saturated, after at most a constant shift of the leading remainder at `rho=4delta/3`. The resulting polynomial equations admit a complete UFD parametrization. This replaces root-by-root multiplicity bookkeeping by three polynomials D,T,S.

## 1. Saturated equations

Let `r` below denote the effective leading remainder polynomial, including the possible constant shift at the unique resonance. The universal saturation equations are

    q^3=36 G r^2,                                        (1)
    n=q^2/(6r),                                          (2)

with all displayed quantities polynomial and nonzero.

Choose once and for all

    gamma in C*,  gamma^3=36.                            (3)

## 2. Primewise exponent equation

Fix an irreducible polynomial pi and write its exponents in G,q,r as

    A=ord_pi G,
    B=ord_pi q,
    C=ord_pi r.

Equation (1) says

    **A+2C=3B.**                                         (4)

Equivalently

    A-C is divisible by three.                           (5)

There are two cases.

### A>=C

Write

    A=C+3M,  M>=0.

Then (4) gives

    B=C+M.

The common exponent C belongs to a factor D and the excess M to a factor T.

### A<C

Write

    C=A+3K,  K>0.

Then (4) gives

    B=A+2K.

The common exponent A belongs to D and the excess K to a factor S.

The two excess cases are mutually exclusive at each prime, so globally T and S are coprime.

## 3. Global parametrization

Collecting the primewise factors gives polynomials D,T,S, unique up to nonzero constants, with

    gcd(T,S)=1,                                          (6)

such that after distributing constants compatibly with (3),

    **G=D T^3,**                                         (7)
    **r=D S^3,**                                         (8)
    **q=gamma D T S^2.**                                (9)

Then (2) gives

    **n=(gamma^2/6) D T^2 S.**                          (10)

Conversely (7)-(10) satisfy (1)-(2) identically. Thus this is the complete polynomial solution of the saturated leading system.

The factor D is exactly the primewise common minimum of G and r; T records cubic excess of G, while S records cubic excess of r.

## 4. Degree lattice

Put

    d_D=deg D,
    d_T=deg T,
    d_S=deg S.

Then

    deg G=d_D+3d_T,                                     (11)
    deg r=d_D+3d_S,                                     (12)
    deg q=d_D+d_T+2d_S,                                 (13)
    deg n=d_D+2d_T+d_S.                                 (14)

Therefore `d_D` is simultaneously congruent to `deg G` and `deg r` modulo three. Once `deg G` and `deg r` are known, only finitely many nonnegative degree triples can occur.

## 5. Small-remainder theorem

If

    **deg r<3,**                                         (15)

then (12) forces

    d_S=0,
    d_D=deg r.                                           (16)

Hence S is a nonzero constant and, after absorbing constants,

    **r=D,**                                             (17)
    **G=r T^3,**                                         (18)
    **q=gamma r T,**                                     (19)
    **n=(gamma^2/6) r T^2.**                            (20)

Thus every saturated balance with a constant, linear or quadratic leading remainder has one common low-degree defect factor r and an otherwise pure cubic core.

No separate root-support analysis is needed to obtain this factorization.

## 6. Live beta5 low balances

For beta5,s14 low balances,

    deg(G,r,q,n)=(20,2,8,14).

Equations (11)-(14) force

    d_D=2,
    d_S=0,
    d_T=6.                                               (21)

Therefore universally

    **G=r T^3,
      q=gamma r T,
      n=(gamma^2/6)r T^2,
      deg r=2, deg T=6.**                                (22)

This is the factorized form behind the earlier `G=T^3D2,D2|r^2` statement. It is stronger: the quadratic defect is exactly the leading remainder factor itself, up to a scalar.

The `a=6` next-jet theorem then adds `rad(T)|r`, which reduces T to at most two roots. The present theorem explains why all those roots sit on top of the same quadratic defect structure.

## 7. Odd-balance consequence

At odd rho, `odd-balance-sixth-power-defect.md` says every factor of G away from r has multiplicity divisible by six. In (7)-(8), such factors occur only through T, so their T-multiplicities are even.

Thus the odd-balance theorem is equivalently:

    **T is a square away from the zero set of D.**        (23)

This is often more convenient than the sixth-power statement for next-jet calculations.

## 8. Scope and next target

The parametrization solves the saturated LEADING factorization. It does not lift D,T,S through higher x-jets. The remaining problem is exactly whether the factorization

    (G,n,q,r)=(DT^3, const*DT^2S, const*DTS^2, DS^3)

can be Hensel-lifted through the square and scalar-bracket equations while meeting the opposite proper-power endpoint.

A universal obstruction to such a lift would close every primitive balance simultaneously.
