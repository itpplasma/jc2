# Complete exclusion of the beta=7,s=13,r=14 zero-root nonsquare branch

11 September 2026. AUTHOR PROOF with exact symbolic self-check; independent review pending. Original unrestricted JC2 remains OPEN.

This consumes `primitive-zero-lambda-zero-root-degree2beta-normalization.md`, which reduces the zero-root nonsquare degree-fourteen branch to normalized Cantor e=0 or e=1. Both classes are excluded here using only the last two homogeneous beta-step equations after the monic high square-root rows are solved. No large resultant or rank saturation is needed.

## 1. Common setup

Keep

    beta=7,d=3,g=21,s=13,
    R=t^7(c14 t^7+c7),
    c14*c7!=0,

and

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0.

The normalization theorem gives `Q(0)!=0`, removes the square factor t^6 and reduces the fixed genus-three spectral class to e=0 or e=1.

After dividing by a nonzero constant square root of c14, write

    f=t(t^7+C),
    C in C*.                                              (1)

This constant normalization does not affect source characters.

In both classes, `U=Q/u^2` is monic of degree five. The congruence defining the normalized residue may be absorbed into a degree-eight polynomial K with leading coefficient u, so that

    N=K U+t^3 V0.                                        (2)

Degree collapse gives

    H=t^21+p14 t^14+p7 t^7+terms of degree <=4.          (3)

The rows at degrees 20,...,13 solve monically for the eight lower coefficients of K. For r=14 one has h=4 and M=17. The beta-step equations at j=5,6 have no H-correction term and are homogeneous:

    C_5=0,
    C_6=0,                                                (4)

where C_j is the j-th top coefficient of N^3.

These two late equations are sufficient in both classes.

## 2. Normalized e=0

The identity

    f-V0^2=lambda U

forces

    V0=t^4+b t+c,
    lambda=-2b,
    b*c!=0.                                               (5)

The source characters are

    b: 3alpha,
    c: 4alpha,
    u: alpha                                             (mod 7).

Define source invariants

    X=b c,
    Z=b^7.                                                (6)

After substituting the monic high-row solutions into (4), removing only known nonzero monomial factors, the two equations become exactly

    F0:=X^4+32 C Z-120 X Z=0,                            (7)

    F1:=7X^6+240X^3 Z+96C X^2 Z+96Z^2=0.                (8)

Their exact resultant with respect to Z is

    Res_Z(F0,F1)
      =32 X^6(128 C^2-1560 C X+4053 X^2).               (9)

Since C and X are nonzero, (9) leaves only finitely many possible X-values; then (7) gives finitely many Z-values. Hence any rational coefficient-field branch has

    X,Z in C*.                                            (10)

But Z=b^7, so b itself is a nonzero complex constant. This contradicts its nontrivial source character `3alpha mod 7`, because `gcd(alpha,7)=1`.

Therefore normalized e=0 is empty.

No normalization C=1 is needed, so no exceptional constant ratio is omitted.

## 3. Normalized e=1 and its zero stratum

Now

    f-V0^2=lambda t U

forces

    V0=t^4+b t^2+c t,
    lambda=-2b,
    b!=0,                                                 (11)

while c is initially allowed to vanish.

The exact j=5 equation before any division is

    3u^3(-64 C b^4+28b^6 c+20b^3 c^3-c^5)=0.            (12)

If c=0, this becomes

    -192 C b^4 u^3=0,

impossible because C*b*u!=0. Hence

    **c!=0.**                                             (13)

The source characters are

    b: 2alpha,
    c: 3alpha,
    u: alpha                                             (mod 7).

Define nonzero source invariants

    A=b^3/c^2,
    X=b^2 c/C.                                            (14)

Using (13), substitute the high-row solutions into the two equations (4) and strip only the known nonzero source-character monomials. They become

    G0:=28A^2X-64A^2+20AX-X=0,                           (15)

    G1:=8A^3X-420A^2X+384A^2+30AX-7X=0.                 (16)

Their exact resultant with respect to X is

    Res_X(G0,G1)
      =64 A^2(2A-1)(4A^2-124A+13).                      (17)

Because A is nonzero, A has only finitely many possible values, and then (15) gives finitely many X-values. Thus

    A,X in C*.                                            (18)

The exact invariant identity

    b^7=A X^2 C^2                                        (19)

then makes b a nonzero complex constant, contradicting its nontrivial source character `2alpha mod 7`.

Therefore normalized e=1 is empty, including its c=0 stratum.

## 4. Conclusion

Both normalized classes left by the genus-three zero-root normalization are empty. Hence

**the complete beta=7,d=3,g=21,s=13,degree-fourteen zero-root nonsquare branch is empty.**

At the genuine tuple `(alpha,beta,p,q)=(5,7,6,9)`, the squarefree degree-fourteen branch was already excluded by smooth spectral rigidity and the perfect-square overlap by the universal endpoint valuation window. Consequently the entire beta=7,s=13,r=14 branch is now closed.

## 5. Evidence and mechanism

`check_beta7_s13_r14_zero_root.py` reconstructs the e=0/e=1 normalized identities, solves the eight high K-rows, derives the j=5,j=6 equations, preserves and excludes the e=1 c=0 stratum, and verifies resultants (9),(17) exactly.

The mechanism is stronger than the prior beta7 r7 determinant closure: when h is small enough that j=5,6 lie above the variable H-range, the last two beta-step equations can collapse the normalized singular class by themselves. This is a candidate ingredient for a uniform zero-root degree-2beta singular theorem.
