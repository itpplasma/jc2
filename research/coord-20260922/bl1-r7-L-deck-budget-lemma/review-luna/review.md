# Independent Luna review: Theorem L and Lemma D

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** for the all-degree exclusion stated below. |
| Frozen proof | Source commit `123b8214`; `proof.md` SHA256 `3b7c09cbeeb65ff27a58dd0264e43948a974911f34f062ae4d72d558aaf0a378` (matches the supplied digest). |
| Claim | No Keller map `C^2 -> C^2` of degree `mu >= 2` has the (L) pair as its complete ramified nonproper support, up to affine equivalence; arbitrary additional unramified nonproper components are permitted. |
| First invalid bridge | None found in the decisive chain. The all-degree conclusion is algebraic after the based presentation and reviewed plane source budget are in place; finite censuses are corroboration only. |
| Inputs | Theorem A's missing-boundary structure and the finite-cover/source budget, the complement-monodromy factorization, classical Zariski–van Kampen, and the reviewed (L) normal form. |
| Outside scope | Nodal III*, (V), other shared-end supports, or three or more ramified components. This is not an unrestricted JC2 proof. |

## Presentation reconstruction

For the representative `a=2`, the quotient by `tau(x,y)=(x,-y)` has three graph branches `L0: Y=0`, `Gf: Y=x^3`, and `Gg: Y=(x+1)^2(x-2)`. Let `e,f,g` be their based meridians. The double-cover parity sends `e` to the nontrivial element of `Z/2`; away from `L0` it is the ordinary unramified double cover. Filling `L0` upstairs kills its lifted meridian `e^2`, so the upstairs group is the index-two kernel after imposing `e^2=1`. Reidemeister–Schreier with transversal `{1,e}` gives `a0=f`, `a1=efe`, `b0=g`, `b1=ege`; these four elements generate the upstairs group.

At `x=2`, `Gg` crosses `L0`. In the chosen based system the path to that local crossing transports the `L0` meridian to `f e f^-1`, while the `Gg` meridian is `g`. Thus the local transverse-crossing commutator is `[g,f e f^-1]=1`. Equivalently, `h=f^-1gf` commutes with `e`; rewriting `ehe=h` in the Schreier generators gives

`a0^-1 b0 a0 = a1^-1 b1 a1`.

This is the decisive relation `R_T`. Its based prefix matters: replacing it by `[g,e]=1` would discard the transport along the stem. The source packet's braid words encode that prefix, and the independent upstairs presentation in Opus's review reconstructs the same needed conjugator relation without the quotient/RS route.

At `x=-1`, the quotient branches `Gg` and `L0` have tangency order two, giving `(ge)^2=(eg)^2`. With `e^2=1`, this is equivalent to `[g,ege]=1`. The based prefix conjugates this pair simultaneously by `e f^-1`; upstairs its image is a simultaneous conjugate (possibly with `b0,b1` exchanged) of `(b0,b1)`. Therefore the source's disjoint-support condition at the actual transverse node of `D` is exactly `supp(b0) intersect supp(b1)=empty`. At `x=0`, the local cusp pair lifts, up to simultaneous conjugacy and order, to `(f,efe)=(a0,a1)`. These are the only local identifications used by the proof. The mutual-node words and their numerical census do not enter Lemma D.

## Lemma D

Let `F0=Fix(a0) intersect Fix(a1)` and `T_i=supp(b_i)`, with `T0 intersect T1=empty`. If `q` lies in `F0 intersect T0`, then `b1(q)=q`; evaluating `R_T` at `q` gives
`a0^-1 b0 a0(q)=a1^-1 b1 a1(q)=q`. Since `a0(q)=q`, this implies `b0(q)=q`, contrary to `q in T0`. The symmetric argument excludes `F0 intersect T1`. Thus both `b0,b1` fix every point of `F0`. All four Schreier generators fix `F0`; transitivity and `mu>=2` force `F0` empty. This proves the cusp subgroup has no fixed sheet. It needs neither deck-stability of an individual action nor any finite-degree census.

## Source budget and the extra components

Stratifying the target by all nonproper image curves and their special points, and integrating the number of original-source points in each fibre against compactly supported Euler characteristic, gives the stated pointwise ledger. At a special point `w`, write `m_w=mu-#F^{-1}(w)` and `m_K` for the generic deficit on each image branch. The correction is `E_w=m_w-sum_K m_K`. Theorem A's pairwise-disjoint, unibranch missing curves imply `E_w>=0`: each boundary point over `w` belongs to one source missing germ over one target branch; along every other incident target branch, the nearby sheets from that local orbit remain in the original plane. Unibranch points give the same inequality directly. This is the needed source-specific input; Euler characteristic alone would not make the corrections nonnegative.

If there are extra unramified nonproper image components, their generic meridians act trivially, so the covering action factors through the complement of the ramified pair. Their generic deficits are zero. They remain in the full target stratification, and the same Theorem A argument keeps their special-point corrections nonnegative, including where they meet `C` or `D`. Hence the ledger still gives `mu-1 >= m_p + m_D` at the cusp `p` and a generic point of `D` (indeed the `m_D` term is unnecessary once `m_p=mu`). Theorem A also applies to the actual finite normalizer here, whose missing components are disjoint unibranch `A^1` curves.

An original source point over `p` is an etale point of the finite normalization, hence supplies a fixed sheet for the local cusp group. Lemma D says no such sheet exists, so `m_p=mu`. Then the nonnegative budget would imply `mu-1>=mu`, already impossible. Since `D` is ramified, the author's stronger `mu-1>=mu+m_D` contradiction also follows. This use of the budget retains all exceptional points and all unramified image components.

## Evidence boundaries and controls

The GAP profiles through finite index, the degree-13 statistics, and the independent-presentation replays corroborate the chosen words and the group lemma on listed actions; none establishes the theorem for arbitrary degree. The all-degree proof is the direct fixed-set argument plus the source budget, not an extrapolation from these runs. I inspected the degree-12 support-plus-excess packet as a separate finite corroboration: its reviewed filter correctly retains cusp excess, and explicitly makes no all-degree claim.

The plane input is specific: a finite normalization of the original `C^2`, its disjoint unibranch missing curves, `chi_c(C^2)=1`, and the plane complement's based van Kampen presentation. The three-dimensional control has a boundary surface, not this pair of plane image curves or this pointwise curve-stratified budget, so neither `R_T` nor the nonnegative `E_w` argument transfers. The `C* x C` Euler-zero control also escapes the budget contradiction. These failures occur at the source/budget and presentation hypotheses, not in Lemma D.
