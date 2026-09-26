# Rational-slice and complete-curve audit

26 September 2026. Consumer: `W16_SCOPE_ASSEMBLY`. Independent Luna worker
audit: PASS WITH SCOPE for `proofs.md` sections 1–3 and
`architecture-fallbacks.md` C1–C2. This is a review of conditional lemmas;
it supplies no actual-source adapter or W16 exclusion.

The rational-slice criterion is valid: for a characteristic-zero differential
field `(K,delta)` with constants `C`, the constants in `K(T)` under
`delta+partial_T` are exactly `C` iff no `u in K` satisfies `delta(u)=1`.
For a nonconstant rational first integral `A/B` in lowest terms, invariance
forces `A | D(A)` and `B | D(B)`. Since `D` does not raise `T`-degree, the
common logarithmic derivative lies in `K`; normalizing either positive-degree
factor to be monic makes it `D`-constant. Its next-to-leading coefficient
then gives a rational slice. The converse follows from the first integral
`T-u`.

The finite-extension constant-field lemma also checks: in a finite algebraic
extension of a differential field with algebraically closed constants `C`,
differentiating the minimal polynomial of a constant forces its coefficients
to be constants, so the extension constants remain `C`. A nonzero rational
time change preserves constants and first integrals, but does not preserve
eigenvalues or divergence.

For the Hamiltonian family `D=lambda*E+c*delta`, `H=y^a-x^b`,
`epsilon=ab-a-b>0`, the Kummer substitution `t^N=H`, `u=x/t^a`,
`v=y/t^b` gives `v^a-u^b=1`. Rescaling produces
`delta_0+partial_T`, with
`delta_0=a*v^(a-1)partial_u+b*u^(b-1)partial_v`. The dual form is
`omega=du/(a v^(a-1))=dv/(b u^(b-1))`. It is regular on the affine curve.
At every one of its `g=gcd(a,b)` infinity branches,
`ord(u)=-a/g`, `ord(v)=-b/g`, and
`ord(omega)=epsilon/g-1>=0`. The Kummer extension has finite degree
`epsilon`, and the original ratio remains embedded; hence the family has
constant field `C`. The `epsilon>0` condition is real: for `(a,b)=(2,2)`,
`(x+y)(x-y)^3` is a nonconstant first integral.

The pole-bounded exactness criterion C1 is exact. If a rational differential
has pole order `m_p` at `p`, a primitive can have pole order at most `m_p-1`,
so exactness is precisely membership in `d L(D_omega)` for
`D_omega=sum max(m_p-1,0)p`; a complete basis and differential matrix are
required. Nonzero residues and a nonzero holomorphic form are quick
obstructions. Vanishing residues alone is insufficient: on
`y^2=x^3-x`, `x dx/y` has a double pole with zero residue at infinity, but
`L(infinity)=C`, so it is not exact. Trace commutes with the derivation, so
an exact pullback through a finite cover would descend a primitive to the
base curve.

Hostile controls: on `C(u)` with `delta=d/du`, the form `du` is exact and
`T-u` is a first integral; the elliptic second-kind form above defeats any
residue-only exactness test. Both confirm the stated hypotheses matter.

The remaining adapter is source-specific. For one unchanged actual pair
`P,Q`, derive a stable `K(T)` from the complete source derivation, prove the
finite extension and rational multiplier on generators, then compute the
actual dual form at every finite and infinite place. A generic leading-form
resemblance does not provide this. Next falsifier: test one admitted
same-source chart for these exact field identities and the complete
`d L(D_omega)` membership certificate, retaining all degenerations.
