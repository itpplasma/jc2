# Corrected rootwise-to-global-image status: exact residual remains open

26 September 2026. Consumer `W16_INTEGRALITY`; fixed profile `d=1,
p=2,
q=3,
deg(r)=3`, over `C`, with one unchanged polynomial Keller pair and complete finite arrays. This continuation uses the fresh PASS receipt and its corrected literal-membership rows. It does not use the superseded `H^Q_2` exponent.

## Exact consequence of the correction

Write `A0=alpha*r^2`, `B0=beta*r^3` with `alpha,beta != 0`, and
`P=X+A1*t+A0*t^2`, `Q=B3+Y*t+B1*t^2+B0*t^3`. The corrected rows include

```text
H^P_0 = X-u^2*A1(1/u)+u^4*A0(1/u),
H^P_1 = u^3*A1(1/u)-2*u^5*A0(1/u),
H^P_2 = u^6*A0(1/u),
H^Q_0 = B3(1/u)-u^2*Y(1/u)+u^4*B1(1/u)-u^6*B0(1/u),
H^Q_1 = u^3*Y(1/u)-2*u^5*B1(1/u)+3*u^7*B0(1/u),
H^Q_2 = u^6*B1(1/u)-3*u^8*B0(1/u),
H^Q_3 = u^9*B0(1/u),
```
all required to lie in `C[u]`. `H^P_1` forces `deg(A1)=4` and
`lc(A1)=2*alpha*rho^2` for `lc(r)=rho`. The cross-multiplied R1 identity
`2*A0*B1=3*B0*A1` then gives `B1=(3*beta/(2*alpha))*r*A1` in the domain
`C[s]`, so `deg(B1)=7` and `lc(B1)=3*beta*rho^3=3*lc(B0)`. Consequently,
the only possible negative-power term in the corrected `H^Q_2` is at `u^-1`,
and its coefficient cancels. This row is polynomial and yields no exclusion.

## Same-array system that remains to be decided

The surviving test is on this same tuple and same marked source coordinate. It
retains

```text
R0: B0^2=lambda*A0^3,
R1: 2*A0*B1=3*B0*A1,
R2: B1^2+2*B0*Y=lambda*(3*A0^2*X+3*A0*A1^2),
```
the endpoint `X'Y-A1*B3'=kappa` with exact `kappa != 0`, and

```text
G0=2*B0*B3+2*B1*Y-lambda*(A1^3+6*A0*A1*X),
G1=Y^2+2*B1*B3-lambda*(3*A1^2*X+3*A0*X^2),
G2=2*Y*B3-3*lambda*A1*X^2,
G3=B3^2-lambda*X^3,
```
with all `G_i` polynomial (R3--R6). The additional Jacobian rows are

```text
K1: 2*X'*B1+A1'*Y-A1*Y'-2*A0*B3'=0,
K2: 3*X'*B0+2*A1'*B1+A0'*Y-A1*B1'-2*A0*Y'=0.
```
The seven memberships above remain literal coefficient conditions on these
same arrays. In the endpoint-overlap form, `X=Xstar+u2*T` and
`Y=Ystar+(3/2)*(beta/alpha)*r*u2*T`, with the same scalar `T` in every row,
and the endpoint is the polynomial identity

```text
Xstar'*Ystar-A1*B3'-kappa
 +(3/2)*(beta/alpha)*u2*T*Xstar'*r = 0.
```
No coefficient is inverted in this identity. Polynomial termination of
`X,Y,B3,G0,...,G3` is part of the system.

I find no proof of a compatible common polynomial tuple and no separator of
this coupled residual from the corrected rows. Rootwise solvability or the
layer-two affine image does not imply a common tuple satisfying R0--R6, K1--K2,
the seven memberships, and the nonzero endpoint. Conversely, cancellation in
`H^Q_2` removes the earlier proposed emptiness argument but does not prove
nonemptiness. A bounded prefix cannot settle polynomial termination, and no
finite bound or complete elimination certificate is available in this scope.

**Result: precise unresolved block.** The fixed-profile, same-array polynomial
system just displayed remains undecided. This says nothing about admission of
the chart, other profiles, a q=1 source transfer, or the global W16 statement.
No source pair, exclusion, or narrowing beyond the correction is claimed.
