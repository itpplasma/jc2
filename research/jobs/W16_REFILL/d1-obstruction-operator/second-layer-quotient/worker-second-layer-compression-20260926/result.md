# Complete-system compression for the (2,3), d>=3 slice

26 September 2026. Consumer `W16_INTEGRALITY`; continuation of the exact capsule `W16_REFILL/d1-obstruction-operator/second-layer-quotient`. Scope is only `(h,k)=(2,3), d>=3`, on one unchanged polynomial pair over `C` and the fixed source frame of the capsule reduction. This gives an exact compression of the coupled power/Jacobian identities, but does not decide feasibility of the complete constrained system.

## Exact R/J compression

Keep the capsule's complete zero-padded arrays

```text
A=sum_(i=0)^(2d) A_i z^i, B=sum_(i=0)^(3d) B_i z^i,
G=sum_(i=0)^(d+2) G_i z^i,
D=5d-2, p=2d, w=d+2,
R=B^2-lambda*A^3=z^D G.
```

The full Jacobian identity is

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s = 2*kappa*z*B.
```
Differentiating the full power identity gives `R_s=z^D G_s` and `R_z=D*z^(D-1)G+z^D G_z`. Multiplying the Jacobian identity by `z^D` and substituting these equations yields

```text
A_s*((w+D)*R-z*R_z) - (p*A-z*A_z)*R_s
  = 2*kappa*z^(D+1)*B.
```
Since `w+D=6d=3p`, substitute `R=B^2-lambda*A^3`. The `lambda` terms cancel identically, leaving

```text
B * (3p*A_s*B - 2z*A_s*B_z - 2*(p*A-z*A_z)*B_s)
  = 2*kappa*z^(D+1)*B.
```
Here `B` is a nonzero polynomial because `B_0=beta*r^3` with `beta!=0` and `r!=0`. Cancellation in the integral domain `C[s,z]` is therefore valid and gives the equivalent compressed equation

```text
3p*A_s*B - 2z*A_s*B_z - 2*(p*A-z*A_z)*B_s
  = 2*kappa*z^(D+1).                         (K)
```
Equivalence is conditional on the full power identity `R=z^D G`; (K) alone is not substituted for R. This compression retains every coefficient row of the Jacobian system, including its actual upper endpoint. In particular it does not set any optional leading coefficient nonzero.

## Constraints still imposed on the same arrays

The compression does not remove the capsule residue or literal source conditions. Thus retain `A_1=rJ`, `A_2=-F+(r/S)T`, and the forced `B_1,G_1,B_2,G_2` exactly as in `w1-second-layer-intersection-20260926/result.md`, with all remaining finite array entries free and `C,T` subject to the full identity. Retain all coefficient rows of `R`; equivalently, after imposing `R`, retain all rows of (K) instead of the expanded J rows.

Retain every `H^P_j,H^Q_j in C[u]` row for `0<=j<=2d,3d`, the actual low endpoint `kappa=a_0'*b_1-a_1*b_0'!=0`, both displayed power endpoints `g_0=b_0^2-lambda*a_0^3` and `G_w=B_(3d)^2-lambda*A_(2d)^3`, and the actual high endpoint `A_(2d)'*G_(w-1)-A_(2d-1)*G_w'=2*kappa*B_(3d)`. No endpoint is divided out or replaced by a support surrogate.

This coefficient compression is compatible with the corrected ordinary `J_2` weights because it is derived from the full J identity. It does not use the superseded `d=1` `H^Q_2` pole argument; its corrected leading cancellation remains in force. It gives no `d=2` monomial conclusion. The separate `(2,5)` threshold branches are outside this result.

## Outcome and precise block

**Scoped unresolved block.** Equation (K) is an equivalent compact encoding of all Jacobian coefficient rows only after the complete R identity is imposed. It does not by itself decide the residue-constrained finite coefficient ideal. I have no exact elimination certificate for a valid fixed first-layer fiber and no complete coefficient assignment satisfying R, (K), every literal membership row, both power endpoints, both actual Jacobian endpoints, and `kappa!=0` on one same pair. A finite prefix or a solution of (K) without R and membership is insufficient. Universal exclusion would also need uniform control over all allowed fibers and all `d>=3`.

The next decisive computation still needs to name an allowed fiber (including `r,S,alpha,beta,gamma,Z,d`), impose the entire coupled finite system, and return either a full witness or an exact no-solution certificate without localizing at optional coefficients. The algebraic compression above is a reproducible reduction, not that certificate.
