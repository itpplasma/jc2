# Independent Luna Low review — e3-f2-source

**Disposition: PASS WITH SCOPE.** The transfer from C3 to the stated conditional same-source residue-map ledger is correct, assuming C3 and the cited boundary-budget inputs. This review does not independently prove those author-proof inputs and does not promote or close a parent consumer.

## Freeze and scope

- Base commit is `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`, equal to the checked-out `HEAD` at review time.
- Revised `result.md` SHA-256 matches `freeze.json`: `b9cc60b7fc23748110b79930779de567ab8fc740fe920409b83e86c982ea94ee`. `candidate.patch` matches its frozen SHA-256 `edf2f1c8970212fd9380b2fd225c62e82612a5245ce40ae56bd8429f82e907aa` and is exactly the declared no-index diff of the result against `/dev/null`. `freeze.json` itself has SHA-256 `58110a2a2dd4d84178dfc94f4ad0ff0f20c9eda0f5c6652d76beef98a0bfc39f`.
- All four revised input revision labels resolve exactly: the three docs are read from base `6f8ca69e26999ebcb016c442c5de96afbaf3fb96`, and the historical FA/12 record from `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; each byte hash matches `freeze.json`. The coordination files and untracked controls from the earlier freeze are omitted.
- The mathematical body audited above is unchanged in substance: the carrier setup, `t^2` fibers and marks, infinity behavior, component budget, and same-image aggregate retain the reviewed claims. The provenance revision adds explicit non-witness language and pins the overlap citation to FA/12 §2. That pinned section supports only the recorded “inside R6/R7” overlap label; the result continues to state that no R6/R7 transfer follows.

## Mathematical audit

1. For an actual component with `e=3,f=2`, C3 §5 fixes the whole polynomial residue map up to affine coordinates as `psi(t)=t^2`. Its affine fiber data are exactly one point of local degree `k=2` over the unique finite critical value `q0`, and two distinct points each of `k=1` over every finite `q != q0`. C3 §5 also supplies smoothness along the component and the critical selected branch pair `(m0,2m0-1)`, `m0>=2`, giving `ell=4m0`, `b=ell-3k=4m0-6` at the critical point.
2. The projective map `[T:S] -> [T^2:S^2]` has local degree two at its sole point over infinity. Correctly, this is recorded as compactified residue-cover ramification, not as a finite term in the boundary budget or a determination of the plane infinity germ.
3. At noncritical finite `q`, both points select the same intrinsic analytic branch on the same target normalization. The intrinsic alternatives in C3 §5/§6 give the same `beta(q)` at both preimages: zero for a smooth branch, `2m-2` for first exponent `2m+1`, or `2m-3` for first exponent `2m-2`; the latter allows later characteristic data. The row labels individual normalization points, so coincident plane-image points do not merge marks. Finiteness of the nonzero marks and the formula use C3's own stated finite-exception result.
4. Using the normalization-budget convention `b=ell-ek` and whole-boundary identity, this component contributes `3*2 +(4m0-6)+2 sum beta = 4m0+2 sum beta >= 8`. C3's separate single-component argument yields `mu>=11`; the result accurately attributes that implication to C3, not to a source construction.
5. On a fixed image curve `D`, C3 §6 forces a common intrinsic critical value for all actual `e=3,f=2` components. Each such component contributes `2*(2m0+sum beta)`; each `e=3,f=1` companion is an isomorphism on normalizations and contributes `3+(2m0-3)+sum beta = 2m0+sum beta`. Summing with `d3(D)=sum f_j` gives exactly `d3(D)*(2m0+sum beta) >= 4d3(D)`. This is an aggregate for index three over this one image curve only; the result correctly leaves other indices and image curves separate.
6. The notation transfer is consistent with the mathematical contract: it fixes one original pair, its integral closure and finite map, distinguishes `e,f,k,ell,b,mu`, and does not replace the source by the nearby two-output packet. The packet expressly leaves complete support, infinity type, other components, and R6/R7 marks unfilled.

## Scope boundary / first unsupported bridge

The first unproved bridge is the imported author-proof C3 theorem (including its QS/QSE/ZC/boundary-budget dependencies), not an algebraic step in this packet. The packet explicitly marks C3 and its banked inputs pending independent review. Conditional on them, I found no unsupported transfer in the `t^2` map, finite marks, infinity mark, component cost, or same-image aggregate.

This is not a source witness, does not show that any Keller pair contains such a component, and does not close `COVERING_R4_RESIDUAL` or any R6/R7 consumer. The next same-source full-carrier test stated in the result remains necessary.
