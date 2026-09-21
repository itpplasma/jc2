# BP22 source-global guards: missing divisors and the canonical module

21 September 2026. GPT-6 Astra Pro. AUTHOR derivation; independent review pending. Classical ingredients and elementary deductions are not claimed as novel. Initial source dossier `3cff7594e2d0a4ab290086e6334fedfb9c0f0963`; no universal JC2 implication is proved here.

## 1. Exact source and a classical class-group lemma

Let `Y` be a normal integral complex variety containing an open `X` isomorphic to the WHOLE affine plane. Let `M_1,...,M_k` be all codimension-one irreducible components of `Y\X`. In the intended application `Y` is the original finite normalization of the target in `C(x,y)`, not an auxiliary finite cover.

**Lemma (classical localization argument).** The map

    Z^k -> Cl(Y),   (n_j) |-> sum_j n_j [M_j]

is an isomorphism.

Proof. Every Weil divisor on `Y` restricts to a principal divisor on `X`, because `C[x,y]` is factorial. Subtract the divisor of that same rational function on `Y`. The difference is supported on the `M_j`, proving surjectivity. For injectivity, suppose `sum n_j M_j=div_Y(h)`. Its restriction to `X` has divisor zero. On the normal plane, both `h` and `h^-1` are regular by the height-one criterion. Thus `h` is a unit of `C[x,y]`, hence a nonzero constant. Its divisor on `Y` is zero, so every `n_j=0`. QED.

No smoothness, factoriality or Gorenstein assumption on `Y` is used. This is a statement about Weil classes, not an identification of every Weil divisor with a Cartier divisor. Codimension-two omitted sets do not create a divisor-class relation; the intended Keller application separately retains its no-isolated-omission hypothesis.

In particular no nonzero divisor supported only on the missing primes has a torsion class. To use this as an obstruction one must PRODUCE a nontrivial class relation from independent source structure. The lemma does not produce one.

## 2. Conditional canonical-module consumer

For the actual finite normalization `pi:Y->A2`, let `a_j` be the normal ramification index at `M_j`. The characteristic-zero height-one different calculation in the separate C-to-A packet gives the canonical Weil class

    [omega_Y] = sum_j (a_j-1)[M_j],

because the target canonical class is trivial and the retained source is etale. This use requires the actual finite map, tame height-one calculation and rank-one reflexive canonical module; it is NOT a claim that the different ideal is globally principal.

**Conditional consequence.** If an independent argument forced `[omega_Y]` to be torsion in `Cl(Y)`, the lemma would force every `a_j=1`. At all retained primes the index is already one. The finite normalization is then unramified in codimension one. One may finish using the appropriate reviewed purity/finite-etale-plane consumer, or the actual monodromy: every component meridian acts identically, its normal generators kill the full connected complement action, and hence the original degree is one. The final polynomial inverse conclusion still consumes the repository's exact degree-one suffix.

The new OPEN implication is precisely global canonical-class torsion, or some OTHER nonzero missing-divisor relation. It is not supplied by the class-group lemma, by the different dictionary, or by the fact that the Jacobian is constant on the open plane. No independent review or producer is asserted.

## 3. Guards against an invalid shortcut

Finite flatness of `pi` makes its algebra and trace dual finite projective over the TARGET ring. This is not a source-linear trivialization of the canonical module over `O_Y`. Similarly, a determinant/norm relation in the target class group is not a relation in `Cl(Y)`. A principal target discriminant does not make its individual source ramification divisors principal.

Local Gorensteinness only makes the canonical module locally invertible; it does not force its global line bundle class torsion. Being Q-Cartier is not the same as having a torsion global Weil class. A source-linear trivialization or torsion relation must be constructed, not renamed.

The omitted-divisor argument fails for localized controls for an explicit reason. For `Y=A2_(s,t)` and `X=D(s)=G_m x A1`, the missing divisor `(s=0)` is principal, while `s` is a nonconstant unit on `X`. This is not a counterexample to the lemma, whose open subset is the whole plane. It shows why whole-plane units contain information absent from local exact-volume calculations.

Suggested bounded test for the existing algebraic owner: determine whether the two lifted polynomial target derivations or a pairing on the ACTUAL trace-dual module impose a SOURCE-linear class relation. If the construction only yields target freeness or a norm identity, record that failure and stop this test. Do not launch a new broad class-group programme without checking the repository's historical routes.

## 4. Primary source checks and scope

The following primary statements were read online on 21 September 2026. Their standard ingredients are used only at the stated scope; none is cited as a new source-forcing theorem.

- Stacks 0AVB: finite reflexive modules over a Noetherian normal domain are the intersection of their height-one localizations. https://stacks.math.columbia.edu/tag/0AVB
- Stacks 0BE9: normality/local factoriality and the comparison of Picard and Weil class groups; it does not trivialize the global class group of the normalizer. https://stacks.math.columbia.edu/tag/0BE9
- Stacks 0BWI: derivative formula for the different of a monogenic quasi-finite algebra, used after the appropriate tame height-one reduction in the separate Route A proof. https://stacks.math.columbia.edu/tag/0BWI
- Stacks 0BJF: finite locally free discriminant criterion for etaleness. No emptiness of the actual discriminant is inferred merely from its principal target equation. https://stacks.math.columbia.edu/tag/0BJF

The localization lemma above is reconstructed directly rather than attributed to a misidentified tag. The separate Route A file is `research/route-A-20260921/CA-663c97d4-astra/01-different-and-trace-saturation.md`; its full source/duality bridge still has its recorded AUTHOR status. Novelty is unresolved; this packet is an exploratory conditional consumer and a control against confusing the target and source modules.
