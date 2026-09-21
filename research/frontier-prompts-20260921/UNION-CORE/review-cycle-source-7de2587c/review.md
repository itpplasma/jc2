# Independent audit: invariant missing-set neighbourhood candidate

Date: 2026-09-21. Reviewer: Luna Max independent audit.

## Frozen input

The review is against `main@7de2587c`. The working tree had only the
pre-existing unrelated changes in `scripts/README.md`, `scripts/gate.py`, and
`research/r24-common-prefix/global-prefix-verification.json`; none was
modified. The packet was introduced by `ca69598f`.

Packet SHA-256 digests at the frozen revision:

| file | SHA-256 |
| --- | --- |
| `proof.md` | `620435a190d7919c887bd82c1a526c910ae8a90faf5ba1615447955893b2a776` |
| `check_controls.py` | `c4db1f2006359ed12cbacaf8236f55b32e3ec00cf9fceee01b1e9ee184c73768` |
| `README.md` | `16b31a18135cbcea4313cf556821e8591b21a12ee11633b22d2e215726d53aad` |
| `frozen-inputs.md` | `1164056ddb50c87ea17a15659684510098691173d1bb84e74058e03431bd00a4` |

Reviewed dependency SHA-256 digests at this revision:

| dependency | SHA-256 |
| --- | --- |
| C/126 branch separation | `6bfe38cca99e767a51f7e40a375e3cc380ac8a3215eed668cca2c63748389065` |
| C/201 actual source | `1894446186b2eb2de07599a12f03140c36812f53e221f84ab314a8a125e409be` |
| C/202 review | `ae6dd997fc7d5bbb31089c180ebe8ea44fa075c15ccb6de70f799d93dafb7236` |
| C/284 tube repair | `0b8fd3a76e5f10bb5c67e5be6bcb7afd6270934c3f7b97477d3bfcddeadef2b7` |
| C/285 review | `8b660150b97f41c134d3faba158238cc0a92088de52894d516062d6362848bc5` |
| C/287 source-core budget | `ec5748361dc1cc66558ca64043289bf564d46aa13a6c20b2f1565b91b468652f` |
| C/288 review | `f4c1140baaa8bc2fdb2399a28952ac213934b7706a53c75d4dc14321559105a7` |
| C/299 immersed-source review | `4425574b50598d5951f4529431087f9ece9b330e3ff9b6e191c1548aea179bb4` |

The primary Nori PDF was read directly at the URL in the packet, pages
305--306 (WLT statement), 313--314 (neighbourhood construction), 322
(`Div h`), and 329--330 (the index bound). Its SHA-256 is
`1b848c19dcaaa016ff8070a7843cfd89db70cbbec3ce13cd9de080074739cc45`.

## VERDICT: REPAIR

The source arithmetic, full-local-group invariant-set lemma, coset/index
calculation, self-intersection calculation, and exact Nori index direction
survive at the stated actual-source scope. The first load-bearing bridge not
proved at the needed level is the normalized-neighbourhood van Kampen adapter
in proof.md §§4, especially the claim that every loop in `U\q^{-1}R` is
generated in the same frame by the normal tube and selected full local groups,
with no extra infinity generator. An explicit replacement lemma below repairs
this bridge under the packet hypotheses. Without that lemma the candidate is
not yet a theorem; with it the stated sufficient producer is valid.

## REVIEWED SCOPE

I reconstructed, in dependency order: the actual finite-normalization/source
ledger and component-meridian normal generation; Lemma 1 for every full local
group based through a smooth distinguished branch, including an order-one
missing sheet and singular branches of other components; the common
normal-tube transport; coset averaging and the index-one/two/three exclusions;
Nori WLT(A,C), the normalized neighbourhood and `H^2=c-2 delta`; the strict
`c>(8/3)delta` threshold; and the finite, polynomial, threshold, sign, and
wrong-frame controls. No universal H_C, leakage, or JC2 conclusion was
reviewed as closed.

## 1. Full local groups preserve the missing set

Let `O` be a local monodromy orbit over a finite point `y`, and let `beta` be
the chosen smooth branch of `C`. C/126 identifies `O` with one point of the
actual normal finite fibre. If that point is in the open source, etaleness
gives a retained singleton. If it is missing on another branch, C/126 gives
`R_beta intersect O=O`. If it is missing on `beta`, C/126 makes every other
branch meridian pointwise trivial on `O`; invariance of `O` makes their normal
closures pointwise trivial as well. C/299 then identifies the orbit's normal
extension with `(u,v)->(u^a,v)`, including `a=1`, so every sheet in `O` is
missing along `beta`.

These cases exhaust the local fibre. Thus `E_beta` is a union of full local
orbits, including missing singleton orbits, and the full local group preserves
it. Other branches need not be smooth: only their individual branch
meridians enter the filling quotient. C/284--285 transports the complement of
the retained set, hence `E_C`, as a set along the actual normal tube over
`C\Sing(D)`. Internal path changes are harmless because the full local group
preserves `E_beta`; tube path changes are harmless because the tube image
preserves `E_C`. Arbitrary complement-path conjugation is correctly excluded.

Therefore, with all connectors literally in that tube,

    <Gamma_C, K_(y,beta)> <= Stab(E_C).

This part is sound conditional on the exact C/126, C/201--202 and C/299
interfaces, including missing unramified singleton sheets.

## 2. Source ledger and low-index arithmetic

The original-plane C31 identity is

    sum_i e_i + sum_y Delta_y = mu-1.

No quotient action or auxiliary surface receives an Euler characteristic. The
complete nonproper divisor gives `e_i>0`, while the retained generic source
degree gives `e_i<mu`; hence every component meridian fixes a source sheet.

If `J` preserves `E_C` and `[G:J]=n`, summing indicators over the left cosets
gJ gives the invariant constant

    n e_C = mu t,   t in Z_{>0}.

For `n=2`, the strict inequalities on `e_C` force `t=1`, so the two translates
are equal blocks. Every component meridian fixes a source sheet and therefore
its block; normal generation makes the whole block action trivial, contrary
to transitivity. For `n=3`, an intrinsic multibranch point gives
`2e_C<=mu`, hence `t=1`, `e_C=mu/3`. The `C` meridian fixes its block, while
every other component has support at most

    e_j <= mu-1-e_C = 2e_C-1.

A nontrivial permutation of three equal blocks moves at least `2e_C` sheets,
so all component meridians again act trivially on blocks. Normal generation
contradicts transitivity. Index one is immediate. Index four is not excluded,
as the packet's abstract control correctly records.

For `delta>0`, immersion of every finite normalization branch means a finite
singularity has at least two smooth branches, so the index-three hypothesis is
available. For `delta=0`, the geometric index bound is one directly.

## 3. Nori and `H^2`

Nori's primary WLT takes a connected compact analytic Cartier subspace `H`
of a connected complex manifold `U`, with positive normal bundle
(`I_H^vee|H` ample), a holomorphic locally invertible `q:U->S` to a smooth
projective `S`, and any Zariski-closed `R` in `S`. For the image `J` of
`pi_1(U\q^{-1}R)` in `pi_1(S\R)`, WLT(A) gives finite index and, in
dimension two, WLT(C) gives

    [pi_1(S\R):J] <= (Div h)^2/H^2.

This is WLT(A,C), not WLT(B), so `q(H)` may lie in `R`. With
`R=B union D_strict`, `S\R=A2\D`, the original complement group is used.

For the Nori neighbourhood of the immersed normalization `h:P1->Cbar`,
`q^*Cbar=H+Z` and local biholomorphicity give

    H.q^*Cbar = Cbar^2 = c.

At every finite singularity, smooth normalization branches contribute their
pairwise intersection multiplicity at each of the two branch preimages. The
separated smooth transverse infinity point contributes none. Hence

    H.Z=2delta,       H^2=c-2delta=v.

When `v>0`, the normal bundle is ample and `Div h=Cbar`; Nori gives
`n<=floor(c/v)`. If `delta>0` and `c>(8/3)delta`, then `c/v<4`, hence
`n<=3`. If `delta=0`, the ratio is one when `c>0`. The exact mutation
`c>(5/2)delta` is insufficient: `(c,delta)=(13,5)` leaves index four. The
root-unity calibration `(c,delta)=(5,4)` has `v=-3`, so the theorem does not
apply.

## 4. First unsupported bridge and exact repair

The paragraph beginning “Remove small disjoint parameter disks” is the first
compressed load-bearing bridge. Nori supplies a finite-index image, but not by
itself the assertion that this image preserves `E_C`. The phrase “one
attaching collar” and the infinity assertion require a literal decomposition.

### Replacement lemma: normalized-neighbourhood same-frame adapter

Let `P` be the finite subset of `P1` consisting of preimages under `h` of
all finite points in `Sing(D)` and the unique point over `Cbar intersect B`.
Choose disjoint closed parameter discs `Delta_p` and put
`H0=P1 minus union int(Delta_p)`. Shrink the Nori neighbourhood so that:

1. over `H0`, the punctured normal neighbourhood maps into one actual
   normal-circle tube over `C\Sing(D)`, and no other strict component of `R`
   meets it;
2. each `Delta_p` has a chart `W_p` mapping biholomorphically to a target
   ball around `h(p)`; and
3. the overlaps with the tube part are collar annuli, using the fundamental
   groupoid version of van Kampen when basepoints differ.

These choices exist because `h` is an immersion, all self-intersections and
intersections with other strict components are in `P`, and the separated
infinity hypothesis leaves exactly the transverse pair `Cbar union B` in the
last chart. The tube part has image in `Gamma_C`; each finite chart is the
full local complement germ entered through the branch represented by `p`, so
Lemma 1 says its image preserves the same `E_C`.

At infinity choose local coordinates `(s,t)` with `B={s=0}` and
`Cbar={t=0}`. The local complement is generated by the meridians of these
two axes. The `t` meridian is the normal-fibre meridian in `Gamma_C`; the `s`
meridian at fixed small nonzero `t` is the large parameter loop around the
omitted point of the affine normalization, with the same normal offset, so it
is a loop in the actual tube and lies in `Gamma_C`.

The groupoid van Kampen theorem applied to

    U\q^{-1}R = W0 union union_(p in P) W_p

therefore generates its image by the tube group, the based full local groups,
and collar paths all lying in the same tube. Every generator preserves
`E_C`, so the Nori image `J` preserves `E_C`. Distinct parameter discs over
one multibranch target point remain distinct charts in `U`; no unproved
comparison loop is added. This is the missing implication needed before the
coset averaging. It should be stated in any consuming theorem instead of
the compressed “one attaching collar” sentence.

## Independent controls

The packet checker was rerun unchanged:

    python3 -B .../cycle-closing-source-73699721-astra/check_controls.py
    PASS: 54 exact finite-group, polynomial, and mutation controls

An independently written oracle in this review directory was also run:

    python3 -B review-cycle-source-7de2587c/independent_oracle.py
    PASS: independent finite-action, threshold, H2, and mutation oracle

The independent oracle reconstructs the same-frame invariant/wrong-frame
controls, coset partitions for indices two/three/four, the strict threshold,
the `H^2` sign, and deliberate threshold/sign mutations. Neither oracle
verifies Nori applicability or an actual Keller realization.

## CONDITIONAL SUFFIX THAT SURVIVES

With the replacement lemma inserted, the exact sufficient producer is:

    actual Keller source + complete A1 divisor data
    + immersed C + separated transverse infinity
    + c>(8/3)delta
    => a finite-index same-frame subgroup preserves nonempty proper E_C
    => index <=3
    => contradiction by the original source ledger.

This avoids any local-core generation theorem. It is a producer for the
precise class above, not a universal H_C theorem.

## Exact applicability and non-claims

Consumption requires the complete reduced nonproper divisor of an actual
Keller map, the actual finite normalization and no isolated omissions, A1
normalizations for the source-Euler interface, every finite branch of `C`
smooth, a strict transform smooth/transverse/separated at infinity, all
actual blowup costs included in `c=Cbar^2`, and the replacement adapter in the
literal target frame.

The reviewed `(3,5)` root-unity case has `c=5`, `delta=4`, `v=-3`, and is
outside the producer. General cycles with nonpositive or too-small `v`,
nonimmersed distinguished branches, unseparated infinity, and arbitrary
based nongraph unions remain open. The target-only mixed-contact calibration
is not a Keller source and closes no known residual. No quotient Euler data,
arbitrary-connector generation, universal cycle closure, or JC2 conclusion
is claimed.

## UNNECESSARY DEPENDENCIES

The finite polynomial calibration is a control, not a premise. No
branch-normal or peripheral-envelope theorem beyond C/126 and C/284--285 is
used. The result does not need a P3/core-generation hypothesis.

## REOPENING CONDITION

Reopen before consumption if an application fails to display the finite
parameter-disc decomposition, uses a non-transverse or unseparated infinity
chart, replaces the actual tube infinity loop by a target-only word, or drops
the actual source/ledger hypotheses. This review must not be promoted to a
universal cycle closure while the `c>(8/3)delta` applicability condition is
unproved for the hard residuals.
