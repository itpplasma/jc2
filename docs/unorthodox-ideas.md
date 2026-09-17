# Unorthodox angles — reviewed verdicts

17 September 2026. This file is the parking lot for ideas outside the current
frontier. It is not a second plan: `PLAN.md` is authoritative. The purpose here
is to prevent attractive dead ends from being reinvented and to preserve the
few unconventional ideas that survive a hostile first test.

The `AGENTS.md` uniformity filter is binding. A proof mechanism must distinguish
instances inside the same weight/degree class, or produce a genuinely global
object whose behavior changes with the instance. A fixed-degree decision
procedure, a new language for the same Newton data, or a reformulation of a
terminal equivalent is not a uniform JC2 mechanism.

## Verdict table

| Idea | Verdict | What survives |
|---|---|---|
| A. Connectivity of the Keller variety | **REFUTED AS A ROUTE** | The Keller locus already deforms every normalized point to its linear part; connectivity cannot separate automorphisms from a hypothetical counterexample. |
| B. Reconstruct from the non-proper set | **PROMOTED — BOUNDED COUNTEREXAMPLE LANE** | Reverse-engineer the simplest admissible `A_f`; one exact reconstruction is terminal. Failure of finitely many candidates proves only those candidates impossible. |
| C. Finite-field point counting | **KILLED AS A JC2 ROUTE** | At most a diagnostic for a precisely specified characteristic-`p` theorem. No uniform characteristic-zero implication is supplied. |
| D. Weyl-algebra transport | **KILLED AS CURRENT ROUTE** | Reopen only if an unconditional Weyl-algebra theorem consumes the present RNS data and returns a strictly stronger statement without importing an equivalent Dixmier/Jacobian problem. |
| E. Mixed Hodge structures on fibres | **KILLED AS POSED** | MHS may be useful only after an unconditional Keller/RNS constraint on cohomology is produced. Starting from Friedland finite generation is circular because that is already terminal-equivalent information. |
| F. Tropicalization of the resultant | **KILLED AS CURRENT ROUTE** | Reopen only with a coefficient-sensitive, instance-varying nontrivial valuation invariant not already encoded by Newton polygons/corner data. |
| G. Arithmetic degeneration over `Spec Z` | **KILLED AS POSED** | The characteristic-`p` failure locus is not supplied here by a classification strong enough to constrain all good reductions of one characteristic-zero pair. |
| H. Formalize the fixed-degree decision procedure | **INFRASTRUCTURE ONLY / DORMANT** | Potentially useful for a load-bearing bounded case; it cannot provide uniformity across degrees and is not a proof strategy. |
| I. Catalogue published failures | **PROMOTED — MAINTENANCE** | Add exact failed lemmas/controls to the literature and blocked-inference ledger as they are verified. No frontier-model budget of its own. |
| J. Berkovich geometry at infinity | **KILLED AS CURRENT ROUTE** | Reopen only if it produces an explicit invariant/inequality not already expressible by the existing valuation/Newton-Puiseux tree. |

## A. Connectivity of the Keller variety — REFUTED

The proposed route was: at fixed degree, prove the Keller locus connected and
invertibility clopen. The first premise is essentially free and therefore gives
no information.

Translate a Keller map `F=(P,Q)` so `F(0)=0`. For a parameter `t` define

    F_t(x,y) = t^(-1) F(t*x,t*y)                     (t != 0).

If `F=sum_(k>=1) F_k` is its homogeneous decomposition, this extends
polynomially to `t=0` as

    F_t = F_1 + t F_2 + t^2 F_3 + ...,
    F_0 = F_1.

The Jacobian is unchanged:

    J(F_t)(x,y) = J(F)(t*x,t*y) = kappa.

For `t!=0`, `F_t` is conjugate to `F` by a dilation, so it has exactly the same
invertibility/noninvertibility behavior. At `t=0`, `F_1` is an invertible linear
map because its determinant is `kappa`.

Therefore every normalized Keller map already lies in an algebraic one-parameter
family whose special point is an automorphism. If a counterexample exists, the
automorphism locus is not clopen along this family. Connectivity cannot prove
JC2; it is compatible with both outcomes. No connectivity computation at small
degree should be run.

## B. Reverse reconstruction from the non-proper set — PROMOTED BOUNDED LANE

This is the only unconventional proposal promoted to mathematical work.
Current main already treats `A_f` as a primary global object: if nonempty it has
strong shape constraints, one point at infinity, and proper component
parameterizations of the prescribed `(m r,m s)` degree type.

Use these constraints adversarially. Pick the smallest *currently admissible*
RNS degree shape and the simplest admissible leading resultant

    R_0(u,v) = C (A^s u^s - B^r v^r)^M + lower weighted terms,

then ask whether there exist polynomial `P,Q` with

    J(P,Q)=kappa,
    Res_y(P-u,Q-v)=R_0(u,v) x^N + lower x-powers,

and the full RNS support conditions.

Scope discipline:

- one exact reconstruction is a terminal counterexample candidate and must be
  independently verified;
- an inconsistency for one `R_0`, one `M`, or finitely many degree shapes proves
  only those cases;
- this is not evidence for universal JC2 unless a symbolic all-parameter
  obstruction is extracted;
- do not launch a huge resultant elimination. First derive the lowest-order
  compatibility equations and stop if they already reproduce known
  Newton/corner constraints.

This lane is counterexample-oriented and bounded. It is subordinate to the live
positive lanes in `PLAN.md`.

## C. Finite-field point counting — KILLED

Counting maps over small finite fields does not supply the missing uniform
characteristic-zero implication. A characteristic-zero pair may be spread out
and reduced modulo many primes, but the behavior of geometric degree,
separability and polynomial invertibility after reduction requires its own
precise theorem. The condition `deg < p` does not by itself provide such a
bridge in this repository.

A finite-field experiment may be used only to test a stated arithmetic lemma.
Blind enumeration of Keller pairs modulo primes is not a JC2 lane and should not
be staffed.

## D. Weyl-algebra transport — KILLED AS CURRENT ROUTE

Moving `J(P,Q)=1` into a Weyl-algebra/Dixmier formulation changes language but
does not currently create a stronger invariant of the RNS survivor. The known
Jacobian/Dixmier correspondences carry substantial equivalence/circularity risk,
and this repository has no unconditional arrow of the form

    current RNS survivor -> simpler Weyl statement -> contradiction.

Do not reopen merely because the operator algebra tools are different. Reopen
only after naming an unconditional theorem that consumes the *present* RNS data
and returns a strictly stronger conclusion than an equivalent Jacobian/Dixmier
statement.

## E. Mixed Hodge structures — KILLED AS POSED

The proposed chain started from Friedland's finite-generation/monodromy
framework and then asked MHS to force genus zero. That begins too late:
finite generation of the native module is already a terminal-equivalent type of
input in this programme. Assuming it and extracting consequences cannot prove
it.

A Hodge-theoretic route would become new only if the Keller/RNS hypotheses
*directly* forced a weight/Hodge-number constraint before any finite-generation
or trivial-monodromy assumption. No such producer is presently supplied.

## F. Tropicalization — KILLED AS CURRENT ROUTE

With the presently available valuations, tropicalizing the resultant packages
the same Newton polygon, slope and balancing data already handled by
Lang/Heitmann and the corner/RNS machinery. That is a reformulation, not a new
instance-varying invariant.

Reopen only if a canonical nontrivial valuation attached to the *coefficients of
the individual pair* produces a numerical inequality or monotone quantity not
recoverable from the existing Newton fan.

## G. Arithmetic degeneration over `Spec Z` — KILLED AS POSED

The proposal assumed that almost all reductions of a hypothetical
characteristic-zero counterexample must fall into a sufficiently classified
"Frobenius-type failure locus" in positive characteristic. No such load-bearing
classification/transfer theorem is present here. Without it, reductions modulo
primes simply move the problem into another unresolved family.

Reopen only after an exact theorem says what every good reduction of a fixed
characteristic-zero noninvertible Keller pair must look like and shows that the
condition is incompatible at infinitely many primes.

## H. Formalize the fixed-degree decision procedure — INFRASTRUCTURE ONLY

For a fixed coefficient/degree bound the problem can be encoded as a finite
algebraic decision problem. Formalizing that fact does not provide a theorem
uniform in degree, which is the missing ingredient.

Do not restart the dormant formalization lane for this. It becomes worthwhile
only when `PLAN.md` identifies a specific bounded degree/corner as
load-bearing and a verified decision computation would actually discharge a
node of the current graph.

## I. Catalogue published failures — PROMOTED MAINTENANCE

This is useful epistemic infrastructure. When a withdrawn/retracted proof or a
published lemma with a known gap is verified, record:

- the exact statement;
- the exact failing step;
- the smallest explicit control if available;
- which tempting inference it forbids here.

Put the result into `docs/literature.md`, `docs/literature-statements.yaml` when
appropriate, and the route ledger / `blocked_inferences`. Do not create a
separate research lane and do not spend frontier-model time merely collecting
failures.

## J. Berkovich geometry at infinity — KILLED AS CURRENT ROUTE

The repository already has the relevant branch/valuation/Newton-Puiseux
objects in explicit algebraic form. Recasting them in Berkovich language does
not by itself add a restriction and risks another equivalent normal form.

Reopen only with a concrete proposed invariant or inequality that can be
computed on two same-weight RNS instances and takes different values. Otherwise
the existing valuation tree is the more direct language.

## Already failing the uniformity filter

These remain prohibited as standalone closers:

- another edge or row identity in RNS;
- further fixed-support CAS enumeration;
- another minimal-counterexample reduction;
- a fixed-degree computation promoted to an all-degree conclusion;
- a reformulation whose invariant is determined entirely by the same weight
  data as the RNS input.

## Net result

Promote only two things from this list:

1. **reverse `A_f` reconstruction**, as a bounded adversarial counterexample
   sublane with strict scope controls;
2. **published-failure cataloguing**, as maintenance.

Everything else is killed as a current mathematical route or deferred as
infrastructure until it has a genuinely new producer.

## Two refinements to the verdicts above

- **C, finite-field counting.** Killed as a JC2 proof route, correctly. Retained
  at zero cost inside the existing bounded counterexample lane, where it is a
  cheap search rather than an argument.
- **G, `Spec Z` degeneration.** Killed as posed because the positive-characteristic
  classification and transfer theorem it needs is absent. Parked rather than
  deleted: an absent theorem is not a bad idea, and the reopen condition is
  exactly that theorem.
