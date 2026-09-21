# Independent review: integral vanishing-cycle saturation

Date: 2026-09-21.  Review mode: proof-audit / primary-source applicability.
No repository or Git state was changed.  The research checkout was dirty; the
immutable source below, rather than its worktree, was reviewed.

## Frozen inputs

Candidate (read with `git show`, not from the worktree):

* `de310fe884986dcb74ab62e42901c88fd5359853`
  (`research/frontier-parallel-20260921/UNIFORM/parity-spectral/03-integral-
  vanishing-cycle-basis.md`), file SHA-256
  `ceddf0440b67e2b50e873df39cf066ee52f6138359036619adc9076ad7232a1c`.
  The same file occurs at author commit `aee00b592ea220f420e9bf7448a6aecaa455e0ec`.
* Neumann--Norbury, *Unfolding polynomial maps at infinity*, arXiv
  `math/9910054v1`, PDF SHA-256
  `959416a9e82bb230c1ea011bd5cb818e9e90b7de625f2f7aa9358c9fbd05e203`.
  Primary URL: <https://arxiv.org/pdf/math/9910054>.
* The conditional C/211 application was not reproved here.  The frozen file
  at the same source revision has SHA-256
  `c0f74a1e2f2e61389480a36eb5de62df21794fa91d5777acfca7ffa99b199b34`.

## Verdict

**VERDICT: PASS, with a notation/scope clarification.**  The new saturation
lemma is correct in the stated polynomial-fibre scope and does not require a
no-infinity or good-at-infinity hypothesis.  Its output is an integral basis
of `H_1(F;Z)`, not a global monodromy identification.

The only required wording clarification is to say explicitly that each
selected fibre is in Neumann--Norbury's isolated-finite-singularity setup
(and reduced; this is automatic for the intended irreducible nodal fibres).
Their theorem permits arbitrary Milnor pieces at infinity.  The printed
Theorem 2.3 target `V_q(F)` is resolved by its proof and Theorem 3.1 as the
`V_q(c)` summand belonging to the selected value; the candidate should cite
that notation carefully.

## Exact primary import

Definition 2.1 of the paper sets

    V_q(c) = ker(H_q(F;Z) -> H_q(N(c);Z)),

where `c` ranges over the irregular values and paths identify all nearby
regular fibres with a reference regular fibre.  Theorem 2.2 (PDF p. 3) says,
for `q>0`, that the maps from all `V_q(c)` induce an integral direct-sum
isomorphism

    direct_sum_{c in Sigma} V_q(c) ~= H_q(F;Z).

No tameness-at-infinity assumption occurs in this theorem.  A finite nodal
value is necessarily irregular: once Theorem 2.3 below is applied, its node
relative group injects nontrivially into `H_1(F)`.

For a selected fibre with isolated finite singularities, the paper defines all
finite Milnor fibres and all noncompact Milnor fibres at infinity.  Theorem
2.3 (PDF p. 5) states that, for `q>=1`, variation followed by inclusion

    (v_i)_q: H_q(F_i(c), partial F_i(c);Z) -> H_q(F;Z)

is injective and the direct sum over *all* such pieces is the `V_q(c)`
subgroup.  The statement is deliberately allowed to have singularity at
infinity.  The proof at PDF pp. 10--11 identifies the target with `V_q(c)`;
the occurrence of `V_q(F)` in the theorem display is a notational typo or
abbreviation, not a second global summand.

## Local node calculation

At an ordinary node, analytic coordinates give `uv=t`.  A nearby local fibre
is an annulus `A`; its relative group `H_1(A,partial A;Z)` is `Z`, generated
by a proper spanning arc.  The local monodromy is one Dehn twist about the
annular core.  Applying `C -> C-h_#C` to the spanning arc gives, up to sign,
one copy of the core, not a multiple.  Therefore the finite-node summand
maps by `(v_i)_1` to the primitive transported node-core class.

For a selected value `c_i` with `N_i` disjoint nodes, Theorem 2.3 therefore
gives an injected direct sum `Z^(N_i)` inside `V_1(c_i)`, even when the same
fibre has additional infinity Milnor pieces.  The word “direct” is important:
the theorem rules out relations between these finite node classes and the
infinity classes at that value.

## Saturation argument

Apply Theorem 2.2 to all irregular values, and retain only the finite-node
subgroups from the selected values.  The preceding direct decompositions show
that their sum is a direct summand

    Z^(N_1+...+N_k)  <=  H_1(F;Z).

For a connected smooth affine curve, `H_1(F;Z)` is free abelian.  If
`b_1(F)=N_1+...+N_k`, the complementary direct summand has rank zero and is
therefore zero.  The selected transported node cores consequently form a
Z-basis.  This is the exact rank-saturation step: any remaining infinity
relative `H_1` summand is forced to vanish algebraically, without assuming
that infinity is tame or that the infinity pieces are collars.

It does not follow that an infinity mapping class is trivial: a homologically
invisible boundary-supported twist can remain.  It also does not identify a
global monodromy product or give a geometric spectral-radius bound.

## Application and downstream parity

Under the separately supplied C/211 data that the two selected fibres each
have `N` nodes and the regular fibre has genus `N` and one puncture,
`b_1(F)=2N`; the lemma supplies the two `N`-element integral node bases.
Within each basis the cores are disjoint.  For cross-intersection matrices

    M_ij = [a_i] dot [b_j],       C_ij = geometric intersection count,

the one-boundary surface intersection form in the integral basis gives
`J=[[0,M],[-M^t,0]]` with determinant one, hence `det(M)=+/-1`.  Modulo two,
`C=M`, so `det(C)` is odd.  This parity consequence is valid for the actual
transported node curves; it does not assert `C=M` over the integers or that
the geometric matrix has spectral radius at most two.

## First gap / exact repair boundary

There is no bad bridge in the reviewed saturation lemma.  The exact repair
to the earlier exhaustion objection is the integral direct-summand argument
above: Theorem 2.3 isolates the finite node summands even in fibres with
infinity pieces, and Theorem 2.2 puts all irregular values in one integral
direct sum; rank equality kills the complement.

The remaining independent gaps are downstream:

1. basis saturation does not prove the finite node monodromy is the complete
   mapping class on the page;
2. it does not prove the geometric crossing matrix has spectral radius at
   most two;
3. it does not prove connected incidence, common-frame marking, or a source
   infinity/open-book adapter.

**REOPENING CONDITION:** use this lemma for the parity input once the C/211
genus/one-puncture calculation and the actual nodal-fibre hypotheses are
independently accepted.  Keep spectral identification and all infinity
topology conditional on their own producers.
