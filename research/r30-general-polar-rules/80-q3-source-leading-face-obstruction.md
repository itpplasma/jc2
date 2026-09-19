# q=3 source-side leading-face premise: an exact first-row obstruction

19 September 2026. **DISCOVER / EXACT-COMPUTATION-SCOPED.** This note is a
bounded source-side control. It does not edit `PLAN.md` or the proof graph and
does not claim a Keller counterexample.

## Target and scope

The target implication is the one still needed before the retained-prefix
chart can be applied:

```text
literal q=3, ell=0, r=2 RNS source with J(P,Q)=1
  => wt_T(P) >= -8, wt_T(Q) >= -4s,
     and a finite nonzero leading P-face root.
```

Here `(u,v)=(2,3)`, `gcd(2,s)=1`, `s>2`, and the literal rectangles are
`[0,4] x [0,6]` for `P` and `[0,2s] x [0,3s]` for `Q`. The toric weight is

```text
wt_T(x^i y^j) = i - 2j,
```

so the two displayed inequalities are precisely the absence of monomials
below the `(2,3)` top face. The direct `m=1` scalar, `lambda`, retained
prefix, and lower-band image are deliberately not used here.

The exact result below is a negative source-side result: the first full
Jacobian row after the two shared edges does not imply either weight bound for
the allowed mate exponents `s >= 5`. A second exact control shows that the
finite-root premise is also not a support consequence. Both controls fail the
constant Keller row (`J=1`) and therefore are not legal Keller pairs.

## The full first lower y-row

Write the highest two y-rows in the original variables as

```text
P = y^6 b(x)^2 + y^5 p_1(x) + lower y-rows,
Q = beta*y^(3s) b(x)^s + y^(3s-1) q_1(x) + lower y-rows,
```

where `b` is monic of degree two, `beta != 0`, `deg(p_1) <= 4`, and
`deg(q_1) <= 2s`. This is the literal RNS edge expansion, not a P-only
truncation. The shared-edge coefficient equations give the displayed powers
of `b`; the two-edge endpoint argument recorded in the RNS working packet
gives `b=x^2` after centering in the unequal `(2,3)` cell. The calculation
below only uses that strongest edge output and therefore remains a test of the
next, unsupported step.

Set

```text
d_1 = 2q_1 - beta*s*b^(s-2)*p_1.
```

Directly expanding the full orientation
`J(P,Q)=P_x Q_y-P_y Q_x`, the coefficient of `y^(3s+4)` is

```text
[y^(3s+4)]J(P,Q)
  = -b * (3b*d_1' - (3s-1)b'*d_1).                  (1)
```

No lower y-row can enter this coefficient: the derivative lowers the sum of
the two y-degrees by one, so only `(6,3s-1)` and `(5,3s)` contribute.
Because `J=1`, this high-degree coefficient is zero. With `b=x^2`, (1)
becomes

```text
3x*d_1' - 2(3s-1)d_1 = 0.                           (2)
```

Comparing coefficients of a polynomial `d_1` shows that a nonzero term would
have degree `2(3s-1)/3=2s-2/3`, impossible. Hence the exact row conclusion is

```text
d_1=0,
q_1=(beta*s/2)*x^(2s-4)*p_1.                        (3)
```

For every allowed odd `s >= 5`, the right side is a polynomial in the legal
`q_1` degree range for every `p_1` of degree at most four. In particular,
`p_1=1` and `beta=1` give `q_1=(s/2)x^(2s-4)`, while (1) still vanishes
exactly. These two terms have weights

```text
wt_T(y^5) = -10 < -8,
wt_T(x^(2s-4)y^(3s-1)) = -4s-2 < -4s.                (4)
```

Thus the first full coupled row leaves precisely the lower-band leakage that
the desired leading-face premise would have to remove. The statement is not
that (3) extends to a complete Keller pair; later native rows and the constant
row may still remove this freedom.

## Exact common-power controls for the missing endpoint/root step

Take `s=5`, `H=x^2 y^3`, and first

```text
R_0 = H + y,
P_0 = R_0^2,
Q_0 = R_0^5.                                          (5)
```

These polynomials have the literal support rectangles, northeast coefficients
`1`, and the monomial shared edge `b=x^2`. Their exact Jacobian is
`J(P_0,Q_0)=0`, so every nonconstant coefficient equation of the full RNS
Jacobian system vanishes, but the Keller endpoint is exactly

```text
J(P_0,Q_0)-1 = -1.                                    (6)
```

The true weighted leading face is nevertheless the monomial
`x^4 y^6`, of weight `-8`; in the chart
`x=T Z, y=T^(-2) Z^(-1)` it is `Z^(-2)`, which has no finite nonzero root.
Consequently support, the monomial edge, and all homogeneous Jacobian rows do
not supply the finite-root premise.

For a separate exact weight-failure control, use

```text
R_- = H + y^3,
P_- = R_-^2,
Q_- = R_-^5.                                          (7)
```

Again `J(P_-,Q_-)=0` and the only RNS defect is the constant `-1`. The
literal rectangles and corner coefficients still hold, but

```text
wt_T(P_-) = -12 < -8,
wt_T(Q_-) = -30 < -20,
```

and the true leading P-face is the monomial `Z^(-6)`, with no nonzero root.
This second control has a nonmonomial top y-edge before the `J=1` endpoint is
imposed; it is included to show exactly what the constant row must exclude.

These are source-shaped controls, not legal Keller sources: they cannot refute
the legal universal claim. Their precise conclusion is narrower and useful:
the full homogeneous face equations and literal rectangles do not derive the
weight inequalities or a finite nonzero face root. A source-faithful proof
must use the remaining inhomogeneous `J=1` equations (and, if needed, the
actual mate/global properness data) to eliminate the controls and propagate
the divisibility in (3).

## Verdict and open boundary

**RESULT: bounded obstruction / no legal falsifier.** The requested
source-to-leading-face implication is not established. The exact first-row
identity leaves arbitrary nondivisible `p_1` for every `s >= 5`, and exact
common-power controls show that a finite nonzero leading P-face root is not a
support or homogeneous-Jacobian consequence. No statement is made about the
`s=3` special row closure, direct `m=1`, `lambda`, retained prefixes, lower
bands, source mates, or global submersion. The first unsupported implication
is the elimination of this lower-band freedom by the complete legal
`J(P,Q)=1` system.

## Reproduction

```text
python3 research/r30-general-polar-rules/check_q3_source_leading_face_obstruction.py
```

The checker replays (1) for a generic degree-four `p_1` and degree-`2s`
`q_1` at `s=5`, verifies the exact `d_1=0` specialization, checks both
common-power support/weight controls, and asserts the endpoint defect (6).
