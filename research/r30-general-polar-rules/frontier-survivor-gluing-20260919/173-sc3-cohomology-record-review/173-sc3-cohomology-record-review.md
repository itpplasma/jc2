# Luna Max review 173 — SC-3 common source/target cohomology record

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
note:    8635183f3c4d37cc380789792369efcf65c6ae15327a26e0e10b7c432eb921b9
checker: 9011a3153d851006a48039dc5d63572663c6c95cf9dbd92066a7332704eb1c09
record:  90664344033635c87a0c9dec4950fb5cfc533e23857419d48ea3092a566951b3
receipt: 084c92287a0ee1536a2faa54ba2a4543a61095e64cf7467ff76d85f0d8213aa6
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
