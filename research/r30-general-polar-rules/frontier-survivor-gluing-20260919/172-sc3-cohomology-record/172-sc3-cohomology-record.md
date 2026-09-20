# SC-3 common source/target cohomology record

This packet integrates four independently replayed SC-3 controls for the
single displayed quadratic-net/Kulikov instance.  It is an exact integration
record, not a source-uniform theorem.

## Frozen chain

The quadratic-net replay supplies three regular source sections
\(b_1,b_2,b_3\), with

\[
b_i\,\omega=\lambda\,\beta_i,\qquad \lambda=-54,
\]

and verifies the displayed blow-up regularity and the three exact identities.
The field-trace replay then gives the three rational traces

\[
T_1=\frac{18U(U+2V-1)}{\Delta},\quad
T_2=\frac{9(U^2+6UV-U+2V^2-V)}{\Delta},\quad
T_3=\frac{18V(U+2V-1)}{\Delta},
\]

with a genuine square-free target pole divisor \(\Delta=0\).  On its
normalization,

\[
E(t)=2t^4-4t^3+6t^2-2t+1,\quad
U=\frac{(t-1)^2}{E(t)},\quad
V=\frac{t^2(t-1)^2}{E(t)},
\]

and the residue audit gives

\[
\rho_i=-\frac{9t^{i-1}\,dt}{E(t)}.
\]

The four simple roots of \(E\) are uncancelled ends.  The local tube-residue
identity therefore yields, at every such root \(\alpha\),

\[
\int_{T_\alpha}\omega_i
  =(2\pi i)^2\left(-\frac{9\alpha^{i-1}}{E'(\alpha)}\right)\ne0.
\]

The checker reconstructs these identities from the four input JSON receipts,
checks the common packet hash, and rejects mutations of the transfer status or
period data.

## Exact scope and first gap

The source classes and nonzero target-complement periods are certified only for
the supplied quadratic-net/Kulikov control.  The source is not shown to be
\(\mathbb A^2\), and the packet contains no second source-fiber chart over
\(4U+2V-1=0\).  The first unsupported implication is therefore

\[
\text{source-labelled class on an actual polynomial }\mathbb A^2\text{ Keller source}
\Longrightarrow
\text{surviving target-complement trace/period class}.
\]

The record must not be promoted to arbitrary Keller sources or used as a
replacement for the universal same-source contradiction.  Its useful output
is a frozen target for SC-4: any proposed source-transfer theorem must pass the
three displayed classes, the four ends, and the missing second-chart control.

Run:

```text
python3 research/r30-general-polar-rules/frontier-survivor-gluing-20260919/172-sc3-cohomology-record/check_sc3_cohomology_record.py
```
