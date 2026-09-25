# Independent audit: fixed-profile continuation

## Finding

The frozen exact reduction and the reported system counts are internally
consistent. I found no dropped membership or Jacobian variables, and no
coefficient-field or saturation error in the generated Singular inputs. This
supports only the stated exact narrowed system; the two 90-second timeouts
give no emptiness or existence verdict.

## Recurrence and degree reduction

Writing `A=R^2(1+x)` with `x=(A_1z+...+A_4z^4)/R^2`, the power identity gives
`B=R^3(1+x)^(3/2)+gamma*z^6/2` through degree six. The added term affects
only `B_6`; coefficients `B_1,...,B_5` have the stated binomial recurrence.
In particular,

```text
B1 = 3 R A1/2,
B2 = 3 R A2/2 + 3 A1^2/(8 R),
B3 = 3 R A3/2 + 3 A1 A2/(4 R) - A1^3/(16 R^3).
```

At `s=0`, the `A1^2/R` term in `B2` has order `2r-3` when
`r=ord_0(A1)`, while `R*A2` has order at least 3. Polynomiality therefore
forces `r>=2`. If `r=2`, the `A1^3/R^3` term in `B3` has pole order 3,
whereas `A1*A2/R` has pole order at most 1 and `R*A3` is regular; that pole
cannot cancel, so `ord_0(A1)>=3`. At `s=1`, the `A1^2/R` term in `B2`
forces `ord_1(A1)>=1`. Since `R=s^3(s-1)`, these conditions imply
`A1=R U` for polynomial `U`.

With this substitution, `B3=3RA3/2+3UA2/4-U^3/16`. The frozen degree
bounds give `deg(RA3)<=9`, `deg(UA2)<=deg(U)+7`, and `deg(B3)<=11`.
For `deg(U)>=4`, `U^3` has degree `3deg(U)`, strictly larger than both
`deg(U)+7` and 9, so its leading term cannot cancel. Therefore `deg(U)<=3`.

The Jacobian identity is `J(P,Q^2-P^3)=2QJ(P,Q)`, by the product/chain
rule and cancellation of the `3P^2 J(P,P)` term. Since `deg_t(P)<=4` and
`deg_t(W)<=6`, `deg_t J(P,W)<=9`. As `Q` has exact `t`-degree 6, the identity
forces `deg_t J(P,Q)<=3` in the integral domain `C[s,t]`. Thus imposing
Jacobian coefficient rows 0 through 3 together with the complete power
identity makes rows 4 through 8 automatic.

## Frozen-input and encoding checks

All six hashes under `input_hashes` in `freeze.json` reproduce. The membership
JSON contains 22 `a` parameters and 51 `b` parameters. Its source coefficients
retain the fixed top coefficients `R^2` and `R^3`; the generator directly
substitutes every polynomial at `(s,t)=(1/u,u^3*c-u^2)` and rejects negative
`u` powers. It then forms all coefficients in `C[s]`, so the Singular ring
`0,(parameters,kappa,gamma),dp` is a characteristic-zero rational coefficient
field with every parameter represented as a variable.

The generated full and reduced inputs contain respectively 296 and 202
distinct equations as reported. All six power rows are kept (including the
unrestricted lower `w_0,...,w_5`), and the reduced file keeps all power rows
and four Jacobian rows. Both saturate by `kappa*gamma`, matching the desired
nonvanishing assumptions. The parameter list includes every membership
parameter plus `kappa,gamma`; I found no unused-variable omission affecting
the encoding. The saturation setup does not turn the timeout into a verdict.

## Disposition

The exact 296-equation system and its 202-equation Jacobian reduction are
verified as encodings of the stated fixed profile. Both Singular runs timing
out after 90 seconds with empty output is only a computational block. No claim
that the ideal is empty, or that the profile is impossible, follows here.
