# Y4 bounded Hurwitz transport and rank control

19 September 2026. `EXACT-COMPUTATION-SCOPED`; independent Luna review
required. This packet is a synthetic transport control for PD-5/PD-6. It
records the signed/unimodular column convention and an explicit dependence;
it is not an actual `Y_a` boundary braid computation.

## Frontier packet

**Claim.** For one frozen transposition record, apply the exact Hurwitz column
matrices to local smooth-tangency relation vectors, verify `Q r_j=0`, and
compute the rational ranks and an explicit dependence. The intended control
has `N=3`, `d=5`, so the candidate count is `d-N+2=4` while the root-kernel
dimension is `d-N+1=3`.

**Established inputs.** For an oriented root

\[
\alpha=e_a-e_b,
\qquad
\langle\alpha,\beta\rangle=\alpha\mathbin\cdot\beta,
\]

the Hurwitz move is recorded in the convention

\[
(\alpha,\beta)\longmapsto
(\beta,\alpha-\langle\alpha,\beta\rangle\beta),
\qquad
Q_{\rm new}=Q_{\rm old}H,
\]

where the adjacent block of `H` is

\[
\begin{pmatrix}0&1\\1&-\langle\alpha,\beta\rangle\end{pmatrix}.
\]

An orientation change is a diagonal signed column matrix. Every such local
matrix is unimodular. If a final local tangency has equal unoriented
transpositions, its relation is `e_i-e_j` when the oriented roots agree and
`e_i+e_j` when they are opposite.

**First open implication.** The projection packet leaves open whether original
source labels and global polynomial geometry force a lower-rank obstruction
stronger than the tautological

\[
\dim\ker Q=d-N+1.
\]

This control tests the opposite possibility: four transported tangency
relations can be dependent even when they span the entire root kernel.

**Falsifier.** A correct replay must fail if a Hurwitz pairing, transposition
update, sign update, transport matrix, `Q r_j=0`, rank, or displayed
dependence is altered.

## Frozen synthetic record

The base transposition tuple is

\[
((1,2),(2,3),(1,2),(2,3),(1,2)),
\]

which acts transitively on three sheets. Its oriented root matrix is

\[
Q=\begin{pmatrix}
1&0&1&0&1\\
-1&1&-1&1&-1\\
0&-1&0&-1&0
\end{pmatrix},
\qquad \operatorname{rank}_{\mathbb Q}Q=2.
\]

Thus `dim ker Q=3`. The four paths are listed with one-based adjacent
positions; `H_i(c)` acts on positions `i,i+1`, and `S_5` flips the fifth
orientation.

\[
\begin{array}{c|l|c|c}
\text{value}&\text{path}&\text{local relation}&\text{transported }r_j\\
\hline
z_1&H_2(-1)&(1,-1,0,0,0)&(1,0,-1,0,0)\\
z_2&H_3(-1)&(0,1,-1,0,0)&(0,1,0,-1,0)\\
z_3&H_4(-1)&(0,0,1,-1,0)&(0,0,1,0,-1)\\
z_4&H_1(-1)H_2(1)H_2(-1)H_3(1)S_5
 &(0,0,0,1,1)&(1,1,0,-1,-1)
\end{array}
\]

The corresponding total transport matrices `M_j`, defined by
`Q_{j}=Q M_j`, are

\[
M_1=\begin{pmatrix}1&0&0&0&0\\0&0&1&0&0\\0&1&1&0&0\\0&0&0&1&0\\0&0&0&0&1\end{pmatrix},
\quad
M_2=\begin{pmatrix}1&0&0&0&0\\0&1&0&0&0\\0&0&0&1&0\\0&0&1&1&0\\0&0&0&0&1\end{pmatrix},
\]

\[
M_3=\begin{pmatrix}1&0&0&0&0\\0&1&0&0&0\\0&0&1&0&0\\0&0&0&0&1\\0&0&0&1&1\end{pmatrix},
\quad
M_4=\begin{pmatrix}0&1&0&1&0\\1&1&0&1&0\\0&-1&0&0&0\\0&0&1&-1&0\\0&0&0&0&-1\end{pmatrix}.
\]

The checker recomputes every matrix from the path, rather than trusting these
displayed matrices. It also verifies the final transposition tuples and the
orientation-sensitive local relation at each selected value.

## Exact result

The four transported rows satisfy

\[
Qr_1=Qr_2=Qr_3=Qr_4=0,
\qquad
\operatorname{rank}_{\mathbb Q}\{r_1,r_2,r_3,r_4\}=3,
\]

and the explicit dependence is

\[
r_1+r_2+r_3-r_4=0.
\]

The relation rows therefore span `ker(Q)` in this control, while the fourth
candidate relation is not independent. This is exactly the rank pattern
allowed by the packet's universal linear-algebra bound.

The runnable checker is

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/154-y4-hurwitz-transport/check_y4_hurwitz_transport.py --write-receipt
```

It uses only exact integer arithmetic and `Fraction` row reduction. The
receipt records the full operation matrices, final tuples, local relations,
transported rows, ranks, and the dependence witness.

## Boundary and consumer

This is useful as a negative control for PD-6: counting `d-N+2` local
relations does not itself yield a contradiction, even when all relations are
valid kernel vectors and all but one are visibly associated to different
synthetic values. A genuine source-level argument must either derive a new
invariant in which the relation is not forced into `ker(Q)`, prove an
additional retained-label condition that rules out this dependence for the
actual source, or explain the dependence through GF/section algebra.

The first unsupported bridge is therefore:

\[
\text{actual source labels and polynomial filling}
Longrightarrow
\text{a rank/dependence restriction beyond }Qr=0.
\]

No source-labelled lower-rank theorem is supplied here.

## Nonclaims

This packet does not provide actual braid paths from a supplied boundary
parametrization, a finite-normalizer certificate, a source-faithful `Y_a`
record, a universal Hurwitz-independence theorem, or a JC2 contradiction. It
does not revisit M1, BD-3/4, q3 partitions, or the Y2 endpoint geometry.
