# Luna Max review — q=3 source-leading-face obstruction

19 September 2026. **PASS WITH SCOPE.** This is an independent audit of the
bounded source-side note and its exact checker. It does not edit `PLAN.md`,
`docs/proof-graph.yaml`, or any authoritative status.

## Frozen packet

The reviewed base is

```text
6ace4da3d9b47b532adf9c424e345157005c5a91
```

The two uncommitted review inputs were frozen by these SHA-256 digests:

```text
f90c0e75a1e76bb15e5025ce5b75769b6643995f32d059c44300410569262b48  80-q3-source-leading-face-obstruction.md
265ac00a940ec200a7b0316d9dc6e34550541ddfa63d3d1cd36470d521076889  check_q3_source_leading_face_obstruction.py
```

## Replay

```text
python3 research/r30-general-polar-rules/check_q3_source_leading_face_obstruction.py
PASS full_first_y_row_identity_s5
PASS d1_zero_specialization
PASS bad_p1_degree_is_legal
PASS bad_q1_degree_is_legal
PASS bad_P_weight
PASS bad_Q_weight
PASS b_x2_ode_has_no_polynomial_mode
PASS R0_support
PASS R0_corner_coefficients
PASS R0_full_jacobian_zero
PASS R0_keller_endpoint_defect
PASS R0_weights
PASS R0_P_face_monomial_no_nonzero_root
PASS Rminus_support
PASS Rminus_corner_coefficients
PASS Rminus_full_jacobian_zero
PASS Rminus_keller_endpoint_defect
PASS Rminus_weight_failure
PASS Rminus_P_face_monomial_no_nonzero_root
PASS: q=3 source leading-face obstruction checks
```

## First-row audit

For

```text
P=b^2 y^6+p_1y^5+lower,
Q=beta*b^s y^(3s)+q_1y^(3s-1)+lower,
```

direct differentiation gives, with `d_1=2q_1-beta*s*b^(s-2)*p_1`,

```text
[y^(3s+4)] J(P,Q) = -b*(3b*d_1'-(3s-1)b'*d_1).
```

The signs and exponent are correct: the preceding `y^(3s+5)` terms cancel,
and any lower y-row has total Jacobian y-degree at most `3s+3`. With the
stated centered edge `b=x^2`, the polynomial identity reduces to

```text
3x*d_1'-2(3s-1)d_1=0.
```

Its only possible nonzero monomial would have degree
`2(3s-1)/3=2s-2/3`, so `d_1=0`; hence
`q_1=(beta*s/2)x^(2s-4)p_1`. For `s=5`, `p_1=1` has legal degrees and
produces weights `-10` and `-22`, below the claimed `-8` and `-20` bounds.
This is a valid obstruction to deriving the weight bounds from this row.

## Scope of the lower-band result

The note does not claim that this specialization satisfies all of `J=1`.
It proves only that the first nontrivial high-y row leaves the displayed
freedom; later native rows and the inhomogeneous constant equation can still
remove it. The checker tests the identity at `s=5`, while the symbolic ODE
argument supports the stated odd `s>=5` family. Thus this is a source-row
obstruction, not a legal Keller counterexample and not a refutation of the
full source implication.

## Common-power controls and finite roots

For `s=5`, `R_0=x^2y^3+y` gives `P_0=R_0^2`, `Q_0=R_0^5` with the required
rectangles and corner coefficients, but `J(P_0,Q_0)=0`, so the Keller defect is
`-1`. Its P leading face is `Z^(-2)` in the stated toric chart, with no root
in `C*`. The second control `R_-=x^2y^3+y^3` likewise has the rectangles and
corners, `J=0`, and P/Q weights `-12,-30`; its P face is `Z^(-6)` and again
has no finite nonzero root. The checker verifies these exact Laurent-face
claims, including the endpoint defect, so neither control is a legal Keller
falsifier.

## Verdict and first open bridge

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: first coupled y-row identity; legal degree ranges for its
  lower-band specialization; exact common-power support/root controls.
FIRST BAD BRIDGE: complete literal RNS plus J(P,Q)=1 has not been shown to
  eliminate the first-row freedom, force the two weight bounds, or force a
  finite nonzero P-face root.
CONDITIONAL SUFFIX: the note's bounded negative result is sound: support and
  homogeneous Jacobian-face equations alone do not provide those premises.
NON-CLAIMS: no legal Keller pair, no source-to-chart implication, no q=3
  row closure, no retained-prefix theorem, and no JC2 conclusion.
REOPENING CONDITION: an exact use of the remaining inhomogeneous Jacobian
  rows (and any separately justified mate/global hypotheses) that closes this
  bridge.
```
