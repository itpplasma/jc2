# Independent Luna review: HK conductor quotient module

20 September 2026. **PASS WITH SCOPE.** Reviewed against `main@def5725b`.

The exact checker returns `PASS_EXACT_HK_CONDUCTOR_QUOTIENT_MODULE`. With

\[
A_C=\mathbf C[H]\oplus z(1+H^2)\mathbf C[H]
\subset N=\mathbf C[H]\oplus z\mathbf C[H],
\]

the quotient is
\(
N/A_C\simeq\mathbf C[H]/(1+H^2)
\), with basis `[z],[zH]`. Multiplication by `H` is

\[
\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\]

and `1+H^2`, `V`, `L`, `U`, and `W` annihilate the quotient. The finite
module calculation and its checker are correct.

The phrase “supported over `V=0`” is only a statement about the `V`
coordinate projection: the conductor support itself is `H^2+1=0,W=0` on
the residual `K=0` curve and is disjoint from `E`; the residual curve meets
`E` separately at the origin of the displayed boundary coordinates.

**First unsupported bridge:** promoting this finite residual-conductor module
to an actual retained-ideal/global conductor-infinity functional that
obstructs a polynomial Keller pair, equivalently proving a boundary-
constancy consequence from `J(P,Q)=1`.
