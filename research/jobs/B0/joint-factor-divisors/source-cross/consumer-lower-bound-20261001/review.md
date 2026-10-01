# Independent final review: B0 finite-ramification lower bound

Date: 2026-10-01
VERDICT: **PASS WITH SCOPE**
REVIEWED SCOPE: the proof of `R_fin >= (s-1)(mu-1)` for one literal polynomial RNS Keller source, with `1<r<s`, `gcd(r,s)=1`, `beta != 0`, `mu>1`, and one same generic target centre satisfying the finite-etale and clean-contact conditions.
FIRST BAD BRIDGE: none in the repaired frozen input. The previously missing affine projection adapter is now supplied explicitly.

## Frozen inputs

- Base commit: `50077d222d4c8cd8eb3abc66d97922414791d322`.
- Repaired candidate result: `research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/result.md`, SHA-256 `8416bcffac1c574fb131fd1c1a35114031f1b51199b615f420160696dcef440f`.
- Exact new-file patch: `/tmp/jc2-rns-consumer-20261001/consumer-repaired-candidate.patch`, SHA-256 `5c975c54c2859453260455a95e1e35650a7a6c8f3a34616652d3cbdd88838f04`.
- Chau 2004 primary PDF at `literature/chau-2004-note-jacobian-nonproper.pdf`, SHA-256 `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af`; official IM PAN version, 8 pages. Read Theorem 1, journal pp. 203–204 and proof pp. 208–209.

## Independent reconstruction

Chau's Theorem 1 applies after a single source shear, since a direction exists where both leading homogeneous forms are nonzero. The RNS total degrees are `(u+v)r` and `(u+v)s`; their top forms satisfy `Q_top^r=beta^r P_top^s`. In the same shear direction, Chau's component parametrization therefore has degrees `(mr,ms)` and leading coefficients `A,B` with `B^r=beta^r A^s`. This establishes the degree ratio and cancellation needed by the argument without using the coefficient relation in Chau that is inconsistent with his displayed parametrization.

The normalization adapter also checks out. A Chau polynomial parameter factors through normalization by a finite polynomial map of degree `n`. The induced finite map from `P1` to the projective normalization shows it is rational and has one point at infinity: every boundary point must have a preimage among the single point at infinity of the parameter line. Since `n` divides both coordinate degrees `mr` and `ms`, coprimality gives `n|m`. Thus the normalization parameter has degrees `r m'` and `s m'`, `m'=m/n`, and the leading ratio survives reparameterization. In particular `P` is nonconstant on each nonproper component.

For each component, integrality of `q_alpha` over `C[p_alpha]` makes its irreducible target equation monic in `Q`. The product equation of the complete reduced nonproper divisor is therefore monic. The candidate's Cauchy root-bound section is continuous on all of the `P`-line and avoids that divisor. Outside the finite discriminant set the projection of its complement is a fiber bundle. A loop can avoid the exceptional fibers, and the bundle sequence writes its class as a fiber loop times a base loop lifted by the section. The section extends over the simply connected base, so the base-loop contribution contracts in the complement. This proves the required generic target-line inclusion on fundamental groups is surjective. The empty-divisor case is also covered: the complement is `A2`, so a connected finite etale cover has degree one.

The actual source over the complement is connected, making the degree-`mu` monodromy transitive. A generic target line meets each target component in `r m'_alpha` distinct smooth points. At a very general point, each missing prime with ramification/residue data `(e_j,f_j)` contributes `f_j` cycles of length `e_j`; retained affine sheets are fixed. Thus its meridian defect is exactly `kappa_alpha=sum_j f_j(e_j-1)`, with residue multiplicity and all missing places included. The tree-on-cycles graph proof then gives `r sum_alpha m'_alpha kappa_alpha >= mu-1`.

The translated contact-degree floor is valid simultaneously for all components: the coefficient at degree `r(s-1)m'_alpha` has nonzero linear slope in the same centre coordinate `c_1`; terms involving `c_2` or higher powers of `c_1` have lower degree since `r<s`. The finite-etale open, the finitely many exceptional `c_1` values, and the finitely many clean-contact opens intersect in a nonempty open of the irreducible centre plane. Thus one centre supplies all these properties together.

At this same centre the clean transverse contacts have multiplicity one. The local normalized base change at each missing place is `w^e=t`, with `f` local residue sheets, so its finite source-ramification contribution is `f(e-1)`. Summing over every component and its `d_alpha` distinct finite contacts yields `R_fin=sum_alpha kappa_alpha d_alpha`. Missing `z_i=0` points are excluded by the finite-etale centre; points at `z_i=infinity` lie outside `B_fin`; finite unramified missing points remain included with zero contribution. The proof uses the same generic centre throughout and does not match source factor marks across distinct centre choices. Combining the contact floor and monodromy inequality gives

`R_fin >= r(s-1) sum_alpha m'_alpha kappa_alpha >= (s-1)(mu-1) > 0`.

## Surviving suffix and non-claims

The conditional contradiction survives if a separate argument establishes `R_fin<=0` for those same source and marks. The candidate itself leaves that conductor bound unproved. This review establishes no upper bound, no B0 closure, and no JC2 result.

The prior repair request concerned only the uncited affine monic-projection adapter. The repaired candidate now provides the needed section/fibration argument, Chau's primary-source adapter, and the empty-divisor case. I found no remaining unsupported necessary implication within the reviewed lower-bound scope.
