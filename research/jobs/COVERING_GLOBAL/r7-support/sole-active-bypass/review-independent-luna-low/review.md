# Independent Luna Low review: CAP as a sole-active R7 bypass

## Verdict and scope

**VERDICT: PASS WITH SCOPE.** The frozen result supports the precise no-go that CAP, by itself, does not close the sole-active one-cycle residual. Its conclusion is limited to this candidate positive-`xy` capacity route; it does not show that every full-support invariant must pass through Row8c, and it leaves the R7 residual open.

## Freeze and input audit

The packet names base commit `89c38626386f21f571971dd9279c9006487d414e`, which exists in the repository. SHA-256 of `result.md` is `7b499a29d192248e10ba56b38f720e5dc52e1746e6df55b847449e913f722332`, matching `freeze.json`; SHA-256 of `candidate.patch` is `c8ccfb337aafacedaacbdebef686065643c381feaf1e086133b38fc5f4fd33c1`, also matching. All five declared input hashes match their present bytes: `docs/target.md`, the sole-active marking result and its independent review, and the CAP proof and its Luna Low review. The target states the unrestricted original-plane Keller problem, so the packet correctly treats the sole-active object as a hypothetical same-source Keller pair and does not call the finite support calibration a Keller witness.

## Reconstructed identity and scope

For the original coordinates, let `t=xy`, `B=x^3y^2`, and define

```text
n_plus  = max({0} union {i-j : p_ij != 0}),
n_minus = min({0} union {i-j : p_ij != 0}),
W(P)    = n_plus - n_minus,
C(P)    = W(P) - deg P(x,0) - deg P(0,y).
```

For each actual missing prime `Z` in the finite normalizer, put `a_Z=v_Z(xy)` and let `f_Z` be its residue degree and `n_P(image Z)` the degree of `P` on that image (zero when constant). The reviewed theorem is

```text
C(P) = sum_{Z missing, a_Z>0} a_Z f_Z n_P(image Z) >= 0.
```

This is a same-source identity and the summation includes every missing prime with positive `v_Z(xy)`, including index-one omissions. The underlying proof's generic `P`-fibre count gives `W(P)` zeros of `xy`; generic intersections with the two affine axes account for the two restriction degrees. The boundary-zero terms with `v_Z(xy)>0` are actual missing finite-normalizer primes: the two-form identity excludes a `Q` pole on such a horizontal boundary component, and the original-plane centre argument excludes a retained prime. The cited independent CAP review accepts these steps at the stated scope. Thus it is sound to use CAP as a global accounting identity on this sign sector.

## First gap: no bound or relation closing the residual

The identity is nonnegative but contains no supplied source-independent upper bound for `C(P)`. The reviewed finite support control with `C(P)=8` is explicitly not an actual Keller source; it prevents inferring a small capacity from the local support data but neither refutes CAP nor witnesses a Keller pair. More directly, the sum omits all primes with `v_Z(xy)<=0`. The sole-active predicate does not remove such primes, whether they lie over the active component or otherwise. No bound on the displayed positive-sign sum alone controls that omitted sector.

The independent single-cycle marking review gives the source-level consequence `c=1`: exactly one ramified missing prime over `W`, with `(e,f)=(e,1)`. Index-one missing primes over `W` and over every inactive component remain in the complete inventory and in the fixed-letter marking. The scalar CAP sum does not identify those fixed labels at singular values, provide paths or connector words, or give a based generating frame for the full complement. Accordingly it cannot discharge the independent group-generation gap either.

The root-capacity bridge also has the stated direction only: distinct nonzero roots actually produced by a positive-pole leading coefficient on the original D0 chart yield distinct ramified missing primes of the same normalizer, hence at most one here. The one-root equality case does not itself produce the additional GI-visible face or a second root. The packet identifies that missing face accurately as a possible additional source input, rather than deriving it from CAP.

## Conclusion

No invalid bridge found. CAP retains all positive-`xy` missing primes, including index-one ones, but supplies neither an upper bound on its capacity sum nor control of primes with nonpositive `v_Z(xy)`, and it supplies no based complement-generation data. The conclusion is therefore only that CAP alone is not a stand-alone bypass for this frozen sole-active one-cycle residual. It does not assert that all full-support invariants must reduce to Row8c, does not discard inactive support or fixed labels, and does not promote or close any R7 contract.
