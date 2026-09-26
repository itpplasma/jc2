# Two-endpoint R2 prefix survives the top H rows

## Result and scope

For the fixed profile `r=s^3(s-1)`, `A_0=r^2`, `B_0=r^3`,
`(h,k)=(2,3)`, there is a concrete finite coefficient prefix with distinct
P- and Q-content endpoints that satisfies the first two power rows and the
top literal membership rows `H^P_3,H^Q_5` on one unchanged array. Thus these
rows together do not yet exclude nonempty content. It is not an E2 or
full-array construction, and it gives no conclusion for universal W16
integrality. The `Pi=1` boundary is separate.

## Exact prefix

Set

```text
A_1=f=4r^2/s^2=4s^4(s-1)^2,     B_1=3rf/2,
A_2=-4r^2/s^4=-4s^2(s-1)^2,     B_2=0.
```

The `z^1` power coefficient is `2B_0 B_1-3A_0^2 A_1=0`. The `z^2`
coefficient is

```text
2B_0B_2+B_1^2-3A_0^2A_2-3A_0A_1^2=0.
```

Both identities hold as polynomial identities. At the P-content endpoint
`s=0`, `A_j(0)=0` for `j=0,1,2`, and `A_j'(0)=0` for `j=1,2`.
At the Q-content endpoint `s=1`, `B_j(1)=0` for `j=0,1,2`, and
`B_j'(1)=0` for `j=1,2`. The nonzero fibre coefficients are the allowed
linear coefficients from the opposite polynomial; the endpoint constant
slopes can be selected to obey the nonzero Jacobian residue. These are the
coefficientwise fibre conditions visible through this prefix.

For the two top literal rows, their exact polynomial numerators are

```text
U=s^2 A_1-4A_0=0,
V=s^2 B_1-6B_0=0=(3/2)rU.
```

Hence the required degree bounds `deg(U)<=9`, `deg(V)<=13` hold. The exact
independent rational-coefficient check is in `verify_two_endpoint_prefix.py`;
it expands the power coefficients, checks endpoint values and slopes, and
checks the two top-row identities.

## Boundary of the result

This example closes the R2 divisibility gap for simultaneous candidate
endpoints and shows that the top H rows do not eliminate this same prefix.
For this selected representative, the recorded E2 solution has
`G_2=r(C+(4c_0+3kappa)/s)`, which vanishes at both endpoints. A P-content
fibre instead needs `G_2(0)=c_0^2` (with the endpoint's nonzero content
coefficient in place of `c_0`), and the Q-content fibre needs a nonzero
`G_1(1)=-c_1^3`; the representative therefore fails the endpoint rows once
E2 is imposed. That is a conditional exclusion of this representative only.

The unclosed implication is family-wide: combine the E1 restrictions on
`G_1`, the rational exactness/principal-part condition from E2, subsequent
power and Jacobian rows, both complete endpoint systems, and every literal H
row on the same arrays. Neither an all-family obstruction nor a completed
`kappa!=0` array is established. At `Pi=1`, endpoint rows are absent; no
claim about that boundary follows from this nonempty-content prefix.
