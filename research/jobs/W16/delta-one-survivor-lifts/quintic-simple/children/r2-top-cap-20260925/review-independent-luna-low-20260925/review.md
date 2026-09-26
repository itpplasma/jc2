# Independent review: quintic-simple R2 and P-side top cap

25 September 2026. **Verdict: PASS WITH SCOPE.** The stated finite-prefix
construction is algebraically compatible under the frozen selected-carrier
profile. It proves no full-array solution or exclusion.

## Reviewed scope

The exact scope is `q_chart=1,n=3,beta=s`,
`rho=(s-a)^5(s-b)`, `delta=b-a!=0`, `r=rho^(d/2)`, even `d>=4`,
coprime `h,k>=2`, `p=dh`, `q=dk`, `kappa!=0`, with the marked coordinate
`s` unchanged. The source profile and carrier are conditional hypotheses;
this review makes no source-admission or transfer claim. Candidate and
verifier hashes, together with the exact parent/input hashes, are in
`provenance.json`.

## Audit

- **R2:** Here `D=d(h+k)-2>=14`, so the coefficient of `z^2` in
  `z^D G` vanishes. Expanding the common-power relation through order two
  gives exactly
  `B2=beta*r^k*((k/h)A2/A0+binom(k/h,2)(A1/A0)^2)`.
- **Strengthened A1 and degree room:** The root orders of `A0` are
  `(5p/2,p/2)`. Thus `A1^2/A0` is polynomial when
  `u>=ceil(5p/4)` and `v>=ceil(p/4)`. The earlier two-root requirements
  are retained by taking coordinatewise maxima with `u0,v0`.
  For `M=max((p-w)_+,d(h-k)_+)`, the prior survivor classification gives
  `M=d(h-k)` if `k<h`, `M=d-2` for `(h,k)=(2,3)`, and `M=0` otherwise.
  Except `(2,3),d=4`, these imply `M<=p-8`; bounding each possible
  max-choice sum by `3p-2` gives `u+v<=3p-2`. In the exceptional slice,
  direct values are `u=10,v=2`, so `N=3p-2-u-v=10>=0`. No bounded grid
  is used as the uniform proof.
- **Polynomiality in the two k cases:** If `k>=h`, the coefficient
  `r^k/A0=r^(k-h)/alpha` is polynomial and `A1^2/A0` is polynomial, so
  every polynomial `A2` gives polynomial `B2`. If `k<h`, set
  `C=A1^2/A0` and `A2=((h-k)/(2h))C+r^(h-k)K`. Substitution cancels the
  `C` term in R2 exactly and leaves `B2=(k*beta/(h*alpha))*K`.
  The scalar used to set the leading coefficient of `K` is
  `binom(p,2)-((h-k)/(2h))*p^2`; multiplying by `k/h` gives `binom(q,2)`.
  In the `k>=h` case the leading coefficient of the R2 expression is
  `beta*((k/h)binom(p,2)+binom(k/h,2)p^2)=beta*binom(q,2)`.
- **P-side H_(p-2):** Since `a_{p-i}=A_i`, this row is equivalent to
  `deg(V2)<=3p-2` for
  `V2=s^4*A2-(p-1)*s^2*A1+binom(p,2)*A0`. The prescribed leading
  coefficient `A2 ~ alpha*binom(p,2)*s^(3p-4)` cancels degree `3p` in
  `V2`, using `A1 ~ p*alpha*s^(3p-2)` and
  `A0 ~ alpha*s^(3p)`. The next coefficient of `A2`, at degree
  `3p-5`, can cancel degree `3p-1` in `V2`; in the `k<h` parametrization
  it is freely set by the next coefficient of `K`. Thus the claimed
  P-side row is compatible. This does not establish any Q-side membership
  row.
- **R1/G1 and unchanged marked point:** The strengthened `A1` retains the
  two-root valuations from the parent. The `R1` multiplier is polynomial
  by those valuations when `k<h`; when `k>=h` it is polynomial directly.
  In `G1`, the correction term `rho^(w/2)*Z` has orders
  `(5w/2-4,w/2)`, nonnegative in the retained range, while the other term
  is polynomial by the `u0,v0` bounds. The factor `s^N` is only a factor
  of the assigned coefficient polynomial; no identification of either
  root with the marked point `s=0` is used.

The exact oracle passed within the required time. It checks a positive
`(d,h,k)=(4,3,2)` slice and a mutated cancellation coefficient. Its bounded
grid is treated only as a consistency check. The proof above supplies the
uniform exponent-room argument independently of that grid.

## First unresolved bridge and boundary

The first unevaluated Jacobian equation is `J2`:

```text
(w-2)A0'G2-p*A0*G2' +(w-1)A1'G1-(p-1)A1*G1'
 +w*A2'G0-(p-2)A2*G0'
 =h*kappa*(h-1)*B0^(h-2)*B1.
```

The construction has not determined `G2`. Because `D>=14`, `G2` is
coupled through the later common-power coefficient `R_(D+2)` (coefficient
`z^(D+2)`), not through `R2`. Consequently this review does not show that
the chosen `A2` can be completed to satisfy `J2` on the same arrays.
The Q-side `H^Q_(q-2)` row is also unresolved, as are all remaining
`R_m,J_m,H_j` and endpoint/bottom conditions. The first-row assignments
are not a full pair and imply no exclusion, chart admission, literal-ring
source conclusion, or W16/JC2 result.

No defect was found in the claimed R2/P-side finite-prefix result. The
reviewed parent two-root artifact itself had no child-specific independent
review at the time of this audit; its ODE/profile input was cross-checked
against the frozen exact-system and ODE-classification artifacts listed in
`provenance.json`.
