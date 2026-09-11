# Uniform normalization of zero-root degree-2beta singular spectral branches

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This generalizes the beta=5 degree-ten normalization and applies directly to the live beta=7,s=13,degree-fourteen zero-root branch. The point is that the large forced square factor at t=0 can be removed before Picard rigidity is invoked; smooth Picard theory is never applied to the singular spectral curve itself.

## 1. Setup

Keep a primitive lambda=0 square-core branch

    N^2=H Q+R,
    [N,Q]-2[H,R]=(8/3)J !=0,

with odd beta and

    R=t^beta(c2 t^beta+c1),
    c2*c1!=0.                                             (1)

Put

    q=deg Q,
    u=lc_t(N),
    U=Q/u^2,
    N=K U+V,
    deg V<q.                                              (2)

Assume

    q >= (beta+3)/2.                                     (3)

This includes the two frontier cases:

    beta=5,s=12,g=20: q=4=(beta+3)/2,
    beta=7,s=13,g=21: q=5=(beta+3)/2.

## 2. Q(0) is nonzero

If Q(z,0)=0 identically, then t divides Q. Since R(0)=0, the square identity gives N(z,0)^2=0, hence t divides N as well. Therefore `[N,Q]` is divisible by t.

Also

    R_t is divisible by t^(beta-1),

so `[H,R]=H_z R_t` vanishes at t=0. Evaluating the scalar bracket at t=0 gives `0=(8/3)J`, impossible. Hence

    **Q(z,0)!=0, and U(z,0)!=0.**                         (4)

Thus every power of t is invertible in `C(z)[t]/(U)`.

## 3. Remove the forced square factor

Write

    beta=2m+1,
    m=(beta-1)/2,

and

    R=t^(2m) f,
    f=t(c2 t^beta+c1).                                   (5)

The polynomial f has degree beta+1=2m+2 and is squarefree: t=0 is a simple root and every nonzero root of `c2 t^beta+c1` is simple in characteristic zero. Therefore

    C_f: Y^2=f(t)                                        (6)

is a smooth hyperelliptic curve of genus m.

Because t^m is invertible modulo U, there is a unique residue polynomial V0, `deg V0<q`, with

    t^m V0 == V (mod U).                                 (7)

The relation `U | V^2-R` becomes

    **U | V0^2-f.**                                      (8)

So `(U,V0)` is a semireduced Mumford pair on the fixed smooth curve C_f.

## 4. One Cantor step reaches degree at most the genus

Set

    W=(f-V0^2)/U.                                        (9)

It is nonzero because f is squarefree and not a square. Since `deg V0<q`,

    deg W <= max(beta+1,2q-2)-q.                         (10)

In the frontier equality cases q=(beta+3)/2=m+2 this gives `deg W<=m`. More generally, under (3) and the square-core frontier degrees for which `q<=beta+1`, the same bound is at most m; equivalently it is enough to retain the explicit condition

    deg W<=m.                                             (11)

For the two applications above, (11) follows directly:

    beta=5,q=4: deg W<=2;
    beta=7,q=5: deg W<=3.

Normalize W to a monic U1 and put

    V1=-V0 mod U1,
    deg V1<deg U1.                                       (12)

Then `(U1,V1)` is already the unique reduced Mumford representative of the divisor class, because `deg U1<=m=genus(C_f)`.

Its coefficients lie in C(z), so it defines a rational map

    P^1_z -> Pic^0(C_f).

The Jacobian is proper and has no rational curves. Hence the map is constant, and uniqueness of the reduced Mumford representative gives

    U1,V1 in C[t].                                        (13)

## 5. Source symmetry forces e=0 or e=1

The source action is

    z -> zeta z,
    t -> zeta^alpha t,
    zeta^beta=1,
    gcd(alpha,beta)=1.

From (5),

    f(zeta^alpha t)=zeta^alpha f(t).                     (14)

Since

    2(m+1)=beta+1 ==1 mod beta,

the induced automorphism of the normalized curve is

    (t,Y) -> (zeta^alpha t,zeta^((m+1)alpha)Y).          (15)

Let e=deg U1<=m. Constancy and uniqueness of the reduced representative imply

    U1(zeta^alpha t)=zeta^(e alpha)U1(t),
    V1(zeta^alpha t)=zeta^((m+1)alpha)V1(t).             (16)

Because e<beta, monicity forces

    U1=t^e.                                               (17)

But `deg V1<e<=m<m+1`, so no monomial degree in V1 has the character `(m+1)alpha mod beta`. Therefore

    V1=0.                                                 (18)

The Mumford divisibility `U1 | V1^2-f` now says

    t^e | f.

The root t=0 of f is simple, so

    **e in {0,1}.**                                      (19)

## 6. Frontier consequences

For beta=5,s=12,r=10 this recovers the earlier genus-two reduction to normalized Cantor e=0/e=1.

For the live branch

    beta=7,d=3,g=21,s=13,r=14,
    R=t^7(c14 t^7+c7), c14*c7!=0,

one has q=5, m=3. Therefore the singular spectral curve normalizes to the fixed genus-three curve

    Y^2=t(c14 t^7+c7),

and one Cantor step leaves only

    **normalized e=0 or e=1.**                           (20)

The squarefree r14 branch was already excluded by the smooth spectral theorem and the perfect-square overlap by the endpoint valuation theorem at `(alpha,beta,p,q)=(5,7,6,9)`. Thus (20) is the complete remaining degree-fourteen zero-root nonsquare allocation.

## 7. Scope

This theorem is a normalization/reduction result, not an exclusion by itself. The remaining e=0/e=1 classes must be substituted back through `t^m V0 == V (mod U)`, `N=KU+V`, the square identity and the scalar bracket.

No smooth Picard statement is applied before normalization, and no generalized-Jacobian theorem is assumed.
