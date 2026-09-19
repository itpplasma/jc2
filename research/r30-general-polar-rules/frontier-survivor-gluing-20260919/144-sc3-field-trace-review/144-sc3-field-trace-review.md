# Independent review of SC-3 field traces

19 September 2026. Luna Max independently reviewed the exact field-trace
checkpoint at base `a87211f7f253f8f27f457b048480df22118b0460`.

## Verdict

**PASS WITH SCOPE.** The final-byte hashes were checked exactly:

| input | SHA-256 |
| --- | --- |
| `08-sc3-field-trace-replay.md` | `2215fba8c80818abe7554794ba55e066731781567dded7cedccd199def21343a` |
| `check_sc3_trace.py` | `cc733e13faddd9aef48f7e65508cb2e3c6d4c715fede80fcce0b9ddd62dd831e` |
| `sc3-trace-replay.json` | `94874a64530b13dbc1e08eca2da1d88a2a8d4e3b6f665fa9d31a799e50be8aa2` |

The checker rerun returned
`PASS_EXACT_FIELD_TRACES_WITH_TARGET_POLE`.

## Independent checks

The reviewer reconstructed the original \(Q_i,q,r\) formulas in SageMath and
independently reproduced the centered factorization
\[
q=3a(as-2),\qquad r=a^2(a(t+t^2)+r_0),
\]
the two linear target equations, and the cubic eliminant
\[
C=6\big[(4U+2V-1)t^3+3(1-U-2V)t^2
+3(U+2V-1)t+1-U-5V\big].
\]
Direct multiplication in \(K[t]/(g)\) reproduced all three trace formulas
and all four exact rational specializations. The independent checks also
returned zero target-equation residuals, the discriminant identity, absolute
irreducibility and squarefreeness of \(\Delta\), unit numerator gcds, and existing
denominator inverses in the cubic quotient.

The chart audit is complete at the stated generic scope. On the omitted
\(a=0\) line, the reviewer obtained
\[
q=6b^2,\quad r=2b^2,\quad U=-1/(3b),\quad V=1/2+2/(3b),
\]
so \(4U+2V-1=0\). Thus the omitted line is the \(t=\infty\) sheet over
the divisor \(4U+2V-1=0\), not generic field data. Any fiberwise statement on
that divisor still needs the second slope chart.

## First remaining implication

The exact field traces and genuine target poles do **not** prove that
\(\operatorname{Tr}(b_i)\,dU\wedge dV\) is nonzero in target-complement
de Rham cohomology. A residue/normalization argument is the next distinct
task. No source-uniform statement, \(\mathbb A^2\) identification,
polynomial Keller counterexample, or unrestricted JC2 conclusion follows.
