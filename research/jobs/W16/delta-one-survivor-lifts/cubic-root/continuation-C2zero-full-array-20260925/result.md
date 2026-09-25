# Cubic-root fixed profile: exact same-array obstruction

26 September 2026. **No complete array exists in the frozen `G2=G3=0`
slice.** The obstruction uses original power and Jacobian rows past the
reviewed `c^6/c^5` chart projection. It is for this fixed profile only.

## Scope and normalization

Keep the selected `q_chart=1,n=3,beta=s` carrier and one unchanged pair, with
`d=6,h=2,k=3`, `p=12,q=18,w=8,D=28`,
`A_0=alpha*x^18`, `B_0=beta*x^27`, `G_0=c0*x^12`,
`G_1=kappa*beta/(3*alpha)*x^10`, `A_1=B_1=0`, `G_2=G_3=0`, and
`alpha*beta*c0*kappa != 0`; here `x=s-a`. The full arrays have endpoints
`A_0..A_12`, `B_0..B_18`, `G_0..G_8` and satisfy
`B^2-lambda*A^3=z^28*G`, with `lambda=beta^2/alpha^3`, plus every actual
Jacobian and literal membership row.

Constantly rescale `A,B,G` by `alpha,beta,c0`. This preserves polynomiality
and membership, makes `lambda=1`, and writes the normalized nonzero forcing
as `rho=kappa*beta/(alpha*c0) != 0`, so
`A_0=x^18`, `B_0=x^27`, `G_0=x^12`, `G_1=(rho/3)*x^10`.

## The `C2 != 0` branch is already excluded by same-array rows

The fixed low-jet equations give
`A_2=C2*x^15`, `B_2=(3/2)*C2*x^24`,
`A_3=-(rho/3)*C2*x^13`, `B_3=-(rho/2)*C2*x^22`.
Let `F` be the unique square-root series in `C(x)[[z]]` with
`F^2=A^3` and `F_0=B_0`; it exists because `2*F_0 != 0` and `R_0` gives
`F_0^2=B_0^2=A_0^3`. For each `1<=n<=27`, subtract the coefficient of
`F^2-A^3=0` from `R_n=[z^n](B^2-A^3)=0`. If `B_i=F_i` for `i<n`, the
difference is exactly `2*B_0*(B_n-F_n)`. Induction gives `B_n=F_n` through
`n=27`; since `B` has endpoint degree 18, `F_19=...=F_27=0`. At row
`R_28`, factorization gives
`[z^28](B^2-F^2)=2*B_0*(B_28-F_28)=G_0`; with `B_28=0`, this is
`F_28=-G_0/(2*B_0) != 0`.

Differentiating `F^2=A^3` gives `2*F*F_z=3*A^2*A_z`. Since `A` and `F`
are units and `F^2=A^3`, this is equivalent to
`2*A*F_z-3*A_z*F=0`. Its coefficient at `z^n` is

```text
2*(n+1)*A_0*F_(n+1)
  + sum_(i=1..12) (2*n+2-5*i)*A_i*F_(n-i+1) = 0,
```

with negative indices zero. At `n=29`, the exact row is
`60*A_0*F_30 + 50*A_2*F_28 = 0`: `A_1=0`; terms `i=3..11` multiply
`F_27..F_19=0`; and the `i=12` multiplier is zero. Hence
`F_30=-(5/6)*(A_2/A_0)*F_28`.

For the other side of the comparison, set `Delta=B-F`. Its order is at least
28, so `Delta^2` starts at 56. The `z^30` coefficient of
`B^2-F^2=2*F*Delta+Delta^2` is
`2*(F_0*Delta_30+F_1*Delta_29+F_2*Delta_28)`. Here `F_1=0` because the `z^1` root row is
`2*F_0*F_1=3*A_0^2*A_1=0`, while `B_28=B_30=0`, so `R_30` and `G_2=0` give
`F_0*F_30+F_2*F_28=0`. The `R_2` and root rows are respectively `2*B_0*B_2=3*A_0^2*A_2` and
`2*F_0*F_2=3*A_0^2*A_2`; with `F_0=B_0` and `B_0^2=A_0^3` they give
`F_2/F_0=(3/2)*A_2/A_0`. Comparing the two expressions leaves
`(2/3)*(A_2/A_0)*F_0*F_28=0`; thus `A_2*F_28=0`, hence `C2=0`.
This does not use the chart-boundary projection; `R_31` is not needed.
Consequently `A_2=A_3=B_2=B_3=0`.

## Same-array recurrence and the first high-row obstruction

Differentiate the *same* power identity in `z` and set

```text
T = 2*A*B_z - 3*A_z*B,
Y = 28*A*G + z*A*G_z - 3*z*A_z*G.
```
Then `B*T=z^27*Y`. Since `B_0` is a unit in `C(x)[[z]]`, `z^27|T`.
Also `deg_z(T)<=29`, and its `z^29` coefficient is
`(2*18-3*12)*A_12*B_18=0`. Therefore

```text
T=z^27*(s0+s1*z),  Y=B*(s0+s1*z),
s0=28*x^3,  s1=(29*rho/3)*x.
```
The second identity is an exact consequence of all same-array power rows,
not a chart projection. Its coefficient `m` is
`sum_(i+j=m)(28+m-4*i)*A_i*G_j=s0*B_m+s1*B_(m-1)`.
The exact Jacobian row is

```text
E_m = sum_(i+j=m)((8-j)*A_i'*G_j-(12-i)*A_i*G_j') = 2*rho*B_(m-1).
```

For `m=4..7`, `R_m` gives `B_m=(3/2)*x^9*A_m`. The syzygy and `E_m`
then force, for arbitrary polynomial coefficients (primes mean `d/dx`),

```text
A_4 = C*x^12,
A_5 = (rho*C/21)*x^10,
A_6 = -(rho^2*C/147)*x^8 + tau*x^9,
A_7 = (13*rho^3*C/9261)*x^6 + (rho*tau/14)*x^7.
```
Here the only resonant Euler mode before `m=8` is the free `tau*x^9` in
`A_6`; the `A_5` and `A_7` resonance exponents are nonintegral, so their
polynomial solutions are unique. The corresponding needed coefficients are
`B_m=(3/2)*x^9*A_m`,
`G_4=(13/16)*C*x^6`,
`G_5=(13*rho*C/42)*x^4`,
`G_6=x^2*(221*rho^2*C+28224*tau*x)/29988`, and
`G_7=rho*(-13*rho^2*C+7056*tau*x)/18522`.

Let `A_8=sum_n a_n*x^n`. The actual row `R_8` and the syzygy coefficient
`m=8` give
`B_8=(3/2)*x^9*A_8+(3/8)*C^2*x^15` and the following exact coefficients:

```text
[x^-2]G_8 = (19/18)*a_4 + (923/2000376)*rho^4*C,
[x^-1]G_8 = (19/18)*a_5 + (71/3024)*rho^2*tau,
[x^15]E_8 = (28/3)*a_4 + (260/83349)*rho^4*C,
[x^16]E_8 = (14/3)*a_5 + (11/252)*rho^2*tau.
```
`G_8` is an actual polynomial coefficient of the same `W`, so its negative
powers vanish. The first and third equations eliminate `a_4`:
`[x^15]E_8-(168/19)*[x^-2]G_8=-(169/175959)*rho^4*C=0`.
Thus `C=0`. With `C=0`, the second and fourth equations similarly give
`[x^16]E_8-(84/19)*[x^-1]G_8=-(8/133)*rho^2*tau=0`, hence `tau=0`.

Now `A_4..A_7=B_4..B_7=G_4..G_7=0`. The same `m=8` rows reduce to
`G_8=(19/18)*x^-6*A_8` and
`[x^(n+11)]E_8=(14/3)*(6-n)*a_n`. Polynomiality of `G_8` removes `n<6`,
and `E_8=0` removes every `n>6`; hence `A_8=xi*x^6`.

At `m=9`, `R_9` gives `B_9=(3/2)*x^9*A_9`. The syzygy gives
`A_9=-(77*rho*xi/246)*x^4`. Substitution into the *actual* `E_9` leaves
`E_9=-(133/123)*rho*xi*x^15`, so `xi=0` and `A_8=A_9=0`.
Inductively for `m=10,11,12`, the preceding `A_i,B_i` and the `G_j` with
`j>=2` vanish, so the syzygy reduces to
`(28-3*m)*A_m*G_0=s0*B_m`, with `B_m=(3/2)*x^9*A_m`; its coefficient
mismatch is `-(14+3*m)*A_m*G_0`, so `A_10=A_11=A_12=0`. Rows
`R_13..R_18` now give `B_13..B_18=0` successively.

The arrays have therefore collapsed to `A=A_0`, `B=B_0`, but then
`[z^28](B^2-A^3)=0` while `R_28` requires it to equal `G_0=x^12 != 0`.
This contradiction is inside the original same-array power/Jacobian rows
and polynomiality of the actual `G` coefficient. Literal `H^P/H^Q` rows
are not needed to exclude the branch.

## Boundary

For this fixed `d=6,h=2,k=3` profile with `G_2=G_3=0` and nonzero
`G_0,G_1,kappa`, there is no complete same-array `A,B,G` polynomial
prefix satisfying the power and Jacobian rows; therefore none can also
satisfy all literal membership rows or either endpoint. This extends beyond
the reviewed `c^6/c^5` boundary projection using `R_2,R_4..R_9,R_28`,
syzygy consequences of the complete power identity, and `J_4..J_9`.
No other `d,h,k` profile, chart, source admission, W16, or JC2 conclusion
is claimed.

## Check

`verify_c2zero_full.py` verifies the displayed exact row reductions and
eliminants over `Q[rho,C,tau]`. It checks the formal-root coefficient
comparison, the `m=4..9` rows, and the polynomiality/Jacobian coefficient
pairings. This is an algebraic certificate for the scoped obstruction, not
an experiment or a finite-prefix extrapolation.
