# Independent proof audit: distinct cubic admission

VERDICT: PASS

REVIEWED SCOPE: The reduced-image and infinity-contact theorems for the stated
normalized cubic maps, plus their conditional adapter from the exact archived
split-chart and complete same-output projection hypotheses. The campaign
checkout is `d46fc18d652f2a6f57e1b1d9c25c9ca5264896fa`; its tracked patch is
empty (SHA-256 `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855`).

FIRST BAD BRIDGE: None within that scope. The implication from an arbitrary
literal source to the exact chart/projection hypotheses and
`beta_0 != beta_1` remains unproved; the candidate correctly marks this as its
first source-admission gap.

EVIDENCE: Set `z=X-beta`, `W=Y-cz-epsilon`. The image equation is
`W^2=z(Lz+d)^2`. Here `v^2=z` makes `v` integral over the image ring, while
`v=W/(Lz+d)` in its fraction field. Thus `A1_v` is its finite birational
normalization, including at singular points. If two reduced images are equal,
uniqueness of normalization identifies their parameters by `v -> av+b`.
Comparing the first coordinates forces `a=+/-1`, `b=0`, and equal `beta`;
comparing the second gives equal `c,epsilon` and
`(L_1,d_1)=sigma(L_0,d_0)`. This is equivalent to equality of the five
signature entries. The converse follows by that sign reparametrization.

The parametrization is two-to-one only at the node when `d != 0`: its two
parameters are `+/-r`, `r^2=-d/L`, and their tangent slopes are `c+Lr` and
`c-Lr`. When `d=0`, `v=0` is the ordinary cusp `(z,W)=(v^2,Lv^3)`; elsewhere
the map is immersive and injective. These fibers do not alter normalization
uniqueness. The projective normalization has only `t=0` over infinity and is
smooth there, with local coordinates `xi ~ t/L`, `eta ~ t^3/L`.

For distinct images `H(v)=g_1(phi_0(v))` is nonzero. Composing the cubic
homogeneous equation with the degree-three normalization gives
`g_1^h(phi_0([s:t]))=t^9 H(s/t)`. Smoothness of the first curve at infinity
therefore gives `m=9-deg(H)`. Direct coefficient comparison in `H` yields
successively `ell_0-ell_1`, `2L_0(c_0-c_1)`,
`2ell(alpha_0-alpha_1)`, and `2L_0(zeta_0-zeta_1)` as the first possible
nonzero leading coefficients. If these four entries agree, subtraction of
the image equations gives
`g_1-g_0=ell Delta(Astar X+Kstar)`. For `Astar != 0`, `H` has degree two
and `m=7`; for `Astar=0`, `Kstar=Delta^2/16 != 0`, `H` is a nonzero constant
and `m=9`. Hence among distinct images `m>=7` is exactly equality of the
first four entries. Equality of the fifth entry makes all signatures equal,
so the images coincide and no distinct-branch contact is defined. I did not
rerun the checker; its finite controls are corroboration, not the proof.

For the source adapter, the archived theorem at `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`
uses the exact common chart, pole pair `(2,3)`, actual distinct primes, full
nonzero constant-J identity, and complete same-output condition
`n_P(W)>=2`. Regularity at its two actual exceptional primes gives
`C=hR`, `D=h^2S`, `E=hU`; the successive negative Jacobian coefficients
then give the shared coefficient identities. Restricting to those same
primes yields common `ell,c,alpha,zeta` in the original target frame. This
matches the archive's independently reviewed conditional result. It leaves
`beta_0 != beta_1` as an extra condition. When the betas agree, the two
distinct primes lie over the same reduced image; their separate `e=3,f=1`
contributions are not a contradiction by themselves.

Freeze and source provenance: the author packet records base
`ae342cd1c6d02eea13f75dfa98ca61000ad1a6f3` and archive commit
`c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`. SHA-256 values are: packet
`freeze.json` `b6ab3f7de2b43a7ca2072ac83ad0fe3328e1aa9be61576f8e13647c1d9977cc2`,
`result.md` `a8f1a33a9b78b0eef79325af5f9698e56840df5947ad9536563024ceb4c350d4`,
`candidate.patch` `6cd774ee2e8ce43fab371420f1d33d5f7406843c3765212310bebabbc5fdd648`,
`check.py` `73899a8a6916c388620380ead9204b73f1f836e1ff2105984fdefa2dca27b164`,
`check-results.json` `1c7b3a5e38cafe5fecee9bb86d6fa6b608b0455e6b1e15d5ab469462ad6ae529`,
and `source-manifest.json` `fca557d066f71d9e6ff20fe9f5c1036c76b70919f069c535e340a34131750be8`.
The manifest's archived theorem and review hashes match the cited commit:
`5ca58161e61e19c202aecbb45cd9cec80c3d35fe31474d79a9e53c8d9d2387a2` and
`eaa7eabd333ec6f9604b68c1203067eaab3d246dd41485db22bd2811896dae94`.
Other manifest source hashes are geometry-scope distinct-image
`6240e968ff0a77776d84c580f55794045adf10ebab35382fb1c961a5304e03f3`,
literal-admission `af27e499d8a415dad74b20ca870629b6d2998ff07360415790a08764d50e43ea`,
mathematical-contract `9f8763521fc9b63e69872a41cae1b9d6d173d558d346fc1b86c6afcb14fb9fe5`,
rules `812e3234086823cfa84d1fa51ab69cf58f2d1e06e36894da446d0f8ca6eebeee`,
and proof-graph `8590b21b215bb89b45385a1c713203ae81ea3ab2ee34ab8effe9c72451316881`.
The rules and proof-graph entries are context hashes and differ from this
review checkout; they are not mathematical premises. The cited archived
theorem/review inputs match exactly.

REPLACEMENT ARGUMENT: None required.

CONDITIONAL SUFFIX THAT SURVIVES: The complete five-entry image signature
criterion and contact classification; and, under the archived chart,
actual-prime, pole, Jacobian, and projection hypotheses, the shared first
four invariants for the two actual images.

UNNECESSARY DEPENDENCIES: The finite checker outputs are not needed for the
written proof. Later topology, full-divisor, RH/norm, and source-generation
consumers are not premises here.

NON-CLAIMS: No universal distinct-image admission, no exclusion of coincident
images, no full-literal theorem or historical central-gate transfer, no
`o=1` or `e_j|k_j`, and no source construction, source exclusion, complete
missing-prime image list, or topology/generation conclusion.

REOPENING CONDITION: To use this consumer for arbitrary literal sources,
prove that every source in the claimed class supplies the exact common chart,
complete projection hypothesis, actual normalizations and common-frame
identities, then prove `beta_0 != beta_1` or close the coincident-image
complement with a separate consumer. Coordinate changes or target-curve
perturbations do not supply that source theorem. The synthesis path keeps
distinct-image m7/m9 separate from the full literal and historical gates.
