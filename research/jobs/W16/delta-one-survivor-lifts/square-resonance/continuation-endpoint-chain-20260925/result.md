# High endpoint is the low Jacobian row in the full power identity

25 September 2026. **UNIFORM ENDPOINT DEPENDENCY.** In the selected carrier,
the high array Jacobian endpoint supplies no independent obstruction once the
full relation `W=Q^h-lambda*P^k` and the low ordinary-`t` Jacobian row are
imposed. The identity holds for every admissible `d,h,k`, each of the three
ODE profiles, and every marked root parameter.

## Exact endpoint calculation

Write the ordinary expansions at `t=0` as

```text
P=a0+a1*t+O(t^2),  Q=b0+b1*t+O(t^2),
W=g0+g1*t+O(t^2),  W=Q^h-lambda*P^k.
```

The full source identity gives

```text
g0=b0^h-lambda*a0^k,
g1=h*b0^(h-1)*b1-lambda*k*a0^(k-1)*a1.
```

The high array endpoint in the frozen notation is
`A_p'*G_(w-1)-A_(p-1)*G_w'=h*kappa*B_q^(h-1)`. Under the ordinary expansion,
`A_p=a0`, `A_(p-1)=a1`, `G_w=g0`, `G_(w-1)=g1`, and `B_q=b0`. Its left side
therefore expands exactly to

```text
a0'*g1-a1*g0'
 = h*b0^(h-1)*(a0'*b1-a1*b0'),
```

because the two `lambda*k*a0^(k-1)*a0'*a1` terms cancel. The low endpoint is
`a0'*b1-a1*b0'=kappa`, so the high endpoint follows identically.

Equivalently, this is the exact full-polynomial chain identity

```text
J(P,W)=J(P,Q^h-lambda*P^k)
      =h*Q^(h-1)*J(P,Q),
```

since `J(P,P^k)=0`. It is not a finite-prefix argument. If `b0` is a nonzero
polynomial, the high row is equivalent to the low row by cancellation in the
integral domain `C[s]`; if `b0` is the zero polynomial, the high row is
identically `0=0` and is weaker. Thus the high endpoint cannot add a profile-
or degree-uniform obstruction.

## Boundary after this narrowing

The low ordinary-`t` row can still constrain the low coefficient tails when
coupled to the complete common-power identity, all Jacobian rows, and every
literal membership row. This calculation does not show that the low row is
automatically satisfiable on a full same-pair array. It produces no
`kappa!=0` Keller pair and excludes none. The first gap is now the full
same-array compatibility of the low endpoint with `R`, all `J_m`, and all
`H^P_j,H^Q_j`; the high endpoint need not be counted as a second independent
endpoint condition.

## Review handoff

Please check the ordinary-to-array endpoint identification and cancellation.
No source-admission, W16, or JC2 conclusion is claimed.
