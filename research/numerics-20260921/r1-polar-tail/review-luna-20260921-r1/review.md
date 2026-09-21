# Independent audit: R1 polar-tail exact discovery lane

Date: 2026-09-21.  Mode: `REVIEW` / exact algebraic falsification and scope
audit.  This packet is evidence only; it does not edit PLAN, the proof graph,
or the route ledger, and it does not promote a theorem.

## Verdict

**PASS-WITH-SCOPE for the finite integral-normalizer computation.** The
advertised 25 certificate rows are reproducible, and a separately written
oracle performs full resultant elimination for all 25 rows (the supplied
verifier does full elimination only for the 15 rows with `e<=4`).  The
all-`e` Jacobian recurrence is an exact chain-rule identity for the displayed
normalizer class.  The computed `Pi_(e-1)=0` and the identity

```text
e G0 = -lambda*j0 + Pi_(e-1)
```

are correct in that class, with the stated reduced resultant equation and
generic branch parameter.

This is not an actual-source result.  No line-bundle descent, compactified
infinity order, source-volume frame, or polynomial Keller realization is
constructed.  The numerical lane correctly stops at the normalizer/source
adapter gap.

One wording repair is required in any later integration: a zero section does
not have a divisor or a line-bundle degree.  Thus the README phrase “`Pi=0`;
equivalently its compactified section has no finite divisor and degree zero”
is not literally equivalent.  The defensible statement is “the coefficient
vanishes identically in this normalizer frame; therefore no nonzero divisor or
degree can be inferred from these rows.”

## Frozen claim and source scope

The input node is `C_20260921_R1_I2_BOUNDARY_CONDUCTOR_REDUCTION`, whose
reviewed local identity is

```text
mu=3e-1, d=2e-1, c=1,
e G0 = -lambda*j0 + Pi_(e-1).
```

The numerical class is instead the explicit finite map

```text
f(z)=z^3+a*z^4,
H(X,Z)=integral_0^Z (f(zeta)-X)^(e-1) dzeta,
P=f(t)+u,
Q=H(P,t),
```

with `e>=2`.  The fixed output samples `e=2,...,6` and
`a in {-2,-1,0,1,2}`.  “Rational `a`” in the prose is a class description,
not a claim that every rational parameter was enumerated.

The packet's declared base is `main@293d91bc...`; the review freezes the
packet by the hashes in `execution.md`.  The requested replay at
`991ceef1` passed before the shared checkout advanced.  Relevant source files
were unchanged in the later shared-checkout advances; this review does not
pretend that an uncommitted packet was part of any of those commits.

## 1. Recurrence and Jacobian

Put `n=e-1`.  Direct differentiation gives

```text
P_u=1,  P_t=f'(t),
Q_u=H_X(P,t),  Q_t=H_X(P,t) f'(t)+H_Z(P,t),
H_Z(P,t)=(f(t)-P)^n=(-u)^n.
```

Therefore

```text
J_(u,t)(P,Q)=P_u Q_t-P_t Q_u=(-u)^(e-1).
```

This is an exact identity for every polynomial `f`, every integer `e>=2`, and
the displayed antiderivative; it is not a finite numerical extrapolation.
The rewritten oracle checks it for seven unrelated polynomial examples and the
25 certificate rows.

The identity says nothing about a Keller pair: the model Jacobian vanishes on
the critical divisor `u=0` and is not a nonzero constant.

## 2. Independent elimination and certificate rows

For each of the 25 rows the rewritten oracle computes

```text
R(U,V)=Res_Z(U-f(Z), V-H(U,Z))
```

and independently factors `R`.  Each sampled resultant has one reduced image
factor (with no hidden second image component), and the reduced factor `h`
satisfies `h(f(t),H(f(t),t))=0`.  It checks directly that

```text
ord_u h(P,Q)=e,
deg_t H(f(t),t) = deg_(U,V) h,
```

with degree `3e-2` for `a=0` and `4e-3` for `a!=0`.  Thus the high rows
`e=5,6` are not merely accepted from the supplied degree predictor.

For each row it computes

```text
lambda = h_V(f(t), q(t))/f'(t),
Pi = [u^(e-1)]( grad(h)(P,Q).(P_u,Q_u) + lambda*J ),
```

as a rational function in `t`, and obtains `Pi=0`.  The quotient by `f'` is
interpreted generically and then cancelled; at a special zero of `f'` this is
not a separate pointwise regularity proof.

## 3. Why `Pi=0` is true in this model

The computation is not only a table pattern.  On the dense locus where
`f'(t)!=0`, use `(P,t)` as coordinates and let `s(P)` be the local inverse of
`f`.  The critical image is the graph

```text
q(P)=H(P,s(P)),       H_t(P,t)=(f(t)-P)^(e-1).
```

Writing `n=e-1` and `delta=t-s(P)`, Taylor expansion at fixed `P` gives

```text
H(P,t)-q(P)
  = f'(s(P))^n * delta^(n+1)/(n+1) + O(delta^(n+2)).
```

Along `P=f(t)+u`, `delta=-u/f'(t)+O(u^2)`.  If `h` is the reduced graph
equation, its leading normal coefficient is `h_V=lambda*f'`.  Consequently

```text
h(P,Q) = (-1)^(n+1) lambda(t) * u^(n+1)/(n+1) + O(u^(n+2)),
G0 = (-1)^e lambda/e.
```

Since `j0=[u^(e-1)]J=(-1)^(e-1)`,

```text
e*G0 + lambda*j0 = 0,
```

which is exactly `Pi_(e-1)=0` in this normalizer frame.  The derivation is
generic in `t`; extending it through singular/special points requires a
regular section/frame argument that the numerical packet does not supply.

## 4. The `G0`/`j0` cancellation is correctly limited

The audit explicitly checks the `e=3`, `f=t^3` row.  With the resultant
normalization used by the code,

```text
lambda = -1134*t^12,
G0     =  378*t^12,
j0     =  1,
Pi     =  0.
```

Thus neither `G0` nor `j0` vanishes; only their signed combination cancels.
Adding `u^3 A(t)` to `Q`, with `A=1+t^5`, changes both `G0` and `j0` by
nonzero terms while preserving `Pi=0` and
`3*G0+lambda*j0=0`.  A wrong sign in the compensating term fails, and using
the exponent `e-2` changes the Jacobian order from `e-1` to `e-2`.

This is the key control against silently replacing the reviewed identity by
`G0=0`, `j0=0`, or a claim that the residual contact divisor itself is the
polar tail.  The cancellation is a model-level relation, not an exclusion.

## 5. Frame and elimination controls

The rewritten oracle independently checks the normal/tangential substitution
`v=2u`, `s=t+u` in the `f=t^3`, `e=3` model.  The order coefficient scales by
`2^(-e)`, as expected for the displayed representative.  This supports the
local frame behavior but does not provide the source-induced line-bundle
frame at infinity.

The supplied verifier's positive nonmonomial row, exponent mutation, and
`u^e A(t)` mutation all pass.  The rewritten oracle additionally checks every
certificate row by full elimination and includes unrelated `f` examples;
these are independent algebra checks, not source controls.

## FIRST BAD BRIDGE / MISSING HYPOTHESES

The first unsupported application is the replacement of an actual boundary
chart by the exact integral-normalizer form.  The numerical class assumes all
of the following, none of which is supplied by the reviewed I=2 identity:

1. a global polynomial parameter `t` on the actual `M^nu` and a legal actual
   chart in which `P=f(t)+u` (not merely a local equation `u=0` for `M`);
2. the exact antiderivative relation `Q=H(P,t)`, hence the normalized
   source-volume coefficient `J=(-u)^(e-1)` rather than the actual
   `J=u^(e-1)j(u,t)` with its source-induced unit;
3. the actual reduced target equation `h` is the model's reduced resultant
   image and the branch parameter/frame remains regular through every
   singular value;
4. no other critical divisor or competing branch enters the same chart, and
   the parameterization is in the required finite/birational source scope;
5. the original `X=A^2`, constant nonzero Jacobian, complete nonproper
   divisor, actual finite normalization, and source-coordinate inclusions are
   retained; and
6. the normal/tangential frame and its transition to the compactified
   `M^nu` are known in the original `dx wedge dy` volume frame, including the
   added-point order and extension across singular points.

The two-cusp and cusp-plus-smooth `I=2` profiles are also not represented by
the isolated unibranch triple model.

## Surviving conditional suffix and non-claims

The exact recurrence, all-25 elimination check, generic `Pi=0` derivation,
and `G0/j0` mutation are reusable as a calibration for any future source
adapter that proves the six hypotheses above.  They do not prove a global
polar-tail section vanishes, do not determine its compactified degree or
infinity order, do not globalize the finite normalizer, and do not exclude an
actual `I=2` Keller source or unrestricted JC2.

The first distinct next action is therefore source-faithful: either construct
the legal actual-frame adapter from the finite normalization to this
normalizer (including source volume and infinity), or produce an exact actual
chart with a non-normalizer normal jet.  Raising `e` or adding more sampled
`a` values is retired by the extracted recurrence.

## Cycle record

```text
MODE / RESULT: REVIEW / PASS-WITH-SCOPE with wording repair
CLAIM AND SCOPE: exact finite integral-normalizer rows and recurrence only
EVIDENCE: full 25-row independent elimination; 14 unrelated-f rows; mutations; frame check
FIRST GAP: actual-source/frame/line-bundle adapter and compactified infinity order
SURVIVING CONDITIONAL SUFFIX: eG0=-lambda*j0+Pi and model Pi=0 under the exact normalizer hypotheses
NON-CLAIMS: no Keller-source realization, global section, exclusion, or JC2 conclusion
NEXT DISTINCT ACTION: source-faithful normalizer adapter or explicit non-normalizer normal jet
```
