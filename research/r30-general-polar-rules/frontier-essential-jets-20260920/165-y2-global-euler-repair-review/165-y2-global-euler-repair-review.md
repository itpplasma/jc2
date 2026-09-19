# Y2 note 06: repair-only fresh review

20 September 2026. **PASS WITH SCOPE.** This is a bounded fresh Luna Max
verification of the two repairs applied to note 06. It does not reopen the
global Euler proof, review note02 again, or promote any graph node.

## Frozen state

The repaired working note was based on

    main@bffde657e4efd4f1ffbbce6ea8893e26d90c5856.

The note was an uncommitted patch at review time. Its exact patch digest was

    2090deb1cc5358466a3d21a59770eaa3b62bb1b2afd9b9331f72341b83025209

and its repaired full-file SHA-256 was

    e7feeffc016ea607b9e67874c159434b9e56bda795327095bc8eed97e3e452e5

No PLAN, proof-graph, status, route-ledger, or frozen file was edited. Other
uncommitted receipts and review directories were preserved.

## Repair 1: finite flatness

The inserted paragraph now states the needed hypotheses and conclusion:
`Y` is a normal finite-type surface, hence Cohen--Macaulay; the finite map is
dominant to the regular two-dimensional target; finite miracle flatness then
gives a finite locally free map of constant rank `N`. This is exactly the
input required for

    sum_(q over p) d_q=N

and for every later local fiber-length calculation. The statement is correct
at the actual-normalizer scope. It does not silently claim that an arbitrary
finite map from a normal variety is flat: equal dimension, finite dominance,
and the regular target are explicitly retained.

The canonical version should attach the project’s existing miracle-flatness
citation, but no mathematical repair remains in this paragraph.

## Repair 2: explicit exceptional set

The revised `S0` is now explicitly assembled from finite sets: singular
values of the target curves, images of singular points of `Y`, intersections
with other boundary/retained components, critical values of the curve maps,
and the branch/discriminant points of the finite map along each `E_j`.
Away from this union, the generic transverse cyclic model applies,
`ell_q=1`, and `d_q=e_j`; hence every nonzero `epsilon_q` lies over `S0`.
This removes the former circular phrase “any other exceptional values
needed” and makes the finite support used in equations (10)--(13) explicit.

The finite-support assertion is valid because each `E_j` is an affine line,
distinct boundary/retained curves have only finitely many intersections,
the normal surface is regular at the generic point of `E_j`, and the finite
map’s non-generic locus restricted to `E_j` is proper finite data. The later
Euler stratification therefore has the required finite exceptional set.

One editorial clarification remains advisable: “singular values of `D_i`
and their normalization preimages” should say “their images in `D_i`” when
describing `S0`, since normalization preimages lie in `D_i^nu`. This does not
alter the set intended or the proof.

## Verdict

**PASS WITH SCOPE.** Both requested repairs are mathematically sufficient and
non-load-bearing to the theorem’s scope: finite flatness is now stated with
the correct hypotheses, and the epsilon-support set is explicit and
non-circular. The remaining dependencies are unchanged: note02’s
root-chart/disjointness theorem and note04’s local degree inequality remain
upstream conditional inputs. No PLAN, graph, or status promotion was made.
