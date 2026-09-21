# The coprime (3,7) two-A4 stratum has one quadratic-shear normal form

21 September 2026. Author proof, pending independent review.
Consumer: the explicit two-A4 septic marked-source Euler exclusion.

## Statement and scope

Suppose an irreducible affine plane curve has a polynomial parametrization
(p(t),q(t)) of degrees (3,7), and has two distinct A4 unibranch singularities.
Then an affine parameter change and an invertible polynomial triangular
target transformation carry it to

    p(t)=t^3/3-t^2/2,
    q_0(t)=t^7-49*t^6/18+28*t^5/15.                    (1)

In particular the whole stated stratum is in this member's polynomial
automorphism orbit. No enumeration or fixed-stratum group theorem is used.
This statement does not by itself exclude the member as a nonproper divisor.

## Derivative factorization

As in the coprime (3,5) adapter, [C(t):C(p,q)] divides both 3 and 7 and
therefore equals one. Integrality over C[p] makes the parametrization the
finite affine normalization. Both A4 points have distinct normalization
preimages where p'=q'=0. These exhaust the two roots of p', so they are
simple. Put them at 0 and 1 and scale/translate the first target coordinate
to obtain the displayed p. Scale the second target coordinate so q has
leading coefficient one. Then

    q'=p' B,             deg B=4, lc(B)=7.

At a simple critical point c of p, write h=t-c. The first non-tangent
cubic coefficient of q is p''(c) B'(c)/3. It is nonzero exactly when
the multiplicity-two branch has characteristic exponent three, an A2 cusp.
An A4 branch therefore requires B'(c)=0. Applying this at 0 and 1 gives

    B'=t(t-1)(28t+beta)

for a constant beta, because B' has degree three and leading coefficient 28.
Integrating,

    B=7t^4+(beta-28)t^3/3-beta*t^2/2+c.                (2)

## Remove the free directions by an actual target automorphism

Replace q by q-(beta/2)*p^2-c*p. Its derivative divided by p' is

    B-beta*p-c=7t^4-28t^3/3.

Integrating once more and removing an additive constant yields exactly
(1). Every target change used here is triangular with nonzero constant
Jacobian and polynomial inverse. The quadratic shear in p has degree six
in the parameter, so it does not change the degree-seven leading term.

For completeness the model has A4, not higher cusps, at both critical
parameters. At t=0, p has order two and q_0 has leading term (28/15)t^5.
At t=1+h put u=p(1+h)-p(1). Removing the tangent and the quadratic term
from q_0 gives

    q_0(1+h)-q_0(1)+(7/3)u-14u^2
       = (28/15)h^5+O(h^6).

Both branches have multiplicity two and first odd characteristic exponent
five, hence are A4. This checks that the necessary derivative constraints
select the intended types in this degree, not a hidden higher stratum.

## Relation to Fable's member and source transport

The member in torsion/37 has

    q_F=t^7+4*t^6/9-229*t^5/30+57*t^4/8-2*t^3/3+t^2-2.

Its exact relation to (1) is

    q_F=q_0+(57/2)*p^2-2*p-2.                         (3)

Thus the source-geometric calculation can use the simpler real form (1)
without changing its affine curve or complete nonproper-set hypothesis
except through the displayed lawful target automorphism.

For an actual Keller map, postcomposition with this automorphism preserves
its generic degree and nonzero constant Jacobian and transports its complete
nonproper set exactly. Applying a marked-source exclusion still requires
that the entire nonproper set be this single component and that the
explicit member's local groups, common retained test and original-source
Euler calculation be independently certified. No statement about additional
components, other degree pairs, or universal JC2 coverage follows here.

Provenance: torsion/37 supplies the tested two-A4 member. This exact
derivative calculation replaces finite rigidity enumeration for this
particular stratum. Historical novelty remains unresolved.
