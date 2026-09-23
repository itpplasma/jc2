# Independent review: cusp adapter on the exact (K) carrier

## Frozen inputs

- Base commit: `bc53d25a53e74044bc08d20f01c3c95213b8e0ed` (verified as `HEAD`).
- Untracked binary patch SHA-256: `e2577dabd8da59f49587260a2c641bf5fabbcd22a1ac0989ab228dade1b0b523` (verified).
- Candidate `proof.md` SHA-256: `c530260fbe9f1bbfbb18d7587273899054ca88e45d7bcffc47fe3506a5b4dff4`.
- Exact (K) contract and Proposition D: `research/coord-20260922/bn3-adm-step-e-embedded-a1-fibre/proof.md`, §§1, 3.
- Formal cusp theorem and its Luna review: `research/coord-20260922/bp1-r8c-adm-boundary-mmp-cuspidal/{proof.md,review-luna-max/review.md}`.

## Verdict

**PASS-WITH-SCOPE.** The source adapter and local contradiction are valid on an actual original-plane Keller source carrying the stated smooth (K) leaf and a cuspidal cubic restriction. No invalid bridge occurs within that scope.

The result excludes that cuspidal (K)+Keller configuration. It does not produce such a leaf from arbitrary row-8c data, settle the smooth or nodal alternatives, prove S4, or close row 8c or JC2.

## Reconstruction of actual-source applicability

The exact (K) contract has a smooth SNC completion of the original `A^2`, a `(-1)` leaf `M` with sole neighbour `E`, `ord_M(dx∧dy)=2`, `a(E)=2`, `v_M(P),v_M(Q)≥0`, and `v_E(P,Q)=(-2,-3)`; S5 supplies `dP∧dQ=κ dx∧dy` with `κ≠0`. The argument uses the smooth completion, the order-two volume coefficient, M-regularity, and S5. The other listed K data are compatible boundary data and are not needed in the local contradiction.

By Proposition D, after contracting `M` to the point on `E`, the restriction to `M°=M∖E ≅ A^1` is a polynomial map `w↦(a(w),b(w))`, with `deg a≤2` and `deg b≤3`. In the cuspidal-cubic case it is primitive/birational onto its image and has the form, after affine changes, `(w^2,w^3)`; this is not a multiple cover.

The cusp has a finite preimage `w_0` in `M°`. Indeed, Proposition D's map is finite onto its affine image: for any nonconstant coordinate polynomial, `w` is integral over the ring it generates. It is birational in the cusp case, so it is the normalization map and covers the affine cusp point. Thus the preimage cannot be only the omitted point `M∩E` (the parameter value at infinity).

At the normalization point over a unibranch cusp, the differential of the normalization map vanishes; otherwise the image branch would be smooth there. Hence `a'(w_0)=b'(w_0)=0`. Put `z=w-w_0`. The degree-≤2 coordinate must have a nonzero quadratic coefficient: otherwise its zero linear term makes it constant, so the image lies in a line. The degree bounds and zero derivatives therefore give coordinates

```text
a = a_0 + A z^2,
b = b_0 + B z^2 + C z^3,
```

with `A≠0`. Also `C≠0`: if `C=0`, both coordinates depend only on `z^2`, so the map is nonprimitive (and its image is not a cubic cusp). Subtracting constants, scaling the first coordinate, subtracting `(B/A)` times it from the second, and scaling the second yields exactly `(z^2,z^3)`. This verifies the parametrization normalization at a finite cusp point and rules out both a cusp-at-infinity and nonprimitive-cover gap.

Let `q` denote this point of `M°` (distinct from the contraction point used in Proposition D). Because `q` lies on no boundary curve except `M`, and `v_M(P),v_M(Q)≥0`, neither original polynomial has a pole at `q`. On the smooth surface, absence of a polar divisor through `q` implies regularity in `O_{S,q}`, hence in its completion `C[[t,z]]`. The target affine changes preserve this regularity.

The source form `dx∧dy` has no zero or pole on the original `A^2`, so its divisor on the completion is boundary-supported. Near `q`, only `M` occurs in that divisor, with coefficient exactly two. In smooth local parameters with `M={t=0}`,

```text
dx∧dy = t^2 h(t,z) dt∧dz,    h(0,0) ≠ 0.
```

For the normalized outputs `U,V`, the affine target change has determinant `λ≠0`, and S5 gives
`dU∧dV = λκ dx∧dy`. Therefore their formal Jacobian is `t^2` times a unit. The reviewed all-orders cusp theorem applies to these regular formal outputs with restrictions `U(0,z)=z^2`, `V(0,z)=z^3`; it says the coefficient `(J(U,V)/t^2)(0,0)` must vanish. The unit calculation says it is nonzero. This is a contradiction.

## Controls and limits

- The exact bn3 cusp control `c7` fails S5 and has `v_M(J)=4`; it is not a Keller counterexample to this pure order-two argument.
- The reviewed formal Keller non-stub control on an original-plane completion has an immersed nodal restriction `(c^2,c^3+ηc)`, not the cusp `(z^2,z^3)`. It supplies neither a global constant-Jacobian polynomial pair nor the cusp hypothesis, so it does not falsify this result; the nodal case remains outside scope.
- The smooth finite-free three-dimensional normalization control has no plane boundary chart of this kind. The reviewed step here depends on the original plane's smooth surface completion and the specific order-two divisor at the finite cusp point; it makes no dimension-free inference.

## Required verdict fields

- **REVIEWED SCOPE:** The actual-source adapter from the exact (K)+S5 carrier's cuspidal cubic restriction to the smooth local formal hypotheses, and the resulting local contradiction.
- **FIRST BAD BRIDGE:** None within this scope.
- **REPLACEMENT ARGUMENT:** None needed.
- **CONDITIONAL SUFFIX THAT SURVIVES:** Every actual source satisfying the stated K data and cuspidal restriction is excluded. The formal cusp lemma remains valid at any other smooth source point with its precise hypotheses.
- **UNNECESSARY DEPENDENCIES:** Theorem A, the finite-normalizer sheet argument, Proposition D's conclusions about S4, and computation are not used in the local contradiction once the actual K leaf and cusp restriction are given. Proposition D is used only to verify the degree-bounded, primitive cusp parametrization for its carrier.
- **NON-CLAIMS:** No universal row-8c source admission, smooth/nodal exclusion, nodal S4 conclusion, or unrestricted JC2 proof.
- **REOPENING CONDITION:** A proposed counterexample to this adapter must violate one of the verified local inputs: regular outputs, the finite primitive cusp parametrization, a unique order-two volume divisor at that point, or S5.
