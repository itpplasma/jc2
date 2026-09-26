# Independent Luna Low audit

**Verdict: PASS WITH SCOPE.** I found no algebraic gap in the stated
weight-sign alternatives, degree-bounded B2 normal form/support band,
full weight convolution, or the two displayed controls. This is a
conditional ring/support audit only. It does not establish actual source
admission, a bracket-one pair, or a W16/JC2 conclusion.

## Scope and freeze

The audited packet is frozen at base `740781e372c26e529bc2d2b5d2f4901af1741228`;
that object resolves as a commit. The result and candidate-patch hashes, and
all 11 input hashes in `freeze.json`, match their recorded SHA-256 values.
The packet declares `executable_verifier: null`; there is therefore no
packet verifier to execute. I independently checked the displayed
identities, including an exact symbolic expansion of the mixed example.

## Independent checks

1. For a top row of degree `D=dh` and `deg(rho^h)=A=hR`, each term has
   `nu=2a-D <= h(2R-d)`. If `2R<d`, all nonzero top-row terms have negative
   q=2 weight; if `2R=d`, only the terminal `a=A` term has weight zero.
   B2 weight is `-nu`, so the top row is nonnegative, with minimum
   `h(d-2R)`. The same calculation applies to Q. The gcd assumptions imply
   `d>=6`; equality in `2R=d` forces even d and `R=d/2>=3`.

2. Under the reviewed embedding `x=Y`, `v=1-XY^2`, `r=X^2Y^2-X`, each
   normal-form family has maximal source Y-degree respectively
   `m+2 deg f_m`, `2k+2 deg g_(2k)`, and
   `2k+3+2 deg h_(2k+1)`. Their leading source monomials cannot cancel
   between families: for a fixed maximal Y-degree, the X-degrees separate
   by parity and by the disjoint exponent ranges. Thus the stated bounds
   are necessary and sufficient for `deg_Y F<=D`. The weights are
   `m`, `-2k`, and `-(2k+1)`, giving exactly the claimed band. The
   degree-D coefficient in weight `m=D-2a` is fixed by
   `alpha*c_a(1-v)^a`; lower-Y terms in that weight have smaller v-degree.
   Negative-weight components can still occur in lower Y rows. No
   halfspace support for the whole polynomial follows.

3. The transferred Poisson brackets have degree shift +1 in B2 weight:
   the three generator brackets have weights 2, 0, and -1, matching the
   input-weight sums plus one. Hence output weight t receives exactly
   `i+j=t-1`; the constant slice is `i+j=-1`, and every other slice must
   vanish. Nonnegative top-row weights alone cannot contribute to that
   constant slice. The packet correctly retains mixed lower-row terms and
   does not replace the full convolution by the constant slice.

4. The hostile family is in the exact intersection termwise. Its leading
   monomial has q=2 weight `h(2R-d)<=0`; each `Y^j` has negative weight;
   and `B=X^2Y^2-X` has weight polynomial `z^2-1`, divisible by the
   required `z+1`. Thus the exact all-row criterion is met, not just a
   truncation. In B2 coordinates its weights include `-2,1,2,3,4` for
   each coordinate, so both strict signs occur regardless of any overlap
   with the extra nonnegative top-row weight. The top Jacobian row
   vanishes by the common-power identity; the next row has no first
   subdiagonal contributions.

5. For `H=Z^3+Y^5`, `Z=XY^2`, the boundary example is in the intersection
   ring since `Y,Z,B` are its generators. Expanding gives top rows
   `X^6Y^12` and `X^9Y^18`, first subdiagonal coefficients `2X^3` and
   `3X^6`, and the stated ratio cancellation. The B2 supports are exactly
   `{-2,0,5,10}` and `{-2,0,1,5,10,15}`. Direct source-bracket expansion
   yields coefficient rows `[Y^0]J= kappa`, `[Y^2]J=-2*kappa*X`, and
   `[Y^9]J=10`; in particular it is not a constant-bracket pair. The
   displayed decomposition of J and the identity `Y^2B=Z(Z-1)` also
   check exactly.

## Scope boundary

The all-row membership conclusion uses the reviewed criterion and the
exact source intersection `C[Y,Z,B]`; it does not identify the source field
with the Kummer-cover field. The examples refute inference of global
one-sided support from top-row data and show a mixed control with the
specified low coefficient rows. They do not solve the full mixed-weight
system. **First unresolved step:** impose additional original-source
conditions on the lower B2 components or solve the full convolution for a
nonzero constant bracket.
