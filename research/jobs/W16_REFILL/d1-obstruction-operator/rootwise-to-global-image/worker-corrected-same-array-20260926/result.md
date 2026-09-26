# Corrected same-array discriminator: exact reductions, residual block

26 September 2026. Consumer `W16_INTEGRALITY`. Scope is only the fixed
`d=1,p=2,q=3,deg(r)=3` array over `C`, with one unchanged polynomial pair,
the fixed marked source coordinate, nonzero `alpha,beta,kappa`, all
`R0--R6`, `K1--K2`, seven literal memberships, both endpoints, and polynomial
termination. This continues the corrected row system; it does not reuse the
withdrawn `u^4*B1` exclusion.

## Exact consequences checked

Write `rho=lc(r)`, `A0=alpha*r^2`, and `B0=beta*r^3`. The corrected
`H^P_1` gives

```text
deg(A1)=4,                 lc(A1)=2*alpha*rho^2.
```

Cross-multiplied `R1`, cancelling only the nonzero polynomial `r^2` in
`C[s]`, then gives

```text
B1=(3*beta/(2*alpha))*r*A1,
deg(B1)=7,                  lc(B1)=3*beta*rho^3.
```

The corrected row is `H^Q_2=u^6*B1(1/u)-3*u^8*B0(1/u)`. Its only
possible negative power is `u^-1`; its coefficient is
`lc(B1)-3*lc(B0)=0`. All other terms have nonnegative exponent. This row is
polynomial and provides no exclusion.

The remaining membership rows give further exact degree restrictions. `H^P_0`
forces `deg(X)<=2` and `lc(X)=alpha*rho^2` at degree two. `H^Q_1` forces
`deg(Y)<=5` and `lc(Y)=3*beta*rho^3` at degree five. `H^Q_0` forces
`deg(B3)<=3` and `lc(B3)=beta*rho^3` at degree three. In particular these
are bounds with the displayed nonzero top coefficients, not free zero-leading
branches. `H^P_2` and `H^Q_3` are automatic from the fixed degrees of `A0`
and `B0`.

There is also an exact reduction of `R2`. Using `R0` (`lambda=beta^2/alpha^3`)
and the cross-multiplied `R1`, its difference of sides is equivalent in
`C[s]` to

```text
r*Y = (3*beta/(2*alpha))*r^2*X
       + (3*beta/(8*alpha^2))*A1^2.                (R2')
```

Thus the residual fiber necessarily satisfies `r | A1^2`, and `Y` is then
fixed by `X,A1` through this identity. No rootwise choices are made. The
highest degree-six coefficients in the endpoint `X'Y-A1*B3'=kappa` cancel
from the forced leading coefficients above, so that endpoint gives no
leading-term contradiction. The remaining coefficients of `R2'`, `K1--K2`,
`R3--R6`, the endpoint, and the lower membership coefficients are still
coupled through the same arrays, especially `B3`.

On the squarefree-cubic subcase, `r | A1^2` entails `r | A1` in `C[s]`.
This exact divisibility observation does not apply as stated to repeated-root
cubics, which remain covered only by `r | A1^2` here.

## Result and exact remaining gap

These reductions do not decide whether one common polynomial tuple satisfies
the full corrected system. I have no verified completion, and no separator
of its residual coefficient fiber. In particular, the degree/divisibility
conditions do not imply the remaining array equations or polynomial
termination. The local second-layer affine image and separate local
solvability likewise do not construct a common polynomial array.

**Result: precise unresolved block.** The next missing implication is a
solution or emptiness proof for the coefficient fiber after imposing `R2'`,
all remaining `R/J` rows, the scalar endpoint, and every lower literal
membership coefficient on the same arrays. The `d=2` monomial case remains
unresolved and untouched. No chart admission, source transfer, or W16
conclusion is claimed.
