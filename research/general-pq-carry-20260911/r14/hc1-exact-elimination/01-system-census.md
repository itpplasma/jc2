# HC1 system census

Frozen before HC1 computation on 2026-09-16. The counts below are the exact
compiler census, not a Groebner result and not a completeness claim for every
JC2 corner.

## Sector X1-FP72 (fixed sparse native `P`, complete bounded `Q` rectangle)

Discrete labels:

    P = x + lambda*x^16*y^56 + mu*x^8*y^20
    Q support = {(i,j): 0 <= i <= 24, 0 <= j <= 84}
    kappa = 1
    coefficient field = Q[lambda,mu] before base change to C

The source terms, including the `lambda=0`, `mu=0`, and both-zero strata,
are retained. No coefficient is divided out. The fixed-P formulation is
linear in every `Q` coefficient.

| quantity | census |
|---|---:|
| native `P` parameters | 2 (`lambda`, `mu`) |
| native `Q` coefficients | 2,125 |
| full Jacobian rows | 4,341, including affine row `(0,0)` |
| nonzero coefficient-matrix entries | 6,324 |
| fixed integer linear pivots | 2,100 |
| retained `Q` constants | 25 (`c_0,...,c_24`) |
| retained coefficient rows | 2,241 (2,168 identically zero) |
| nonzero residual equations | 73 |
| residual degree histogram | degree 2: 23; degree 3: 31; degree 4: 18; degree 5: 1 |
| variables after pivots, before collision | 27 |
| variables after adding `(a_1,a_2,b_1,b_2,u,v)` | 33 |
| equations after pivots, before collision | 2,244 including retained zero rows |
| equations after collision marks | 2,247 |

Expected Krull dimension before the 73 residuals is 27 (the graph variables
`lambda,mu,c_0,...,c_24`); the dimension after the residual ideal is not
assumed and will be measured only by exact/module computations. The collision
distinctness saturation is encoded by the literal equation

    u*(a_1-b_1) + v*(a_2-b_2) - 1 = 0.

No leading-unit saturation is needed for this fixed-P exclusion. If a later
raw rectangle job uses corner units, it must adjoin an auxiliary inverse
variable rather than divide by the corner coefficient.

## Reduction obligations

1. Eliminate only the 2,100 fixed nonzero integer derivative pivots.
2. Substitute the graph into every remaining Jacobian row and collision mark.
3. Retain all 25 constant modes and every zero/rank stratum.
4. Verify each dual identity against all 2,125 native `Q` columns and the
   affine source row.
5. Treat the resulting sparse source family as fixed-P evidence only.

## Sector X2-FIXED-A

The polynomialized X2 candidate has

    A(T,Y) = 4*(Y-1)*(Y+2)^2/27,
    B(T,Y) = 2*T*(Y-1)*(Y+2)/9,
    J(A,B) = -8*Y*(Y-1)*(Y+2)^2/81.

For fixed `A`, a polynomial mate `Q(T,Y)` with constant Jacobian would have

    J(A,Q) = A_Y*Q_T = kappa,
    A_Y = 4*Y*(Y+2)/9.

The exact divisibility obstruction `A_Y | kappa` is the complete fixed-A
polynomial-mate check in `Q[T,Y]`; it is not an obstruction to every possible
correction of `A`. The three collision points and all denominator conditions
remain in the X2 control input.

## Predictions recorded before runs

- X1-FP72: every full-Q dual replay returns zero in every native column and
  the two exact parameter obstructions `lambda^2` and `mu^4`.
- X2: the rational seed passes its exact identities; the polynomialized pair
  passes polynomiality and collision but fails constant-Jacobian.
- A fixed-A mate search returns no polynomial constant-J mate for any tested
  positive support cap; the reason is the exact nonunit factor `A_Y`.
- The modular replay agrees with the rational-pivot rank and does not by
  itself change any evidence status.
