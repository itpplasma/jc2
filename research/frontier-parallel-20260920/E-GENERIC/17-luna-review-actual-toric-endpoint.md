# Independent Luna review: actual toric boundary adapter and distinguished endpoint

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE / SCOPED REPAIR.** This
review covers the first-visible-transverse source-to-normalizer packet. It
does not close the E route, the remaining boundary strata, or JC2.

Frozen repository base: `d931db59d0e6f8209f43dffd4a28344cbc346efd`.
The reviewed packet received one local proof repair during review: its
quasi-finiteness paragraph now uses the dense-intersection argument for a
curve not contained in the original torus, and its component-coverage
paragraph explicitly proves `psi^(-1)(E)=E_v`. The repaired packet hash is:

    research/frontier-parallel-20260920/E-GENERIC/actual-toric-neighborhood-and-distinguished-endpoint.md
      e28fbeeb0e54fa71d3a005b2362c3555b9e7923a9be91f1b1866f999fd6f6e50

The independent exact controls are in
`research/frontier-parallel-20260920/E-GENERIC/check_actual_toric_endpoint.py`
(SHA-256
`2773fb1dfea53675dd034970c60f25a6c9d69d6ac0b8135aa12a43784f411c14`).

    PYTHONDONTWRITEBYTECODE=1 python3 research/frontier-parallel-20260920/E-GENERIC/check_actual_toric_endpoint.py
    PASS: independent visible-transverse toric endpoint controls

## Algebraic controls that pass

For `B*s-A*r=1`, the Laurent source change

    x=tau^s rho^(-A),   Y=tau^(-r) rho^B

has determinant `tau^(s-r-1) rho^(B-A-1)`. The checker also verifies the
corresponding source-volume identity and the normal-index arithmetic
`e_E=b-a+sigma=g(B-A)+sigma`.

With `gcd(g,sigma)=1`, the invariant cover

    delta=u^sigma w,   rho=u^g,
    (u,w) -> (zeta*u,zeta^(-sigma)w)

has invariant monomial criterion exactly
`sigma*n+g*j >= 0` for `delta^n rho^j`, and restriction to `u=0` is
`C[w^g]`. This verifies the displayed semigroup and the boundary coordinate
`z_0=w^g`; it does not replace the source coefficient-row calculation.

For `z=delta^g rho^(-sigma)` and
`h=delta rho^ell A_0(z)`, direct determinant expansion gives

    det(dz,dh)=(g*ell+sigma) z rho^(ell-1) A_0(z) ddelta wedge drho.

The `A_0'` terms cancel exactly. This is the endpoint factor used to obtain
the forced `z_0` zero when `g>1`. The checker separately confirms that the
congruence permits an `n=0` initial layer when `g=1`, so the packet's explicit
exception is necessary. Polynomial chain-rule controls reproduce
`J(P,H(P,Q))=J(P,Q)H_V(P,Q)` and its companion identity.

The cusp control `C[t^2,t^3]` has normalization `C[t]` but does not contain
`t`. Thus the warning that `E^nu=A^1` alone does not imply
`C[E]=C[t]` is genuine.

## Source-to-normalizer adapter

The ring step is valid under the imported complete coefficient-row result
from the reviewed valuative-rows packet. If `Acal` is the integral closure of
`C[P,Q]` in the original field `L`, then every element of `Acal` is integral
over the original normal ring `C[x,Y]`, hence `Acal` is contained in that
source ring. A valuation centered on the actual divisor gives
`Acal subset S_v`; the full row formula supplies `S_v subset R`, where `R` is
the displayed localized invariant ring. This yields the same-field
finite-type birational morphism `Spec R -> X` without replacing the source
field by the auxiliary cover.

The review treats `S_v subset R` as a dependency, not as a consequence of a
leading face or residue-field notation. The dependency is exactly the
first-visible-transverse, nonconstant-corrected-residue sector recorded by
the valuative-rows review.

## Quasi-finiteness and boundary normality

The repaired fiber argument is sound. The complement of the original source
torus in the displayed chart is the single curve `E_v`. If a positive
dimensional fiber contained a curve not lying in `E_v`, its intersection with
the torus would be dense, while the torus open immersion gives at most one
point in any fiber. If the curve were `E_v`, it would be ruled out by the
proved equality of its normalized valuation with the actual missing divisor;
it is not contracted. Thus the morphism is quasi-finite.

Zariski's Main Theorem then gives an open immersion because the target `X` is
normal and the source and target have the same function field. The argument
does not use a false affine-quasi-finite-implies-finite shortcut.

Moreover `psi|T` lands in the original affine source, disjoint from `E`, so
`psi^(-1)(E)=E_v`. Consequently the image of `E_v` is an open subset of the
actual component `E`. The normalization of `E` is affine and contains this
open `A^1` with the same function field. Its smooth projective completion is
`P^1`; an affine smooth curve containing that `A^1` can only be the same
`A^1`. The finite normalization map is therefore already covered by the
displayed open immersion, proving that the actual component is smooth and
that `C[E]=C[z_0]`. This is the missing strengthening that a bare statement
about `E^nu` would not provide.

## Distinguished endpoint

For `g>1`, the valuation congruence forces every least layer of the reduced
target equation to have delta exponent `n=1 mod g`, so its initial symbol has
the form `delta rho^(B-A) A_0(z_0)`. Pairing it with the lifted coordinate
`Z|_E=z_0` and dividing by the source volume gives

    res_E J(Z,H(P,Q))
      = c_0^(1+r-s) e_E z_0 A_0(z_0).

The higher-order bracket estimate makes this an identity for the full source
polynomials, not only their initial symbols. The Keller chain rule then gives

    p'(z_0)c_E = kappa H_V(p,q),
    q'(z_0)c_E = -kappa H_U(p,q),

so the actual point `z_0=0` is a singular point of the target image. The
checker independently validates the determinant factor and the `g=1`
exception; the source packet supplies the valuation and higher-order adapter.

## Scope and first unsupported bridge

The reviewed result is a source-faithful adapter for one actual missing
divisor in the first-visible-transverse, nonconstant-corrected-residue sector:

    actual source rows -> invariant chart -> actual A^1 boundary
    -> integral source coordinate -> forced singular target endpoint.

It does not cover constant corrected residue/deeper characteristic layers, no
regular affine direction, both-polar components, intersections or complete
infinity data. A singular target endpoint is not itself a contradiction, and
no target-gradient consumer or E/JC2 closure follows. The full valuative-row
adapter remains an explicit prerequisite; this review does not promote it to
an all-source theorem.

No claim is made that the auxiliary cyclic cover is an original-plane
coordinate change. Its residue degree and normal ramification are kept
separate throughout.
