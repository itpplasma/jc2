# Independent review: finite-ramification lower bound

Date: 2026-10-01
Verdict: **REPAIR** (one citation/adapter gap repaired below).
Reviewed scope: the lower bound `R_fin >= (s-1)(mu-1)` for the literal, generic-centred RNS Keller source in the frozen packet, including its transfer to the complete marked finite source boundary. This does not review or prove the missing upper bound `R_fin <= 0`.

## Frozen inputs

- Exact base: `50077d222d4c8cd8eb3abc66d97922414791d322`.
- Candidate result: `research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/result.md`, SHA-256 `51da56bd8d0b182ced4504529fae25e8cc9cefd7df0de15d15ba39605fa2395f`.
- Exact new-file patch: `/tmp/jc2-rns-consumer-20261001/consumer-candidate.patch`, SHA-256 `e84b9e51107767dc8be78249fb9ecbc3f797ea43ddf8369e1f4514d6c0b0247b`.
- The patch hash and result hash were verified in the checkout. No repository files were changed by this review.

## Independent verification of the degree input

I searched the local literature directory first. The Chau PDF named in a prior source manifest was absent from this checkout, so I fetched the exact primary journal PDF to scratch storage: Nguyen Van Chau, “Note on the Jacobian condition and the non-proper value set,” *Annales Polonici Mathematici* 84 (2004), 203–210, official IM PAN download URL `https://www.impan.pl/shop/en/publication/transaction/download/product/85283`, 8 pages, SHA-256 `68b968f0fd7e69946a10e1dfb5033e56a89e38f9e6eaba9861de0ef7fe9150af` (`/tmp/jc2-chau-2004-primary.pdf`). I read Theorem 1 on journal pp. 203–204 and its proof on pp. 208–209.

A single linear source shear can make `deg_y P=deg P` and `deg_y Q=deg Q`, since the two nonzero top forms are simultaneously nonzero in some direction. For the literal RNS pair, put `k=u+v`; the total degrees are `kr,ks`, and the top homogeneous forms obey

`Q_+^r = beta^r P_+^s`.

On the same shear direction, Chau's Theorem 1 gives every component a polynomial parameterization with leading terms `(A xi^(mr), B xi^(ms))`. Evaluating the top-form identity in that direction gives `B^r=beta^r A^s`. Thus both the degree ratio and the leading cancellation used by the packet follow directly from the theorem and the RNS top forms. This argument does not rely on Chau's separately printed coefficient relation, whose direction is inconsistent with the displayed parameterization in the scan.

If Chau's polynomial parameterization is not birational, it factors through the normalization by a polynomial map of some degree `n`. The normalization is `A1`: the finite map from `A1` to the component extends to a finite map from `P1`; its boundary has one point because the source has only one point at infinity, and its smooth projective normalization is rational by Lüroth. Since the coordinate degrees in Chau's parameterization are `mr,ms` and `gcd(r,s)=1`, `n` divides `m`; dividing by `n` gives a polynomial normalization parameter with degrees `rm'` and `sm'`. The ratio `lc(q)^r/lc(p)^s=beta^r` is invariant under this reparameterization because the two exponents agree. Therefore, for each component in the same target frame,

`nu_alpha(xi)=(p_alpha(xi),q_alpha(xi)),   deg p_alpha=r m'_alpha,   deg q_alpha=s m'_alpha,   m'_alpha>=1`.

In particular `p_alpha` is nonconstant, so no component is vertical for target projection `(P,Q)->P`.

The degree floor is correct in one common target centre. Expanding `(q_alpha-c_2)^r-beta^r(p_alpha-c_1)^s`, the degree `r(s-1)m'_alpha` coefficient has slope `beta^r s c_1 lc(p_alpha)^(s-1)`, which is nonzero. Terms involving `c_2` have strictly smaller degree because `r<s`, as do terms involving `c_1^j`, `j>=2`. Removing the finitely many exceptional `c_1` values (one for each component) preserves a nonempty open after intersection with the finite-etale and clean-contact centre opens. Hence one centre satisfies `d_alpha>=r(s-1)m'_alpha` for all alpha. Translation of the source to a chosen preimage preserves the RNS rectangles and the leading data.

## Repaired projection-generation bridge

The candidate's first unsupported bridge is its unadapted citation for the affine monic-projection statement. I checked E. R. van Kampen, “On the Fundamental Group of an Algebraic Curve,” *American Journal of Mathematics* 55 (1933), 255–260 (primary scan: `https://webhomes.maths.ed.ac.uk/~v1ranick/papers/vankampen.pdf`, pp. 255–257), and D. Cheniot, “Une démonstration du théorème de Zariski … et du théorème de Van Kampen …,” *Compositio Mathematica* 27 (1973), 141–158 (primary Numdam PDF: `https://www.numdam.org/item/CM_1973__27_2_141_0.pdf`, §5.1, Theorem 5.1.5, PDF p. 17 / journal p. 157). They establish the classical projective curve-complement method, but do not themselves state the exact affine monic-projection adapter in the candidate’s cited form. The claimed surjection is true here, and the following elementary argument supplies the missing adapter.

Let `A_F` be the complete reduced nonproper target divisor. For each component, `C[xi]` is finite over `C[p_alpha]` because `p_alpha` is a nonconstant polynomial. The coordinate `q_alpha` is integral over `C[p_alpha]`; since `C[P]` is integrally closed, the irreducible equation of `D_alpha` is monic in `Q`. Their product `g(P,Q)` is monic in `Q` and defines all of `A_F`. Therefore the projection

`pi:Y=A2\A_F -> A1_P`

has fibers `A1_Q` with finitely many points removed. The discriminant of the reduced monic polynomial `g` is a nonzero polynomial in `P`, so outside a finite set `Z` the roots form a locally trivial finite configuration and `pi^{-1}(A1\Z)->A1\Z` is a fiber bundle. It has a continuous section over all of `A1`: choose positive real `Q(P)` larger than a Cauchy root bound for the roots of `g(P,Q)` (the bound can be chosen continuously from its polynomial coefficients). This section lies in `Y` and extends across `Z`.

A loop in `Y` can be perturbed off the finitely many fibers over `Z`, since those are real-codimension-two subsets of the smooth complex surface `Y`. In the fiber bundle over `A1\Z`, its class is a product of a fiber loop and a loop from the base, using the section. The base-loop part is null in `Y`, since the section extends over the simply connected `A1`. Consequently, for a generic `a`,

`pi_1(L_a\A_F) -> pi_1(Y)`, where `L_a={P=a}`,

is surjective. This is exactly the claim needed; it uses a generic **target** line in the existing target frame.

Choose `a` outside critical values of every `p_alpha` and projections of singularities and component intersections. Then `L_a` meets each `D_alpha` in exactly `deg p_alpha=r m'_alpha` distinct smooth points, and no multiple point of `A_F`. Their puncture meridians generate the fiber group. The actual cover `F^{-1}(Y)->Y` is finite etale of degree `mu`; its source is a nonempty open subset of `A2`, hence connected, so its monodromy action is transitive.

At a very general smooth point of `D_alpha`, every missing normalized divisor `E_j` over it, with ramification index `e_j` and residue degree `f_j`, contributes `f_j` cycles of length `e_j`: the residue cover splits into `f_j` local complex sheets after shrinking the generic stratum. Retained affine sheets are unramified and fixed. Thus the actual meridian defect is

`mu - #cycles(sigma_alpha) = sum_j f_j(e_j-1) = kappa_alpha`.

This includes every missing place; an unramified missing place is still present but contributes defect zero. Meridians at distinct smooth points of one irreducible component are conjugate, so each of its `r m'_alpha` punctures has this same defect.

For a transitive family of permutations on `mu` letters, connect the letters in each cycle of each generator by a tree. The union graph has the generated orbits as its connected components. Transitivity makes it connected, so the sum of cycle defects is at least `mu-1`. Applying this to the fiber puncture meridians gives

`r sum_alpha m'_alpha kappa_alpha >= mu-1`.

This repairs the precise missing generator inequality; it does not assume a single meridian is transitive.

## Transfer to all finite marks and conclusion

The same-centre hypotheses in archived B0 packets 35–36 supply clean transverse contacts with every component, avoid component collisions and horizontal branch values, and put the centre in the finite-etale open. For each contact the intersection multiplicity is one. The normalized tame base change at a missing place is `w^(e_j)=t`, with `f_j` local residue sheets, so that contact contributes `f_j(e_j-1)` to finite source ramification. Summing over the `d_alpha` distinct finite contacts gives the exact all-place identity

`R_fin = sum_alpha kappa_alpha d_alpha`.

The generic centre excludes missing `z_i=0` places; `z_i=infinity` places are outside `B_fin`; finite unramified missing places remain included with zero ramification. Thus the equality is on the complete marked source boundary, not on a selected subset. Combining it with the two inequalities above yields

`R_fin >= r(s-1) sum_alpha m'_alpha kappa_alpha >= (s-1)(mu-1) > 0`.

## Independent conclusion and scope

The independently checked Chau input, common-centre degree floor, monic projection, transitive cover, residue multiplicities, permutation graph bound, and same-centre finite-boundary transfer establish the stated lower bound for a literal polynomial RNS Keller pair with `1<r<s`, coprime `r,s`, `beta!=0`, and `mu>1`, subject to the cited/reconstructed B0 generic-centre and normalization premises. The only repaired item is the exact affine projection-generation adapter. This is **REPAIR**, not acceptance of the candidate's bare literature citation.

Conditional suffix that survives: if the source-cross candidate supplies a separate proof of `R_fin<=0` under the same source and marks, it contradicts this strict positive lower bound. The candidate's own source-cross result explicitly leaves that inequality unproved. No B0 closure or JC2 conclusion follows here.

Reopening condition: a challenge must identify a failure of the stated monic-projection section/fibration adapter, the common-centre Chau degree/leading-coefficient transfer, or the all-place contact-to-ramification identity under the recorded hypotheses.
