# Independent Luna review: source-coordinate u-degree transport and chart filters

- **Verdict:** `FAIL WITH SCOPE` for the full lower-degree / “first surviving d=22” conclusion. `INDEPENDENT-PASS-WITH-SCOPE` for the d=20 exclusion and the d=22 numerical filter, conditional on the stated nonminimal normalization lemma, Theorem T chart inputs, and the cited standard-pair results.
- **Reviewed scope:** source-coordinate u-degree under inverse polynomial automorphism; zero-weight edge cases and possible top-column cancellation; completeness of the raw ratio-(2,3) standard-pair census for normalized sums at most 45; d=20 and d=22 conclusions; imported d=18 and lower-degree consumers.
- **First bad bridge:** importing Corollary D to eliminate the exact chart cell `(72,108)`, `deg_u=(18,27)`. The fresh reconciliation at `research/autonomous-20260923/d18-corner-bridge-reconciliation-luna/review.md` finds this exclusion conditional on an unproved GGV17 successor / upper-corner bridge (`G1'`), equivalently the two stated chart coefficient equalities. Thus the proof does not establish that d=22 is the first surviving chart value; d=18, `G=36`, remains unresolved.

## Frozen inputs

- Base commit: `6ec31595f790075f92e7c32c0d9af56324bae0bc`.
- Frozen candidate patch SHA-256: `8e91a1e9947231baaa50e614bdfc1b47bd0af8d1298b6d1f4a83ed69a430759e`.
- `proof.md` SHA-256: `37c60dd88838afdeaa3a282c595ad5d15fceea4f96b4748adcd52517360db5b6`.
- The input manifest pins the checker, its output, the normalization packet, Theorem T and its review, Theorem D and its review, and the three primary-source PDFs. I read the source normalization argument and the exact GGHV17 table passages directly from the pinned PDFs. The current D18 reconciliation supersedes the earlier Theorem D review only for the Corollary D source adapter; it leaves Theorem D's chart-to-standard-pair dictionary intact.

## Source normalization and degree transport

The normalization argument is sound at its stated conditional scope. The cited rectangle theorem gives the transformed pair support in `[0,ma]×[0,mb]` and an attained corner `(ma,mb)`, with `a,b>0`. For any inverse source automorphism with coordinate total degrees `M,N>0`, every other supported monomial has strictly smaller `(M,N)`-weight than that corner. The leading homogeneous term of the substituted corner is nonzero in the domain `C[x,y]`, so it cannot cancel with lower-weight terms. This gives original degrees `mG,nG` with `G=Ma+Nb` and normalized sum `G0=a+b≤G`; nonlinear inverse coordinates raise `G` by at least `min(a,b)`. The standardizing translation preserves the rectangle and its corner. This reconstructs the nonminimal degree inequality without making the degree-preservation claim of GGV Proposition 4.7. The geometric rectangle theorem remains an explicit external dependency, as the author packet states.

For the u-degree lemma, if `p=deg_u A>0` and `q=deg_u B>0`, the attained corner term of `R(A,B)` has u-degree `cp+eq`; every other rectangle monomial has strictly smaller weighted degree. Its top u-coefficient is a product of nonzero leading coefficients in `C[f]`, hence nonzero. There is no cancellation at the top degree.

If `q=0`, then `B=B(f)` and the automorphism determinant is `-A_u B_f`, a nonzero constant. Since both factors are polynomials, each is a nonzero constant. Therefore `B=βf+γ` and `A=αu+h(f)`, with `αβ≠0`. Writing `R=Σ_i r_i(y)x^i`, the coefficient of `u^c` in `R(A,B)` is exactly `α^c r_c(βf+γ)`, which is nonzero: the rectangle corner ensures `r_c` is nonzero. No lower x-column can contribute to `u^c`. Thus `deg_u R(A,B)=c`. The `p=0` case is symmetric; both cannot be zero for an automorphism. This also handles nonconstant top-column coefficients. The finite checker is only corroborative; the symbolic argument supplies the universal result.

## Raw standard-pair census and chart consequences

The table census is complete for the stated bound. If `G0≤45` and the standard degree ratio is `2:3`, then the maximum degree is `3G0≤135`; the GGHV17 Section 6 census explicitly enumerates possible pairs through maximum degree 150. Filtering its family table and its complete-chain tables, allowing output exchange as the source does, gives exactly:

| `G0` | Initial corners |
|---:|---|
| 25 | `(5,20)` |
| 28 | `(7,21)` |
| 32 | `(8,24)` |
| 33 | `(9,24)` |
| 36 | `(8,28)`, `(9,27)` |
| 40 | `(8,32)` |
| 42 | `(7,35)`, `(12,30)` |
| 44 | `(11,33)` |
| 45 | `(9,36)`, `(12,33)` |

This is the raw census: it retains `(8,32)` at sum 40 and does not use the disputed later sum-40 elimination. The finite table is applied to a standard pair, exactly the scope of GGHV17 Theorem 2.20 and Section 6. It is not being transferred directly to the original unnormalized degrees.

On the exact chart, `g=deg_u(P,Q)/gcd(2,3)=d/2`, and `G≤4g+1`. The alternatives proved by the transport lemma are: positive weights give `g≥G0`; a zero weight gives `g=a` or `g=b`. With Theorem T's `G0≥16`, this proves:

- **d=20:** `g=10`. Positive weights are impossible because `G0≥16`; none of the complete raw corners through `G≤41` has coordinate 10. So d=20 is excluded without any corner elimination, including the sum-40 row.
- **d=22:** `g=11`, `G≤45`. Positive weights are impossible, and the only corner with coordinate 11 is `(11,33)`. It forces `G0=44`, the zero-weight orientation `(p,q)=(1,0)`, and `G=11M+33N`. Since `M,N≥1` and `G≤45`, `M=N=1`, hence `G=44`. Thus all other `G≤45` values, including `G=45`, are excluded at d=22. The sole numerical survivor is `(deg P,deg Q)=(88,132)` with normalized predecessor `(11,33)`. This is a numerical filter, not a construction of a Keller pair.

## Lower-degree scope and surviving suffix

The raw census also supports the stated conditional checks at `d=8,10,12,14,16` and the `d=18,G=33` branch, provided the separately cited scoped standard-pair eliminations are applied. For d=18, the `G0=36`, `(9,27)` predecessor has `G=36` and is affine under the transport inequality; the chart's `(72,108)`, u-degree `(18,27)` cell is therefore exactly the D18 consumer. The D18 reconciliation confirms that its chart dictionary and standard-pair identification pass, but the subsequent GGHV22 polygon exclusion does not follow without the missing `G1'` upper-corner adapter. This is the first unsupported bridge in the claimed complete lower-degree floor. It is not a counterexample to the exclusion theorem; the source implication is simply unproved at this scope.

Consequently, the proof establishes a scoped d=20 filter and a scoped d=22 filter. It does **not** establish that d=22 is the first surviving numerical chart cell, nor a complete degree floor below 22. The exact d=18 cell remains open. The valid suffix at d=22 is independent of the disputed G=40 elimination and of the conditional D18 corner adapter.

No counterexample is constructed. No project authority, PLAN, graph, or status file was edited.
