# Fresh independent review: split-face fibre winding obstruction

24 September 2026. **PASS-WITH-SCOPE (`INDEPENDENT-PASS-WITH-SCOPE`).**

## Frozen inputs and provenance

Reviewed base: `ef77dcf055aff0aba66da8d315bf4ddb1cf5f5a6`.
Candidate SHA-256: `529a3db2b1b302c046426e1cb377a4f84ae9e60f433c924f1e581ad385f005e6`.
Candidate patch SHA-256: `7c8a78e71fb94c24a7490693cbfc0be0ab5cd9d7504d9e541b3191cc082fb500`.
Both hashes and all seven dependency hashes in `freeze.json` match. The base is the current checkout HEAD. The frozen author and dependency files were not changed.

## Reviewed claim

Under the exact source and geometric hypotheses stated in the candidate, the two distinct nodal image components have common weighted initial equation
`Y^2 - lambda^2 X^3`. Their component fibres have cross-component winding at most five, while the chosen generic common weighted loop has winding six around each. Winding in the complete target complement is conjugacy invariant. Therefore neither component fibre is conjugate to that weighted loop, and no oriented annulus or based connector identifies them. This retires only the specified direct loop-identification route.

**First bad bridge:** none within that conditional claim. It does not establish that an actual source has the split face, two distinct nodal components, or the complete same-coordinate projection hypothesis. It leaves Q54 fibre placement unlocated and does not infer inequality of restricted monodromy actions from inequality of loop classes.

## Independent reconstruction

The split application gives, in the same output coordinates and at either root,
`X_i(w)=w^2+a_iw+b_i` and `Y_i(w)=epsilon_i lambda w^3+c_iw^2+d_iw+e_i`, with `epsilon_i=±1`. This uses the full regular restrictions: the leading coefficients come from the face, and lower Laurent layers have lower parameter degree. The additional projection hypothesis in Section 3 is needed to produce the index-three, residue-one prime at the second root; the application explicitly proves the same exact-index argument at the first root. Thus the split producer supplies the required numerical data, conditional on its stated source premises.

After shifting each parameter, write `X=v^2+B`, `Y=L v^3+C v^2+Dv+E`, where `L=epsilon_i lambda`. With `Z=Y-C(X-B)-E`, elimination gives

`g_i=Z^2-(X-B)(L(X-B)+D)^2`.

The parametrization satisfies this equation, and its function field is recovered generically by `v=Z/(L(X-B)+D)`; the denominator is not the zero polynomial since `L != 0`. Equivalently, the monic quadratic in `Y` is irreducible because its discriminant has the nonsquare factor `X-B`. Hence this is the reduced irreducible image equation. Its only weight-six part for weights `(2,3)` is `Y^2-lambda^2 X^3`; all other terms have weight at most five.

For distinct components `C_i,C_j`, `g_j(X_i(w),Y_i(w))` is nonzero: otherwise irreducibility would give the same image curve. Its possible degree-six coefficient is exactly the difference of the two leading weighted terms and cancels. Thus its degree is at most five (with degree zero allowed). This argument requires no assumption that target intersections are isolated.

On a large parameter circle avoiding its finite zeros, a sufficiently thin parallel section of `C_i` has linking with `C_j` equal to the argument-principle winding of `g_j(X_i(w),Y_i(w))`, hence at most five. The component-fibre marking in the reviewed nodal transport proof has longitudinal degree one and differs from that section only by a meridional framing on the `C_i` torus. Such a meridian has zero winding about the other component. Therefore the same cross-component coordinate for `h_i` is at most five. This imports precisely the reviewed component-knot marking, not a full-link or Q54 marking.

For the loop `eta=(R^2 e^{2i theta}, A R^3 e^{3i theta})`, the leading term in each `g_i(eta)` is `(A^2-lambda^2)R^6e^{6i theta}`. Taking `A` outside the finite exceptional set, including zeros of every other component's nonzero weighted initial form, and then taking `R` sufficiently large makes eta avoid the complete divisor and gives winding six around both `C_i`. Winding under each reduced component equation is a homomorphism of the complete complement's fundamental group, so it is invariant under conjugation. The values `<=5` and `6` prove the claimed obstruction. An annulus between oriented loops would give free homotopy and hence conjugacy; a based connector cannot change these winding values.

## Scope and surviving open adapter

The distinction is an ordinary fundamental-group distinction in the complete complement. It does not show that the two loops act differently after restricting monodromy to a selected cluster: a representation can kill a loop difference with nonzero linking, and eta is not shown to preserve that cluster. The candidate correctly requires a separate cluster-preservation and pointwise-action argument for any monodromy transfer. The Q54 cable witness likewise does not locate its fibre in this actual complement. Q54 placement and row 8c remain OPEN.

The reviewed split source supplies common leading terms, while distinctness and nodality of the two image components and the complete same-coordinate projection bound remain explicit hypotheses of this conditional adapter. No synthetic carrier or unrestricted JC2 conclusion is obtained.
