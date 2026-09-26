# Area exactness review

Review base: `origin/main` at `4958b19cb` (worktree `/private/tmp/jc2-m9-area-review-20260926`). Scope: L3 of `research/coord-20260926/cross-lane-bridges/lemmas.md` and its complete-curve consumer C1.

## Verdict

L3 is correct for every normalized component of an actual polynomial Keller source, provided `kappa=J(P,Q) != 0` and the component maps to the stated normalization of `G=0` as in L2. It gives an explicit rational primitive in the same source function field. Therefore an actual component cannot furnish the proposed nonexact `x dy` profile. This rules out source-forced nonexactness of this differential; it does not itself prove a candidate hypothetical profile is source-realizable or exclude a source.

## Reconstruction

Write `theta=A dx+B dy=P dQ-kappa*x dy`, where `A=P Q_x` and `B=P Q_y-kappa*x`. Then

`d theta=(B_x-A_y) dx wedge dy=(J(P,Q)-kappa) dx wedge dy=0`.

The polynomial de Rham complex of `A^2_C` has `H^1=0`; concretely, integrate `A` in `x`. The difference between `B` and the resulting `y` derivative has zero `x` derivative by closedness, so it is a polynomial in `y` and can be integrated. This gives a polynomial `K(x,y)` with `dK=theta`.

On the base normalization, `P=z^2`, `Q=z^3+z`, hence

`P dQ=z^2(3z^2+1)dz=d(3z^5/5+z^3/3)=d phi`.

Pull both identities back to any normalized source component `B_i^nu`. Since `kappa` is a nonzero constant,

`x_i dy_i = d f_i`, where `f_i=(phi(z)-K(x_i,y_i))/kappa`.

This is an identity in that component's function field, not merely a residue cancellation or a construction on the base curve. It applies to every component and retains the original `P,Q`, `x,y`, and one polynomial `K`.

For the C1 test, let `Cbar_i` be the smooth projective completion and `omega_i=x_i dy_i`. The coordinates `x_i,y_i` are regular on the affine normalization, so `omega_i` has no affine poles. Its complete pole set is in `Cbar_i\B_i^nu`; retain every omitted point, including ones over finite `z`, and all points over `z=infinity`. At each such place with `ord_p(omega_i)=-m_p<0`, set the coefficient of `D_omega` to `m_p-1`; places with no pole have coefficient zero. As `omega_i=df_i`, characteristic zero gives `ord_p(f_i)=-(m_p-1)` at a pole of `f_i`, and `f_i` has no poles elsewhere. Thus `f_i` belongs to `L(D_omega)` and `omega_i` belongs to `d L(D_omega)`. Exactness also excludes simple poles (their residues would be nonzero).

## Exact missing data

No equations for a particular actual `B_i^nu`, its function field, or the rational functions `x_i,y_i` are supplied in this capsule. Thus a profile-specific list of omitted places and exact orders, a complete Riemann–Roch basis, and a matrix certificate cannot be instantiated. Those data are needed to audit a proposed profile computationally, but not to prove L3 or C1 membership: the displayed same-source primitive is already a universal certificate. A nonexact control such as `x=z, y=1/z` is only a curve control; it cannot be transferred as an actual Keller component without contradicting this primitive identity.
