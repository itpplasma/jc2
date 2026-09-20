# Y1/Y2 source-labelled common-record assembly

20 September 2026. **EXACT-COMPUTATION-SCOPED; independent Luna review
pending.** This packet assembles several reviewed blocks on one literal
source. It is deliberately non-Keller and is not a source-uniform theorem.

## One source, one normalization

Use

\[
 F(x,y)=(U,V)=(x,y+xy^2),\qquad J(F)=1+2xy\ne1,
\]

and \(W=xy\). The finite smooth normalization is

\[
 N=\operatorname{Spec}\mathbb C[U,V,W]/(W^2+W-UV),
\]

with retained \(R=(U,W)\), missing \(E=(U,W+1)\), and degree two over
\(\mathbb C(U,V)\). The assembly checker independently recomputes the
normalization relation, the trace pole \(\operatorname{Tr}(y)=-1/U\), the
source subgroup \(H=\langle a,b^2\rangle\subset\Gamma=\mathbb Z^2\), and
the filling quotient \(H_{\mathrm{fill}}=1\).

## Signed norm block

For the target factor \(h=V\),

\[
 V=y(1+xy).
\]

The generic boundary rows are \((-1,+1)\) at \(E\) and \((0,0)\) at
\(R\). The conjugate \(W'=-W-1\) gives

\[
 \operatorname{Norm}(y)=-V/U,
 \qquad
 \operatorname{Norm}(1+xy)=-UV,
 \qquad
 \operatorname{Norm}(y)\operatorname{Norm}(1+xy)=V^2.
\]

These are compatible with the corrected divisor/class/norm identities but
do not imply an effective sign inequality.

## Exact target-slice defect

Take the zero-dimensional target slice \((U,V)=(0,0)\). The target ring has
length one. The finite normalizer slice is

\[
 \mathbb C[W]/(W^2+W),
\]

of length two, with the two points \(W=0,-1\) corresponding to retained and
missing components. The source quotient is

\[
 \mathbb C[x,y]/(x,y+xy^2)\simeq\mathbb C[y]/(y),
\]

of length one. Thus this literal record has the exact positive missing-slice
defect

\[
 \beta=2-1=1.
\]

The checker derives the lengths from the displayed equations and rejects a
mutated source identity or a mutated value of \(\beta\).

## Scope and first unsupported bridge

This is the first complete Y1/Y2 record assembled on one realized source. It
shows why trace poles, trivial filling, signed norm rows, and a positive
missing-slice defect must be tracked together rather than imported from
different models. Since the source is non-Keller, none of these facts is a
contradiction. The first unsupported implication remains

\[
 \text{arbitrary hypothetical Keller source}
 \Longrightarrow
 \text{the same complete source-labelled record with a global incompatible condition}.
\]

No arbitrary Keller adapter, universal beta-vanishing theorem, or JC2
conclusion follows.

Replay:

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/171-y1-y2-common-record-assembly/check_y1_y2_common_record_assembly.py
```

Expected output: `PASS_EXACT_SOURCE_LABELLED_Y1_Y2_COMMON_RECORD_WITH_SCOPE`.
