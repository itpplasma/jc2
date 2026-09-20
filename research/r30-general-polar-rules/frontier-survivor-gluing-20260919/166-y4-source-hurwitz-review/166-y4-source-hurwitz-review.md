# Luna Max review 166: Y4 source-faithful branch cycles

20 September 2026. Fresh Luna Max independent review of the literal Y1
projection packet. The audit checks the source-level branch polynomial, branch
values, sheet labels, branch-cycle tuple, root kernel, and the stated Hurwitz
convention. It does not promote the control to a plane-complement presentation
or a Keller-source transport theorem.

## Verdict

**PASS WITH SCOPE.** The exact branch-cycle and root-kernel control is correct
for the supplied non-Keller projection. No repair was required.

## Frozen inputs

The packet was reviewed from the following frozen files (controller base
`6084abe0768236de4fadecdd40377d9a4e99d3d2`):

```text
166-y4-source-hurwitz.md
  00715a98b2e8921e79b781492e9af2caf01f91722ec142c6d84b045e767b01ee
check_y4_source_hurwitz.py
  b6e79ab6cee048d9a0a3f12bcdd5396088bd78ecf8d6f752ae21268ea8d6d779
y4-source-hurwitz-receipt.json
  675d34e3c1d5d67d6be11b9322e97e2be49ce26927df5c607e8b91877805bf60
```

## Replay and reconstruction

```text
PYTHONDONTWRITEBYTECODE=1 python3 \
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/166-y4-source-hurwitz/check_y4_source_hurwitz.py
```

Observed status:

```text
PASS_EXACT_SOURCE_HURWITZ_BRANCH_CYCLE_CONTROL
```

The source-level computation is consistent. For

```text
f(y)=y(1-y)/(y^3-2),
```

the derivative numerator is y^4-2y^3+4y-2, the branch polynomial is

```text
108*x^4 - 36*x^2 - 12*x - 1,
```

and its discriminant is -80621568, which is nonzero. At x=0, the projective
sheets are 0, 1, infinity. The exact branch values and the real/conjugate
continuation argument give the tuple

```text
((0 infinity),(1 infinity),(0 1),(1 infinity))
```

in the displayed counterclockwise order. Its ordered product is the identity
and it is transitive. The root matrix and kernel are correctly recomputed as

```text
Q = [[1,0,1,0], [0,1,-1,1], [-1,-1,0,-1]]
ker(Q) = span{(-1,1,1,0), (0,-1,0,1)}.
```

The H1(1) block and the transported-root check are also correct.

## Scope and caveats

The checker hard-codes the tuple, but the packet supplies the source-level
identification: the two real pairings, complex conjugation, and the
unramified-infinity product relation. "Radial transport matrices are the
identity" means open-tail sheet identification; it is not a claim about
closed-loop monodromy. The packet supplies no transported tangency-relation
rows, plane-divisor complement presentation, retained/missing labels, or
source-uniform independence theorem.

The pair is deliberately non-Keller. Thus the first unsupported implication
remains

```text
source-fiber branch cycles
  -> based retained-prime words and a global H_fill
```

for a hypothetical Keller normalization. No filling contradiction or JC2
conclusion follows.

PLAN, the proof graph, and the frozen registry were not modified by the
reviewer.
