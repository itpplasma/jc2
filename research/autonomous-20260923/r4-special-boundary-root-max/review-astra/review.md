# Independent review: resolved-pencil obstruction and R4 order-one root

VERDICT: PASS — INDEPENDENT-PASS-WITH-SCOPE.

REVIEWED SCOPE: Theorem H on an actual original polynomial Keller plane whose complete finite normalizer has no u-constant missing prime; its application to the reviewed R4 mu=11, f=2, r=4 carrier; the k>=2 exclusion and saturated k=1 first-exceptional (4,6) root; and the exact rational local control. This is a no-entrance theorem for u-resolved models, not an exclusion of R4.

FIRST BAD BRIDGE: none within that scope.

## Frozen inputs and evidence

Reviewed base `008ccc7c5b396f4910d3e938f1f2c3f15261c4b1`, candidate patch SHA256 `544a470e544755cedd5b283449de29d63b0e2b79f80d37fe9e63b58b0209bc46`. The independent oracle verified every candidate and source content hash in `freeze.json`, and the patch digest. Frozen author files were not edited. Provenance checks are not mathematical tests.

I read the frontier and queue, context index, relevant atlas/registry entries, mathematical source-transfer/computation contract, RM proof/application and scoped review, the R4 source reduction and five-horizontal adapter with reviews, the conditional Low horizontal packet, the local cusp control review, and the three-dimensional normalization control. Prior reviews are used at their literal scope. The Low packet's obsolete pending-review wording does not invalidate the independently reviewed RM theorem, and no theorem here depends on promoting that Low packet.

The author checker was replayed under `timeout 120`, exit 0, with its output redirected to this review directory. `oracle.py` independently passed under `timeout 120`, exit 0. It reconstructs the local coefficients from the Jacobian constraint, eliminates the normal coordinate by a resultant, computes the general quadratic divisibility obstruction, and tests mutations and vertical/polar-crossing controls. Its exact computations are local evidence, not a replacement for the geometric argument.

## Reconstruction of H, including special points

At a base point of the mate pencil, a generic local pencil member passes through the point. Resolving the pencil forces a nonconstant exceptional component: otherwise all exceptional components have finitely many constant values and a generic member could not meet the exceptional fibre. Holomorphicity of the two-form on a neighborhood of the centre makes the first exceptional order positive. Every subsequent centre above it lies on a positive exceptional component and on no polar divisor, so all later exceptional orders remain positive. This works at a boundary crossing as well as a free point; it does not rely on the lone-boundary hypothesis of RM.

Because u is a morphism before these blowups, the exceptional fibre maps to the single value u(p). If u(p)=infinity, its valuation along a mate-dicritical C is negative. With u=z^-m U and v=v0(s)+O(z), the coefficient of z^(-m-1) in du wedge dv is -m U(0,s)v0'(s), nonzero in characteristic zero. Terms involving u_s v_z have higher order. This contradicts the positive volume order. There is no cancellation loophole at infinity.

If u(p) is finite, C maps onto the vertical affine line u=u(p). Resolve both outputs and use the proper Stein factorization over P1 x P1. The finite middle surface restricted to the affine target is precisely the normalization in the original field. Since C has a curve image, it is not contracted there; its valuation and residue field agree with the resulting prime on the normal surface. That prime is missing: over the original open X the birational morphism is an isomorphism, so a divisor centred in the original boundary cannot be a retained divisor of X. This produces a forbidden u-constant missing prime, rather than merely an anonymous boundary curve.

The reviewed R4 menu consists of exactly E and E', each of u-degree four. Consequently it satisfies H's complete no-vertical-missing-prime hypothesis. Vertical omissions in the ruled open image are not being identified with extra primes of Y or deleted from the argument. A common boundary resolution preserves the resolved u map, and every further blowup does likewise. Thus special vertical fibres and crossings cannot produce an RM root where the total form is holomorphic. A nonnegative order on just one crossing component does not meet that condition. The statement leaves polar-support base points and possible global incidence contradictions untouched.

## Reconstruction of the unresolved-model root budget

RM applies at the stated smooth lone-boundary point. Its nonempty prime set has indices at least k+2. The complete menu {3,2} excludes k>=2; for k=1 it allows only E. The first exceptional has volume order two. Every subsequent exceptional above this point has order at least three, since all original local orders are nonnegative and each blowup adds one. Therefore the actual e=3 valuation, of volume order two, must be the first exceptional. The argument uses this discrepancy fact, not the insufficient assertion v_E(z)=1 alone.

Both outputs are nonconstant on E, so both pencils were indeterminate at its contracted centre. At a lone boundary, an indeterminate output must have a positive pole and a positive leading root: a regular function cannot be indeterminate, and a polar numerator that is a unit makes the map regularly infinity-valued. RM on the same sole E then gives root multiplicities four and six, including residue degree two.

For z^-r H(z,w), finiteness on the first exceptional implies that H has total order at least r. The w^h term then gives r<=h. Its restriction is the degree-r homogeneous initial Taylor part at (1,s), a polynomial of degree at most r. Its actual function-field degree h gives h<=r. This proves the exact pole orders (4,6) without imposing a Laurent ansatz.

The first-exceptional restrictions are polynomials on the affine s-chart. Their cusp relation makes them q(s)^2 and q(s)^3 for a quadratic polynomial q. All coefficients obtained after the blowup are polynomial in s: any original local denominator is a unit with constant nonzero initial value. In particular K0 in v^2-u^3=z^3 K is polynomial, not an arbitrary rational function. Normal index three makes it nonzero. The volume unit restricts to a nonzero constant on this exceptional. The leading differential identity therefore gives -3 q' K0=C q^2. The single zero of q' must be a zero of q, forcing a double root. This polynomiality is essential; allowing poles in K0 would destroy the conclusion. The oracle's general quadratic remainder is (b^2-4c)^2/16, confirming the precise obstruction and detecting split-root mutations.

## Local control and limitations

Direct elimination of z from the finite cusp map gives the stated degree-eight equation in s. Together with the monic quadratic equation for z it proves finiteness; the smooth polynomial source is then the full normalizer in its own fraction field. The irreducibility argument using the primitive polynomial linear in the independent target variable is valid. The e=3 value follows independently from the implicit cusp equation; residue degree two follows from C(s)/C(s^2). These are one prime, not two primes, and the four and six generic endpoints are not independent valuations.

The birational substitution produces constant rational Jacobian 3/4 but leaves the genuine x^-2 pole of the mate on the retained line x=0. Removing that term restores polynomiality and destroys the constant Jacobian. Thus the control realizes the saturated local root, not the actual R4 global source. Its degree eight and missing R4 partner are correctly disclosed.

The surface-specific pencil, exceptional curves, and two-form discrepancy argument do not invert the three-dimensional normalization control.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: the exact root budget on an unresolved original-source model, preserving the complete same-coordinate R4 menu. No producer of such a model with an incompatible root is supplied.

UNNECESSARY DEPENDENCIES: the five-horizontal valuation formula is not needed to prove H; the complete no-vertical-prime menu suffices for its R4 application. The triad explains the selected ruled carrier, not H's validity. The local rational control is a sharpness calibration, not a premise.

NON-CLAIMS: no R4 exclusion, complete hostile R4 realization, arbitrary-source root admission, global polynomial Keller counterexample, or unrestricted JC2 conclusion. No authority file, shared index, commit, or push was changed.

REOPENING CONDITION: a changed normalizer/source identification, omission of a vertical missing prime, a changed same-coordinate degree menu, or a claimed original-polynomial global producer requires fresh review. Blowups of a u-resolved model alone cannot supply the proposed holomorphic-volume entrance.
