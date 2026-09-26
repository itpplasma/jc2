# Independent Luna Low audit

Result: **PASS WITH SCOPE**.

Audited the exact frozen result at base `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`.
The result SHA-256 matches freeze (`509eb368fcf150846b02e48d0c5b5136dd14bad7c2110d207850e3a7f5a9deba`), and all seven `freeze.json` input hashes match.

## Checks

1. **Coordinate transfer and sign.** In the conditional chart, `Z=XY^2` and `B=X(Z-1)=X^2Y^2-X`. The reviewed B2 coordinates are `x=Y`, `v=1-Z`, `r=B`, with weights `(1,0,-2)`. Both source monomials in `B` have B2 weight `-2`, while their q=2 chart weight is `2a-j=2`; generally the B2 weight is `j-2a`, the negative of the chart weight. This is a ring-coordinate transfer for the stated chart and does not identify the source and cover fields.

2. **Same-intersection control and leading profile.** For `m=D/2`, `B^m+Y+Y^2+Y^3+Y^4` belongs to `C[Y,Z,B]=S intersect T`. Since `B=X^2Y^2-X`, its top Y term is `X^{2m}Y^{2m}=X^D Y^D`; the added terms have degree at most four. Thus `deg_Y P=D`, `lc_Y(P)=X^D=(X^d)^h`, and analogously for Q. Here `D,E>=8`, `rho=X^d`, and the stated arithmetic conditions hold. Each member is in the all-row intersection by generator membership, rather than only a finite truncation of the chart rows.

3. **Fixed-coordinate supports.** The B2 supports are exactly `{-D,1,2,3,4}` and `{-E,1,2,3,4}`: `r^m` has weight `-D` (respectively `-E`), and the four powers of `x` have weights 1 through 4. These are distinct nonzero layers with both signs. Therefore the displayed first coordinate is not in a one-sided support class, `f(x)`, constant-affine-in-`r`, the named two- or three-layer classes, or the literal reflection constructor (whose fixed support includes its prescribed `q^8r^6`, `r`, `q^b`, and weight-zero terms). This is only a fixed-coordinate support check. No conclusion is made about polynomial Poisson-shear orbits.

4. **Top two Jacobian coefficients.** The coefficients of `Y^(D-1)` and `Y^(E-1)` are zero: `D,E` are even, `B^{D/2}, B^{E/2}` have only even Y exponents, and added terms have degree at most four while `D,E>=8`. For `a=X^D`, `b=X^E`, `p=D`, `s=E`, the top coefficient `s a' b-p a b'` is zero by direct substitution. The next coefficient equation also vanishes since both first subleading coefficients vanish. No lower or constant Jacobian coefficient was checked or asserted.

## Boundary

The control establishes coexistence of the diagonal leading profile, all-row chart membership, and the top two Jacobian coefficient equations with supports outside the specifically listed fixed-coordinate classes. It is not a bracket-one pair, a full Keller source, or an admitted chart realization. It does not establish shear-orbit nonmembership, arbitrary B2 nonexistence, chart admission, or any W16/JC2 conclusion. No first defect found within the stated scope.
