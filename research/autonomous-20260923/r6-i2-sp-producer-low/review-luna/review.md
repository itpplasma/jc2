# Independent Luna review — R6 I=2 scalar producer route kill

Date: 2026-09-23.

## Frozen input

- Review base: `b7d1d5363b82d1b59577605de2c49cfb5aa3502d`.
- Frozen patch SHA-256: `b874c4b15b45bf5c588e5beb21d9780fdc7039ff3890b8912c72b58f3eb6bd41`.
- Proof SHA-256: `ca90540eeb06e7a79f251338f9952810d76b6ee07ce74061942814002c136d67`.
- The packet files and all listed source inputs reproduce their frozen hashes at the stated base. The shared checkout has since advanced; I evaluated the packet against the frozen base and exact patch, not the later live PLAN/frontier edits.
- Ran `timeout 120 python3 research/autonomous-20260923/r6-i2-sp-producer-low/check.py`; it passes. I also independently recomputed the curve pair resultant and the six-root partner identities in SymPy, rather than relying on the packet's assertions.

## Verdict

**INDEPENDENT-PASS-WITH-SCOPE** for the route kill: the scalar source ledger and separately realizable local germs do not force `c=1` at `I=2`. The packet does not refute the actual-source SP1/SP3 assertion, prove protected-rigid membership of its curve, or produce a global branched cover or a Keller map. R6 and unrestricted JC2 remain open.

## Reconstructed source-counting obstruction

With `e=Σa_j f_j`, `J=Σ(a_j−1)f_j=e−c`, `c=Σf_j≥1`, and total defect `L≥0`, the reviewed identities give

`mu−1=e+I J−L`, hence at `I=2`, `mu=1+3e−2c−L<3e`.

For a finite target point with `b_y` analytic branches, `n_y=mu−b_y e−Δ_y`, with nonnegative branch defects. Therefore `b_y≥3` gives `n_y<0`, excluding three or more branches. At a point with two smooth branches, `Δ_y=0`, so `n_y=1+e−2c−L≥0`; unlike the `I=1` squeeze, this does not imply `c=1`. If the multiplicity-three branch shares a point with another branch, or both multiplicity-two branches meet at one point, their total multiplicity contribution is two and direct substitution gives `n_y=1−e−(L−L_y)<0`. If one multiplicity-two branch meets a smooth branch, substitution gives `n_y=1−c−(L−L_other)`, so that specific incidence forces `c=1`, `L_other=0`, and `n_y=0`. The latter does not imply smoothness over every other singular point.

The proposed ledger point is internally consistent: two missing primes `(a,f)=(2,1)` give `e=4,c=2,J=2`; with `I=2,L=0`, `mu=9` and retained degree `d=mu−e=5`. Two isolated cusp points have `b=1, Δ=2, n_y=3`; every smooth node has `b=2, Δ=0, n_y=1`; a generic smooth point has `n_y=5`. The Euler identity reads `8=4+2·2`. Thus neither nonnegative source counts nor residue integrality reduces this data to one prime.

The local models are compatible as separate local realizations of these labels. The cubic map `(u,z)↦(u,z³−3uz)` is finite because `z` satisfies a monic cubic; its critical curve maps to `(z²,−2z³)`, an ordinary cusp, and its cusp fibre is one point. Two cubic germs account for the two missing index-two primes while three retained singleton sheets give the cusp count three. At a node, four degree-two Kummer germs, two over each branch, and one retained singleton give node count one and meridian type `2²1⁵`. These local constructions do not glue a global cover.

## Exact (4,6) curve calibration

For `p=t⁴−2t²`, `q=t⁶−3t⁴+3t²+t³−3t`, the derivative gcd is `t²−1`. At `t=−1,1` the image points are `(-1,3),(-1,-1)` and the determinants of the second and third derivative vectors are `−480,288`, respectively, so both germs are ordinary cusps. The degree of `q²−p³` is 9. Independently factoring the resultant in `z` of the two divided differences gives

`−(t−1)²(t+1)²(t²−3)(2t⁶−6t⁴+2t³+6t²−6t−1)`.

The degree-six factor is squarefree and coprime to `t²−1` and `t²−3`. On its roots the unique second parameter is `z=−(t⁵−2t³+t−1)/(t⁴−2t²+t+1)`; exact remainders verify `z²+t²=2`, `z≠t`, and nonzero tangent determinant. The six parameters therefore pair into three transverse nodes. The remaining off-diagonal pair `t=±√3` is another transverse node (tangent determinant `96√3`). The normalization map is birational since the divided-difference resultant is not identically zero. This confirms two cusps and four nodes, and intrinsic excess `I=2` from the two multiplicity-two cusps. It is an exact special-(4,6) curve calibration, not evidence that the curve belongs to the protected-rigid class or that its local covers have compatible global monodromy.

## Transfer boundary and next input

The closest positive control is the reviewed `I=1` source-counting producer: at `I=1`, its bound `mu≤2e` together with a two-smooth-branch point forces equality and `c=1`; substituting `I=2` changes the bound to `mu<3e` and leaves the explicit `c=2` face above. This packet correctly retires only the attempted extension of that scalar squeeze, including the proposed individual-germ and chart-tail add-ons. It does not show that a complete degree-nine cover with this branch data exists. Global monodromy, completeness of the target branch locus, compatibility across cusps and nodes, the protected-rigid end condition, and realization by an actual Keller source are all still missing. The next useful test is a same-frame global cover or ball-level obstruction that excludes this exact `c=2` relaxation (or forces the cusp/smooth-branch incidence); re-enumerating the scalar ledger adds no evidence.

The three-dimensional normalization control has a surface nonproper locus and no plane-branch ledger or intrinsic `I` of this form. Nothing here transfers to it or asserts dimension-free invertibility.
