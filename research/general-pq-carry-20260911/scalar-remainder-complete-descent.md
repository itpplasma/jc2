# Complete scalar-remainder descent and lift contradiction

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note combines `scalar-remainder-quartic-field.md` with `scalar-remainder-lift-pde.md` and closes the missing bridge explicitly. The quartic integrality is exactly the original-plane polynomial descent that the earlier PDE note lacked. Therefore scalar Euclidean remainders are impossible in the standard minimal-counterexample argument used by the direct residual route.

## 1. Setup

Keep a primitive lambda=0 square-core branch with t-constant remainder

    A=H^2+N,
    B=H^3+(3/2)HN+(3/8)Q,
    N^2=H Q+c,                                           (1)

where `c in C`, and

    [N,Q]_(z,t)=(8/3)[A,B]_(z,t) !=0.                    (2)

The source-root symmetry fixes H,N,Q, so they lie in the invariant source function field

    L=C(x,y).

Let

    R0=C[A,B] subset S=C[x,y],
    K=C(A,B).                                             (3)

No polynomiality of H,N,Q is assumed initially.

## 2. Quartic integrality forces H into the original polynomial ring

`scalar-remainder-quartic-field.md` proves that H satisfies the monic equation

    H^4-6 A H^2+8 B H-3 A^2+3c=0.                       (4)

All coefficients lie in `R0 subset S`. Thus H is integral over S as well: equation (4) itself is a monic polynomial with coefficients in S.

But

    H in L=Frac(S),

and the polynomial ring S=C[x,y] is integrally closed. Therefore

    **H in C[x,y].**                                      (5)

This is the missing original-plane descent. It uses neither source-cover invariance alone nor a finite normalization over a fraction field; it uses the monic quartic in the original target coordinates and normality of the original source ring.

## 3. N and Q are original plane polynomials

From (1),(5),

    N=A-H^2 in S.                                        (6)

The formula for B gives without dividing by H

    Q=(8/3)(B-H^3-(3/2)HN) in S.                         (7)

Hence

    **N,Q in C[x,y].**                                    (8)

So the lower pair is not merely a coefficient-field or source-cover pair.

## 4. Its Jacobian is an actual nonzero plane constant

In the standard source-root chart

    x=z^beta,
    t=z^alpha y+k(z),

one has

    partial(x,y)/partial(z,t)=beta*z^(beta-alpha-1).     (9)

For invariant original-plane functions F,G,

    [F,G]_(z,t)
      =beta*z^(beta-alpha-1)[F,G]_(x,y).                 (10)

Apply this to both pairs in (2). The common nonzero chart factor cancels, giving

    **[N,Q]_(x,y)=(8/3)[A,B]_(x,y) in C*.**              (11)

Thus `(N,Q)` is an actual original plane polynomial Keller pair.

## 5. The descent is strict in the standing minimality order

For any polynomial F(x,y), after the substitution in Section 4 its t-degree equals its y-degree: the highest y-power contributes the unique highest t-power, with a nonzero coefficient in C(z), and lower y-powers cannot cancel it.

The square-core degrees are

    deg_t A=2g,
    deg_t N=s<g,
    deg_t Q=2s-g<s.                                      (12)

Therefore, now that N,Q are proved to be original-plane polynomials,

    deg_y N=s<2g=deg_y A.                                (13)

This is precisely the strict descent required by the minimal-counterexample ordering already recorded in `primitive-zero-lambda-square-reduction.md`: choose a hypothetical JC2 counterexample minimal in the first y/t-degree and then the second (after the standard target ordering). The lower Keller pair `(N,Q)` cannot be another counterexample. Hence it is a polynomial automorphism:

    **C[N,Q]=C[x,y].**                                    (14)

No new minimality convention is introduced here; equation (13) supplies the missing legitimacy of the existing one by proving the lower pair lives in the original polynomial ring.

## 6. The lift contradiction is automatic

By (14),(5), there is a polynomial

    h(r,s) in C[r,s]

such that

    H=h(N,Q).                                             (15)

`scalar-remainder-lift-pde.md` computes the original Jacobian in these lower coordinates and gives

    **h h_N+2N h_Q=0.**                                  (16)

Its polynomial degree argument is elementary: if `m=deg_Q h>0` and `h_N!=0`, then `deg_Q(h h_N)>=m` while `deg_Q(2N h_Q)<=m-1`, impossible. Hence `h_N=0`; then (16) gives `h_Q=0`. Thus

    h in C.                                               (17)

But `deg_t H=g>0`. Contradiction.

Therefore:

**No scalar-R branch can occur in a minimal counterexample in the primitive lambda=0 square core.**

This includes R=0 and every nonzero t-constant c.

## 7. Frontier consequence

The old split

    SCALAR-DESCENT / SCALAR-DEGREE

is no longer an open terminal interface on the direct route. `SCALAR-DESCENT` is proved by quartic integrality plus normality of C[x,y], and the PDE closes the lift. The quartic intermediate-field theorem remains a useful independent global diagnostic (`4|mu`) but is no longer needed to eliminate scalar remainders.

Hence every surviving minimal-counterexample branch in the first intermediate lambda=0 band must have

    **deg_t R>0.**                                        (18)

This is a genuine family deletion, not a finite-case computation.

## 8. Non-claims

This note does not prove unrestricted JC2 because nonconstant R, primitive lambda!=0, nonprimitive endpoints and the arbitrary-p,q producer remain open. It does not claim that every coefficient-field descent is polynomial; the descent here is special and comes from the monic quartic (4).
