# Luna Max review: affine-boundary discrepancy row

Reviewer: Luna Max, 20 September 2026. Frozen base:
11d0fefc21bbb6a12d7082d57b8219d025bd3732.

Reviewed packet hashes:

- packet:
  3e7ff3e9fdfe5e5e70b2a272242de956161aba39f0d62abf4a2896b54747e8fb
- F_m controls:
  099af1d4f2b31a6527ba7ed96af670b55a651935a19d8a26aedffb1603902eaa
- G_N mutation:
  30ca0e6af18594a42002869503b30adadbabf363652c44725a5e546c2c34032b
- affine/infinity controls:
  ae3f50519b1816a04638d19dd1eb7e7db508807e9bb0552b656c133fa28546de
- centre control:
  b6128db55e594192a0575e71a781df5d5d15a8718325d9131eaf3626527b2bb1

## Verdict

**PASS WITH SCOPE.** The codimension-one different calculation and its
affine target specialization are correct in characteristic zero. For a finite
normal map `pi:Y -> A^2_{P,Q}` and a divisor `Z` over an affine target curve
`h`,

    v_Z(pi^*(dP wedge dQ)) = e_Z-1,
    v_Z(J) + v_Z(dx wedge dy) = e_Z-1,

and for a Keller pair `v_Z(dx wedge dy)=e_Z-1`. On a common smooth source
resolution this gives, for every missing divisor,

    k_Z - 3a_Z = e_Z-1,
    A_Z := k_Z+1-a_Z = 2a_Z+e_Z >= 3,
    k_Z == e_Z-1 (mod 3).

The centre-localization statement `p_Z in L_s` and `G(p_Z)=0` for the common
top form `P_top=alpha G^r`, `Q_top=beta G^s` is also correct under the packet's
minimal-source hypotheses. The packet's negative conclusion is important:
the R25 infinity-row parity argument does not transfer to an affine target
row, so no new lower bound `a_Z >= e_Z+c` follows here.

## Independent proof of the row

At the generic point of `h`, let `s` be a reduced target parameter and `u` a
separating residue parameter. In the target DVR, `ds wedge du` is a basis of
the rank-two differential module. In the source DVR write

    s = unit * t^e.

The same `u` remains separating after the finite separable residue extension.
Thus `dt wedge du` is a basis upstairs and direct differentiation gives

    ds wedge du = unit * e * t^(e-1) (dt wedge du) + higher t-order terms.

Characteristic zero makes `e` a unit, so the order is exactly `e-1`.
Since `dP wedge dQ` is a global generator of the target affine canonical
module, its target order along every affine `h` is zero. Pullback and
`F^*(dP wedge dQ)=J dx wedge dy` give the displayed identities.

On a smooth common source resolution,
`ord_Z(dx wedge dy)=k_Z-3a_Z`, which yields the affine row. The log-discrepancy
identity follows by substitution. The controls exercise both `v_Z(J)>0`
non-Keller examples and the failure of the affine row over the target line at
infinity, so the affineness hypothesis is not cosmetic.

For a missing divisor, nonnegativity on the finite normalization gives
`v_Z(P),v_Z(Q)>=0`. Its source centre cannot lie in the affine plane or at the
generic point of `L_s`, hence it is a closed point of `L_s`; the valuation of
the line equation is `a_Z>=1`. If that point did not lie on `G=0`, the leading
form of `P` would be a unit there and

    v_Z(P) = -deg(P) a_Z < 0,

contradiction. This proves the centre localization. The common-resolution
divisor representing the codimension-one valuation is the strict transform
of the codimension-one point of the normal finite model; normality makes the
map an isomorphism near its generic point.

## Scope and first unsupported downstream step

The row proof does not review or promote the separate R25 assertion
`k_Z>=a_Z`; that remains AUTHOR-PROOF. The statement that the affine row gives
no R25-style lower bound is conditional on that elementary comparison only,
and its conclusion is negative even if the comparison is granted. The `E2`
sum in Corollary D is also consumed only with its recorded scope. Jelonek and
Chau remain imported theorem-level inputs for the affine nonproperness and
degree decorations.

The first unsupported downstream implication is exactly the one identified by
the packet: turn the decorated rows into a source-degree lower bound or a
contradiction. The new row removes `k_Z` as an independent coordinate and
forces log discrepancy at least three, but it excludes no `mu`, degree sector,
or RNS survivor by itself.

## Controls

All four exact controls exit zero:

    python3 research/unblock-round-20260920/packets/P-INV-C-algebra-1-fm.py
    python3 research/unblock-round-20260920/packets/P-INV-C-algebra-1-mutation.py
    python3 research/unblock-round-20260920/packets/P-INV-C-algebra-1-controls.py
    python3 research/unblock-round-20260920/packets/P-INV-C-algebra-1-centre.py

They are consistency checks and do not instantiate a genuine nontrivial Keller
counterexample; the only Keller control has no missing divisor.

Promotion: **INDEPENDENT-PASS-WITH-SCOPE** for
`UNBLOCK_20260920_AFFINE_BOUNDARY_DISCREPANCY_ROW`. No R25 degree-budget
closure or JC2 conclusion follows.
