# Scalar-remainder lower-pair lift: the only remaining issue is polynomial descent

11 September 2026. AUTHOR PROOF; independent review pending. Original unrestricted JC2 remains OPEN.

This note resolves one half of the scalar-remainder descent warning in the primitive lambda=0 square core. It does **not** prove that the lower pair `(N,Q)` descends to an original plane polynomial Keller pair. It proves that, once such polynomial coordinate descent is available, there is no further independent problem of lifting invertibility back through the square formulas: the resulting polynomial PDE forces the approximate square root `H` to be constant, contradicting its positive degree.

## 1. Exact scalar-remainder setup

Keep

    A=H^2+N,
    B=H^3+(3/2) H N+(3/8) Q,

and suppose the Euclidean remainder `R=N^2-HQ` is t-constant. Since `[H,R]=0`, the exact square-core bracket identity gives

    [N,Q]=(8/3)J,
    [A,B]=J,

with `J!=0` the same coefficient-field scalar as in the residual chart.

The previous square-reduction theorem correctly records this as a strict lower t-degree Keller pair, but also correctly warns that invertibility of `(N,Q)` cannot be promoted to invertibility of `(A,B)` without an explicit lift.

## 2. Conditional coordinate hypothesis

Assume, in addition, that the lower pair has been recognized as a polynomial coordinate pair in the same polynomial algebra in which `A,B,H` live. Equivalently, assume there is a polynomial inverse for `(N,Q)` at the relevant descended plane level, so that

    H = h(N,Q)

for some polynomial `h`.

This is precisely the hypothesis which the current source-root/signed-strip descent packet does **not** yet supply automatically. The theorem below consumes it and nothing stronger.

## 3. Chain-rule identity

Use `(N,Q)` as polynomial coordinates and write `h_N,h_Q` for the formal partial derivatives of `h`. Then

    A=h^2+N,
    B=h^3+(3/2)hN+(3/8)Q.

The Jacobian determinant with respect to `(N,Q)` is

    det d(A,B)/d(N,Q)
      =(3/8)(2 h h_N+4 N h_Q+1).

This is a direct polynomial identity. By the chain rule,

    [A,B]
      =[N,Q] det d(A,B)/d(N,Q)
      =J(2 h h_N+4N h_Q+1).

Since `[A,B]=J!=0`, cancellation gives

    **h h_N+2N h_Q=0.**                                  (PDE)

## 4. The polynomial PDE has only constant solutions

**Lemma.** If `h in C[N,Q]` satisfies

    h h_N+2N h_Q=0,

then `h in C`.

**Proof.** Put `m=deg_Q h`.

If `h_N!=0`, then because `C[N,Q]` is a domain,

    deg_Q(h h_N)=m+deg_Q(h_N) >= m.

But

    deg_Q(2N h_Q) <= m-1

when `m>0`, while for `m=0` the second term is zero. Thus the two nonzero terms cannot cancel. Therefore `h_N=0`.

The PDE then becomes

    2N h_Q=0,

so `h_Q=0`. Hence `h` is constant. QED.

No genericity, factorization, saturation, or finite computation is used.

## 5. Consequence for the scalar-R branch

In every genuine square-core branch `deg_t H=g>0`. Therefore the coordinate hypothesis of Section 2 is incompatible with the scalar-remainder formulas.

Hence:

**Scalar-R lift theorem.** If the strict lower-degree pair `(N,Q)` obtained from a t-constant Euclidean remainder descends to a polynomial coordinate pair in the same original polynomial ring, then the branch is impossible. There is no additional lift obstruction beyond that descent/coordinate-recognition step.

This sharpens the old warning:

    old wording: lower-degree Keller descent is not terminal until minimality/lift is proved;

    sharpened wording: the lift half is automatic by (PDE); the unresolved issue is polynomial descent / coordinate recognition of the lower pair.

## 6. Why this is not yet terminal

The source-root cover has the correct invariant field but its polynomial invariant ring is a cyclic quotient ring, not automatically the original plane polynomial ring. The signed-strip hatted objects also carry scaling powers. Thus source-root invariance of `N,Q`, or invertibility after passing to a coefficient field, is not enough to invoke the theorem.

A valid terminal producer must still prove that the descended lower pair is an actual plane polynomial Keller pair to which minimality applies, or otherwise prove directly that `H` is polynomial in `N,Q` in the required ring.

Rational dependence is insufficient: the PDE admits nonconstant rational/algebraic characteristic solutions, so polynomiality in the lower coordinates is essential.

## 7. Frontier effect

The scalar-remainder terminal-leverage lane is now reduced to one explicit statement:

    **SCALAR-DESCENT:** prove that a scalar-R lower pair `(N,Q)` produced by the signed-strip square core descends to an actual polynomial coordinate pair in the original plane setting (or produce an exact counterexample to that descent).

If SCALAR-DESCENT is proved, every scalar-R branch is excluded immediately by the PDE lemma. No separate reconstruction of the inverse of `(A,B)` is needed.
