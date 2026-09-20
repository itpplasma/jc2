# Luna review: C1 factor saturation

20 September 2026. Independent review of note 20 at
`main@240a884f`.

## Verdict

**PASS WITH SCOPE for the exact lattice replay; FAIL WITH SCOPE for the
factorwise exclusion claim.**

The normal basis gives the generic leading-coefficient lattice
\(\mathcal L_m=\mathbf C[t]\) for every integer \(m\). The parity choice of
\(j\in\{0,1\}\), followed by \(i\) or \(\ell\), realizes every prescribed
value and every monomial \(t^d\); distinct normal terms have independent
initial powers. The restrictions of the displayed \(\rho_{-n}\) and
\(K+cH\) factors to the normalized \(K=0\) curve, and the resulting orders
\(12,10,n+8\), replay correctly.

The weak assertion that a product leading coefficient belongs to
\(\mathcal L_4\) therefore carries no source-global information. The
stronger assertion that a regular product forces each signed factor to be a
regular conductor section is false: the \(f_n\) family has a negative factor
with a pole at \(C\cap E\), while the product is regular there.

## Exact boundary

The calculation is an exact fixed-chart algebra control. The \(f_n\) are not
shown to equal \(h(P,Q)\) for a Keller pair, so they do not refute a theorem
about actual target pullbacks. Conversely, the calculation gives no method to
exclude their signed records from such a factorization.

**First unsupported implication:**

\[
\text{product valuation/conductor/infinity data}
\Longrightarrow
\text{factorwise regularity or non-realizability by one Keller pullback}.
\]

No graph promotion of a universal source contradiction is justified.
