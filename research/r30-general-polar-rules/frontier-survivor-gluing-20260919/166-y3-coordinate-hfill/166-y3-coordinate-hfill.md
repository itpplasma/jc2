# Y3 exact (H_{\rm fill}) computation for the coordinate-Kummer source

20 September 2026. `EXACT-COMPUTATION-SCOPED`; source-faithful bounded
control only. This packet consumes the literal ((x,y)\mapsto(x^3,y))
finite cover and does not assert a Keller source or a universal filling
theorem.

## Source record

On the target complement (U=(\mathbb C^*)^2), use

\[
 \Gamma=\langle a,b\mid [a,b]=1\rangle,
 \qquad
 H=\pi_1((\mathbb C^*)^2)=\langle\alpha,\beta\mid[\alpha,\beta]=1\rangle,
\]

with the source-labelled inclusion

\[
 \alpha=a^3,\qquad \beta=b.
\]

The two source boundary primes have based meridians

\[
 E_P:x=0\longmapsto \alpha,
 \qquad E_Q:y=0\longmapsto \beta.
\]

The formal source infinity word is

\[
 \gamma=(\alpha\beta)^{-1}.
\]

It is kept separate from the target infinity meridian (c=(ab)^{-1}),
which has no based lift in this degree-three cover.

## Exact filling table

Since (H\cong\mathbb Z^2) in the basis ((\alpha,\beta)), a retained
relation set (S\subset\{E_P,E_Q,\infty\}) gives the exact abelian quotient

\[
 H_{\rm fill}(S)=\mathbb Z^2/\langle v(S)\rangle,
 \qquad
 v(E_P)=(1,0),\quad v(E_Q)=(0,1),\quad v(\infty)=(-1,-1).
\]

The Smith invariants are therefore:

\[
\begin{array}{c|c|c}
 S& H_{\rm fill}(S)&\text{first relation that kills a candidate finite quotient}\\ \hline
 \varnothing&\mathbb Z^2&\text{none}\\
 \{E_P\}&\mathbb Z\langle\beta\rangle&\alpha\text{ only}\\
 \{E_Q\}&\mathbb Z\langle\alpha\rangle&\beta\text{ only}\\
 \{E_P,E_Q\}&0&E_P\text{ and }E_Q\\
 \{E_P,\infty\}&0&E_P\text{ and }\infty\\
 \{E_Q,\infty\}&0&E_Q\text{ and }\infty\\
 \{E_P,E_Q,\infty\}&0&E_P\text{ and }E_Q
\end{array}
\]

For example, the quotient (H\twoheadrightarrow\mathbb Z/3) sending
(alpha\mapsto1,eta\mapsto0) survives (E_Q) but is killed by (E_P),
while the quotient sending (alpha\mapsto0,eta\mapsto1) is killed by
(E_Q). The two-boundary filling is trivial because ((1,0),(0,1)) form a
unimodular basis. This is a relation-level certificate, not an inference from
ambient target coordinates: (a\notin H), so one must use the H-basis
((\alpha,\beta)).

## Scope and first unsupported bridge

The checker recomputes the cover rank, the source subgroup basis, all relation
vectors, the Smith invariants and the candidate-quotient killers. It gives a
complete (H_{\rm fill}) calculation for this supplied source record.

The first unresolved implication for JC2 is still

\[
\text{actual hypothetical Keller normalization}
\Longrightarrow
\text{the same certified }(\Gamma,H,\text{paths},\text{retained words})
\]

with its actual retained/missing labels. The source pair here has Jacobian
(3x^2), and the table cannot be transferred to a Keller source or used as
a universal (H_{\rm fill}=1) proof.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/166-y3-coordinate-hfill/check_y3_coordinate_hfill.py
```

Expected status:

```text
PASS_EXACT_SOURCE_HFILL_COORDINATE_KUMMER_CONTROL
```

