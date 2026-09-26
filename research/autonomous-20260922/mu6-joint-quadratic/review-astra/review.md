# Independent Astra audit: joint quadratic theorem

22 September 2026. Fresh review of the frozen candidate, independent of its
authors. Only this review directory was written; no author proof, earlier
review, authoritative status, staging, commit, or push was changed.

VERDICT: PASS, at the scope below.

REVIEWED SCOPE: The finite flat degree-two map and literal invariant-ring
identity under the two one-place and finite-intersection-two hypotheses;
the common reflection, simultaneous nodal descriptions and joint
almost-square embeddings under the additional stated curve hypotheses;
and the lawful target descent and seven-node necessary condition for the
reviewed actual degree-six profile. The RED Lemma T and Corollary E1 inputs
are reused at their unchanged independently reviewed scope.

FIRST BAD BRIDGE: none.

## Freeze

Candidate: `../proof.md`.

```text
requested base: 8f64b9b5b39a5c8edc00d0f447338cb81281fada
candidate SHA256: a5a660541fbb4f13fbc3ae3cb150dd15429bedff8af919e7b2760b28abd1c0f1
dev/null patch SHA256: ef10d286b31d46ca46fec8987bb373d285bedede60c8c502c50ac9783c730179
observed HEAD: 4bf6992e6c5577dfd34301ce336bffeda775a045
RED source SHA256: bab5c1350c7091362e000f73c393491cb8286b9a3c086589efc2765275ea095d
RED scoped review SHA256: 9bf96649704cfe3365bd5a7a5e9589c4d61f78554617411ccac24227c718f549
```

The candidate, dependency hashes and uncommitted-addition patch digest were
recomputed. The RED source is
`research/unblock-round-20260920/torsion/workers-20260921/RED-mu6-profile/02-result.md`;
the reused review is its `review-luna-20260922/review.md`. That review was
read in full. This audit does not re-audit its unchanged foundations.

## Evidence

1. **The original contact propagation is valid.** In
   [García Barroso--Płoski, arXiv:1208.0913v1](https://arxiv.org/pdf/1208.0913v1),
   the log-distance definition is on printed page 9, Theorem 2.2 on printed
   page 10, and its proof finishes on printed page 11. Its inequality is
   `D(A,B) >= min(D(A,C),D(B,C))`, with denominators given by intersection
   with the fixed smooth branch. If two contacts are `1` and `c<1`, the
   third, `r`, satisfies `r>=c` and `c>=min(1,r)`, hence `r=c`. Apply this
   first to `A_a,A_0,B_0`, then to `A_a,B_0,B_b`. In particular the earlier
   report's proposed contacts `(c,1,1)` violate the inequality with the
   `c` contact on the left. They are not a counterexample.

   The pencil input applies in characteristic zero; degree-one members
   are direct. One formal branch at the sole infinity point also excludes
   any extra global component, since every projective component meets the
   infinity line. Thus translated curves are irreducible and reduced.
   Bézout then gives scheme length two in every affine fibre, including
   nonreduced fibres. The different-center case is immediate.

   Theorem 8.4 and Remark 8.5 are both on printed page 32; permissibility
   is defined on printed page 22. Theorem 6.9 is on printed page 24.
   Their zero-based PDF indices are respectively 31, 21 and 23. The
   author's page references are correct; the earlier review confused
   printed pages with PDF indices. These statements and the cited proofs
   were read in the primary version.

2. **Finiteness and flatness follow at the claimed strength.** Nonempty
   closed fibres imply dominance and algebraic independence of `f,g`.
   Finite closed fibres imply quasi-finiteness: its locus is open, and a
   nonempty complement in this finite-type complex source would contain
   a closed point. After shrinking the base, the map is finite flat, so
   its generic rank is two. The integral closure `Bbar` is finite over
   `A=C[f,g]` and lies inside normal `B=C[X,Y]`. The affine algebraic
   [Zariski Main Theorem](https://stacks.math.columbia.edu/tag/03GS)
   makes `Spec B` open in `Spec Bbar`. Normal surfaces are
   Cohen--Macaulay; [miracle flatness](https://stacks.math.columbia.edu/tag/00R3)
   applies over the regular surface `Spec A`, with local dimensions
   `2=2+0` at closed points. Hence every normalization fibre has length
   two. Its open `B`-fibre already has that length, so no local Artinian
   component can be missing. There is no nonempty closed complement.
   This proves `B=Bbar` and finite flat degree two; no extra repair is
   needed to the candidate's generic-rank argument.

3. **The involution and ring equality are ambient statements.** The
   quadratic field automorphism preserves the integral closure, hence
   `B`. Normality of `A` gives `B^sigma=A`. The amalgam in
   [Lamy, Theorem 2 and §4.2](https://www.math.univ-toulouse.fr/~slamy/stock/jung_translation.pdf)
   (printed pages 1 and 15) supports the finite-order conjugacy argument:
   a cyclically reduced word of length at least two has nontrivial powers.
   The displayed affine and triangular conjugations are correct. The
   simultaneous sign change has a singular invariant ring and is excluded
   by the regularity of `A`. Thus `sigma=(x,-y)` in actual polynomial
   coordinates and `C[f,g]=C[x,y^2]` literally.

4. **The joint curve consequences pass.** Each axis base change is an
   integral reduced rank-two curve over its quotient line; the induced
   involution is nontrivial. Reynolds averaging gives
   `(B/(c_i))^sigma=A/(c_i)`. The two smooth transverse mutual
   intersections make `c_j` have degree two on the normalization, so
   invariants give the actual embedding
   `C[P_i(s),s H_i(s)^2]=C[s]`. Consequently
   `C[C_i]=C[t_i^2,t_i H_i(t_i^2)]`. Immersion forces `H_i(0)!=0`, and
   ordinary nodes force the other roots to be simple. The quotient
   embedding separates their `P_i` values and the fixed point. Each node
   is an opposite normalization pair on `y=0`, so `delta_i=deg H_i`.
   The restriction `b_i` has one simple zero and `delta_i` double zeros;
   the two `b_i` generate `C[z]`. A common zero would be a ramified
   length-two fibre, contradicting the two distinct transverse mutual
   points. Thus the joint almost-square condition and coprimality follow.

5. **The target descent and actual-source application pass.** Theorem 6.9
   applies to the quotient-line embedding. For `n=2delta_i+1>=3`, a
   constant `P_i` cannot generate `C[s]` with `sH_i(s)^2`. Whenever
   `n|m`, the shear exponent `2m/n` is an even positive integer. This is
   an actual target automorphism, commutes with the reflection, fixes
   `y,H_i`, preserves the embedding, and lowers `m`. Descent ends with
   `0<m<n`, `m|n`, hence odd `m` and `n=km` with odd `k>=3`.

   Postcomposition transports the same Keller source, degree six and
   labelled local profile; projection genus and pole data are recomputed.
   The reviewed Lemma T gives `2m>=6+g`, so odd `m>=3`. If `m=3`, a
   critical point `s_0` of the cubic `P_1` gives two tangencies when
   `s_0!=0`, or contact at least four at `t=0`. The former points are
   distinct and smooth: a zero of `H_1` would force `P_1'!=0` by the
   quotient embedding. The latter point is smooth because `H_1(0)!=0`.
   Lemma T(c), including its reviewed local node-word convention, excludes
   projection degree six. Therefore `m>=5` and
   `delta_1=(km-1)/2>=7`. No quotient map or reflection was lifted to the
   source or substituted for the Keller map. The unreviewed general
   `rho_i` formula and old residual semigroup classification are unused.

## Exact control replay

The existing independent oracle was read and replayed without edits:

```text
/Users/ert/code/infra/.venv/bin/python -B research/autonomous-20260922/mu6-joint-quadratic/review-luna/independent_oracle.py
oracle SHA256: 2a2c39b593399b6f82b79476f24ec533ceb3a72046da7062a3713ca764529fe1
Python 3.14.6; SymPy 1.14.0
result: 33 check PASS lines, one terminal PASS line, zero failures
```

It checks the explicit `(6,9)+(2,3)` quadratic algebra in the reflection
frame, its parametrizations, fixed-line restrictions and bitangencies;
the different-center toy pair; and the `C*` mutation with a whole-line
translated fibre. These are behavioral controls, not proofs of the
universal statement or of the reused source inputs. The ambient-adapter
countercontrol remains compatible with this theorem: its four-node curve
has terminal `m=3` geometrically and fails the actual-source consumer.

REPLACEMENT ARGUMENT: none required. The earlier report's valuation proof
is also valid, but is optional: at the common infinity point,
`ord_B0(F)=de-2<de=ord_B0(Z^d)`, so replacing `F` by `F-aZ^d` preserves
that order. On the resulting branch `A_a`, the same strict-order argument
for `G-bZ^e` gives `de-2` for every `b`. This uses the same pencil input.

CONDITIONAL SUFFIX THAT SURVIVES: the entire stated candidate passes. The
degree-six conclusion inherits only the already stated RED review scope;
it is not conditional on inserting a new contact lemma.

UNNECESSARY DEPENDENCIES: the STI can be replaced by the optional valuation
calculation, but need not be. Equisingularity of translated branches is
stronger than needed; irreducibility and one place suffice. No general
semigroup classification, source deck lift, or finite search is used.

NON-CLAIMS: no exclusion of the complete degree-six profile, no solution
of the remaining joint almost-square/source problem, no unrestricted JC2
proof or counterexample, and no novelty assessment. Authoritative
promotion belongs to the controller.

REOPENING CONDITION: a changed decisive hypothesis, target descent map,
or reviewed source dependency, or a concrete defect in one of those maps.
The remaining source obstruction is a separate open implication.
