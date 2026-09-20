# Independent Luna Max review: Y1/Y2 common-record assembly

20 September 2026. **PASS WITH SCOPE.** Review was performed at
`main@67adb745`. The assembly replay returns
`PASS_EXACT_SOURCE_LABELLED_Y1_Y2_COMMON_RECORD_WITH_SCOPE`; the sibling Y1
and Y2 controls also replay successfully.

## Replayed common source

The exact source identities agree across the packets:

\[
 F=(x,y+xy^2),\qquad J(F)=1+2xy\ne1,
 \qquad W^2+W=UV,
\]

with \(R=(U,W)\) retained and \(E=(U,W+1)\) missing. The conjugate
\(W'=-W-1\) gives \(\operatorname{Tr}(y)=\operatorname{Tr}(W/U)=-1/U\).
The cover/filling data are consistent:

\[
 \Gamma=\mathbb Z^2,\qquad H=\langle a,b^2\rangle,
 \qquad H_{\mathrm{fill}}=1.
\]

The signed rows and norms replay exactly:

\[
 E=(-1,+1),\quad R=(0,0),\quad
 N(W/U)=-V/U,\quad N(W+1)=-UV,
 \quad N(W/U)N(W+1)=V^2.
\]

For the slice \((U,V)=(0,0)\), the independent length calculation is

\[
 \mathbb C[U,V]/(U,V)\cong\mathbb C\ (1),
\]
\[
 \mathbb C[U,V,W]/(W^2+W-UV,U,V)
 \cong \mathbb C[W]/(W^2+W)\ (2),
\]
\[
 \mathbb C[x,y]/(x,y+xy^2)\cong\mathbb C\ (1),
\]

so the exact deleted-boundary defect is \(\beta=2-1=1\). Source-identity
and beta-mutation controls reject altered records.

## Scope decision

The source is explicitly non-Keller. This is therefore a complete
source-labelled integration control, not a Keller contradiction. The positive
slice defect and mixed norm row do not establish a universal beta-vanishing or
sign theorem. The first unsupported bridge remains

\[
 \text{arbitrary hypothetical Keller source}
 \Longrightarrow
 \text{the same complete source-labelled record with a global incompatible condition}.
\]

No arbitrary Keller adapter or JC2 conclusion follows. The checker’s slice
lengths use elementary equation/degree guards rather than a general quotient
length engine; the displayed length computations are independently verified
above.

## Frozen inputs

* note: `89ed1e8ed20742b902060bb92e4e2be33a698fd0217b16254d64b8ac72b3e7a7`
* checker: `e6e2a72d71a7ac350afb78a094f0950f95027602be48e665d5ebb95aeaefc755`
* record: `0ef0164d547e90940ce29e5e6d22fd12ce222c1cfba1e77de0e8fc34ef0ee7b0`
* receipt: `3cf374249cfb3c34a3c9f6b9d1343bf00c11745d32d16fb4ff654cd2d839dfb6`
