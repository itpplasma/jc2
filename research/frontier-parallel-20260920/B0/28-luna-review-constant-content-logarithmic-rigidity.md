# Luna review: constant-content logarithmic rigidity

20 September 2026. **INDEPENDENT-PASS-WITH-SCOPE.**

The constant-content lemma in `28-astra-constant-content-logarithmic-rigidity.md`
is correct at its stated affine-plane scope. For commuting polynomial fields
with divergence one, coprime contents `f,g`, and determinant `fg`, the dual
forms are closed. Their difference from `df/f` and `dg/g` lies in both
`f^{-1}C[x,y]` and `g^{-1}C[x,y]`, hence is polynomial; polynomial de Rham
exactness on `A^2` gives the stated `dF` splitting and Jacobian identity.
A rational logarithmic derivative cannot equal a nonzero polynomial across an
irreducible zero or pole, so rational eigenfunctions force `F` constant and
are constant multiples of `f,g`.

The displayed constant-`Delta` fields in `a,b` commute, have divergence one,
contents `a,b`, determinant `ab`, and the stated entire eigenfunctions. After
the polynomial shear, the potential and leading `X`-orbit coefficient are
consistent; the orbit is linearly independent. This is a control, not a
literal polynomial Keller pair: its eigen-coordinates are transcendental and
its RNS rectangles are absent.

The coupled differential-ideal stabilization is a valid finite source
statement, but it neither yields closed target rows nor upgrades Noetherian
source-module stabilization to a constant-coefficient spectral relation. The
cotangent--Rees determinant calculation gives the claimed Smith factors only
after separately supplying the asserted unit entry and nonnegative Rees-lattice
hypotheses in the chosen specialization; the determinant alone does not prove
those hypotheses. It is not used in the surviving logarithmic lemma.

**First unsupported implication:**

    literal RNS polynomial eigenpair + coupled rectangles + Delta=1
    => a constant-coefficient annihilator of the canonical Euler potential.

The reviewed logarithmic splitting does not provide this implication. No B0,
ORIGINAL_DEGREE_ONE, counterexample, or JC2 conclusion follows.

Finite checks: replay the dual-form splitting and coprime denominator step,
the constant-`Delta` field identities and shear potential, the leading orbit
coefficient, and the weighted Smith determinant/nonclosed-row calculation.
