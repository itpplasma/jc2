# Two-endpoint R2 lift: exceptional H0 rejects one fixed slice

## Disposition and scope

**Scoped no-go for one fixed first-layer/R2 lift.** In the selected strict
`q_chart=1,n=3,beta_chart=s` carrier, take `d=2`, `(h,k)=(2,3)`,
`r=s^3(s-1)`, and the two endpoint assignment
`V_P={0}`, `V_Q={1}`. The following same coefficient slice satisfies the
leading terms, the first common-power row, the `R_2` row, the joint content
divisibilities for rows `m>=2`, and both exact endpoint fibre identities.
It fails the exceptional `H_0` membership row at both endpoints. This rejects
that slice, not the endpoint assignment or every R2 lift.

Set `lambda=1`, `kappa != 0`, and write the ordinary source coefficients as
`P=sum P_m t^m`, `Q=sum Q_m t^m`. The fixed slice is

```text
P_0=kappa*s, P_1=s^2, P_2=0,
P_3=s^2*(s-1)^2, P_4=r^2;
Q_0=-kappa*(s-1), Q_1=(s-1)^2, Q_2=Q_3=0,
Q_4=3/8*s*(s-1)^3, Q_5=3/2*s^5*(s-1)^2, Q_6=r^3.
```
The `z`-array first layers are `A_1=P_3=s^2(s-1)^2` and
`B_1=Q_5=3rA_1/2`. With `A_2=P_2=0`, the exact second power row gives
`B_2=Q_4=3A_1^2/(8r)=3s(s-1)^3/8`. Each `P_m` (`m>=2`) is divisible
by `U_P=s^2(s-1)` and each `Q_m` (`m>=2`) by `U_Q=s(s-1)^2`.

At `s=0`, the displayed polynomials give `P(0,t)=0`, `Q(0,t)=t+kappa`,
and `P_s(0,t)=kappa`; at `s=1`, they give `Q(1,t)=0`,
`P(1,t)=t+kappa`, and `Q_s(1,t)=-kappa`. Thus both endpoint slopes and
residues have the required values on this same slice. Direct coefficient
substitution in the power identity gives `R_0=R_1=R_2=0`; the exact
Jacobian coefficients likewise give `E_0=E_1=E_2=0`. These are finite rows,
not a completed power or Jacobian system.

## Exceptional membership-row obstruction

The exact `j=0` row is

```text
H_0^F(u) = sum_m (-1)^m u^(2m) F_m(1/u).
```
For the displayed `P`, the coefficient of `u^(-1)` is `kappa`: `P_0` supplies
it, while no `P_m`, `m>=1`, has an `s^(2m+1)` term. For `Q`, the coefficient
is `-kappa` for the same reason. The independent direct substitution
` s=1/u, t=(c-1/u)u^3 ` gives the full `c^0` rows

```text
H_0^P = kappa/u - u^4 + 2u^3 - 2u,
H_0^Q = kappa - kappa/u - 3u^7/8 + 9u^6/8 - 21u^5/8
       + 27u^4/8 - 5u^3/2 + 2u^2 - u.
```
Both violate polynomiality for `kappa != 0`. This is a real same-slice
interaction: endpoint residues fix the nonzero linear coefficients of `P_0`
and `Q_0`, while this particular tail has no exceptional-row term to cancel
them. The exact `H_0` calculation is independently reproducible with
`check_prefix.py`, which compares the row formula with direct substitution.

## Global edge, transfer, and missing implication

The edge advanced is only the rejection of the fixed coefficient slice above
inside the selected conditional q=1 source carrier. Any actual source pair
having exactly these coefficients is ruled out by `P,Q in I`; no conclusion
transfers to another first layer, another R2 lift, a different source frame,
q>1, or universal source coverage. The result does not imply W16 or literal
integrality for the original problem.

The first missing implication is a family-wide elimination showing that every
endpoint-compatible first layer and every polynomial R2 lift forces the same
uncancellable `H_0` residue (or another full-row contradiction), while
retaining all power/Jacobian rows. Tails with nonzero coefficients at
`s^(2m+1)` can cancel the exceptional residues, so the displayed slice does
not establish that implication.

**Named hostile falsifier:** `TERMINATED_TWO_ENDPOINT_ARRAY_AT_BUDGET` is a
single unchanged polynomial pair with this `(d,h,k,r,V_P,V_Q)`, both exact
endpoint fibres, every coefficient of `B^2-A^3=z^D G`, every exact-J row,
and every literal membership row satisfied. Such a pair would show that the
content budget is attained and defeat any proposed family-wide exclusion.
No such array is exhibited here. An independent behavioral oracle for this
scoped calculation is the direct source-to-cover substitution in
`check_prefix.py`; it reports the nonzero negative-power coefficients rather
than checking repository state.
