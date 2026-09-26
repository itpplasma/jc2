# Independent review: fixed n=2, J2, and the R4 obstruction

**Verdict: PASS WITH SCOPE.** I independently reconstruct the stated affine low-row/membership locus and the mandatory R4 pole. The finite certificate is valid for `n=2, a=2, b=5` and the displayed first-layer family only.

## Frozen input and replay

The packet pins base `5da28be119c8afb80f635b8c156c632b2e59416b`. Every digest listed in its `freeze.json` matches, including the three artifact hashes and the worktree patch digest. The patch applies with `git apply --check` and applies successfully to a temporary extraction of that exact base. The exact verifier exits 0 and prints its five expected PASS/locus lines. Provenance records the current checkout separately; it was not substituted for the pinned base.

## 1. Low-row and membership locus

Put `R=(s-2)^3(s-5)^3`. The normalization gives `A0=R^4`, `B0=R^10`, `G0=R^7`; the displayed `A1=8(s-2)^2(s-5)^2 s^18`. The first power row gives `B1=(5/2)R^6 A1`; the second gives `B2=(5/2)R^6 A2+(15/8)R^2 A1^2`. Thus `R1=R2=0` hold for the corresponding same-array coefficients.

For arbitrary polynomial `T=A2`, the two membership numerators are exactly `H^P_6=u^18 T(1/u)-7u^20 A1(1/u)+28u^22 A0(1/u)` and `H^Q_18=u^54 B2(1/u)-19u^56 B1(1/u)+190u^58 B0(1/u)`. Requiring both to have no negative powers, with unrestricted finite-degree polynomial `T`, yields precisely

`T=Σ_{i=0}^{18} c_i s^i +1568 s^19+28 s^20`, with arbitrary `c_i∈Q`.

This follows by linear coefficient elimination: the first numerator bounds/couples the top coefficients; the second numerator fixes the degree-20 and degree-19 coefficients, and all degrees above 20 vanish. The packet verifier solves a degree-32 generic polynomial system and returns exactly this affine solution, with no remaining free coefficients beyond `c_0,…,c_18`.

## 2. Same-array J2

The first Jacobian row fixes `G1=R^7 Z+(7/4)(G0/A0)A1`, with the displayed `Z`. Substitution into J2 with

`G2=R^6((13/8)A1 Z/R^3 +(21/32)A1^2/R^7 +(7/4)A2/R^3)`

makes J2 an identity for arbitrary differentiable `A2`; in particular the `A2` contribution is the actual `+(7/4)R^3 A2` in `G2`, and the derivative terms cancel in J2. It is not a separately selectable coefficient. For every polynomial on the affine locus, `G2` is polynomial. The verifier also checks a concrete member against R2, J1, J2, both membership conditions, and polynomiality.

## 3. Formal R1…R4 binomial expansion

In `Q(s)[[z]]`, `A/A0=1+Σ x_i z^i`, `x_i=A_i/A0`. Since `B0^2=A0^5` and the constant term of `B/B0` is 1, the coefficient equations R1 through R4 force the unique formal root `(B/B0)=(A/A0)^(5/2)`. Expanding through order four gives

`[z^4]= (5/2)x4 +(15/4)x1 x3 +(15/8)x2^2 +(15/16)x1^2 x2 -(5/128)x1^4`.

This uses the same arrays and the branch with constant coefficient 1; it is not an extra ansatz.

## 4. Unavoidable pole and R28 status

At `x=s-2`, `ord(A0)=12`, `ord(A1)=2`, `ord(B0)=30`, hence `ord(x1)=-10`. For arbitrary polynomial `A2,A3,A4`, each `ord(x_i)≥-12` for `i=2,3,4`. The five summands in the displayed fourth coefficient have orders respectively at least `-12,-22,-24,-32`, and exactly `-40` for `-(5/128)x1^4`. The order `-40` term is unique and cannot cancel. Therefore `ord(B4)=ord(B0)+(-40)=-10`, contradicting that the actual array coefficient `B4` is polynomial. This is independent of all coefficients of `A2,A3,A4`, and consequently of the membership parameters.

R28 is correctly identified as the same-array coefficient equation `[z^28](B^2-A^5)=G2` (the z^26 Jacobian prefactor supplies this target row). It has no polynomial array to act on because R4 has already ruled out every complete array. No separate R28 algebra is needed for this empty-locus implication.

## Scope

This review certifies only the fixed `n=2`, `a=2`, `b=5` instance with `R=(s-2)^3(s-5)^3` and displayed `A1=8(s-2)^2(s-5)^2s^18`, as requested. The stated local-order extension to the displayed `H(2)H(5)≠0` first-layer family is consistent with the same proof. It establishes no result for other first jets, general n, chart admission, source transfer, W16 as a whole, or JC2. This is a scoped finite no-go, not a promotion of broader status.
