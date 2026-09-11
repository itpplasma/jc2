# Scalar remainder forces an exact quartic intermediate field

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note strengthens `scalar-remainder-lift-pde.md` without assuming polynomial descent of the lower pair. In every primitive lambda=0 branch with t-constant Euclidean remainder `R=c in C`, the lower-pair function field is an explicit degree-four intermediate extension of the original target field.

## 1. Setup

Keep the exact square formulas

    A=H^2+N,
    B=H^3+(3/2)HN+(3/8)Q,
    N^2=H Q+c,

where `c in C` and

    [N,Q]=(8/3)J !=0.

The source-root symmetry fixes `H,N,Q`, so they belong to the invariant source function field `L=C(x,y)`. Put

    K=C(A,B) subset L,
    M=C(N,Q) subset L.

No polynomial descent to `C[x,y]` is assumed.

## 2. The quartic equation for H

Eliminate `N=A-H^2` and `Q=(N^2-c)/H` from the formula for B. Multiplying by `8H` and simplifying gives

    **F(H)=0**,                                           (1)

where

    F(T)=T^4-6 A T^2+8 B T-3 A^2+3c
         in K[T].                                        (2)

Thus H is integral over `C[A,B]` and algebraic of degree at most four over K.

A useful derivative control is

    F'(H)=3Q.                                             (3)

Indeed

    F'(T)=4T^3-12AT+8B,

and substituting the square formulas reduces the value at T=H to `3Q`.

## 3. F is irreducible over K

**Lemma.** For every `c in C`,

    T^4-6AT^2+8BT-3A^2+3c

is irreducible in `C(A,B)[T]`.

**Proof.** The polynomial is monic in T, so by Gauss it is enough to rule out a nontrivial factorization in `C(A)[B,T]` after clearing coefficient content.

Regard F as a polynomial in B over the domain `C(A)[T]`:

    F = 8T B + G(T,A),
    G=T^4-6AT^2-3A^2+3c.                                (4)

Its B-degree is one. In any nontrivial factorization, B-degrees add, so one factor P is independent of B. Comparing the B coefficient and constant term shows that P divides both

    8T,
    G(T,A)

in `C(A)[T]`. But

    gcd(T,G)=gcd(T,-3A^2+3c)=1                           (5)

because `A^2-c` is nonzero in the rational function field `C(A)`. Hence P is a unit. Contradiction. QED.

Therefore

    **[K(H):K]=4.**                                      (6)

This proof does not use a sampled specialization, generic coefficient assumption, or external field-degree theorem.

## 4. The lower-pair field is exactly K(H)

From the formulas,

    N=A-H^2 in K(H).                                     (7)

Also, since H is nonzero in the function field,

    Q=(N^2-c)/H in K(H).                                 (8)

Thus

    M=C(N,Q) subset K(H).

Conversely (8) rearranges to

    H=(N^2-c)/Q in M,                                    (9)

because Q is nonzero: otherwise `[N,Q]` would vanish. Hence `K(H) subset M` after adjoining K, and A,B themselves are rational expressions in H,N,Q by the displayed square formulas. More explicitly `K(H)=C(A,B,H)` and (7)-(9) show each side is contained in the other inside L. Therefore

    **M=K(H).**                                          (10)

Combining (6),(10):

    **[ C(N,Q) : C(A,B) ] = 4.**                         (11)

## 5. Consequence for the original Keller field degree

Let

    mu=[L:K]

be the geometric/function-field degree of the original Keller map. Since

    K subset M subset L

and `[M:K]=4`, the tower law gives

    **4 divides mu.**                                    (12)

Thus a scalar-R branch is impossible in every residual sector whose original Keller field degree is not divisible by four.

This is a genuine global field restriction. It does not require the lower pair to be polynomial on the original plane.

## 6. Relation to polynomial descent

If one additionally proves that `(N,Q)` descends to a polynomial coordinate pair in the original plane, `scalar-remainder-lift-pde.md` immediately excludes the branch: in lower coordinates the chain rule forces `H H_N+2N H_Q=0`, whose only polynomial solutions are constants.

The present theorem is independent of that missing descent. It supplies a second terminal interface:

1. **SCALAR-DESCENT:** prove original-plane polynomial coordinate descent, then use the PDE contradiction; or
2. **SCALAR-DEGREE:** exclude a degree-four intermediate field in the retained finite-normalization/boundary data.

Either route kills every scalar-R square-core branch.

## 7. Non-claims

This note does not prove that the degree-four intermediate extension is Galois or unramified, does not identify it with the full source extension unless `mu=4`, and does not by itself exclude multiples of four. The finite normalization may contain boundary valuations not visible on the affine source. Those distinctions must be retained.
