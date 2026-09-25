# Independent Luna review: W16 intersection syzygies

**Verdict: PASS WITH SCOPE. Promotion: none.**

## Frozen inputs and replay

Reviewed candidate patch SHA-256 `fdd9bc0fd889df2fe944a18a315b38193853587a610c36c16a8c1b90abf48605` against base `638e6689db33b17fec5a14e9947e5e32feec6b5d`. The patch hash and every entry under `artifact_sha256` in `freeze.json` match the supplied files. The three captured source hashes in `inputs.json` are consistent with their named inputs. The freeze file itself is not listed as a candidate artifact.

Replayed with Singular 4.4.1:

- `presentation.sing`: elimination kernel, Groebner leading monomials, two first syzygies, all six generator brackets, cross-multiplied fraction checks, relation derivatives, and corrected fiber/component equality all reproduced with zero remainders.
- `control.sing`: source and chart Jacobian formula residuals and the modulo-`u^8` boundary remainder all reproduced as zero.

## Independent algebra audit

Set `x=t`, `y=st`, `z=s^2t`, `w=s^3t+s`. The three relations
`z^2-yw+z`, `yz-xw+y`, `y^2-xz` vanish. Elimination gives exactly these generators. Their leading monomials are `z^2,yz,y^2`, with no `x`; hence multiplication by `x` is injective modulo the ideal. After inverting `x`, `s=y/x`, `t=x`, and the relations recover `z=y^2/x`, `w=y(z+1)/x`; thus the localized map is an isomorphism to `C[x,x^{-1},y]`. Injectivity of localization on the quotient proves the full kernel claim.

The two syzygies are `(y,-z,w)` and `(x,-y,z+1)`. They are the Hilbert–Burch columns: their signed minors are the three displayed relations, and the ideal has height two (the quotient has dimension two, also seen from the finite type image and the localization plus the `x=0` fiber). They generate the full first syzygy module.

At `x=0` the fiber is
`C[y,z,w]/(y^2, y(z+1), z(z+1)-y*w)`.
The `y*w` term is essential. From `z(z+1)=yw` and `y^2=0`, one gets `z^2(z+1)^2=0`; the factors are comaximal. The component ideals are `(y,z)` and `(y^2,z+1+y*w)`, whose intersection is exactly the fiber ideal. The first is prime; the second is primary since its quotient is `C[y,w]/(y^2)`. Thus the fiber has no embedded associated prime. The total initial ideal `(y,z)^2` also avoids `x`, proving `x` is regular and excluding a component supported entirely on this fiber.

Direct differentiation gives the six brackets in `result.md`; in particular `{y,w}=-2w+y/x` and `{z,w}=-yw/x`. Differentials of each defining relation pull back to zero, so the bracket is compatible with the quotient. For arbitrary polynomial lifts `F,G`, the stated chain-rule determinant follows exactly. The coefficient formula `(J_m)` is the coefficient of `t^m` in that determinant. The source/chart determinant conversion and the membership coefficient rows are exact substitutions, retaining all coefficients.

The geometric-series control lies in the same intersection because its outputs are polynomials in `x,y,z,w`. Its exact determinant has a nonconstant term divisible by arbitrarily high powers of `u` in the chart. Therefore no criterion depending only on a fixed finite boundary-`u`-jet prefix can imply full Jacobian constancy or integrality of `u`; a pole valuation along `s=0` rules out a monic equation for `u` over `C[P_m,Q_m]`.

## Scope and minor endpoint convention

The stated no-go is valid for the selected carrier `q_chart=1, n=3, beta=s`, conditional on `P,Q in I`. It establishes that the unary presentation syzygies and any fixed boundary-jet prefix supply no extra cross-output tail equation. It does **not** exclude a method using the full all-row constant-Jacobian system with the exact membership tails, and it makes no source-admission or universal-transfer claim.

For literal completeness, the displayed `(J_m)` range presumes `p+q>=1`. If `p=q=0`, the range is empty but `J=0`, so a nonzero `kappa` is impossible. Add this as an explicit impossible case or state the range under `p+q>=1`; it does not affect the no-go or control.

## Reproduction provenance

Commands run from repository root:

```text
Singular -q research/jobs/W16/all-row-algebra/intersection-syzygies/presentation.sing
Singular -q research/jobs/W16/all-row-algebra/intersection-syzygies/control.sing
```
