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

## Additions of 18 September 2026 (master review)

Each entry passes the uniformity filter on paper, names its falsifier and its
first decidable step. Ranking is in `PLAN.md`; this is the pool. Entries K1 and
K2 are live scoping items; K3-K6 are fallbacks.

### K1. Trace-residue bridge at escaping branches - PROMOTED, primary R27-A

For `f in C[x,y]` and generic `c`, on the compactified normalized fibre `P=c`
the form `f dQ/(Q-d)` has residue `f(p)` at each affine point `p` with
`Q(p)=d` and residues at the punctures. The residue theorem gives

    Tr(f)(c,d) = -sum_{gamma: Q->inf} Res_gamma(f dQ/(Q-d))
                 -sum_{gamma: Q->b_gamma(c)} Res_gamma(f dQ/(Q-d)).

The first sum is a polynomial in `d` of degree at most `A_gamma/e_gamma`; the
second is a sum of principal parts at the escape values `b_gamma(c)`. The left
side is a rational function on the target, regular off `A_f`, whose components
Chau parametrizes with degrees `(m r, m s)` and one point at infinity. So the
escape values `b_gamma(c)` are the branches of `A_f` over the `c`-line, and
their principal-part coefficients are Laurent coefficients of the fibre branch
expansions of the RNS survivor. JC2 is equivalent to the second sum being
empty for every `f`, by the trace criterion for properness.

- Filter: passes. The number of escaping branches, the escape values and the
  pole orders all vary across instances with the same weights.
- Uses `kappa`: through `Q dP + kappa x dy = dR` when `f` is chosen as `x` or
  `y`, so the residues along `Q->inf` branches are the R17 ones.
- Falsifiers to run first: (i) `P=x+y^n, Q=y` (no escape; `Tr(f)` polynomial);
  (ii) the non-Keller map `P=xy, Q=x` (`A_f={s=0}`, `Tr(y)=c/d`: one principal
  part, one escaping branch); (iii) the common-power control `P=H^3, Q=H^5`
  with `J=0` (the identity must hold; a closer must visibly use `kappa`).
- First decidable step: prove the identity, write the checker with an
  independent oracle (direct fibre solve versus branch residues), then compute
  the second sum for the RNS survivor's escaping branches from the R17/R20
  escaping-branch data and compare its `c`-dependence with Chau's `(m r, m s)`
  parametrization. A mismatch in the degree of `b_gamma(c)` as an algebraic
  function of `c`, or an inequality between the number of principal-part
  coefficients and the free branch coefficients, is the target.
- What would kill it: the second sum for every polynomial `f` being
  determined by the same face data as the R17 residues, in which case the
  bridge is a restatement of `R17_RESIDUE_METHOD_BOUNDARY`.

### K2. Minimal model of `A_f` under target automorphisms - SCOPING, R27-E

If `A_f` is nonempty it contains a polynomially parametrized curve `Gamma`
(Jelonek). Target automorphisms `psi` act on Keller pairs and carry `A_f` to
`psi(A_f)`. Choose `psi` minimizing the degree of `psi(Gamma)` in the
Abhyankar-Moh-Suzuki sense. A smooth minimal model is a line, which Chau's
line-component theorem forbids; so the minimal model is a singular polynomial
curve with a characteristic sequence. Chau's description (one point at
infinity, leading form `(A^s u^s - B^r v^r)^M` in the `(r,s)` of `F`) must hold
for `psi o F` for every `psi`, with the `(r,s)` of `psi o F`.

- Filter: passes; the characteristic sequence of `Gamma` is a global
  instance invariant.
- First step: decide whether Chau's constraints are `psi`-equivariant (then
  nothing new) or produce one condition per `psi` (then intersect them for the
  elementary family `psi=(r, s+lambda r^k)`).
- Falsifier: a polynomial curve and a target-shear family realizing every
  condition simultaneously.

### K3. F2 as a construction cell, not an exclusion target - PROMOTED, R27-D

After GGHV, `(75,125)` Family F2 is the smallest admissible parameter cell.
The R26 system (`PLAN.md` history) is therefore the right place to attempt an
exact construction: fix the passport (`[2,2]` golden or `[2,1,1]`), solve the
row system with exact arithmetic (msolve, modular replay), and lift any
row-system survivor to literal `P,Q`. A Keller pair is terminal; an empty
system is `EXACT-COMPUTATION-SCOPED` and nothing more.

### K4. Equivariant ansatz for construction - FALLBACK

RNS carries the torus action fixing `H=x^u y^v`; the S211 cell carried a
spontaneous cubic character. Search for Keller pairs with a finite cyclic
symmetry `(x,y)->(zeta^a x, zeta^b y)` compatible with `H`; the invariant
subspace cuts the unknown count by the group order. A construction heuristic
only; no exclusion may be drawn from an empty symmetric search.

### K5. Escape-time growth of the Hamiltonian flow - FALLBACK

`D=(P_y d_x - P_x d_y)/kappa` has `D(P)=0`, `D(Q)=1`; JC2 is equivalent to `D`
locally nilpotent, and non-properness is finite-time escape of the flow along a
level of `P`. The formal flow `sum t^n D^n(x)/n!` has `deg D^n(x) <= 1+n(deg
P-2)`. A counterexample needs, at some point, a finite radius of convergence in
`t`, hence coefficient growth `|D^n(x)(p)|/n! ~ T^{-n}`. Reopen only with an
explicit inequality between polynomial degree growth and the required
coefficient growth; without one this is the LND reformulation the ledger
already blocks.

### K6. Blind replication of a frozen packet - PROCESS FALLBACK

For any packet claiming AUTHOR-PROOF at the frontier, run the same frozen
packet through two independent models with no access to the author's note and
diff the first named gaps. Agreement on the gap is evidence about the gap;
agreement on success is not promotion. Cheap, and directly addresses the
review debt of R23-R26.


### K7. Shared-band polar absorption and Hermite compatibility - PROMOTED TO TEST

R30 proposes a global replacement for partition-by-partition local maxima. On a normalized polar branch the exact Euler identity is `G=M phi-(tau/n)phi'`; at first band, high contact at a multiplicity-at-least-three root forces a double zero of the shared coefficient polynomial `B`. Thus repeated roots compete for the same finite-degree bands. At later bands, the required jets form confluent Vandermonde/Hermite systems.

- Closest prior art: Lê--Weber 1994; Cassou-Noguès--Dimca 1999; Gwoździewicz--Płoski 2001/2002; Joe 2010; Artal Bartolo--Cassou-Noguès--Maugendre 2003; Teissier and later polar-invariant/Jacobian-Newton-polygon work; Guccione et al. 2017 intersection-number restrictions. The shared-band Hermite step has no located exact match, but negative search is not novelty evidence.
- Filter: passes. The compatibility expressions depend on the actual root positions and native coefficients, not only on the weight tuple.
- First test: complete the open fourfold C0=0 chart and all quadratic-B allocations, using the all-branch resultant as a reference.
- Degree-uniform test: audit the candidate selected-infinity formulas `10r^2-6r-1` and `M(D-k-1)-b` on complete higher-weight native families, including exceptional strata.
- Desired mechanism: an explicit left-nullspace compatibility expression that is nonzero on the legal residual locus or forces `lambda=0`.
- Failure criterion: a reconstructed legal critical-free source satisfying the full required polar budget. Such a source is sent to R28 and is not by itself a Keller counterexample.
- Scope: `research/r30-general-polar-rules/00-general-polar-rules-and-falsification-programme.md`; uniform formulas and the strict absorption gap remain OPEN.

## Additions of 18 September 2026 (second foreign-field sweep, master review)

The sweep deliberately searched fields without Jacobian-conjecture vocabulary
and mapped mechanisms back afterwards. Verdicts below are against the R24
terminal system as sharpened by `research/r24-common-prefix/03-terminal-self-interaction-and-resonance.md`
(packet 03): the row operator `L` has `ker L/gauge = coker L = C[W]/(g)`,
leakage is a class in that space, its first nonlinear effect is the quadratic
map `[h] -> [m h^2 Wr(a,b)]` at row `2m-1`, and the endpoint prescribes the
nonzero class `[kappa/alpha]`.

### L1. Algebraic entropy / singularity confinement - KILLED FOR THE CURRENT TERMINAL SYSTEM

Not because the row index is not time. Standard algebraic entropy requires a
closed finite-dimensional rational/birational update whose iterates have a
well-defined degree sequence. The terminal system (T) is instead a growing-jet
convolution: the state dimension grows with the truncation order and the raw
row variables are polynomial, not rational iterates. Packet 03 observes only
linear-in-order bounds for degree/pole growth in a chosen free-data
parametrization; calling this "entropy identically zero" was too strong because
there is no canonical fixed-state entropy to compute. Reopen only if a
genuinely finite-dimensional state map for the **native** rows is exhibited,
with a computed degree sequence.

### L2. tau-functions, Hirota, Laurent phenomenon, cluster mutation - KILLED AS A TERMINAL-ROW CLOSER

The terminal Keller recurrence is already bilinear (a 2D Wronskian), and in
the raw row variables no denominator phenomenon needs a tau substitution.
This makes the usual Laurent-phenomenon diagnostic non-discriminating for (T).
The stronger claim that **no** change of variables could ever help the native
RNS system is not established. Reopen only with an explicit tau/cluster
variable that changes the native support or gauge problem, not merely the
terminal recurrence.

### L3. Massey / A-infinity towers, anomalies, Livsic cocycles, normal-form resonance - PROMOTED AS LANGUAGE, NOT AS A THEOREM IMPORT

These analogies point to the same finite obstruction structure already present
in packet 03: `L` is a homological operator, `[h_m]` is the primary
gauge-invariant class, and the first nonlinear self-interaction gives the
quadratic class `Q_m[h]=[m h^2 Wr(a,b)]`. No external Massey/A-infinity,
anomaly or Livsic theorem has been imported or shown applicable. Moreover,
the packet-03 audit separates two cases: if `2m-1<Delta-2`, the homogeneous
row requires `Q_m[h]=0`; if `2m-1=Delta-2` (odd `Delta` endpoint
resonance), the correct condition is `Q_m[h]=[kappa/alpha]`, not zero. In
the current strongest even-`Delta` R24 sector only the homogeneous case
occurs. The open mathematical content remains native/original polynomiality,
not the cohomological terminology.

### L4. Multidimensional consistency, three-way holonomy - KILLED

Target shears `B -> B + lambda A^k` leave `h_m` fixed and rescale `b`, so
the class `[h_m]` is shear-invariant and any P/Q/shear holonomy vanishes.
Packet 05 already found the two-sided comparison automatic.

### L5. Loop calculus, pseudocodewords, discriminator search - KILLED AS A ROUTE, KEPT AS A DESCRIPTION

The standing controls are pseudocodewords in the coding sense. The proposed
discriminator search over hundreds of candidate identities is fixed-support
enumeration and is on the stop list. The missing parity check is already
named: native polynomiality in `x,y` before push-forward (R27 packets 08, 09).

### L6. Bounded-width CSP, Sherali-Adams, proof complexity - KILLED AS POSED

Barto-Kozik and Bulatov are finite-domain theorems. Over `C` the analogue is
Nullstellensatz degree, and the literature has measured it: the `(72,108)`
pair needed two public certificate projects. Certificates in different
degrees live in different rings; a uniform certificate is a structural proof.

### L7. Fine-Wilf, defect theorems, Cobham rigidity - KILLED

R24's global polynomial approximate root is the Fine-Wilf analogue and ends
exactly at the endpoint by design; packet 02's immersed branch shows the
prefix need not continue. `r`- and `s`-scaling repackage the Newton fan
(verdict F above).

### L8. Lenard-Magri bi-Hamiltonian chains - KILLED

On a surface every pair of bivectors is compatible and every chain is
functionally dependent (`dH_{n+1} = f dH_n` exact forces `H_{n+1} = F(H_n)`).

### L9. Differential Galois / Morales-Ramis around a control - KILLED

The variational equation of `{P,Q} = kappa` around a Kummer or common-power
control is first-order linear with abelian Galois group. No obstruction.

### L10. Reaction-network deficiency, additive-combinatorics inverse theorems - NO READING

No transferable theorem schema was found; not pursued.

### Net result of the second sweep

This was a **bounded sweep, not an exhaustive search of mathematics**. It
tested L1-L10 against the terminal system. One item was promoted only as useful
language (L3), and the hand calculation produced a real structural sharpening:
first leakage is early. In the current strongest even-`Delta` sector its
first self-interaction is homogeneous and satisfies
`g | h_m^2 Wr(a,b)`; at a simple common critical point this forces
`(A'',B'')` parallel to `(A''',B''')`. For odd `Delta`, endpoint
resonance is a separate inhomogeneous case and the old blanket divisibility
claim is withdrawn. The derivative-parallelism condition is not by itself a
complete analytic cusp classification. See corrected packet 03.


## Audit note — 18 September 2026

The first version of the L1-L10 verdict overclaimed in three places. Standard
algebraic entropy was called zero even though no fixed-dimensional iterate map
had been defined; L2 was worded as if tau variables were globally impossible
rather than merely non-discriminating for the terminal recurrence; and L3
inherited packet 03's missed endpoint-equality case. Those statements are
corrected above. The ledger is an idea triage document, not evidence that
unlisted areas of mathematics have been exhaustively searched.


## K. Fiber-labelled polar/delta budget — PROMOTED AS AN R30 INGREDIENT

The q=3 genus/delta closures and the generic g5 legal-survivor control show
that local contact order alone is not the right global bookkeeping variable.
Retain the resonant critical value K of every polar branch. Convert each
branch's contact to an intersection/delta cost on the actual fiber carrying
that K, then apply the normalization/genus budget fiber by fiber.

This is a component of the live R30 generalization programme, not a second
dashboard or a proved theorem. Its first falsifier is note 30: two branches
can satisfy all generic g5 equations with distinct K-values and only contact
6, so an argument that silently charges them to one fiber or claims g5-only
emptiness is invalid.

The complementary algebraic producer is the actual native shared-band jet
image. Toy Hermite dimension counts are insufficient; compute an explicit
cokernel class for the linked native coefficients or classify its zero locus.
