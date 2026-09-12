# Primitive balanced leading data lie on the twisted-cubic cone

11 September 2026. AUTHOR PROOF / structural reformulation; independent review pending. Original unrestricted JC2 remains OPEN.

This packages `balanced-leading-first-integral.md` and `saturated-balance-ufd-parametrization.md` into one universal algebraic object. Every primitive pre-scalar balance has leading data on a scaled affine twisted-cubic cone. The higher-band hard core is therefore a deformation problem away from that cone, not a collection of unrelated factorization cases.

## 1. Normalized four coordinates

At a primitive balance let `r_eff` be the effective leading remainder polynomial from the first-integral theorem: `r_eff=r` except at `rho=4delta/3`, where one complex constant is absorbed into r.

The universal saturated equations are

    n^2=Gq,
    nq=6G r_eff,
    q^3=36 G r_eff^2.                                   (1)

The last two imply

    q^2=6 n r_eff:                                      (2)

indeed square `nq=6Gr_eff` and use `n^2=Gq`, or use the UFD parametrization.

Define

    X0=G,
    X1=n,
    X2=q,
    X3=6 r_eff.                                          (3)

Then (1)-(2) are exactly

    **X1^2=X0 X2,**                                      (4)
    **X1 X2=X0 X3,**                                     (5)
    **X2^2=X1 X3.**                                      (6)

These are the three quadratic 2x2 minors of

    [ X0 X1 X2 ]
    [ X1 X2 X3 ].                                        (7)

## 2. Twisted-cubic parametrization

The affine variety cut out by (4)-(6) is the cone over the projective twisted cubic. Over the UFD C[w], the polynomial solutions have the parametrization

    **X0=D T^3,**                                        (8)
    **X1=D T^2 S,**                                      (9)
    **X2=D T S^2,**                                      (10)
    **X3=D S^3,**                                        (11)

up to the harmless distribution of nonzero constants. This is the standard twisted-cubic monomial parametrization.

Equations (8)-(11) are equivalent to the earlier UFD parametrization after rescaling S by a cube root of six.

Thus D is the common cone factor and `[T:S]` is the projective twisted-cubic parameter.

## 3. Interpretation of endpoint root multiplicities

At any irreducible factor pi, let

    d=ord_pi D,
    t=ord_pi T,
    s=ord_pi S.

Then

    ord(G,n,q,6r_eff)
      =(d+3t, d+2t+s, d+t+2s, d+3s).                   (12)

The local multiplicity identities used throughout the endpoint-order work are precisely the exponent vectors of this toric parametrization.

For example, away from the defect `r_eff=0` one has `d=s=0`, giving the cubic pattern

    (3t,2t,t,0).                                         (13)

At odd balance order, the spectral Kummer parity forces t even, producing the sixth-power refinement.

## 4. Why the leading equation is saturated

The balance differential equation is tangent to the twisted-cubic cone: `balanced-leading-first-integral.md` proves every primitive solution of the leading balance lies on (4)-(6), after the single constant translation in X3 at `rho=4delta/3`.

Therefore attempting to derive another independent algebraic relation from the SAME leading balance cannot close the branch. The cone has a genuine polynomial family of primitive marked controls.

This geometrically explains the saturation negative control.

## 5. The next-jet problem is a normal-deformation problem

Write the four full hatted coefficient blocks near a balance as deformations of

    (X0,X1,X2,X3)

in the x-direction. The square equation is the first minor (4) plus the prescribed x^rho normal forcing. The bracket equation controls a derivative combination of the normal directions. The scalar carrier is the first nonzero obstruction at total order `5delta`.

Thus the universal higher-band question is:

> can a polynomial curve in coefficient space start on the twisted-cubic cone at BOTH proper-power ends, leave it through the allowed normal directions, and reach the prescribed nonzero scalar carrier while satisfying original polynomial descent?

The beta5 `a=3` and `a=6` next-jet calculations are low-order probes of this single deformation problem.

## 6. Two-ended relevance

The former identification of the global normal defect with naive
square-convolution digit defects is refuted by
`canonical-carry-square-defect-countercontrol.md`. The two-ended support
theorem constrains the actual t-polynomial normal defect between two endpoint
cones; a carry-corrected endpoint image is a separate open object.

The twisted-cubic formulation therefore provides a common algebraic target for:

- zero-end next jets;
- infinity Newton endpoint jets;
- two-ended digit-defect support;
- nonprimitive common-power refinements (higher Veronese-type endpoint cones).

This is the preferred universal abstraction over further root-by-root leading classification.

## 7. Scope

This note is a structural reformulation, not a new contradiction. The cone is singular along its vertex and its normal deformation theory alone need not force a polynomial path to remain on it. The scalar/two-ended equations are essential.
