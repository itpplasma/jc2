# Independent Luna Max review — arbitrary-depth native saturation

## Verdict

`PASS WITH SCOPE`.

The review is frozen against `main@48cb1252ac74e35d2e6201add73664eaa7f137cb`.
The audited note and independent derivation script are:

```text
07-native-arbitrary-depth-saturation.md
  1b15668a7880e864e331c6c3f97d59eedd05e0519c98720805b840f9cd960ad3
review_20260919_sonnet_native_arbitrary_depth_saturation.py
  0e3f2e55ff919ab1bd25026514340c5ca8c60e49d91b9409bbe4e88c8f48b062
```

The independent replay passed for `k=3`, `r=2`, `lambda=3`, `N=1,2`
(exact Jacobian identity and orders `2,3`) and for the `k=2`, `N=0,1`
controls. The existing q3 shadow checker also passes all 39 assertions.

## Passed statement

For `H=y^k(x^2 y-1)`, `P=H^r+lambda*x`, the displayed integral formula
for `T_j` is polynomial. Direct differentiation gives

```text
J(P,T_j) = c_j F'(z) F(z)^j,
F(z)=z^k(z-1),
```

so the finite sum `Q_N` has the claimed closed-form Jacobian. Lagrange
inversion supplies the coefficients `c_j`, with `c_(N+1) != 0`, giving exact
order `N+1` at `z=1` and the stated terminal agreement. All denominators are
nonzero under `k,r >= 2`, `lambda != 0`, and `N >= 0`. The terminal
normalization and first residual-class calculations are consistent with the
note.

## Boundary and first unsupported bridge

Every finite `Q_N` has a nonconstant global Jacobian defect; these are
stress-test controls, not Keller pairs. The result rules out only a
bounded-depth closer independent of mate degree. It does not extend the
shadow to a genuine constant-Jacobian/source-submersion result, prove native
exclusion for arbitrary RNS sources, or close JC2.
