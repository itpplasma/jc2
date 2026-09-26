# Independent review: exact generic R4 mate control

24 September 2026. Reviewer: fresh Luna Low. Verdict: **PASS-WITH-SCOPE**.

## Frozen inputs

- Base: `0a1a239997ab16068ce03f3622cc853ceff9be40`.
- Candidate patch SHA-256: `859c54da418a15b3f98b282bb540aa176d45e40ac5db430be650ab25ccd00ed5`.
- Proof and checker hashes match `freeze.json`; both cited dependency proof hashes also match.
- The checkout has since advanced; this review concerns only the frozen proof packet.

## Audit

The displayed rational function has degree 11: its numerator has degree 11,
its denominator has degree 2, and the numerator is nonzero at both finite
poles. The poles at 0 and 1 are simple; at infinity the pole order is 9.
Differentiating gives

```
v' = -3(t^4-u)^2(9t^4-10t^3+2ut-u)/(8u t^2(t-1)^2).
```

Thus the two finite critical closed points are the indicated quartics, with
indices 3 and 2. Over `C(u)`, `t^4-u` is Eisenstein at `u`. The second
quartic is `(2t-1)u+t^3(9t-10)`; its two coefficients are coprime in
`C[t]`, so it is irreducible as a primitive linear polynomial in `u`, and
hence irreducible over `C(u)` by Gauss's lemma. They are distinct and avoid
0 and 1. The pole numerator values given in the proof are nonzero.

Modulo `R=t^4-u`, `v=u t^2`, so its image has field `C(u,t^2)=C(u,sqrt(u))`
of degree two over `C(u)` and satisfies `v^2=u^3`. The stronger congruence
modulo `R^3` is consistent with the stated multiplicity. The second point
has degree four over `C(u)` because its projection is `u=U(t)`, a rational
function of degree four.

I independently replayed the rational identities in Sage (separate from
the submitted SymPy checker): the derivative factorization, the `R^3`
congruences, and the substitution producing `V` on `S` all hold exactly.
For the `S` image, `U=0` only at `0` and `10/9`; `V` is finite at 0 and
has a simple pole at `10/9` (the numerator quartic there is
`-33275/2187`). Hence the image point `(U,V)=(0,infinity)` has one
preimage, with local degree one. The finite map from `P1_t` to the
normalization of the image therefore has degree one. This verifies that
`U,V` generate `C(t)`, so the `S` point has residue degree one over its
image.

The poles of `U` are `1/2` and infinity. The poles of `V` are `1/2`,
`10/9`, and infinity: the numerator is nonzero at both finite denominator
roots, and the degree difference gives a pole at infinity. Since the
parametrization is birational, the affine image normalization is `P1`
with these three points removed, not `A1`. In particular this candidate
fails the actual R4 condition that `D'^nu` be `A1` with polynomial
projection of degree four.

## Source scope and controls

The reviewed six-passport theorem is an actual-source incidence reduction
for the `mu=11, f=2, r=4` carrier. Its six passports and the five-horizontal
adapter retain the original-plane triad, both actual missing primes, and
special-fibre incidence. This candidate checks only their generic
one-variable mate dictionary: three rational poles; two distinct
irreducible quartic points; cusp value/residue data; and the stated
ramification. It supplies no original-plane triad, no family over the six
special-fibre passports, and fails the `A1` normalization condition before
those extensions are considered.

The older degree-eleven branch-cycle control is weaker in a different
direction: it checks a cover of a line and local meridian/Riemann--Hurwitz
data, but no complete-complement representation or polynomial source.
The new formula is a stronger exact generic rational control, not a
replacement actual-source construction. It cannot be used to promote any
R4 passport to a source or to exclude the complete R4 carrier.

No fatal gap was found in the rational-function calculation or in the
claimed bounded scope. The unresolved adapter remains: impose the actual
`A1` normalization and original-plane incidence/triad identities on the
same mate, or derive a contradiction from those additional data.
