# Exact Euclidean square reduction in the primitive lambda=0 branch

11 September 2026. AUTHOR PROOF; independent review pending. This continues `primitive-zero-lambda-gap.md`. It converts the entire normalized polynomial target to one finite Euclidean square-division identity and exposes an exact lower-degree Keller descent when the Euclidean remainder vanishes.

## 1. Global two-term positive target

Keep the primitive 2:3 endpoint hypotheses

    p=2d, q=3d,

and assume

    lambda=a_d=0.

By `primitive-zero-lambda-gap.md`, after polynomial target shears every effective positive Magnus coefficient below the top column vanishes. Negative Magnus powers have no polynomial part. Hence globally

    **B=(A^(3/2))_+.**                                   (1)

No endpoint specialization remains in (1).

## 2. Approximate square root and one Euclidean quotient

Let H be the unique monic approximate square root of A:

    A=H^2+N,
    deg_t N < g:=deg_t H=n/2.                            (2)

Divide

    N^2=H Q+R,
    deg_t R<g.                                            (3)

The formal binomial expansion is

    A^(3/2)
      =H^3 +(3/2)HN +(3/8)N^2/H
        -(1/16)N^3/H^3+... .                             (4)

For every term after N^2/H the t-degree is negative: for k>=3 the k-th binomial term has degree at most

    k(g-1)-(2k-3)g=(3-k)g-k <0.                          (5)

Therefore the polynomial part truncates EXACTLY:

    **B=H^3+(3/2)HN+(3/8)Q.**                            (6)

Thus no infinite carry remains in the polynomial target.

## 3. Exact bracket identity

Put

    J=[A,B]_{z,t}.

Using A=H^2+N and (6), direct bilinearity gives

    J=-(3/2)N[H,N]
       +(3/4)H[H,Q]
       +(3/8)[N,Q].                                      (7)

From R=N^2-HQ,

    [H,R]=2N[H,N]-H[H,Q].                                (8)

Substituting (8) into (7) yields the exact finite identity

    **[N,Q]-2[H,R]=(8/3)J.**                             (9)

On an actual normalized Keller branch J=n s'(z) is a nonzero element of the coefficient field and is independent of t.

An equivalent form follows by bracketing (3) with N:

    H[N,Q]+[N,R]=Q[H,N],                                 (10)

so multiplying (9) by H gives

    **Q[H,N]-[A,R]=(8/3)J H.**                           (11)

Both forms are exact polynomial identities.

## 4. Immediate exclusion of the small square remainder

Assume

    deg_t N < g/2.                                       (12)

Then N^2 has degree <g, so

    Q=0,
    R=N^2.                                                (13)

Equation (9) becomes

    -4N[H,N]=(8/3)J.                                     (14)

The right side is a nonzero coefficient-field scalar. Hence the product of the two polynomials in t on the left has t-degree zero.

If N has positive t-degree, this is impossible. If N is t-constant, then

    [H,N]=-H_t N_z,

which either vanishes or has t-degree g-1>0. Thus (14) is again impossible for g>=2.

Therefore every actual branch in this lambda=0 primitive case satisfies

    **deg_t N >= g/2.**                                  (15)

This is an all-degree theorem, not a sampled cutoff.

## 5. Exact degree descent when R=0

Suppose instead that the Euclidean remainder in (3) vanishes:

    R=0.                                                  (16)

Then (9) reduces to

    **[N,Q]=(8/3)J !=0.**                                (17)

Thus (N,Q) is itself a polynomial Keller pair over the same coefficient field.

Its t-degrees are strictly smaller than that of A:

    deg N=s<g=n/2,
    deg Q=2s-g<s.                                        (18)

Therefore, in any minimal-counterexample argument ordered by the first t-degree (and then the second), the branch R=0 is impossible unless the lower-degree pair is already invertible and that invertibility can be lifted through (2)-(3). At minimum, (17) is a genuine polynomial degree descent rather than a new formal carry condition.

The repo must keep the usual distinction: a lower-degree Keller pair being invertible does not automatically give a polynomial inverse for the original pair without an explicit lift. The strong conclusion asserted here is the exact existence of the lower-degree Keller pair (17).

## 6. The remaining lambda=0 core

After Sections 4-5, a lambda=0 primitive residual branch must lie in the strict intermediate Euclidean regime

    g/2 <= deg N < g,
    R !=0.                                                (19)

It is governed entirely by the finite system

    N^2=HQ+R,
    [N,Q]-2[H,R]=(8/3)J,                                 (20)

with

    deg H=g,
    deg N,deg R<g,
    deg Q=2deg N-g >=0.                                  (21)

No Magnus coefficient, infinite tail coefficient, or arbitrary quotient function remains in the polynomial target equation.

This is the correct next object for the lambda=0 primitive branch.

## 7. Scope

The identity (20) is not yet a contradiction in the intermediate regime. In particular the two bracket terms in (20) can cancel at high t-degree. A finishing theorem must force R=0, force degree reduction by another mechanism, or show that no polynomial quadruple (H,N,Q,R) satisfying (20) is compatible with the original signed-strip endpoint/descent data.
