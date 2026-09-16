# R9-03 lemma: positive defect forces a positive source weight at every positive face

Status: **AUTHOR PROOF on this worker branch**, not promoted to `PROVED HERE`.

## Statement

Consider a complete root-marked state with

```
E>=1, W>=1, p>=0,
Z=(p+1)E-W>0.
```

Let an actual joint face have primitive normal `(-a,b)`, `a,b>0`, and positive common face weight

```
D=bW-aE>0.
```

Define

```
theta=b/a,
T=(p+1)b-a.
```

Then

```
T>0.                                             (1)
```

This includes every first-edge slope `theta<1` and the equality boundary `theta=1`. In particular the old restriction `b>a` is unnecessary once `Z>0` and `D>0` are known.

## Proof

From `D>0`,

```
b/a > E/W.                                      (2)
```

From `Z>0`,

```
(p+1)E>W,
E/W > 1/(p+1).                                  (3)
```

Combining (2)--(3),

```
b/a > 1/(p+1),
(p+1)b-a>0.
```

Since the last quantity is integral, `T>=1`. QED.

## Equality slope

If `theta=1`, primitivity gives `a=b=1`. Then

```
D=W-E>0,
T=p.
```

If `p=0`, positive defect would say `E-W>0`, contradicting `W-E>0`. Hence at an actual positive-face unit-slope edge in the positive-defect sector,

```
p>=1, T=p>=1.                                   (4)
```

Thus the complete tied face at slope one has a genuine nonzero inhomogeneous source weight. No division by `theta-1`, `Z`, or a tied leading coefficient is allowed or needed.

## Strict subunit slopes

For `theta<1`, one has `b<a`, but (1) still gives

```
a < (p+1)b.
```

Hence `p>=1`, and the same complete source-extraction equation used at larger slopes is well-defined. A local negative exponent from some individual monomial is not declared a pole; only the full positive face weight `D` and the complete source equation are used.

## Zero coefficient strata

The statement uses an **actual** face. Rows whose coefficient is zero simply do not occur in its support. No coefficient is divided by and no genericity condition is imposed. If the attained first-edge maximum is computed from row valuations, zero rows have infinite valuation and are absent from the maximum; the conclusion applies to the face produced by the remaining actual support.

## Nonprimitive content

Nothing in the proof uses a primitive effective root. It concerns the complete common face weight before any extraction `Q=B^g`. Therefore the entry gate applies unchanged for every `g>=1` and every H6 deck degree.

## Consequence

After the positive-root switch of `r9-03-root-defect-switch-20260915.md`, every actual positive-face first edge, including all slopes `<=1`, satisfies the `D>0,T>0` hypotheses required for the complete common-face/source equation. The next step is to reprove the positive-defect next-choice and well-founded termination for **all** positive normals, so no unreviewed `b>a` extension is being silently promoted.

## Persistence decision

**FOLLOW THROUGH.** The slope boundary is an entry condition, not a new terminal family. Next reconstruct the all-normal continuation directly from the source ODE and prove strict decrease of an integer complexity while retaining the same complete marked pair.

Claude-Session: https://claude.ai/code/session_01TYiT6Fae38SmDpaC3LpXGb
