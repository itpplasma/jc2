# Extending finite trace duality to the whole source

22 September 2026. **AUTHOR-PROOF; no independent review.**
Author: `a1_cross_lane_strategy_max`.
Writing base: `3a2a7c85f70562854d192c2f21321d0ce0d8c052`.

The canonical-module attempt does not produce A1 integrality. Its first
missing map is already a finiteness criterion, even before compatibility
with either target derivation is imposed. The elementary lemma below makes
that threshold precise for a reviewer deciding whether to reopen this route.

## Carrier and attempted producer

Retain the original rings

    R=C[P,Q] subset S=C[x,y], K=Frac(R), L=Frac(S),
    A=the integral closure of R in L, mu=[L:K].

The actual finite normalization is `Y=Spec(A)`, with the whole original
plane `X=Spec(S)` open in `Y`. All comparisons take place in this same
field. The finite trace-dual module is

    A^vee={b in L : Tr_(L/K)(b A) subset R}.

The established canonical interface is

    A subset A^vee subset S,       D_P(A),D_Q(A) subset A^vee.

It uses the original source being etale at every retained divisor. The
source has a trivial canonical module, constant units, and two commuting
polynomial target lifts. The proposed additional step was to use this whole
source information to extend a nonzero member of `Hom_R(A,R)` to an
`R`-linear map `S -> R`. Such a map would feed the reviewed de Rham
coefficient-descent consumer, if it were also normalized and compatible
with the lifts. The following checkpoint removes those extra requirements.

## A nonzero functional forces finiteness

**Lemma.** Let `R` be a Noetherian domain and `S` a domain algebra over `R`.
Suppose `K tensor_R S=L` is a finite field extension of `K=Frac(R)`.
Then

    Hom_R(S,R) != 0  if and only if  S is finite over R.       (1)

No derivation, normalization, separability, or prescribed value at one is
required.

**Proof.** Suppose `p:S -> R` is a nonzero `R`-linear map. Its localization
is a nonzero `K`-linear functional `p_K:L -> K`. Choose a `K`-basis
`b_1,...,b_mu` of `L` with every `b_i` in `S`, and define

    Phi:S -> R^mu,       Phi(s)=(p(sb_1),...,p(sb_mu)).        (2)

This map is injective. If `Phi(s)=0`, linearity gives `p_K(sL)=0`. For
`s!=0`, multiplication by `s` is a bijection of the field `L`, contradicting
`p_K!=0`. Thus `S` embeds in the Noetherian module `R^mu` and is finite
over `R`.

Conversely, if `S` is finite, choose any nonzero `K`-linear functional
on `L`. Clear its values' denominators on finitely many `R`-module
generators of `S`. A nonzero scalar multiple restricts to a nonzero
`R`-linear map `S -> R`. This proves (1). QED.

For the actual Keller carrier, the localization hypothesis holds:
`K[x,y]` is a finite-dimensional domain over `K`, hence a field, and
equals `L`. Therefore a nonzero `R`-linear map `S -> R` alone makes the
Keller map finite. Its connected finite etale analytic cover of `C^2`
has one sheet, and normality of `R` gives `R=S`. Both source coordinates
then belong to the literal target ring; algebraic independence verifies
the other two inverse identities. This conclusion is dimension independent.

In particular, the reviewed coefficient-descent theorem may add the
equivalent condition `Hom_R(S,R)!=0`. A normalization `p(1)=1`, cochain
compatibility, and commutation with the target lifts remain useful for
identifying a proposed map, but are unnecessary for this implication.

## The exact failure of canonical trace extension

In the characteristic-zero field extension, every localized functional
has the form `s |-> Tr(bs)` for a unique `b in L`. Suppose one nonzero
`b` had

    Tr(b S) subset R.                                        (3)

Since `A subset S`, equation (3) applied to every product `sa` gives

    b S subset A^vee.                                       (4)

The finite module on the right would contain an isomorphic copy of `S`.
This is also a direct proof of the forward implication in (1) on the
normalization carrier.

The admitted A1 missing prime gives an exact valuation diagnosis. On the
original field, `v_M(x)=-q<0`, whereas the trace-dual lattice has lower
bound `v_M(A^vee)>=1-e`. For every fixed nonzero `b`, the sequence

    v_M(b x^N)=v_M(b)-Nq

eventually violates that bound. Therefore (4) cannot hold. Equivalently,
some `a in A` makes `Tr(b x^N a)` nonregular on the target. This conclusion
retains possible cancellations in the scalar trace: it does not assert
that `Tr(b x^N)` itself has a pole for every large `N`.

Thus finite canonical duality supplies many functionals on `A`; extending
even one nonzero functional to the entire original source requires the
unproved global step. Multiplying trace by a fixed rational coefficient,
including a source canonical unit, cannot repair an existing missing prime.
No replacement of the literal target ring is involved.

## Canonical classes and the reviewed two-polar exclusion

The calculation in `docs/finite-boundary-carrier.md`, Section 6, already
gives the free missing-prime basis of `Cl(Y)` and

    [K_Y]=sum_M (e_M-1)[M].                                 (5)

Torsion of this class would eliminate ramification and give inversion.
Triviality of its restriction to `X` supplies no torsion conclusion: every
missing-prime class restricts to zero there. Finite freeness over `R` is
also distinct from a trivial canonical class on `Y`.

The reviewed two-polar continuation supplies the stronger information in
its stated genus-zero, two-pole scope. It constructs the entire actual
normalizer as `xi eta=h(u)` and exhibits a nowhere-zero canonical form on
its smooth locus. Restriction to the whole source then makes its volume
ratio a constant unit and yields the Euler-derivation contradiction. No
such global canonical generator or presentation has been produced for
the remaining A1 carrier. That successful source-unit argument therefore
cannot be inserted before its conic construction.

## Higher-dimensional calibration and handoff

The actual C3 control has a smooth finite free normalizer, polynomial
source lifts, and a trivial whole-source canonical module with constant
units. On its `c!=0` chart,

    a=(c t^3-2t^2+b t)/2,
    d=3c t^2-4t+b,       x=2/d.

At the generic ramification prime `d=0`, the trace-dual valuation bound is
`-1` and `v(x)=-1`. For every fixed nonzero multiplier `b_0 in L`, the
elements `b_0 x^N` eventually leave the trace-dual lattice. Multiplying by
an appropriate integral element then detects a nonregular trace, exactly
as above. Hence the canonical data and the coordinate lifts do not give
the attempted extension in this control. A successful plane proof still
needs a genuinely two-dimensional producer.

MODE / RESULT: REPAIR; the trace-extension checkpoint is sharpened to (1).

FIRST GAP: construct a nonzero target-ring-linear functional on the whole
original source, or produce a global canonical trivialization by information
not already present in the C3 control. Neither construction is obtained.

SURVIVING CONDITIONAL SUFFIX: any such functional gives finiteness and all
four inverse identities; any actual A1 monic relation still feeds the
reviewed retained-reciprocal contradiction.

NON-CLAIMS: no new source class is excluded, no literal `u`-integrality is
proved, and unrestricted JC2 remains OPEN. This note supplies no finite-jet,
moment, or derivation-stable-module substitute for the missing producer.
The elementary lemma uses no computer calculation and has not received an
independent review. No authoritative file or Git index entry was changed.

Frozen source SHA-256 values:

    docs/finite-boundary-carrier.md
      6e2f9611466bd81070350c93b1881a73ad53ede1af10df59b461e5eabddeb9a1
    docs/control-normalization.md
      6f1d395498899927dd7a4ebea6fa3343e53e38d31cb2f975c287bfaffd6c14e5
    ../a1-literal-integrality-max/proof.md
      dd02cbbd56d01df74a5c657734424b57b0b2edad7e46c40d539941540652e5f3
    ../singular-chart/review-luna/review.md
      47f7cad698f8624ea6aaac36a771c5a85c89bab709a188e052a8819d88516a27
    ../de-rham-feec-max/proof.md
      6dd79b6a675f7e9d03ac3219d1f68e152fde9adc66aae7de955ee1a2833ada00
    ../de-rham-feec-max/review-astra/review.md
      884bc92133a009e077d6b52cb165ba37588977310cbd404a21317240ac382ea6
    ../two-polar-source-sections/continuation-max.md
      ceafae0abd0a5413649285b752207e55448639631b012919891a23fe78477717
    ../two-polar-source-sections/review-source-astra/review.md
      a9a49d50b460c2418d65996756458be2a106856d86a6139877901b6973469629
    ../two-polar-source-sections/review-conic-astra/review.md
      056466b1f67d52cbf9bf7d53732874360ca183939d4476ab4dc37f8122920ea5
