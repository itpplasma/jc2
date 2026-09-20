# Luna Max review 172 — SC-3 common source/target cohomology record

**Verdict: PASS WITH SCOPE.**

Reviewed against `main@865b2119`. The packet replays
`PASS_EXACT_SC3_SOURCE_TARGET_COHOMOLOGY_RECORD_WITH_SCOPE`.

The independent review verified:

- packet 07 gives \(\lambda=-54\), three regular \(b_i\), and
  \(b_i\omega=\lambda\beta_i\);
- packet 08 gives the three displayed field traces
  \[
  \frac{18U(U+2V-1)}{\Delta},\quad
  \frac{9(U^2+6UV-U+2V^2-V)}{\Delta},\quad
  \frac{18V(U+2V-1)}{\Delta};
  \]
- packet 09 gives
  \[
  E=2t^4-4t^3+6t^2-2t+1,\quad
  U=(t-1)^2/E,\quad V=t^2(t-1)^2/E,
  \]
  with residues \(\rho_i=-9t^{i-1}dt/E\);
- packet 10 gives the nonzero tube coefficients
  \(-9\alpha^{i-1}/E'(\alpha)\) at all four simple uncancelled roots;
- transfer-status and period mutations are rejected, and input JSON hashes
  agree with the generated receipt.

Hashes:

```text
note:    cde5bb6bc6aecd09a732b80d3c9036357ddb3eb619bb0ac5f06d7b632b4ab079
checker: d1876d0df694da10ab3eb304ecef3a970042fe9ef9534d761fcc13a51b2238a1
record:  90664344033635c87a0c9dec4950fb5cfc533e23857419d48ea3092a566951b3
receipt: a6fc184209f7442aae8f90ff3b960880e9206bcfef825492444bdf988ebd99ba
```

The checker validates frozen packet-hash fields and exact formulas; the
upstream checkers remain responsible for hashing and replaying their source
files. The local tube-residue identity and analytic de Rham comparison are
accepted as stated standard inputs.

## First unsupported bridge

\[
\text{Kulikov source }H^2\text{ class}
\Longrightarrow
\text{source-labelled class surviving transfer for a general Keller source}.
\]

No \(\mathbb A^2\) source, source-uniform transfer, Keller counterexample, or
JC2 conclusion is claimed.
