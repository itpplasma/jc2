# Source-row block control: nilpotence rows do not force the target into N

## Scope and exact block

This tests only the fixed profile `d=2, R=s^3(s-1), h=2, k=3, delta=3, D=6`, with the reviewed unsaturated 50-variable/177-generator quotient and target `F=gamma*kappa`. The selected block is the exact nilpotence derivation in the reviewed 59-variable linear quotient: quotient rows 79, 81, 97, 99, 122, together with the reviewed initial linear quotient and the exact substitutions `b4_0=b4_11=b4_12=0`. These are quotient-row indices, not indices in the original 296-row source list.

The verifier's exact row identities are

```text
79:  -b5_13^2/3
81:  2*b4_12 - 2*b5_11*b5_13/3 - b5_12^2/3
97:  -2*b5_3*b5_5/3 - b5_4^2/3
99:  -b5_3^2
122: 2*b4_11*b5_13 - 8*b4_12*b5_12/3 - 8*b4_12*b5_13/3 - 6*b5_13^2
```

As reviewed, these imply `N^11=0` for `N=(b5_13,b5_3,b5_4,b5_12)`, with coordinate exponents `2,2,4,6`. The block does **not** force `F` into `N`.

## Exact control against this block

In the 53-variable stage used by the reviewed unit-elimination packet, set every variable to zero except

```text
a0_0 = 1, a1_0 = 1, a2_4 = 1, b1_3 = 1.
```

Set `b5_13=b5_3=b5_4=b5_12=0` (and `b4_0=b4_11=b4_12=0` through the exact linear substitutions). This satisfies all five displayed block rows. Direct substitution into the packet's exact pre-elimination expressions gives

```text
gamma = -13,   kappa = -1,   F = gamma*kappa = 13.
```

Thus `F` does not vanish on the zero set of this selected row block plus `N`; in particular these identities alone cannot certify `F in N`. This is a control for the selected block, not a point of the full 177-generator ideal.

## Disposition

**Scoped no-go:** the reviewed coordinate-nilpotence source rows and their exact linear substitutions establish the exponent-11 transfer but do not provide the requested structural `F`-in-`N` step. A further source-row block or an explicit multiplier identity is needed. The first gap is membership of a power `F^m` in the complete 50-variable unsaturated ideal; neither this control nor the prior bounded basis timeouts decide that membership. No saturation or Rabinowitsch relation is used in the 50-variable query.

Closest control: the exact zero-J full power-and-membership controls in the fixed-profile packet; they do not have `kappa != 0` and therefore do not settle this target. The sparse-multiplier product-power search remains a distinct method and was not repeated.

Non-claims: no full-profile emptiness or existence result, no certificate `F^m` in the 50-variable ideal, no characteristic-zero nonmembership result, no consequence for other profiles, source admission, W16 as a whole, or JC2. The prior timeout remains no verdict.
