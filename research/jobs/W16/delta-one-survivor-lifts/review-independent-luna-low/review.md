# Independent Luna review: delta-one low-row packets

25 September 2026. Fresh equation audit of the square-resonance packet and the [3,1] residual packet, reconstructed from the parent strict-membership system and the independently reviewed rational ODE classification. The source-degree cutoffs are checked against the reviewed Moskowicz filter. Scope is the selected `q_chart=1` same-source carrier only; no transfer to `q_chart>1`, chart admission, source existence, exclusion, or JC2 conclusion.

## Verdicts

- **Square-resonance packet: PASS WITH SCOPE.** Its ODE particular-plus-resonance formulas, first-row relations, `R2`, `J2`, `p-2/q-2` membership rows, and endpoint indexing agree with the parent equations. The cutoff `d>=3` is the correct residual after the conditional same-source Moskowicz filter.
- **[3,1] residual packet, frozen original version: FIRST INVALID FORMULA is (ODE-31).** The stated particular has the wrong sign for the stated right-hand side. The dependent normalized relation repeats the same sign error. The downstream `R2-31` and `J2-31` formulas, indices, and residual cutoff are correct independently of that sign, but the packet as frozen does not pass as written.

## Reconstruction and checks

For the square branch, solve `2S Z' + S' Z = nu` directly. For `S=c`, `c(s-a)^4`, `c(s-a)^6`, the solutions are respectively

```text
nu*s/(2c)+C;
-nu/(2c(s-a)^3)+C/(s-a)^2;
-nu/(4c(s-a)^5)+C/(s-a)^3.
```

These are exactly the packet formulas, including the homogeneous `C/sqrt(S)` terms. The definition `Z=G1/G0-(w/p)A1/A0` and the displayed `B1,G1` expressions agree with the `z^1` power and Jacobian rows. The membership residual compatibility (M1) follows by substituting those definitions. Expanding the parent `H_j` formula at `j=p-2` yields the three terms and exponents printed in the packet; the Q row is identical after replacing `p,A_i` by `q,B_i`.

For `m=2`, the parent Jacobian coefficient is

```text
(w-2)A0'G2-pA0G2' +(w-1)A1'G1-(p-1)A1G1'
 +wA2'G0-(p-2)A2G0'
 = h*kappa*(h-1)*B0^(h-2)*B1.
```

Both packets' `J2` equations match. Their `R2` equations are the order-two binomial expansion; the normalized [3,1] version follows after `lambda=1`, `A0=rho^h`, `B0=rho^k` and division by the common nonzero factor. Since `D=d(h+k)-2`, `[z^2]` is in the vanishing range in both stated scopes. At the high endpoint, `N=p+w-1=q(h-1)+1`; only `(i,j)=(p,w-1),(p-1,w)` contribute on the left, yielding the printed endpoint row. The top power row is at degree `dhk=D+w` as stated.

For the [3,1] ODE, put `x=s-a`, `Delta=b-a`, `S=sigma*x^3*(x-Delta)`. Direct differentiation gives

```text
(2S*d/ds + S') (C/x^2) = sigma*Delta*C.
```

Therefore the unique rational solution to right-hand side `eta` is
`Z=+eta/(sigma*Delta*x^2)`, not the packet's negative expression. Its later relation for `G1/G0` must likewise have `+eta/(sigma*Delta*(s-a)^2)`. The packet's control `a=0,b=1`, `Z=eta/s^2` confirms this positive sign. The homogeneous solution is proportional to `S^(-1/2)`, which is not rational for multiplicities `(3,1)`, so uniqueness is valid. This sign correction repairs the ODE bridge; it does not change `R2-31`, `J2-31`, or prove anything about extension to the full arrays.

## Queue-scope arithmetic

The reviewed Moskowicz filter gives `G=gcd(d,R)` for common-factor degree `R`. In the square branch `r=eta^d`, `R=d*e` and `G=d` (also for `e=0`); the conditional adapter covers `d=1,2`, leaving `d>=3`. In the [3,1] branch, `rho=gamma*S^(d/2)`, `deg(S)=4`, so `R=2d`, `G=d`; with even `d`, the covered case is `d=2`, leaving even `d>=4`. These are queue filters for literal same-source `q_chart=1` profiles, not source-admission or existence results. The square packet correctly labels its adapter as conditional/unreviewed; the independent filter review validates the stated arithmetic/theorem scope.

## Scope limit

No finite prefix settles the remaining coefficient functions. Even after correcting the [3,1] sign, the coupled full `R/J/H` system and endpoint conditions remain open. No conclusion is transferred to `q_chart>1` or an arbitrary chart field.
