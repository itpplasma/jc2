# Full-system (2,3), d>=3: exact conditional compression and block

26 September 2026. Consumer `W16_INTEGRALITY`; capsule `W16_REFILL/d1-obstruction-operator/second-layer-quotient`. This records the next-test outcome on the capsule's one unchanged polynomial pair over C. It does not solve or exclude the complete constrained system.

## Scope and retained hypotheses

Use the fixed source frame and all second-layer data from `../w1-second-layer-intersection-20260926/result.md`, only for `(h,k)=(2,3)`, `d>=3`:

```text
p=2d, q=3d, w=d+2, D=5d-2;
A=sum_(i=0)^p A_i z^i, B=sum_(i=0)^q B_i z^i, G=sum_(i=0)^w G_i z^i;
B^2-lambda*A^3=z^D G.
```

Keep `A_0=alpha*r^2`, `B_0=beta*r^3`, `G_0=gamma*r*S`, `S|r`, `S'/S=(2/d)r'/r`, `alpha*beta*gamma!=0`, `r!=0`, and `deg(r)<=3d`. Keep the exact residue `A_1=rJ`, `A_2=-F+(r/S)T`, the forced `B_1,G_1,B_2,G_2` formulas and the complete power identity R. All zero-padded entries otherwise remain available. Keep every literal source membership row `H^P_j,H^Q_j in C[u]`, both power endpoints, both actual Jacobian endpoints, and `kappa=a_0'*b_1-a_1*b_0'!=0`. No optional coefficient or endpoint is inverted. The distinct `(2,5)` thresholds are unchanged and outside this result. Nothing here applies to `d=2` or reversed exponents.

## Conditional compression

The full Jacobian identity in this slice is

```text
A_s*(w*G-z*G_z) - (p*A-z*A_z)*G_s = 2*kappa*z*B.       (J)
```

Assume the complete R identity. Differentiation gives
`R_s=z^D G_s` and `R_z=D z^(D-1)G+z^D G_z`, where `R=B^2-lambda*A^3`. Multiply J by `z^D` and substitute these identities:

```text
A_s*((w+D)*R-z*R_z) - (p*A-z*A_z)*R_s = 2*kappa*z^(D+1)*B.
```
Since `w+D=6d=3p`, substitution of `B^2-lambda*A^3` cancels all lambda terms and yields

```text
B * (3p*A_s*B - 2z*A_s*B_z - 2*(p*A-z*A_z)*B_s)
    = 2*kappa*z^(D+1)*B.
```
Here `B` is nonzero because its constant-in-z coefficient is `B_0=beta*r^3!=0`. Cancellation in the integral domain `C[s,z]` is valid, giving the compressed equation

```text
3p*A_s*B - 2z*A_s*B_z - 2*(p*A-z*A_z)*B_s
    = 2*kappa*z^(D+1).                                  (K)
```
Under R, K is equivalent to the complete J identity: it is obtained by reversible algebra and cancellation of the known nonzero polynomial B. Retain every coefficient row of R as well as every row of K. K by itself is not a replacement for R.

## Outcome and boundary

**Precise scoped block.** This derivation compresses all Jacobian rows after imposing R but gives no feasibility verdict for the finite coefficient system cut out jointly by R, K, the exact second-layer residue, every literal membership row, the stated endpoints, and `kappa!=0`. No full coefficient witness or exact no-solution certificate for even one named valid first-layer fiber has been obtained here. In particular, the identity K alone, a finite prefix, or a solution omitting any membership or endpoint condition would not resolve the capsule's next test. Universal exclusion would require additional control over all allowed fibers and all `d>=3`.

This is not a conclusion about `(2,5)`, `d=2`, reversed exponents, q>1, chart admission, or W16 as a whole. Fresh independent Luna review is required before any decisive mathematical promotion.

## Evidence and provenance

Relevant existing evidence (paths relative to repository root):

- `research/jobs/W16_REFILL/d1-obstruction-operator/second-layer-quotient/w1-second-layer-intersection-20260926/result.md`, SHA256 `fcd32010abefb9b6448bd04bc3d6e10572e90673c690d312cd8ac6dd701d0d8b` (full residue, arrays, memberships and endpoint conditions).
- `research/jobs/W16_REFILL/d1-obstruction-operator/second-layer-quotient/worker-second-layer-compression-20260926/result.md`, SHA256 `f42d7dbc41a268cf3d1355abca077b952b690dc88ffcf52b94cfc50c12b2c95e` (same conditional R/J compression; this record states the result as an explicit block).
- `research/jobs/W16/delta-one-survivor-lifts/square-resonance/continuation-j2-aligned-20260925/result.md`, SHA256 `352799ad3140c3868e95c5698e3579bdd44722070ae95365dfe19cb871eb2f6a` (corrected J2 finite-prefix context; no full-array verdict).

Base commit: `1d784ee9fd001104d66be4cf9e952cb79450ff68`. Observed HEAD: same commit. The capsule worktree had no tracked diff when this record was prepared. This result and its patch are new uncommitted, capsule-local artifacts. Exact artifact and patch digests are recorded in the accompanying `freeze.json`.
