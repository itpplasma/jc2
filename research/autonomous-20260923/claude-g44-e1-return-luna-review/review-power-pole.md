# Independent review: last-crossed-edge power-pole filter

23 September 2026. Frozen candidate: `research/connector-20260923/g44-e1-return-obstruction/power-pole-filter.md` at `1d7721c852fe44208190b1d19a6f2a5da842be82`; blob `1af9abe6afd0293d73f234f13831e461caae2c46`. This is a separate derivation, not a revision of the reciprocal-polynomiality argument.

**VERDICT: PASS / INDEPENDENT-PASS-WITH-SCOPE.** The finite-support divisibility lemma and its actual-E1 application are valid on the stated integral Laurent carrier. They independently exclude the same exact G44 cell. The generic statement remains conditional on all its displayed lattice, valuation, and interval hypotheses.

## Reviewed scope

I checked the support-envelope argument, valuation formula, GGV Corollary 7.4 exponent and interval, root-to-E1 residue calculation, and both ends of the divisibility implication. I read the cited GGV v3 Proposition 7.3 and Corollary 7.4 in the local primary PDF at `research/autonomous-20260923/gghv-per-pair-scope-repair-low/sources/1401.1784v3.pdf`. Its corollary gives an `(rho,sigma)`-homogeneous root in `L(l)` with power `q m`; here the actual carrier has `l=1`, `p/q=3/11`, and `(m,n)=(2,3)`, so the power is exactly 22. This is integral Laurent support, not a fractional-X lattice.

## Reconstruction

For the finite-support lemma, at `r=s` the vertex `T=((s+1)D,D)` uniquely has value `D`, while at `r=s+1` it has value zero. If terminal support value `p` is positive, the upper envelope must leave `T`. Every crossing before `s+1` has positive value because `T` still contributes `D(s+1-r)>0`. At the last crossing, both endpoints of the exposed edge are in `M Z^2` by hypothesis; after that crossing the terminal maximizing vertex is one of those endpoints. If the last crossing is at `s+1`, the terminal exposed edge has the same endpoint property and either endpoint has value `p`. Thus `p=i-(s+1)j` is divisible by `M`. If no crossing occurred before the terminal direction, positive `p` itself forces a terminal tie/change, so the terminal-edge case applies. An M-th power in `C[X,X^-1,Y]` has Newton polytope equal to M times the root’s Newton polytope, so its vertices are indeed in `M Z^2`.

For the valuation formula, `nu(X)=-1` and `nu(Z)=s+1` make a monomial `X^i Z^j` have value `-(i-(s+1)j)`. At the maximum weight, factoring out the common power of `X` leaves a nonzero polynomial in the residue `t=res(X^(s+1)Z)`. Transcendence prevents that polynomial from vanishing; all lower-weight terms have strictly larger valuation. Hence `nu(H)=-v_(s+1)(H)` for every finite Laurent H in this carrier.

In G44, before using polynomiality, the upper-face residue calculation gives `r=-b3`. With `Z=Y-rX^-2` on the original E1, `nu(X)=-1`, `nu(Z)=3`, and direct expansion of the pinned source formula gives `res(X^3 Z)=L-b2-2b3 lambda`, which is transcendental. Therefore `nu(H)=-v_3(H)` for the sheared output `H(X,Z)=Pbar(X,Z+rX^-2)`, and since it is the same original P, `nu(H)=-2`; so `v_3(H)=2`.

The shear correction `rX^-2` has `eta=(-1,4)` weight 2, below the weight 4 of Y. It therefore preserves the actual certificate and initial forms at eta. The reviewed entrance has normalized start `(33,11)`, auxiliary start `(9,3)=(3/11)(33,11)`, and integral `L(1)` carrier. Corollary 7.4 consequently gives 22nd powers for every edge in its eligible positive interval. For normals `(1,-r)` with `2<r<3`, the fixed support vertex `(66,22)` has value `22(3-r)>0`; at the terminal `(1,-3)`, the assumed value is `p=2>0`. Along the angular interval from eta `(-1,4)` to `(1,-3)`, support at T stays positive except that T itself has value zero at the terminal; the actual support value there remains positive. Thus each intervening genuine edge lies after the proposition’s first-positive cutoff and before eta. The last-crossed edge lemma applies with `s=2`, `D=M=22`, and yields `22 | 2`, contradiction. For Q the corresponding values are `D=M=33`, `p=3`, giving `33 | 3` only, so the P contradiction is the decisive one.

The power conclusion is applied only at genuine edges in the stated positive interval. The argument does not require an edge exactly at `(1,-3)` or propagation beyond the last positive edge. The reviewer-visible controls in the candidate correctly show why positive terminal poles alone do not contradict the lemma and why a nonintegral root lattice would weaken the divisibility conclusion.

## Audit card

**FIRST BAD BRIDGE:** none found in the exact G44 application.

**CONDITIONAL SUFFIX THAT SURVIVES:** on the exact original-plane common-chart G44 carrier, the returned E1 pole contradicts the reviewed integral power propagation; hence the cell is excluded. The abstract criterion is valid whenever its stated finite-support and same-valuation hypotheses hold.

**NON-CLAIMS:** no arbitrary row-8c admission, no G44 exclusion outside the exact chart contract, and no unrestricted JC2 result. The saved finite-support diagnostics are not proof of the universal lemma and were not used as such.

**REOPENING CONDITION:** for another chart, prove the same integral Laurent carrier, actual source valuation return, upper-envelope starting vertex, and full positive interval before applying the criterion. A fractional-power carrier only yields the correspondingly weakened lattice divisibility.
