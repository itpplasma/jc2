# Fresh independent audit: R7 [3,3] residue-two cusp-cost obstruction

24 September 2026. Read-only audit of the final frozen candidate.

## Freeze verification

- Base commit: `ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6` (checkout HEAD).
- `proof.md` SHA-256: `8a784179d545eda87bea450766f913a58e3a6d7f024b4aee38a096eb7c84e405`, matching `freeze.json`.
- `candidate.patch` SHA-256: `057ff94e4b327912f0f13cbc304f7609a4dc3bd7c6fadf1404fa990326962362`, matching `freeze.json`.
- All five pinned dependency hashes in `freeze.json` match the files at the base.

## Verdict

**PASS-WITH-SCOPE.** No invalid bridge found in the claimed exclusion of the `mu=12`, sole-active trigonal `[3,3]` residue-two carrier under the stated ADM/BGV actual-source contract and reviewed multi-prime cusp-budget inputs.

## Independent reconstruction

The reviewed budget gives `H=1`, `e=3`, `f=2`, `u=0`, and `U_+ + U_-=17`. The unique missing prime has normalization `A1`, with a degree-two polynomial map to `W^nu=A1`. The budget places all its finite ramification over the two distinct cusp parameters, so its fibres have sizes one and two; local residue degrees are respectively `2` and `1,1`. These are fibres of that same map, not independently selected local covers.

For the actual index-three prime, the ADM quotient order is `g=1` at a smooth point or `g=2` at a singular point. Substituting `(p,q)=(2,n)` into the reviewed LC-k source application gives

`N = 6*n*g*k^2 / ((n+2)*g*k-1)`.

The divisor arithmetic is exhaustive. For `k=1,g=1`, integrality requires `n+1 | 6` and `n+1` is even and at least four, hence `(n,N)=(5,5)`. For `k=1,g=2`, `2n+3 | 18` is odd and at least nine, hence `(n,N)=(3,4)`. For `k=2,g=1`, `2n+3 | 36` is odd and at least nine, hence `(n,N)=(3,8)`. For `k=2,g=2`, `4n+7 | 84` is odd and at least nineteen; its only possible divisor is 21, which would give `n=7/2`. Thus this final case has no integral local degree.

At the one-point fibre, therefore, `n_+=3`, `g=1`, and its local orbit has size `N_+=8`; the reviewed orbit-to-point interface identifies this size with its contribution to `U_+`. At the split fibre both points lie over the same target cusp exponent. If `n_-=3`, each has `g=2,N=4`, so their two distinct local orbits contribute `U_-=8`. If `n_-=5`, each has `g=1,N=5`, giving `U_-=10`. The split fibre has two nontrivial orbits, so the reviewed orbit-merging inequality also requires

`U_- >= mu-s+c+2-1 = 12-6+2+2-1 = 9`.

This rules out the `U_-=8` option. The other option gives total support `8+10=18`, contradicting the budget equality 17 (equivalently, cusp excess 6 exceeds the total finite excess 5). Hence no exponent and quotient-chart choices satisfy all constraints.

## Scope and controls

The proof correctly retains the positive local control `P=v^4+uv`, `Q=v^6+(3/2)uv^3+(3/8)u^2`: it realizes the ramified fibre signature `e=3,k=2,n=3,N=8`, so that fibre alone is not excluded. The contradiction comes from the other fibre of the same degree-two polynomial and its required full local orbit sizes. The reviewed orbit-merging/support argument includes retained sheets in those sizes and does not require a simultaneous meridian frame at both cusps.

The LC-k formula is applied only after lifting the actual ADM quotient chart to its smooth uniformizing cover; the proof does not apply it directly to a singular normal surface or replace a singular link by `S^3`. It no longer relies on the componentwise one-singular-point bound. The inactive target components, residue-two map, and original-source saturated budget remain within the cited reviewed carrier. The three-dimensional normalization control has no such plane cusp/boundary-curve carrier and is not asserted to be excluded by this argument. The statement does not extend to other meridian profiles, projection degrees, active-support patterns, or unrestricted JC2.

**First bad bridge:** None found within the stated source contract. Outside that contract, the earliest unsupported step would be applying the ADM/BGV chart and LC-k actual-source adapter to the selected missing-prime points.
