# A relative polynomial de Rham realization of the trace-generation defect

**AUTHOR-LEVEL — pending independent Astra xhigh review.** 26 September 2026.
Consumer: `W16_SCOPE_ASSEMBLY`. Mode: DISCOVER/FALSIFY. No promotion.

**Result: a new exact sequence and a narrowed mechanism.** The actual polynomial
source supplies an explicit relative differential complex whose first cohomology
surjects onto `T`. Source de Rham acyclicity constructs this obstruction space;
it does not annihilate it. The sharp quotient germ also globalizes to an exact
finite-normalization control. Its natural étale open has exact volume, both
regular commuting derivations and vanishing `H^2`, but is a Laurent cylinder,
not a polynomial plane. This falsifies a vanishing argument using those weaker
inputs. No actual Keller source is constructed or excluded.

## Frozen inputs and exact scope

Base commit: `8d79d4c75b1371c08145689836c485408e20c8ab`.
Frozen author input:
`/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-3/pivot-trace-inputs/worker-5-result.md`.
Its SHA-256 is
`2b62f3b2a383ef8642e9d21f2c7e3a498a64863b2910a48e61e8e0a0c5ce6150`;
its frozen input-patch SHA-256 is
`6c1735342a2ef13da29eaf8eb4ae877eb78b4fb54e63206375bfc9462af6c65b`.
`freeze.json` records the exact new result/checker hashes and worktree patch
hash; `candidate.patch` freezes these new files against the stated base.
The earlier point lower bound remains an author input under separate review.
The exact sequence below does not depend on that point theorem.

Use one unchanged pair `P,Q in S=C[x,y]`, with `J(P,Q)=kappa != 0`.
Put `R=C[P,Q]`, `L=Frac(S)`, and let `A` be the actual finite normalization
of `R` in `L`. Use the actual open `X=Spec(S) in Y=Spec(A)` and every
missing height-one prime `p_i`. Write

    C = A^vee,  J = A delta_P(A) + A delta_Q(A),  T = C/J,
    Omega = dP wedge dQ = kappa dx wedge dy,
    V = delta_P(A) + delta_Q(A)                 (C-vector-space sum).

Here `delta_P=J(-,Q)/kappa`, `delta_Q=J(P,-)/kappa` are commuting
polynomial derivations. The reviewed trace-dual theorem and its localization
repair supply `A subset J subset C subset S` and `J**=C`. In particular
`T` has finite length. **V is not silently replaced by its A-span J.**

## 1. The source-global complex and its actual maps

Consider the following complex of **complex vector spaces**:

    Q^0 = S/R  --d0-->  Q^1 = (S/A)^2  --d1-->  Q^2 = S/C,
    d0(h+R) = (delta_P h+A, delta_Q h+A),
    d1(a+A,b+A) = delta_P b - delta_Q a + C.                 (1)

The maps are well-defined: derivatives of `R` lie in `R`, derivatives of
`A` lie in `C`, and the two derivations commute. There is no assertion of
A-linearity. Starting degree zero with `S/A` would generally be invalid:
`delta_P(A),delta_Q(A)` need not be contained in `A`.

For a cocycle `(a+A,b+A)`, its differential before taking the last quotient
is an element of `C`. Define

    Theta: H^1(Q) -> C/V,
    [(a+A,b+A)] |-> delta_P b - delta_Q a + V.               (2)

Then `Theta` is an isomorphism, and it gives the exact sequence

    0 -> J/V --iota--> H^1(Q) --Psi--> T -> 0,              (3)
    Psi([(a+A,b+A)]) = delta_P b - delta_Q a + J.

An explicit inverse to (2) is useful. For `h in C subset S`, integrate
coefficientwise in the **original source variable x**:

    I_h(x,y) = integral_0^x h(t,y) dt,
    eta_h = kappa I_h dy = a_h dP + b_h dQ,
    a_h = kappa I_h delta_P(y),
    b_h = kappa I_h delta_Q(y).                             (4)

These are source polynomials, `d eta_h=h Omega`, and
`Theta^{-1}(h+V)=[(a_h+A,b_h+A)]`. Thus `iota(j+V)` is given by (4)
with `h=j`; this is a map on the stated quotient, not a choice of an
A-valued primitive.

**Proof.** The target frame is a basis of `Omega_S^1`, because its
Jacobian is the nonzero constant `kappa`. Changing `(a,b)` by an element
of `A^2` changes its curl by an element of `V`. Changing the cocycle by
`d0(f+R)` changes its curl by zero. Formula (4) proves surjectivity.
If its curl belongs to `V`, subtract an `A^2` pair with that same curl.
The remaining polynomial one-form is closed. It is `df` for some `f in S`:
for a closed form `r dx+s dy`, integrate `r` in x and then integrate the
remaining y-only coefficient in y. This proves injectivity. Finally
`V subset J subset C` gives (3).

Equivalently, (1) is the quotient of polynomial de Rham by the subcomplex
`R -> A dP+A dQ -> C Omega`; its last cohomology is `C/V`.
The proof used polynomial primitives only in `S`, never in `A`.

This complex retains **all** boundary primes. Normality/reflexivity give
injective maps

    S/A -> direct_sum_i L/A_(p_i),
    S/C -> direct_sum_i L/C_(p_i),                          (5)

using the actual complete list. On `X`, the relevant lattices are already
regular, so zero in every displayed component means membership in `A` or
`C`, respectively. The derivative map on principal parts is well-defined
because `delta_P(A_(p_i)),delta_Q(A_(p_i)) subset C_(p_i)` by the quotient
rule. Formula (1) therefore asks for simultaneous boundary compatibility,
with polynomial exact-form changes coupled across all primes.

Conditional on the frozen point theorem, (3) forces
`dim_C H^1(Q) >= length(T) >= sum_z (N_Hilbert(z)-2)` over distinct actual
cyclic quotient points. This is a lower bound, not a contradiction; `H^1(Q)`
and `J/V` need not be finite-dimensional. The missing upper bound is now a
specific relative differential question. Ordinary `H^2_dR(S)=0` has already
been fully used to construct (2).
