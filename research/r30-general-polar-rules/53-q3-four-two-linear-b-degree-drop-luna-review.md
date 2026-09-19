# R30 note 52 — independent Luna Max review

19 September 2026. **PASS WITH SCOPE.** JC2 remains **OPEN**. This review
does not promote `PLAN.md` or `docs/proof-graph.yaml`.

## Frozen inputs and replay

The candidate note is the untracked
`52-q3-four-two-linear-b-degree-drop.md`, with current SHA-256

```text
4ce6dfe9bcd6a032a2814a055cdc963550c122630c61686b67c95e95874d8ffa
```

The earlier review freeze recorded `468014ba...`. A byte comparison shows
that the candidate changed only by adding the two-line replay-environment
metadata (`Python 3.14.6, SymPy 1.14.0, msolve 0.10.1`); deleting those lines
reproduces the earlier hash exactly. No equation, checker input, scope, or
mathematical claim changed.

Its checker hash agrees with the candidate's recorded value:

```text
research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
b5c45c42330aabdd090dc1eaca0330bb366ff2fbc1b2d88abb380bf26b675d15
```

The declared base is
`79b835006a41c0613f0ae6d34963074d51b62ae2`; current `main` is that same
commit. The named predecessor-path patch is the empty-patch hash

```text
e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
```

For a reproducible review freeze, the following 11-path manifest includes the
candidate/checker and the directly consumed ledger, finite-chart, and prior
synthesis/review inputs. In lexicographic order, `sha256sum` on these paths
followed by `sha256sum` gives

```text
368e8f93d1aa04e55869aa2870323a20e1fbf1600da30fb031fc56e3f4a4ae27
```

```text
research/r30-general-polar-rules/01-four-two-allocation-ledger.md
research/r30-general-polar-rules/04-four-two-simple-at-double-reduction.md
research/r30-general-polar-rules/05-four-two-simple-at-double-r10.md
research/r30-general-polar-rules/06-four-two-simple-at-double-r10-luna-review.md
research/r30-general-polar-rules/50-q3-fourfold-allocation-synthesis.md
research/r30-general-polar-rules/51-q3-fourfold-allocation-synthesis-luna-review.md
research/r30-general-polar-rules/52-q3-four-two-linear-b-degree-drop.md
research/r30-general-polar-rules/check_four_two_allocation_ledger.py
research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
research/r30-general-polar-rules/check_four_two_simple_at_double.py
research/r30-general-polar-rules/check_four_two_simple_at_double_r10.py
```

The candidate did not print a complete manifest digest/path list; the review
manifest above is an independent provenance clarification, not a mathematical
repair. The current candidate records the replay environment as Python 3.14.6,
SymPy 1.14.0, and `msolve` 0.10.1. A control with an inconsistent
characteristic-zero system
returned `[-1]`, while a consistent control returned a root list, confirming
the solver marker used below.

The exact replay was:

```text
python3 research/r30-general-polar-rules/check_four_two_linear_b_degree_drop.py
```

It exited zero and returned:

```text
PASS R30 [4,2] (0,1) linear-B degree-drop chart
literal chart: B=p*t, p!=0; projective second zero is infinity
contact pivot: H=C1+3*p^2+1; leakage factor: L=C1+p^2+2
direct fingerprints P5..P9: {5: (5, 13), 6: (6, 24), 7: (7, 35), 8: (8, 71), 9: (9, 88)}
H=0 fingerprints: {5: (5, 8), 6: (6, 13), 7: (7, 21), 8: (8, 33)}
H!=0 pivot system R6..R9: [-1]:
direct branch-complete system g5..g9: [-1]:
```

**Follow-up freeze:** after the metadata-only candidate update, the current
note hash is
`4ce6dfe9bcd6a032a2814a055cdc963550c122630c61686b67c95e95874d8ffa`, the
checker remains
`b5c45c42330aabdd090dc1eaca0330bb366ff2fbc1b2d88abb380bf26b675d15`, and the
command was rerun with exit code zero and the identical output above. The
review manifest remains
`368e8f93d1aa04e55869aa2870323a20e1fbf1600da30fb031fc56e3f4a4ae27`.

The checker also reports the expected `H!=0` fingerprints and rank-drop
`[-1]`; the finite-field, timeout, and real-root failure modes are absent.

## Literal global reconstruction

The source fidelity is valid at the stated normalized separation. The checker
first forms, in the global coordinate `U`,

```text
A0=(U-a)^4(U-a-1)^2,
B0=beta*(U-a-1)+gamma*(U-a-1)^2,
C0=c0+c1 U+c2 U^2-2 a4 U^3-2 a5 U^4-2 U^5,
D0=d0-gamma U,
E0=U^4+a5 U^3+a4 U^2-(c2+a3)U-(c1+a2).
```

It then specializes `beta=p`, `gamma=0`, solves the three global `C`-jet
equations at the actual double root `c=a+1`, and only afterwards expands with
the local coordinate `t=U-c`. Exact assertions recover

```text
A=t^2(t+1)^4,       B=p*t,       D=D0,
C=C0+C1*t+C2*t^2+(-2*a^2+4*a-6)*t^3+(2*a-6)*t^4-2*t^5,
E=(-C1+C2*a+C2+a^4+4*a^3+2)
  +(-C2-2*a^3-2*a^2+2*a-2)*t
  +(3*a^2-2*a+1)*t^2+(-2*a+2)*t^3+t^4.
```

Thus this is a literal global coefficient-image reconstruction, not a source
translation followed by reuse of translated packet relations. Homogenizing
`beta*t+gamma*t^2` shows that `gamma=0`, `p!=0` is exactly the simple finite
zero at `t=0` plus the second projective zero at infinity. The fourfold point
is `t=-1`, where `B=-p!=0`, so the inherited first-band rule gives
`I_a=3`. The leakage is the literal `lambda=b1+d0=p+D0`.

## Smooth graph, resonance, and legal divisor

The checker has `F_t(0,0)=2`, so the `F=0` branch at the double root is one
smooth formal/analytic graph with no parameter denominator. Its exact
recursion gives

```text
g1=0,
g2=(4*C0-p^2)/2,
g3=(2*D0-C1*p-p^3)/2,
g4=0.
```

For contact beyond four, the first two equations force

```text
C0=p^2/4,
D0=(C1*p+p^3)/2,
lambda=p*(C1+p^2+2)/2.
```

Consequently the legal leakage divisor is exactly
`p*L!=0`, with `L=C1+p^2+2`. If either `g2` or `g3` is nonzero, contact stops
before the needed order. The identically vanishing `g4` is the expected
Euler resonance and is not treated as an extra equation.

After the forced substitutions, the direct `g5,...,g9` coefficients have the
recorded fingerprints and `g5=p*N5/8`, with `C2` coefficient in `N5` equal to
`-4H`,

```text
H=C1+3*p^2+1.
```

## Rank and degree-drop audit

The pivot split is complete on the legal chart:

* `H=0` is retained as a separate rank-drop system. Substitution gives
  `C1=-3*p^2-1` and `L=1-2*p^2`; the full `g5,...,g8` system plus the
  expanded inverse equation `z*p*(1-2*p^2)-1=0` returns `[-1]`.
* On `H!=0`, solving only `N5=0` for `C2` gives the stated `R6,...,R9`.
  The checker retains `p*H*L` by the expanded inverse equation and returns
  `[-1]`; it does not divide by `L`.
* The direct system retains all `C2`, does not divide by `H`, and imposes only
  `z*p*L-1=0`. Its exact characteristic-zero `[-1]` certificate covers both
  pivot charts and every `C2` rank component at once. Thus the direct system,
  rather than either pivot branch alone, supports the contact bound.

No legal rank/drop divisor is silently discarded: `p=0` is the separate
`B_0=0` allocation, `L=0` is the forbidden zero-leakage locus, `H=0` is
explicitly solved, and the finite-chart parameter `u=1/j` is never used.
The root-collision/separation boundary is outside the fixed `[4,2]` cell.
The finite `gamma!=0` `(0,1)` chart and the distinct `(0,2)` allocation are
separate packets, not hidden assumptions in this degree-drop calculation.

Since `g2=g3=0` and `g4=0` are necessary for high contact, the direct
no-solution result for `g5=...=g9=0` forces `I_c<=9`; hence

```text
I_a+I_c <= 3+9 = 12 < 24.
```

## Verdict and first unsupported implication

```text
VERDICT: PASS WITH SCOPE
REVIEWED SCOPE: literal, position-honest normalized q=3, ell=0, r=2
  packet-13 `[4,2]` `(0,1)` allocation with b2=0, p!=0, lambda!=0.
FIRST UNSUPPORTED IMPLICATION: transport from this fixed normalized source
  chart to arbitrary source-to-chart/passport data (and therefore any JC2
  conclusion). Locally, this does not close finite gamma!=0 `(0,1)`, `(0,2)`,
  root-collision boundaries, or other partitions.
REPAIR: none. The checker and literal reconstruction are sound at the stated
  scope; the manifest list above is only a reproducibility clarification.
```

No `PLAN.md` or `docs/proof-graph.yaml` file was changed by this review.
