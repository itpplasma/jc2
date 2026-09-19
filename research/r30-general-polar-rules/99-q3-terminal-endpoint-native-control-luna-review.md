# Luna Max review — q=3 terminal endpoint native control

19 September 2026. **PASS WITH SCOPE.** This independent review audits note
98 and its exact checker. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or the candidate files.

## Frozen packet

Base:

```text
9aaaaaff3babbafce695505b21dedd72354a4ef2
```
Candidate and checker hashes:

```text
b598234213cc16b62d1e1344eda2ede0a5221b2f0561e7bd55e52da0d2a9bab8  98-q3-terminal-endpoint-native-control.md
a2c8e5b4c9305eabcdf3a0ab0cabedd77f8d291e039cd2c9e2a48ed97e6d7866  check_q3_terminal_endpoint_native_control.py
```

The candidate is untracked in the shared worktree; these hashes freeze the
review inputs. No candidate-file repair was needed.

## Replay and independent controls

```text
python3 research/r30-general-polar-rules/check_q3_terminal_endpoint_native_control.py
PASS (delta,r,s)=(4,2,3) terminal chart determinant
PASS inhomogeneous endpoint forces nodal b != 0
PASS native support/corners and endpoint jet for non-Keller control
scope: terminal endpoint implication plus source-shaped control; no bridge
```

The cited terminal checker also passes its 78 exact assertions:

```text
python3 research/r24-common-prefix/check_terminal_newton.py
PASS: 78/78 exact checks
```

I independently recomputed the determinant, the quadratic-cubic Jacobian
identity, the control Jacobian, and the first terminal series coefficients.

## 1. Terminal determinant and jet identity

With (x=tZ), (y=t^{-2}Z^{-1}), and (Z=1+t^4W), direct differentiation
gives

\[
 \det\frac{\partial(x,y)}{\partial(t,W)}=\frac{t^2}{Z}.
\]

Therefore an actual constant Jacobian kappa has transformed leading term
kappa*t^2/Z=c*t^2+O(t^3), with c nonzero. The distinction between the
source constant and the normalized coefficient c is correctly kept in the
candidate.

For

\[
 P=W^2+a(t)+O(t^4),
 \qquad
 Q=b_3(t)W^3+b_2(t)W^2+b_1(t)W+b_0(t)+O(t^4),
\]

the terms shown in note 98 give

\[
\begin{aligned}
J_{t,W}(P,Q)={}&-2b_3'W^4-2b_2'W^3
 +(3a'b_3-2b_1')W^2\\
 &+(2a'b_2-2b_0')W+a'b_1.
\end{aligned}
\]

The omitted (O(t^4)) terms can first contribute at (t^3), because one
derivative in (t) lowers their order by at most one. Thus this is an exact
coefficient identity modulo (O(t^3)), which is the order needed for the
δ=4 endpoint. The phrase “at the displayed order” must be read in this
truncated sense; no candidate repair is required.

Equating the nonconstant coefficients gives (b_3=\beta), (b_2) constant,
and (b_1=b+(3/2)\beta a), after the legal constant target shear and
translation. The remaining equation is

\[
 a'\left(b+\frac32\beta a\right)=c t^2+O(t^3).       \tag{E}
\]

If (b=0) and (a=a_k t^k+\cdots), the first nonzero self-interaction has
order (2k-1), which is odd and cannot supply the nonzero order-two term.
If (b\ne0), equation (E) forces

\[
 a(t)=\frac{c}{3b}t^3+O(t^4).
\]

The conditional nodal limit (A(W)=W^2), (B(W)=\beta W^3+bW) is therefore
correct. The coefficient b is a terminal target coefficient; it is not the
packet source residual lambda.

## 2. Native support and endpoint control

For

\[
 H=y^2(x^2y-1),\qquad
 P=H^2+\frac{x^3}{3},\qquad
 Q=H^3+H+\frac{x^3H}{2},
\]

independent expansion gives support in `[0,4]x[0,6]` and
`[0,6]x[0,9]`, respectively, with both northeast corners equal to one. With
`z=x^2y`,

\[
 J_{x,y}(P,Q)=z(3z-2)\left(1+\frac{x^3}{2}\right).
\]

This is nonconstant, and (P_x(0,0)=P_y(0,0)=0), so the control cannot be a
Keller pair. In the terminal chart it nevertheless has limits

\[
 P\longrightarrow W^2,\qquad Q\longrightarrow W^3+W,
 \qquad J_{t,W}(P,Q)=t^2+O(t^5).
\]

Thus it exactly tests the claimed endpoint mechanism while retaining a global
failure of (J=1). It is a valid hostile control, not a source-level
counterexample.

## Verdict and first unsupported bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: terminal determinant; inhomogeneous delta=4 endpoint;
  quadratic-cubic coefficient identity with all lower displayed cross terms;
  b=0 parity obstruction; native support/corners; and the non-Keller control.
FIRST BAD BRIDGE: applying the conditional terminal jet to every literal
  q=3, ell=0, r=2 passport source, or treating the terminal coefficient b as
  the packet residual lambda. The chart, maximal-span face, actual Q scale,
  source residual, prefix behavior, and full native Keller rows remain open.
CONDITIONAL SUFFIX THAT SURVIVES: once the terminal chart and quadratic-cubic
  hypotheses are independently supplied, the inhomogeneous endpoint forces
  b!=0 and the nodal jet above. The control shows endpoint data alone do not
  imply global J=1.
NON-CLAIMS: no passport-to-chart theorem, no advertised-scale result, no
  prefix-removal theorem, no Keller counterexample, and no q=3 or JC2 closure.
REOPENING CONDITION: establish the terminal hypotheses from source data or
  derive a full native-row restriction that rules out the hostile control
  mechanism while retaining degree-drop and collision strata.
```
