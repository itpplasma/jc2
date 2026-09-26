# Independent review: endpoint conductor calculation

**Verdict: PASS WITH SCOPE.** The claim that the endpoint multiplier generates
the conductor is correct, conditional on the exact endpoint Jacobian identity
and the cited primitive-eliminant gradient identity. It proves unfiltered
membership `lambda H(p,q) in C[p,q]`; it says nothing about a representative
of bounded total target degree, nor about any uniform degree obstruction.

The frozen result SHA-256 is
`81399acc4a83148a9aaf48e0fa418c2b84fae34b0b48e1d53f5be3aad9c265c4`, matching
`freeze.json`; its recorded base `90750cb369d9e131233f9229550251d90884e213`
is the checkout HEAD. Both cited input hashes also match the freeze.

Put `a=P_y(x,0)`, `b=Q_y(x,0)`, `p=P(x,0)`, and `q=Q(x,0)`. Restricting
`J(P,Q)=1` gives `p'b-aq'=1`, hence `(p',q')=C[x]`. The endpoint image kernel
is the height-one prime `(ell)` in `C[U,V]`. Differentiating `ell(p,q)=0`
gives `ell_U(p,q)p'+ell_V(p,q)q'=0`. Since `p'` and `q'` generate the unit
ideal, this syzygy is uniquely
`(ell_U(p,q),ell_V(p,q))=lambda(q',-p')` for a polynomial `lambda`.
Restricting the cited eliminant gradient equation and differentiating
`E0=ell H` on the endpoint then gives
`E1(p,q)(q',-p')=H(p,q)lambda(q',-p')`. The vector `(q',-p')` is nonzero,
so cancellation in the domain `C[x]` proves `E1(p,q)=lambda H(p,q)`. This
step does not divide by values at singular preimages.

Here `A=C[p,q]` is an affine domain of dimension one. A nonconstant endpoint
coordinate makes `x` integral over its polynomial ring (rescale its
polynomial equation to be monic), so `B=C[x]` is finite over `A`. For
birationality, let `K=Frac(A)` and `A'` be its integral closure in `K`.
Every element of `A'` is integral over `A`, hence lies in integrally closed
`C[x]`; also `C[x]` is integral and finite over `A'`. Lüroth gives a rational
function field `K=C(h)`, so the smooth projective compactification of
`Spec(A')` is `P1`. The finite map from the x-line extends to `P1`; all finite
x map into `Spec(A')`, so the target boundary has just one point (surjectivity
of the projective finite map rules out an empty boundary). Its unique pole
preimage is infinity, hence `A'=C[h]` with `h` a polynomial in x. If
`[C(x):K]>1`, then `deg h>1`, and `h'` divides both `p'` and `q'`, contrary
to their unit ideal. Thus `K=C(x)`, and `B` is the normalization of `A`.

For the conductor calculation, `A` is a plane hypersurface, hence Gorenstein,
with rational dualizing differential `eta=dU/ell_V=-dV/ell_U` wherever the
displayed denominator is nonzero. Pulling back the first expression gives
`p' dx/ell_V(p,q)=-dx/lambda`; if `p'` vanishes identically, then `p` is
constant, `q'` is a unit by `p'b-aq'=1`, and the second expression instead
gives `-q' dx/ell_U(p,q)=-dx/lambda`. These are identities of rational
differentials; denominators need only be nonzero generically. Finite duality
for the finite normalization identifies `Hom_A(B,omega_A)` with `omega_B`.
Inside rational differentials, `Hom_A(B,A eta)=(A:B)eta`, while
`omega_B=B dx`. Since `eta=-dx/lambda`, this yields `(A:B)=lambda B` (the
sign is a unit). This includes the smooth case, where both ideals are the
unit ideal. It uses no smoothness assumption on the image.

As `H(p,q)` lies in `A` and the conductor is an ideal of `B` contained in
`A`, `lambda H(p,q)` lies in `A`. The frozen conclusion is therefore valid
for unfiltered membership. The exact scope excludes membership in
`A_{<=d}`: conductor membership supplies no bound on the least total degree
of a target representative. No filtered nonmembership, degree exclusion, or
source-pair existence claim follows.
