# Independent Luna review: finite-flat bad-locus completion

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** I found no invalid bridge in the
component-extraction sequence, relative/absolute dualizing conventions,
all-point normalization and resolution formulas, or finite-flat quotient
correction. The result is an exact structural completion for the stated m=7
carrier plus a hostile finite-flat normal control. It yields no new numerical
source bound and no exclusion.

## Frozen inputs and provenance

Reviewed against base 784e9df58475816e482952e86088ec9897f1a29b, not the later
working HEAD. The author freeze records result SHA-256
61712fbe174b58fc5ba8c0e12214d16cb5c3003255c498ba1c2246a4136137dc and
candidate-patch SHA-256
01252544f61decd15c018217e9e64f467fe10130ef58500ec6b74d43285e3c10; both
match. I rehashed every listed input at the frozen base, including the pinned
historical atlas blob; all match. The separate freeze.json records the input
digests and this report's hash.

## Component extraction and dualizing conventions

Let S = O_Γ and C = Y ×_T Γ. In the stated finite-flat carrier, O_C is finite
locally free over S, so ω_(C/Γ) = Hom_S(O_C,S) is the relative dualizing
module. The absolute dualizing module is

    ω_C = Hom_S(O_C,ω_Γ) ≅ ω_(C/Γ) ⊗ ω_Γ.

These conventions are consistent; the absolute factor is not silently
omitted in (A).

For the irreducible plane curve Γ, S is a one-dimensional Gorenstein domain.
Since B → Γ is finite dominant, O_B is torsion-free and hence maximal
Cohen–Macaulay over S. The ideal I_B ⊂ O_C is also torsion-free because O_C
is flat over S; both modules therefore have depth one. Thus
Ext¹_S(O_B,S) = 0. Applying Hom_S(-,S) to
0 → I_B → O_C → O_B → 0 gives (A). The kernel of restriction to I_B consists
exactly of functionals annihilated by I_B, so its identification with
Ann_(ω_(C/Γ))(I_B) is correct. The proof uses the whole scheme-theoretic
fiber and does not require it to be reduced.

On normalization, finite duality and
K_(B̄) = q* K_(Γ̄) + R_q give

    (ν_B* ω_(Bpl/Γpl))_tf ≅ O_(B̄)(R_q + C_B^ω − q* C_Γ).

The conductor signs in (B) are correct. The coefficient equation for e_b−1
is the corresponding local-lattice identity after compatible canonical
representatives are fixed; it does not assert that the unknown lattice
coefficients vanish.

## All-point resolution formula and cancellation

On the smooth common resolution, adjunction gives
K_(B′) = (K_W + B′)|_(B′). Since Γpl is a Cartier plane curve,
K_(Γpl) = (K_(P²) + Γpl)|_(Γpl), and the normalization relation is
K_(Γ̄) = ν_Γ* K_(Γpl) − C_Γ. Subtracting q* K_(Γ̄) yields exactly (C),
including +q* C_Γ. Thus the formula remains valid without pulling back a
possibly undefined canonical divisor from singular Y.

At the generic point of B′, the characteristic-zero DVR map is tame:
m_(B′) = ε_B and j_(B′) = ε_B−1. Hence its coefficient in (C) is
j_(B′)+1−m_(B′) = 0. For other strict transforms above the same affine
target curve, j_D = m_D−1, leaving signed coefficient −1 on their
intersections with B′. Exceptional divisors and divisors above target infinity
retain their actual j_D−m_D; no bound or sign is inferred. The infinity
contribution is included, and
Σ_(b→∞)(e_b−1) = δ_B − #q⁻¹(∞) follows from Σ_(b→∞) e_b = δ_B over C.

## Quotient control and ledger comparison

For A = C[s,t]^(μ₃), u = s³, v = t³, the invariant algebra is free of rank
three over R = C[u,v]. The divisor arithmetic is consistent: on
Y = Spec(A), D_π = 2B + 2B_v and π*Γ = 3B, so
D_π + B − π*Γ = 2B_v. Since 3B_v = div(v) and v|_B has a simple zero,
its Q-Cartier restriction is +2/3[0].

On the toric resolution, the relevant coefficients are
(j,m)_(B′) = (2,3), (j,m)_E = (1,1), and (j,m)_(B_v′) = (2,0). Therefore
K_(W/P²) + B′ − f*Γ = 2B_v′ near the point; B_v′ is disjoint from B′,
so its restriction is zero, as required by q = id and R_q = 0. Meanwhile
ρ*(2B_v) = 2B_v′ + 2/3 E, whose restriction contributes +2/3[0]. The
missing resolution correction is −2/3 E|_(B′) = −2/3[0]. The signs and
cancellation are consistent. This control is finite-flat and normal but is
not an original-plane Keller source with retained open A² and Jacobian one.

The comparison is also accurate: deg(R_q) = 2δ_B−2 is exactly the previously
reviewed Riemann–Hurwitz identity. The m=7 equation
δ_B d_i = 3I_(i,B) + T_(i,B) still contains the full residual contacts;
(A)–(D) concern the component dualizing module and pullback of Γ₃, not a
second copy of the cubic zero divisor. The packet adds an exact component
extraction and an all-resolution adjunction completion, with an explicit
signed correction in the quotient control. It adds no bound on T_(i,B),
δ_B, or μ; no actual-source exclusion; and no JC2 conclusion.

## First remaining bridge

There is no bad bridge inside the formulas at their stated scope. The first
unproved step would be to turn them into a source bound or contradiction:
that requires the actual I_B ⊂ O_C, its normalized dualizing lattice, every
relevant j_D−m_D and incidence with both cubic pullbacks, and the conductor
and infinity data. The finite-flat control supplies none of these for an
actual Keller source. Riemann–Hurwitz continues to give only 2δ_B−2.
