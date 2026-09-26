# Independent review: UFC branchwise contact-to-ramification

**VERDICT: PASS WITH SCOPE.** The branch-labelled divisor identity and its contact split follow from the stated complete relative-canonical divisor identity, adjunction on the selected multiplicity-one affine component, and the complete fibre equation. No bound on the residual or on other components follows.

## Freeze and provenance

The declared base commit `8c323cc2c1ef730da32a274d1510796bc0b1d03d` exists. It is an ancestor snapshot, not the current shared HEAD (`6cdccdc2611b20551593bf18bbd636d129f2737c`). All 18 listed input files, the result, and candidate patch match their SHA256 values in `freeze.json`, except that the current working-tree `docs/proof-graph.yaml` has since changed. Its blob at the pinned base hashes to the frozen value `3d4e4b2b2550302501c930b8e19828446e81c22de0ddeec9bb5decd223cf6a21`; the mathematical audit uses that pinned input. The frozen result hash is `23f4af889cd6c5c2278fcbb9054b719bff9d747755f4b0e38341e80f4924b35d`, and the candidate patch hash is `276aadc014542e3e2a37c1393c56eb949b7c6db73c83390345883f1fcf226de5`.

## Reconstruction and checks

Fix the stated source and selector `A`. At a normalized branch `b` of `D0` over `p`, the pullback of the complete fibre equation has order `e_b`. Additivity of orders gives

`e_b = Σ_A' iota_b(A') + Σ_V m_V iota_b(V)`.

The local intersection multiplicity of the `D0` branch with `A` is `iota_b(A)`; therefore (C-A) is exactly this equality rearranged. It keeps each normalization branch separate. If the branch is vertical-only, all affine terms vanish and the full contact remains in the vertical sum. At a point shared with a vertical component, both local orders are present.

For the divisor identity, adjunction gives `ω_X|A = ω_A(-A|A)`. Since `F_p|A=0` and `m_A=1`, `A|A = -Σ_{C≠A}m_C(C·A)`. The base canonical factor in `ω_{X/P}` is trivial on a component contracted to `p`. Consequently the restricted relative canonical line identifies with `ω_A(Σ_{C≠A}m_C(C∩A))`. On the dense affine part, the relative differential is `d(Q|A)`; equality there identifies the rational sections globally. Thus `ord_z(η|A)=rho_A(z)+Σ_{C≠A}m_C I_z(C,A)`. Subtracting this correction from the full divisor coefficients gives (BTR), including the negative intersections with other affine fibre components and the net `(c_V-m_V)I_z(V,A)` when isolating a vertical component at `A∩V`.

Summing (BTR) over the selected branch incidences gives (BTR-b), using (C-A). At finite values `rho=e^Q_z-1`; at a pole of order `n_z`, `rho=-(n_z+1)`. Moving these negative pole orders to the other side gives exactly (BTR-b-fin), with a positive `n_z+1` correction. Thus the finite-Q conversion neither loses horizontal poles nor counts them as finite ramification.

The vertical companion equation (VS-V) is (VS) for `V` with the `D0` intersections expanded branchwise. The fibre relation (FR-V) is `F_p·V=0` with all affine and vertical components and their multiplicities retained. These equations preserve vertical-only branches and all `A∩V` incidence data; they do not solve for or bound `c_V`.

For component consistency, `Q|A` is nonconstant and has nonzero differential on its affine locus, by `dP∧dQ=dx∧dy`. Its finite ramification is therefore supported at the boundary of the normalization. At infinity, a pole of order `n` contributes `n-1` to RH total ramification, while its signed differential order is `-(n+1)`; the difference is `2` per pole. Equivalently, the positive correction `Σ(n+1)` in the signed-order ledger is `degree(q_A)+r_A`. This agrees with (RH-p), including distinct poles and all finite boundary ramification, also away from `D0`.

## First bad bridge, scope, and surviving suffix

**FIRST BAD BRIDGE: none in the stated branchwise identities.** The input `LC` is a substantive source premise; conditional on the asserted complete divisor formula on the resolved source, every subsequent restriction, intersection, and pole conversion is valid with the stated normalizations.

The valid suffix is the fixed-selector identity (BTR-b-fin), the full vertical component/fibre equations, and the componentwise RH consistency check. The selected component receives only the contact `iota_b(A)` from a `D0` branch. Contact on other affine components and vertical-only contact remains visible in (C) and the vertical equations, not transferred to this component. The complete residual `Gamma_A` remains uncontrolled. The selector is fixed for the claim; no estimate uniform in sources, selectors, or fibre components is established. In particular, there is no source-uniform bound, sign exclusion, or JC2 conclusion.

**UNNECESSARY DEPENDENCIES:** none within the displayed adapter beyond the complete divisor identity, multiplicity one, resolved branch intersections, and the Keller nonvanishing for the component RH check. Earlier RH and vertical packages supply useful context but do not strengthen the branchwise equality.

**NON-CLAIMS:** no bound or sign for `Gamma_A`, `k_D0`, or `c_V`; no control of other affine components; no transfer of vertical-only branches to affine ramification; no source-uniform result and no JC2 conclusion.

**REOPENING CONDITION:** a source-level argument controlling the complete residual `Gamma_A` and accounting for contacts on every other affine and vertical component, for a fixed selector on an actual polynomial Keller source. Any broader conclusion additionally needs a uniform selector/component estimate.
