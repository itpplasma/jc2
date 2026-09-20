# Independent Luna Max review — R30 vanishing-coefficient source bridge

20 September 2026. This is an independent audit of
`vanishing-coefficient-source-bridge-20260919.md`. It does not edit or
promote the proof graph, PLAN, route ledger, or frozen receipt.

## Verdict and frozen inputs

**PASS WITH SCOPE.** The signed-weight exclusion, coefficient-rigidity
argument, exceptional `A=0` and `a=1` strata, and the displayed
rational-time/torsion controls are correct at the stated source-family scope.

The review is frozen at
`main@064e0e768b0e446ca5e1280769f0b0ce65a2c5e`.

| input | SHA-256 |
|---|---|
| `vanishing-coefficient-source-bridge-20260919.md` | `43e35b30cdbb22b113bc2ad97ee06e840fb40b760adbc22ff9b8181f9b5fa0c7` |
| `check_vanishing_coefficient_bridge.py` | `e320eeafc99f8d76b4b868d55d7c44cb5cb0b2986158c975042df6f363277600` |
| `verification_vanishing_coefficient_bridge.json` | `c0035bb4fadd5e8afdc7b6651382a1b0e708e3d08e0192a247aee226f9c8de0e` |

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 research/r30-general-polar-rules/check_vanishing_coefficient_bridge.py
```

Current replay: `PASS_EXACT_CONTROLS`, Python 3.14.6 / SymPy 1.14.0,
with the following counts:

```text
signed_face_sources = 30
graded_brackets = 252
coefficient_rigidity_certificates = 9
actual_critical_points = 9
monomial_ODE_systems = 75
generalized_rational_times = 6
zero_coefficient_descent = 4
axis_boundary_controls = 3
```

## Mathematical audit

For signed weights `wt(x)=k`, `wt(y)=-1`, the leading part of a polynomial
mate has weight `m`. If `m>0`, the highest Jacobian term is
`-m*y^(k-1)*F'(xy^k)*Q_m`, which cannot vanish; weight comparison forces
`m=k-1` for a possible constant, but that term remains divisible by
`y^(k-1)`. The `m<=0` cases are also excluded. This proves the displayed
ansatz has no polynomial mate for every coefficient choice, including `A=0`.

On the smooth `A!=0` locus, a nonzero root of `A'` away from the roots of
`A` gives an explicit affine critical point. Counting derivative/root
multiplicities therefore forces `A=alpha*y^a`. The smoothness scalar is
correctly split between `a>=2` and `a=1`, and the checker retains the genuine
`a=1` case where `q(0)` can supply the nonzero derivative. The `A=0` locus is
handled separately by `q'(0)!=0`.

The cyclic field reduction for `A=alpha*y^a` gives the stated scalar ODE.
Its pole coefficients at `T=0` and `T=-rd` are nonzero, so a rational solution
has polynomial `H`; the coefficient recursion succeeds exactly when
`a | br` and `a` does not divide `b`. The six rational-time controls and the
four `A=0` descent controls replay the claimed Jacobian-one and annihilator
behavior. These are conditional source-family results, not arbitrary-source
evidence.

## First unsupported bridge and nonclaims

The first unsupported implication is:

```text
arbitrary minimal/RNS original source
  => this signed-face ansatz, cyclic scalar reduction, and line-fibre chart.
```

No source-uniform target nonvanishing, arbitrary-RNS transport, global mate
descent, or unrestricted JC2 conclusion follows. The `lambda`/field and
smoothness hypotheses used by the rational-time classification must also be
retained; invalid smooth strata are already excluded by the signed-face
argument. No files other than this review record were edited.
