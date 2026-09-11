# Cantor normalization of the beta=5, s=12, deg R=10 zero-root singular branch

11 September 2026. AUTHOR PROOF; independent review pending. This continues
`primitive-zero-lambda-hyperelliptic-reduction.md` after the squarefree
spectral stratum has been excluded. Original unrestricted JC2 remains OPEN.

## 1. Setup

Keep the primitive lambda=0 square core

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with

    beta=5, d=4, g=20, s=12,
    deg Q=4,

and take the singular degree-ten remainder branch

    R=t^5(c10 t^5+c5),
    c10,c5 in C*,                                        (1)

so this note treats `c0=0` but excludes the overlap `c5=0`, where R is a
perfect square and is handled separately.

Put

    u=lc_t(N),
    U=Q/u^2.

Then U is monic of degree four.

## 2. Q(0) is nonzero

If Q(z,0)=0 identically, then t divides Q. Equation (1) has R(0)=0, so
`N(z,0)^2=H(z,0)Q(z,0)+R(0)=0`; hence t divides N as well. Therefore the
polynomial bracket [N,Q] is divisible by t. Also

    R_t is divisible by t^4,
    [H,R]=H_z R_t,

so [H,R] vanishes at t=0. Evaluating the scalar bracket equation at t=0 would
give `0=(8/3)J`, impossible. Thus

    **Q(z,0) !=0, and hence U(z,0)!=0.**                  (2)

In particular t, and therefore t^2, is invertible in the finite algebra
`C(z)[t]/(U)`.

## 3. Desingularize the fixed spectral curve

Write

    R=t^4 f,
    f=t(c10 t^5+c5).                                     (3)

The polynomial f is squarefree of degree six, so

    C_f: Y^2=f(t)

is a fixed smooth genus-two hyperelliptic curve.

Divide N by U:

    N=K U+V,       deg V<4.                              (4)

Because t^2 is invertible modulo U, there is a unique residue polynomial
`V0`, `deg V0<4`, such that

    t^2 V0 == V  (mod U).                                (5)

The relation `U | V^2-R` and (3)-(5) give

    **U | V0^2-f.**                                      (6)

Thus `(U,V0)` is a degree-four Mumford pair on the fixed genus-two curve.

## 4. One Cantor reduction step

Set

    W=(f-V0^2)/U.                                        (7)

This is a polynomial and

    deg W<=2.                                             (8)

It is nonzero because the squarefree degree-six polynomial f is not a square.
Normalize W to a monic polynomial `U1`; put

    V1=-V0 mod U1,
    deg V1<deg U1.                                       (9)

The standard Cantor reduction identity says that `(U1,V1)` is the reduced
Mumford representative of the same divisor class as `(U,V0)`. Since
`deg U1<=2=genus(C_f)`, no further degree reduction is needed.

The coefficients of U,V0, hence also U1,V1, lie in C(z). The divisor class
therefore gives a rational map

    P^1_z --> Pic^0(C_f).

The Jacobian is proper and contains no rational curves, so this map is
constant. Uniqueness of the reduced Mumford representative implies

    **U1,V1 in C[t].**                                    (10)

This is the same Picard-rigidity input used in the smooth spectral theorem,
now applied after normalization of the singular curve.

## 5. Source symmetry leaves only degrees zero or one

The source action is

    z -> zeta z,
    t -> zeta^alpha t,
    zeta^5=1,
    gcd(alpha,5)=1.

On the normalized curve (3),

    f(zeta^alpha t)=zeta^alpha f(t).

Since 2*3=1 mod 5, the induced curve automorphism is

    (t,Y) -> (zeta^alpha t, zeta^(3alpha)Y).             (11)

The family at zeta z is the image under (11) of the family at z. Since the
reduced class is constant, its unique reduced representative is fixed by this
automorphism.

Let e=deg U1<=2. Monicity and (10)-(11) imply

    U1(zeta^alpha t)=zeta^(e alpha) U1(t),                (12)
    V1(zeta^alpha t)=zeta^(3alpha) V1(t).                (13)

Because e<5, (12) forces

    U1=t^e.                                               (14)

Because `deg V1<e<=2`, equation (13) has no allowed monomial degree congruent
to 3 modulo 5, hence

    V1=0.                                                 (15)

If e=2, the Mumford condition `U1 | V1^2-f` would require `t^2 | f`, but f has
a simple zero at t=0 because c5!=0. Therefore e=2 is impossible.

Consequently

    **deg U1 is 0 or 1.**                                 (16)

Equivalently, after a nonzero scalar normalization, the one-step Cantor
quotient (7) is only

    **W in C(z)^*   or   W in C(z)^* t.**                (17)

No degree-two reduced spectral class can survive.

## 6. Interpretation and remaining branch

The singular `c0=0,c5!=0` degree-ten branch is therefore not a generic
four-point spectral family. After removing the forced square factor `t^4` of R,
its genus-two divisor reduces in one step to either the trivial class or the
fixed branch-point class represented by `(t,0)`.

The remaining exact task is finite and algebraic: substitute the two cases in
(17) back through

    t^2 V0 == V (mod U),
    N=KU+V,
    U=Q/u^2,

and the scalar bracket. A contradiction or a lower-degree Keller descent would
close this singular branch.

The overlap `c5=0`, i.e. `R=c10 t^10`, and the second singular family
`R=c(t^5-tau)^2` are perfect-square spectral branches and are intentionally not
claimed here.

Standard input: the Mumford representation and one-step Cantor reduction on a
smooth hyperelliptic curve. No external proof prose or code is copied.