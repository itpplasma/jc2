# Independent review: fixed-sample two-cubic-root R2

**Disposition: PASS WITH SCOPE.** At the frozen sample, the proposed polynomial
coefficients satisfy the `z^2` power row exactly in the marked coordinate
`s`. This verifies an R2 extension of the given first-row witness only. It
says nothing about `J2`, membership, a full array, chart admission, source
transfer, or JC2.

## Checks

- The exact base commit resolves to
  `4be11e71dc62b745ac4cbd9ecc73cadc80a9d408`. SHA-256 checks match the frozen
  new result, parent result, and parent verifier.
- The parent verifier passes: shared ODE, R1, and marked top-two P/Q/W rows;
  its output correctly states that it checks no higher R/J/H rows.
- Independently, integer polynomial convolution in the unshifted variable `s`
  with `R=(s-2)^3(s-5)^3` gives `Q_A=floor(R^4/s^2)` of degree 22 and
  remainder `1000000000000-8400000000000*s`. Thus `Q_A`, `A_1=8Q_A`,
  `B_1=20R^6 Q_A`, and `B_2=120R^2 Q_A^2` are polynomials in the actual
  marked coordinate; no root translation is involved.
- Coefficient extraction from `B(z)^2-A(z)^5` at `z^2` gives
  `2 B_0 B_2+B_1^2-5 A_0^4 A_2-10 A_0^3 A_1^2`. With `A_2=0`, the four
  terms are respectively `240`, `400`, `0`, and `-640` times
  `R^12 Q_A^2`, so the coefficient is zero identically. Because the exact
  right side is `z^26 G`, with `G` a polynomial in nonnegative powers of `z`,
  its `z^2` coefficient is zero. This is precisely the R2 row.
- The calculation uses the fixed `d=4,h=2,k=5,a=2,b=5` profile
  (`p=8,q=20,w=14,D=26`). It uses no zero-J control. The root-shape/ODE
  result is only an input describing a necessary first-correction profile;
  this review audits neither that separate classification nor later rows.

## First unresolved bridge

The next requirement is simultaneous solvability of the same-array `J2`
coefficient and the `j=p-2,q-2` literal membership rows, with the already
fixed lower coefficients. No compatibility or obstruction for that coupled
layer is shown. Later R/J/H rows and endpoint conditions remain unresolved.

No inference is made about J2, membership, full-array existence or exclusion,
chart admission, source-side integrality/transfer, or JC2.
