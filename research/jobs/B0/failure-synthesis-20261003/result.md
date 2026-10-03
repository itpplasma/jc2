# From accumulated failures to one map-coupled comparison

2026-10-03. Controller architecture synthesis; NOT a new JC2 theorem.
Read base: `f12ca2283608031a6fab7bd7da6cd6bee6e42ccb`.
Consumer: `B0_NEW_GLOBAL_INPUT`. Mathematical acceptance remains in
`docs/proof-graph.yaml`; this document is evidence for a strategy decision.

## 1. What was synthesized, and what was not

This audit joins the current B0 frontier to named W16, normalizer, connection,
source-geometry, and earlier control packets. It is not an independent review of
every proof in the repository, an exhaustive literature search, or a cost audit.
The evidence manifest pins each input at the read base. A recorded independent
review is reported as that review's scoped conclusion, not a new certification.

The shared failure is NOT simply that the source must be the whole affine plane.
Some controls already contain that whole plane, have only constant source units,
and carry its exact volume form. Others also have an actual finite free map.
What is lost differs between controls. There is no proved single property whose
absence from every control identifies the unique closing lemma.

The recurring unsupported move is to replace one part of the simultaneous data

    R=C[P,Q] subset A subset S=C[x,y], pi:Spec(A)->Spec(R),
    X=Spec(S) open in Spec(A), DP,DQ, dP wedge dQ=kappa dx wedge dy,
    all retained/missing markings and the SAME clean target centre

by a weaker object, and then infer a restriction not supplied by that object.
Normality can glue genuine regularity. It cannot supply regularity at missing
primes. Exact identities can compute a defect. They cannot supply its sign.
This is a synthesis of the named no-gos, not a theorem that every future proof
must use this language or that local techniques can never contribute.

## 2. Evidence compression: repeated failure families

The paths below are repository-relative and pinned in `sources.json`.

| Family | Information actually obtained | First missing implication | Disposition |
|---|---|---|---|
| Complete boundary defect | A finite intrinsic T supported on every omitted divisor, including index-one omissions; local length e | Finite support and local lengths do not imply T=0 or IT=0; transverse derivatives leak | Keep the construction; stop stability-by-finiteness retries |
| Whole-source trace extension | Even a nonzero R-linear functional S->R would force S finite over R | A functional on A does not extend to S; powers of an original pole coordinate defeat a fixed trace multiplier | Keep the terminal criterion, not another unnamed extension assumption |
| Generic connection and multiplication tensor | Two commuting lifts, flatness, horizontal unit and multiplication on L/K | All are automatic for finite separable extensions; none makes the actual A-lattice stable | Park generic-flatness/tensor-only variants |
| Principal-cover gluing | S/A and saturated numerator classes identify the actual extension obstruction; normality detects it at height one | H^1(X,O_X)=0 does not annihilate supported cohomology on Y; quotient-point defects are a different object | No Cech/derived relabelling without an explicit new map |
| Finite adjoint extraction | Whole operator defect has no finite-dimensional stable subspace and no compatible finite quotient of the specified kind | This does not make the original infinite defect zero | Keep the scoped no-go; do not infer an unproved growth ceiling |
| Whole-plane host geometry | Affine-plane open, disjoint missing lines, free boundary classes, positive canonical coefficients and exact original volume can coexist | The SAME finite polynomial pair with no retained ramification is absent | Park surface-only class/period/exact-volume conclusions |
| Finite-flat cone deformation | Nonzero fibres have whole-plane opens and finite free maps; special fibre is a positive cone | The source open collapses and the map is not Keller; class groups/actions do not transfer automatically | Park unqualified degeneration transfer |
| Affine/Euler selector | Explicit finite tangency test and author conditional inverse suffix | No source theorem forces a nonzero kernel | Keep the suffix review; hold automatic symmetry production |
| Centre transport | Author all-N action preserves characteristic flags but changes raw N | A low-N distinguished centre need not be a full retained fibre | Keep exact transport review; no N-ladder or silent recentering |
| Full-cusp periods | Reviewed complementary branches detect errors missed by selected-factor exactness; a whole-source polynomial primitive identity is available | Neither cancelling residues nor the full identity gives the marked conductor allocation | Preserve branchwise data; do not call an identity a sign law |

Exact evidence locations:

- Boundary: `research/jobs/B0/whole-source-completion-sol-20261002/complete-boundary-ideal/sol-result.md` and `sol-review.md`.
- Trace: `research/autonomous-20260922/a1-source-canonical/proof.md` (author-level).
- Connection: `research/jobs/W16_GLOBAL/algebra/ramified-connection-obstruction/review-independent-luna-20261002.md` (recorded independent scoped pass).
- Gluing: `research/jobs/W16_REFILL/interior-cancellation-obstruction/principal-cover-gluing-class/astra-xhigh-20260926T013522Z/result.md` (author-level).
- Adjoint: `research/jobs/B0/sol-global-dmodule-20261002/sol-weyl-20261002-no-finite-defect.md` (author argument; preserve its precise subspace/quotient scope).
- Host: `research/connector-20260923/y-normalizer-constraints/y_fibration_scope.md` (author-level explicit controls).
- Cone: `research/jobs/B0/structural-global-20261003/positive-euler-normalizer/transfer-audit-20261003/result.md` (author-level controls).
- Affine: `research/jobs/B0/structural-global-20261003/positive-euler-normalizer/affine-normalizer-rigidity-20261003/result.md` (author-only conditional suffix).
- Centre: `research/jobs/B0/structural-extraction-20261003/q1-symbolic-recurrence/centre-transport-20261003/result.md` (author-only).
- Cusp: `research/jobs/B0/nonlinear-sign-mechanisms/sign-countercontrol/campaign-20261002/luna-review-delta.md` (recorded independent scoped pass; no new sign).

## 3. The hypothesis differences are pairwise, not one synthetic model

**Laurent/full-J control:** retains a finite normalization and exact Jacobian
relations, but not global polynomial extension of both outputs on the original
plane. It cannot refute a theorem that actually uses that extension.

**Whole-plane host Y_a and its multi-boundary relatives:** retain X=A2, constant
source units, canonical boundary coefficients and a regular EXACT source volume.
For example the two-chart transition x=1/u, z=u^(2a)c-u^a gives

    omega=dx wedge dz=-u^(2a-2) du wedge dc,
    beta=(u^(2a-2)c-u^(a-2))du, d beta=omega.

Thus neither ordinary period vanishing nor exact volume plus free boundary
classes distinguishes the desired source. What the host packet lacks is the
actual finite pair P,Q with dP wedge dQ=kappa omega and the required target
residue maps. Its positive coefficients are not indices of a supplied map.

**Finite-free cone-family control:** supplies an actual finite pair and a
whole-plane open on the nonzero fibres, but its source Jacobian is nonconstant.
Retained ramification is present. Its special-fibre action does not descend to
the general source pair. This is stronger than a surface-only countercontrol,
but still is not a Keller counterexample.

These controls must remain separate. One cannot combine the exact Jacobian of
the Laurent control with the whole-plane source of the host and the finite map
of the cone family to manufacture an all-hypotheses counterexample. Conversely,
one cannot claim that removing one missing hypothesis from one control excludes
all the others. The conjunction to exploit is simultaneous finite-map
realization, original polynomial source, and absence of retained ramification.
That conjunction is a search target, not a newly proved sufficient theorem.

## 4. Architecture comparison and decision

**Candidate A: a surface-only canonical class or period invariant.** Reject as a
fresh discovery assignment at this scope: Y_a already has the proposed source
geometry and exact volume. A NEW invariant depending on the actual finite pair
is not excluded, but must specify that extra dependence and its comparison map.

**Candidate B: a generic flat/derived connection defect.** Reject at the generic
field and ordinary Cech scopes: the connection review and principal-cover
packet already identify those automatic identities and extension failures.
Derived language is not ruled out; naming a complex without defining its maps,
proving its action and identifying a new source consequence earns no admission.

**Candidate C: a map-coupled, marked finite/infinity comparison on the SAME
source.** Retain as the single design direction of this synthesis. Start from
the already reviewed lower-bound carrier rather than from a new symmetry demand.
The job is to construct a new comparison, not to recalculate the known totals.
No such comparison, upper law, or new source exclusion is proved in this audit.
This direction is selected for a gated construction attempt, not labelled a
successful paradigm shift. It can fail the admission test below.

The intact lower-bound input is

    k_alpha=sum_(missing E over D_alpha) (e_E-1) f_E,
    R_fin(c)=sum_alpha d_alpha(c) k_alpha
            >= (s-1)(mu-1)>0.

Its independent reconstruction is at
`research/jobs/B0/joint-factor-divisors/source-cross/consumer-lower-bound-20261001/review.md`.
The clean centre c is chosen ONCE. If the ramification dictionary is consumed,
its independent gate is additionally required: W_c=IT/C_c IT has the claimed
R_fin dimension only with that packet's clean-contact hypotheses.

The desired NEW comparison must derive an opposite allocation from the same
finite pair. It must retain finite, infinity, cross-factor, residue-degree and
retained/missing corrections, and explain why its inequality fails when
retained source ramification is allowed. An equality with unsigned terms, a
total different, a compatible Fitting length, the old full-cusp primitive
identity, or E(A) subset A assumed as input does not supply the comparison.

## 5. The first executable task and its stop condition

After independent reconstruction of this evidence/scope audit, the single new
construction capsule must return:

1. The explicit comparison map or functional, including its domain, codomain,
   coefficients, original-source adapter, and all infinity corrections.
2. The precise implication it proves or proposes beyond the existing full-cusp
   identity. State every unproved lemma separately; do not assume the sign.
3. A calculation locating where BOTH whole-plane polynomial extension and the
   SAME map's lack of retained ramification enter. Test the appropriate Laurent,
   host, and finite-map controls separately, recording which premise each lacks.
4. Either a justified path from that comparison to the same-centre upper law,
   or the first unsupported step and a stop disposition.

The integration does not assign an undefined finite experiment or start a new
sector campaign. Follow-on sign extraction is blocked until an explicit
comparison has independently passed at its stated scope. Acceptance of that
comparison alone does NOT accept the sign law. If the only output is another
JC2-equivalent vanishing/symmetry assumption, the family stays held rather than
spawning another conditional inverse theorem.

## 6. Operational change, not theorem promotion

The live queue holds fresh trace-extension, whole-plane-extension-class and
affine-symmetry-producer variants, preserving their frozen evidence and IDs.
The old complete-infinity-functional job is gated behind independent acceptance
of a concrete map-coupled comparison. Existing independent reviews and genuinely
uniform structural obligations are preserved; no capacity quota is added.
No remote mathematical workers are launched; their runtime is unobserved.

The graph gains this synthesis, its independent scope-review gate, an OPEN
comparison producer and its independent review gate. Those are not additional
prerequisites of JC2: the original global upper/vanishing/finite-cover OR routes
remain unchanged. The existing B0 consumer remains the only active prior.

A syntax audit also checks recent hand-edited YAML. A formatting repair is not
a mathematical change. Integration tests must preserve every existing theorem
status, all review acceptances, the immutable target, and every leverage prior.

**Before:** repeated families could be continued from valid but insufficient
objects. **After:** one evidence-backed comparison direction is isolated, its
source discrimination is mandatory, and its sign consumer cannot run merely
because an author construction or a review job finished. No mathematical
quantifier has been discharged and no probability of solving JC2 is asserted.
