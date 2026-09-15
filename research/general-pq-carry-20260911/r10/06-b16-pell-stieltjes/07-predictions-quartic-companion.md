# Predictions before the source-preserving quartic companion attack

Status: PREDICTIONS ONLY. No terminal exclusion is claimed in this checkpoint.

## Exact starting point to verify

Write

    U=A/(b*y),
    C=q/(xi*y^2),
    r=y*C=q/(xi*y),
    n=deg U=2d-1.

The audited fixed-source system has `U(0)=1`, `gcd(U,C)=1`, and the exact factor identity

    y^5*C^4+4*y^2*C^2-16=(8/3)*U*T,

where

    T=4*U'-2*(U-1)/y+3*y^2*C^2.

Hence in `K[y]/(U)`, with `K=Q(theta)` on either retained leading branch,

    y*r^4+4*r^2-16=0.

Because `y` and `r` are units modulo U, define `z=2/r`. Prediction P1 is the literal companion relation

    y=z^4-z^2,
    q(y)=2*xi*(z^3-z).

No root selection or radical is used: z must have an explicit polynomial representative modulo U.

## Companion-factor predictions

Let

    P(z)=z^4-z^2,
    R(z)=q(P(z))-2*xi*(z^3-z).

Since `q(y)` is divisible by `y^2`, `R=z*(z^2-1)*J` with

    J(z)=z^3*(z^2-1)*(q(P(z))/P(z)^2)-2*xi,

and `deg J=4d-3=2n-1`.

P2. Multiplication by z on `L=K[y]/(U/lc(U))` has a monic characteristic polynomial `H` of degree n; `H` is coprime to `z(z^2-1)` and divides J literally. Thus `J=H*K` with `deg K=n-1`, scheme-theoretically over the branch field.

P3. The exact norm identities are

    Res(H,P) = -b/lambda,
    Res(P,J) = (-2*xi)^4 = 16*b^2,
    Res(K,P) = -16*b*lambda,

with orientation checked explicitly. Endpoint values satisfy

    H(0)K(0)=H(1)K(1)=H(-1)K(-1)=-2*xi.

P4. The differential cofactor identity should impose more than the norm identities. The attack will derive the induced relation on H,K (or on their logarithmic derivatives) and test whether it gives a constant-Wronskian / Padé condition incompatible with the three fixed fibres of P at 0,+1,-1.

## Falsifiers and pivots

- If the quartic companion plus all its norm identities is only a repackaging of the already-known sheet factorization, record that explicitly and do not claim progress.
- If the differential condition reduces to an identity for arbitrary H divisors of J, pivot to the exact square-divisor differential equation

      R0^2 | 4*U*U' - 2*U*(U-1)/y + 6,

  where `R0=q/(xi*y)`.
- Repeated roots, the z=0 ramification point, both leading roots, and every multisupport q remain in scope.

Prediction computations will be exact and used only to discover a symbolic identity; finite degrees will not be promoted to a uniform theorem.
