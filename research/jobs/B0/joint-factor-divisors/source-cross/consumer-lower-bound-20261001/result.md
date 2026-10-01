# B0 finite-ramification lower bound with the projection bridge supplied

Proof date: 2026-10-01. Scope: the actual lower bound used by the B0 source-cross packet, its transfer to the marked complete source boundary, and the premises needed for the literal RNS frame. This incorporates the independent review's repair of the affine projection bridge. B0 and JC2 remain open.

## Frozen input and upstream chain

- Checkout HEAD: `50077d222d4c8cd8eb3abc66d97922414791d322`.
- Source-cross input: `research/jobs/B0/joint-factor-divisors/source-cross/astra-ultra-wave-20260926/result.md`, SHA-256 `16c5358ad1c005429723bfe0202a4658a4618a77e8924d3a8b6e49e768c1a0a7`.
- The result marks its lower bound as inherited from packets 25, 26, 29, 42, 43, 52. In the immutable archive `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`, packets 25/26/29 establish the literal recentering, squarefree cusp fibre, component normalizations and degree sum; 42/43 establish the common-source adjunction identity and its reviewed scope; packet 52 states the strong bound. The actual primary derivation is in archive packets 33–36 and 44–45; packet 47 independently reviews the floor and the ramification conversion. Packets 45/47/52 state the complement-generation inequality but do not spell out its proof. The missing bridge is supplied below from the target complement cover and affine Zariski–van Kampen.

## Common source and centre

Fix one hypothetical nonbirational literal RNS Keller pair in the exact scope of the source-cross packet, with `1<r<s`, `gcd(r,s)=1`, `beta != 0`, and generic target centre in the finite-etale open. Use that same recentered pair throughout. Let `A_F` be the complete reduced nonproper target divisor, with every irreducible component `D_alpha` retained. Let

`nu_alpha: A1_xi -> D_alpha`, `P=p_alpha(xi)`, `Q=q_alpha(xi)`,

where `deg p_alpha = r m'_alpha`, `deg q_alpha = s m'_alpha`, with `m'_alpha >= 1`. Here is the primary-source adapter, rather than an inherited degree label. Chau's Theorem 1 (2004, journal pp. 203–204; proof pp. 208–209) applies after one common linear source shear makes `deg_y P=deg P`, `deg_y Q=deg Q`. The literal RNS total degrees are `(u+v)r,(u+v)s`, so that theorem gives polynomial component parameters with leading terms `(A xi^(mr),B xi^(ms))`. The actual RNS top forms obey `Q_top^r=beta^r P_top^s`; evaluating them in the same shear direction gives `B^r=beta^r A^s`. This proves the common leading cancellation without using the direction-mismatched printed coefficient relation in Chau's statement.

If that parameterization has degree `n` onto the component, factor it through the component's normalization. Its nonconstant polynomial coordinates make this map finite. The smooth projective normalization is rational by Lüroth and has just one point at infinity, since its finite cover by `P1_xi` has just one source point at infinity. Thus the affine normalization is `A1`. Both parameter degrees are divisible by `n`; coprimality of `r,s` implies `n` divides `m`, giving `m'=m/n` and the stated normalized degrees. The leading ratio is preserved under the polynomial reparameterization.

The map to the target coordinate `P` is finite: `p_alpha` is a nonconstant polynomial. Therefore no `D_alpha` is vertical for `(P,Q) -> P`. Its defining polynomial is monic in `Q`: `C[xi]` is finite over `C[p_alpha]`, so `q_alpha` is integral, and its minimal polynomial over `C(P)` has coefficients in the integrally closed ring `C[P]`. The product equation of all components is monic in `Q`.

The generic-centre open, the finitely many exceptional `c_1` values excluded by the translated-degree coefficient, and all clean-contact opens have nonempty intersection. Packet 44's coefficient calculation is valid in this one centre: after cancellation of degree `r s m'_alpha`, the coefficient at degree `r(s-1)m'_alpha` has nonzero slope `beta^r s c_1 lc(p_alpha)^(s-1)`; all terms involving `c_2` or higher powers of `c_1` have smaller degree because `r<s`. Hence, simultaneously for every alpha,

`d_alpha = deg((q_alpha-c_2)^r - beta^r(p_alpha-c_1)^s) >= r(s-1)m'_alpha`.

This uses target translation by the chosen centre and a source translation taking one preimage to the source origin. The rectangle support is preserved by the componentwise-lower monomial expansion; `r,s,beta` and the same target components are retained. No second centre or relabelled factorization is used.

## Missing monodromy-generation bridge

Let `Y = A2_target \ A_F`. The actual source `F^{-1}(Y)` is a nonempty Zariski open in `A2_source`, hence connected; `F^{-1}(Y) -> Y` is the connected finite etale cover of degree `mu`. Its monodromy action on the `mu` sheets is transitive.

Take an auxiliary generic target line `L_a = {P=a}` in this same target coordinate system. This is a line in the **target**, not a source polynomial fibre. The following direct projection argument gives

`pi_1(L_a \ A_F) -> pi_1(Y)`

surjective for generic `a`. Write the complete reduced divisor equation as `g(P,Q)`, monic in `Q`. Its discriminant is nonzero, so outside a finite set `Z` of target `P`-values the roots form a locally trivial finite configuration. Consequently the complement projection over `C\Z` is a fiber bundle with fiber the punctured `Q`-line. It has a continuous section over ALL of `C`: if `g=Q^N+sum_(j<N) a_j(P)Q^j`, take the positive real value `Q(P)=2+sum_j |a_j(P)|`, strictly larger than a Cauchy bound for every root.

A loop in `Y` can be perturbed off the finitely many fibers over `Z`, which have real codimension two in the smooth complex surface. The bundle exact sequence and its section write its class as a fiber loop times a section lift of a base loop. That section loop is null in `Y` because the section extends over the simply connected `C`. Hence the generic fiber group surjects as claimed. If `A_F` is empty, the same argument gives the trivial complement group, so a connected finite etale cover has `mu=1`; that case is already excluded for a counterexample. No projective-to-affine theorem is imported without its adapter.

Choose `a` further outside the finite exceptional values of every `p_alpha` and outside projections of component singularities/intersections. Then `L_a` meets each `D_alpha` in exactly `deg p_alpha = r m'_alpha` distinct smooth points, and meets no multiple point of `A_F`. Puncture meridians from these intersections generate a transitive degree-`mu` permutation action. Every one associated with `D_alpha` is conjugate to the meridian permutation `sigma_alpha`; conjugation preserves cycle defect.

At a very general smooth point of `D_alpha`, the normalized finite target extension has every missing divisor `E_j` over `D_alpha` with ramification index `e_j` and residue degree `f_j`. Characteristic zero lets the residue extensions split into `f_j` distinct complex local sheets after shrinking the generic stratum. A positive transverse meridian acts on those sheets by `f_j` cycles of length `e_j`. The remaining affine retained sheets are unramified (the source map is etale) and are fixed points. Thus the defect of this actual degree-`mu` permutation is

`mu - number_of_cycles(sigma_alpha) = sum_j f_j(e_j-1) = kappa_alpha`.

This identifies precisely the `kappa_alpha` used in the clean-contact packet; it includes every missing place and its residue multiplicity, without treating a residue degree as one ramified cycle.

For any finite family of permutations whose generated action on `mu` letters is transitive, the sum of cycle defects is at least `mu-1`: for each permutation, connect the letters in each cycle by a tree, using `length-1` edges. The union graph has the same orbits as the generated action, hence is connected and has at least `mu-1` edges. Applying this to all puncture meridians on `L_a` gives the required quantitative bridge

`r * sum_alpha m'_alpha * kappa_alpha >= mu-1`.

This argument works for arbitrary `mu`, all unbounded coprime `1<r<s`, every actual nonproper component, and all missing divisors above those components. It does not assume that one selected meridian acts transitively or replace normal generation by an unjustified one-generator statement.

## Transfer to the complete marked source boundary

For the same centre, packets 33–36 and their repaired clean-contact hypotheses give, factor by factor and place by place on `T=Q^r-beta^r P^s=product_i T_i`,

`R_fin = sum_alpha kappa_alpha d_alpha`.

Here each distinct finite transverse intersection of the translated cusp with `D_alpha` contributes, for every missing divisor `E_j`, `f_j(e_j-1)` to the ramification of the normalized cusp parameter; all such intersections are counted by `d_alpha`. Generic centre excludes `z_i=0` from the missing boundary. Points at `z_i=infinity` are not in `B_fin`; finite unramified missing points remain in the sum with zero contribution. Thus this equality counts all and only `B_fin` on every normalization `Cbar_i`, with no factor omitted and no infinity place mixed into it.

Combining the common-centre floor and monodromy bridge,

`R_fin = sum_alpha kappa_alpha d_alpha`

`        >= r(s-1) sum_alpha m'_alpha kappa_alpha`

`        >= (s-1)(mu-1) > 0`.

The complete conductor formula `Delta_p=(d-3)ell_p-c_p` is a separate dualizing/conductor reformulation of the same `R_fin` sum. It retains self-conductors, all cross-factor contacts, all finite marks, and all infinity branches. I found no incompatible-centre or missing-place transfer in this source-cross packet once the monodromy bridge above is made explicit.

## Verdict

The archive's “reviewed generation inequality” was not proved in the cited source-cross chain. The explicit generic target-line argument supplies that bridge, including the actual target projection and residue-cycle multiplicities. The first independent review requested a repair of the bare affine van Kampen citation; this version incorporates its direct proof and primary-source degree adapter and awaits confirmation of the repaired frozen input. Its conclusion is only `R_fin >= (s-1)(mu-1)` under the literal polynomial RNS/Keller and one same generic-centre hypotheses. The absent upper/conductor inequality `R_fin <= 0`, B0 and JC2 remain open.

## Primary source and read depth

Nguyen Van Chau, “Note on the Jacobian condition and the non-proper value set,” *Annales Polonici Mathematici* 84 (2004), 203–210. Official PDF: https://www.impan.pl/shop/en/publication/transaction/download/product/85283. The independent reviewer read Theorem 1 on pp. 203–204 and its proof on pp. 208–209. The exact 8-page journal PDF is preserved as `literature/chau-2004-note-jacobian-nonproper.pdf`, SHA256 `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`. The component degree and leading-coefficient adapter is given above; novelty is not claimed.
