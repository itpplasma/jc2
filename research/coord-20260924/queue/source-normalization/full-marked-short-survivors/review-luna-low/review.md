# Independent review: full marked short-word survivors

**Verdict: PASS WITH SCOPE.** The coefficient-complete chart calculation is correct for the four D0 survivor families and the fixed named residues stated in the packet. The two swapped families fail uniformly; the two nonswapped families intersect the named D0/E/M residue stabilizer exactly in the upper shears `x -> x+h(y)`, `h(0)=0`. This is not an actual-source result or a full formal/global-mark stabilizer theorem.

## Frozen-input audit

Base: `9cb0cf676775211a0059017a3c33ab6022ecb489`. The current `result.md` SHA-256 is `f75e9e3cd2379ab22519bd8092433aee2e50f93a42e74c82fc7ea1921dc84f82`; `candidate.patch` is `e2bc84841615a82045ef3349555630739a6459744cb43bdacaffdf8a27cd8b75`. Both match `freeze.json`, as do its declared worktree patch digest and all 15 input hashes. Inputs absent at the base were verified against their current declared snapshots; all matched. No candidate or authority state was edited.

The project map and PLAN identify SOURCE_AUTOMORPHISM as open: short words are D0-classified, other marks must be checked, and full stabilizer/decreasing normalization remain open. This review is limited accordingly.

## Exact substitution checks

Use `t=xy`, `B=x^3y^2`, so on fixed source charts `s=(B-1)/t` at E and `w_i=(B-1-it)/t^2` at each labelled M_i. For a swap-type output with `t'=lambda*t*unit` and `B'=c*t^5/B*unit`, the orders on D0 are respectively 1 and 5. Since the D0 residue `B0` is nonzero, `B'` has zero residue; no allowed coefficient affects those orders. On E, `B'-1` has constant term -1 and `t'` order 1, hence `s'` has exact order -1. On M0 and M1, `B'-1-i*t'` has constant term -1 and `(t')^2` order 2, hence each `w_i'` has exact order -2. The displayed leading coefficients are nonzero (`-1/(lambda)` and `-1/(lambda^2)` up to the chart's units), so there is no cancellation.

This applies to the affine swapped family with `lambda=b0*C`, `c=b0^3*C^2`, and its bracket unit. It also applies to the reduced `alpha o beta` swapped family: its bracket has residue one because `q(y)+nu` is regular at `y=0` on D0/E/M. Its `t'` and `B'` have the same respective powers 1 and 5. Thus the stated order-5 B' and order-1/2 E/M poles are coefficient-complete, including arbitrary translations and permitted polynomial coefficients.

For the affine nonswapped family, direct substitution gives `Delta=(u/(aB))t^2+(b/(aB^2))t^5`, `t'=ad*t*(1+Delta)`, `B'=a^3d^2*B*(1+Delta)^3`. On D0 pointwise retention of arbitrary `B0` requires `a^3d^2=1`; on E, `s'|E=s/(ad)` under that constraint, so pointwise retention of arbitrary `s` requires `ad=1`. Together these imply `a=d=1`. Substituting into each fixed M chart then gives `w_i'=w_i+3u+O(t)`, for both labels; thus both residues are retained iff `u=0`. The free `b` survives.

For the triangular family, `Delta=t^2p(t^3/B)/(aB)`, with the same `lambda=ab`, `kappa=a^3b^2`. The same D0 and E argument forces `a=b=1`; on each separately fixed M_i chart the coefficient of `t^2` in `B'-1-i*t'` gives `w_i'=w_i+3p(0)+O(t)`. Hence both residues are retained iff `p(0)=0`, with `c=0` already forced by D0. This yields exactly `h(y)=p(y) in y*C[y]`. Intersection with the affine survivor is its degree-at-most-one part. The example `x+y^2,y` is nonidentity and preserves each listed residue.

The general transformed-chart formulas in the refreshed packet follow immediately from substituting `B=1+ts` or `B=1+it+t^2w_i` and solving for the original named residue parameter; they are consistent with these expansions.

## Scope boundary

The calculations prove named residue preservation/failure in the unchanged coordinates and keep M0/M1 labels fixed. They do not prove preservation of every coefficient of the formal E/M charts, an arbitrary extra coordinate-bound global mark, or any unlisted completion/source incidence. Intrinsic target-labelled prime transport under precomposition is compatible with the stated polynomial automorphism, but does not supply such additional source-mark transport. No actual Keller source is constructed or excluded, and there is no legal descending normalization or JC2 conclusion.

No material algebraic gap found within the frozen claim. The project node should remain open at its recorded broader boundary.
