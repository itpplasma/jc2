# Route ledger: everything tried, and what killed it

Read this before proposing any route. It is the project's memory of dead ends.
It is **not** a status system: `PLAN.md` is the only live dashboard,
`docs/proof-graph.yaml` is the dependency graph and the authoritative list of
blocked inferences, and `docs/literature.md` is the canonical bibliography.

Three rules follow from the history below and are binding:

1. A route is dead when a **control** kills it, not when it merely stalls. The
   killing control is recorded in the third column and must be rerun before
   anyone reopens the route.
2. A new mechanism must be checked against the standing controls in section 3
   *before* it is developed, not after.
3. Rediscovery is a real cost here: two routes were retired after finding their
   central question already answered in the literature. Check
   `docs/literature.md` first.

## 1. Live routes

| Route | What it is | State |
|---|---|---|
| RNS rectangular residual | `P=H^r+U`, `Q=beta H^s+V`, `H=x^u y^v`, `1<r<s` coprime, closed rectangles minus the northeast corners. Exclude it and the legal degree descent closes; solve it and it is a counterexample | OPEN, primary. `RNS_RECTANGULAR_RESIDUAL` |
| Native-to-original support bridge | Turn native row/endpoint data into a violation of the original polynomial support wedges of both components | OPEN, the single named gap all R17 lanes converged on. `R17_NATIVE_TO_ORIGINAL_SUPPORT_BRIDGE` |
| Arbitrary-rank last row | Generalize the rank<=3 original-field/trace-dual termination to arbitrary rank | OPEN, parallel. `ARBITRARY_DEGREE_LAST_ROW` |
| Conductor / collision divisor | `Cnd(B,A)=H A`, `H=Res_z(DP,DQ)`; degree one iff `H` is a unit | OPEN, **interface only** - see the local gluing control below |
| Non-proper value set `A_f` | JC2 for a Keller pair is equivalent to `A_f = empty`; `A_f` is uniruled of bounded degree, its components parameterized with degrees `(m r, m s)`, one point at infinity | OPEN, promoted 17 Sep. `R19_NONPROPER_PRIMARY` |
| Approximate-root frame | `D=delta_r(P)`, `R=P-D^r`, `S=Q-beta D^s`; a finite parameterization with proved bounds, reduced to whether `E_{s-1}=0` | OPEN. `R19_APPROXIMATE_ROOT_FRAME` |
| Poisson / Danielewski counterexample | `B_n=C[q,w,r]/(q^n r-w(w-1))` plus an exact decoder; a bracket-one pair decodes to a plane counterexample | OPEN, bounded. No pair found |
| Legacy H9/H10 | Marked corner machine: coverage, full-source incidence, all-strata nonmembership | Available fallback, **do not reopen without a new producer** |

### Closed since this ledger was written

- **Slope-one RNS sector** (`R17_SLOPE_ONE_SECTOR_CLOSED`, independent-pass).
  A residue contradiction on `dR = Q dP + kappa x dy`, individual-place and
  surviving arbitrary root multiplicity. The method's boundary is exact:
  `Res(x dy) = -B[tau^{B-A}]X`, so `A>B` is vacuous and `A<B` leaves one named
  coefficient.

### Standing criticisms of the live set (17 September 2026)

- **The finite CAS corpus is in an excluded region** (now checked against the
  primary text of GGV 2017, not an abstract; `R18_LITERATURE_DEGREE_CONSTRAINTS`).** `deg H = gcd(deg P,deg Q)`
  and RNS normalizes `H=x^u y^v`, so `u+v = gcd`; Heitmann's `gcd >= 16` then
  excludes every parameter point the corpus uses (`u+v` in `{3,5,10}`). The
  certificates remain valid fixed-system computations and a valid test of the
  machinery; they are not evidence about JC2. Verify Heitmann's hypotheses,
  then stop enumerating.
- **U4 and the Poisson lane are circular.** U4 concludes that universal JD on
  `B_2` is equivalent to the absence of bracket-one pairs, which is what the
  Poisson lane exists to decide. One of the two must be re-scoped or closed.
- **The non-proper value set deserves promotion.** JC2 is equivalent to
  `S_f = empty` and `S_f` is a bounded global object; the escaping-branch
  construction already builds its points but is only used as a lemma.
- Full argument: `docs/critical-review-20260917.md`.

## 2. Retired routes and what killed them

| Route | Mechanism it hoped for | What killed it |
|---|---|---|
| Gradient / support filter | A support condition forcing a critical point of `P` | **Literature.** It is Oka 1983 (Cor. 6.2, Rem. 6.4); its proposed producer is Oka's closing question, answered affirmatively by Briancon 1985 - the opposite direction. Explicit witnesses satisfy the full sector shape. `research/counterexample-target-20260910/LITERATURE-VERDICT.md` |
| Two-ended budget / squeeze | A degeneration forcing a contradiction between the two ends | **Falsified.** 0 of 323,718 admissible sectors excluded; the contradiction needs a degree drop quadratic in the degrees, the degeneration supplies only linear. `research/cx-20260910/two-ended/findings.md` |
| Counterexample property mining | Infer a universal necessary geometric feature from known examples | **Refuted.** A second Keller counterexample in higher dimension breaks the proposed property; Gao's unbounded family makes the strategy unreliable |
| Global boundary / self-intersection | A universal lower self-intersection bound at infinity | **Wrong direction.** The available inequality is an upper bound; Euler/Suzuki sheet counting reduces to data already held; affine conductor/class-group data cannot recover the compactification numbers. `P2_R15_BOUNDARY` |
| Finite punctures => Brieskorn coherence | Finitely many punctures give finite generation | **Refuted.** P1 produces unbounded higher pole ladders |
| Higher principal parts as new local annihilators | Extra local cokernel beyond the residue | **Refuted.** P1 computes the unrestricted local differential cokernel as the ordinary residue |
| Finite-tail / root-lifting descent | After root lifting the object still has finite support | **False.** Negative Laurent modes acquire infinite Taylor tails; recorded and repaired |
| Fraction-field descent | Fraction-field membership, Laurent polynomiality or integrality in place of polynomial descent | **Forbidden.** Polynomial descent must be explicit membership in the descent ring; a claimed proof was downgraded to CONDITIONAL when this was used silently |
| Local different / stable lattice (D1) | A trace-dual enlargement producing a differential principal part | **Falsified locally.** At `Q-a=t^e` the trace dual is `(e t^(e-1))^-1 O` but `O^vee dQ=O dt`; no principal part. `PLAN.md`, D1 section |
| Local symplectic sheets => conductor unit | Infer global injectivity from local etale/symplectic data | **Refuted.** `f_1=u,g_1=v`, `f_2=u+v^n,g_2=v+a` are individually symplectic and glue with conductor `v^n` |
| Simultaneous stripping `(H^r+U,H^s+V)->(U,V)` | A Keller-preserving descent | **Refuted.** R17 normal-cofactor rigidity: `J(U,V)` and `J(P,Q)` cannot both be nonzero constants |
| Edge/row-only closure of RNS | Enough edge towers and row identities to force a contradiction | **Refuted.** `C=x(1+xy)`, `Z=y/(1+xy)`, `P=C^r`, `Q=C^s+Z/(rC^(r-1))` satisfies all of it with finite poles |
| Corrected pole => original pole | Read a pole of the corrected endpoint as a pole of the mate | **Refuted.** `H=y^2(xy-alpha)`, `P=H^2+1/y`, `Q=H^3+(3/2)y(xy-alpha)`, `J=3/2`: polynomial `Q`, corrected pole, only `P` leaves the wedge |
| Two-sided lower defect as a contradiction | The forced two-sidedness of `J(U,V)-kappa` excludes the survivor | **Neutralized.** The identity map decomposed with `H=x^u y^v` attains the extreme grades exactly |
| Repeated first face as an extra restriction | Exclude survivors by "no simple nonzero root" on the first mixed face | **Redundant.** The shared signed face already forces `G_P=C(X)^r`; the face is *forced*, not exceptional |
| Support-independent dual from the CAS corpus | Lift a fixed dual certificate out of the finite exclusions | **Refuted.** Mechanism extraction over all 1005 duals: only the normalization row is constant, every correction row depends on the support |
| Finite computation as universal proof | Fixed-degree closure or modular replay read as unrestricted | **Forbidden.** An exact certificate for a fixed `(m,n)` proves that `(m,n)` and nothing more |
| Cusp-only arguments | The cusp of the boundary parametrization as a load-bearing step | **Stopped.** Not used by the machine; must not be reintroduced |
| Uniform-in-`B` corner theorem by brute force | Elimination on full chart systems | **No chance with present methods** (controller assessment); the collapsed systems are the right objects. `docs/hard-blockers-20260914.md` section 6 |
| LND classification as a Hamiltonian exclusion | All Hamiltonians are LND | **Refuted.** U1 uses the classification only for LND directions |
| Sum of brackets read as a single bracket | Width-one bracket from a sum representation | **Refuted.** X2/X1 separate the two explicitly |
| Aggregate residue in place of individual punctures | Sum conjugate residues and conclude regularity | **Refuted.** P1/P2 retain distinct missing places |
| Degree-gcd minimality = degree-sum minimality | Import GGV minimality directly | **Forbidden** without the bridge lemma |

## 3. Standing hostile controls

Every proposed argument must survive all of these. If it does not visibly use
the hypothesis that the control violates, it is wrong.

| Control | Kills |
|---|---|
| `f+alpha*w` completion control | Everything except explicit polynomial descent |
| max's finite-row family | Arguments violating the leading form |
| `(32,48)` near-Keller control | Arguments not using `J_11=0` |
| Extreme-row control | Arguments not using row 2 |
| Jacobian-zero composition controls | Face-only arguments (`Z^2,Z^3+Z` passes the common-power relation with `J=0`) |
| `P=x+y^n`, `Q=y+P^k` automorphisms | "Ramification is impossible", "`deg_y>1` is impossible" |
| `P=x+y^d`, `Q=y` | "Polynomial primitive implies unramified projection" |
| Abhyankar weight-(1,0) control `C=x^2y(y+1)^3`, `D=xy(y+1)` | "Leading coefficient is a perfect power" steps not using `J=-kappa w`, the top forms and `gcd(m,n)=1` |
| Briancon's critical-point-free polynomial (top part `x^4y^6`) | `P`-only critical-point or support inferences |
| Rational bracket-one control `P=C^r`, `Q=C^s+Z/(rC^(r-1))` | Edge-only and row-only closures of RNS |
| Polynomial-`Q` corrected-pole control | "Corrected pole implies original pole" |
| Identity map decomposed as `H=x^u y^v` | Defect-width and lower-critical-curve arguments |
| `D=y^2+x`, `r=2,s=3`, `R=xy`, `E_2=-3y` | Reading a top D-adic channel off a total-degree comparison: the `D^3` parts cancel while `J(D,E_2)!=0` |
| `P=x^2y^4-6xy^3+(9+x^3)y^2`, face `(X-3)^2` | Assuming a repeated-root cluster is totally ramified: here it splits into two index-one branches |
| `P=x+(y^2+y)^2`, `Q=y` (an automorphism) | "Irreducible fibres of `P` imply the approximate root is non-composite": all fibres irreducible, `delta_2(P)=y^2+y` composite |

## 4. Blocked inferences

`docs/proof-graph.yaml` `blocked_inferences` is authoritative and currently
holds nineteen entries, each with the control that refuted it. Read it in full
before proposing a mechanism. The names are:
`simultaneous_stripping_preserves_keller`,
`repeated_first_face_is_an_independent_restriction`,
`corrected_endpoint_pole_implies_original_pole`,
`two_sided_lower_defect_is_a_contradiction`,
`local_symplectic_sheets_imply_conductor_unit`,
`edge_and_row_identities_alone_close_rns`,
`finite_dual_corpus_yields_support_independent_certificate`,
`polynomial_primitive_implies_unramified_projection`,
`finite_jet_incompatibility_closes_poisson`,
`higher_principal_parts_give_new_local_cokernel`,
`finite_punctures_imply_brieskorn_coherence`,
`boundary_minimality_gives_universal_lower_bound`,
`lnd_classification_excludes_all_hamiltonians`,
`sum_of_brackets_is_single_bracket`,
`finite_support_exclusion_is_universal`,
`rational_darboux_descent_is_polynomial_descent`,
`aggregate_residue_replaces_individual_punctures`,
`U4_exact_root_differential_implies_genus_zero`,
`U4_arbitrary_divisorial_common_powers_imply_JD`.

## 4b. Retired gate entries, 17 September 2026

The 116 pre-R14 `direct-*` and `r7-*` frozen entries belonged to the corner-machine
and H9/H10 era. No node of the current graph claimed them, so the gate never ran
them: they were configuration that certified nothing. They are retired from
`scripts/frozen-checks.yaml`.

Before retiring, every recorded digest was re-verified against the working tree.
**113 entries were byte-identical** to their frozen state, so their recorded PASS
still described the files on disk. **Two entries had drifted** and their recorded
PASS no longer applied to the current files:

    r7-jc2-universal-bridge-author-proofs   docs/jc2-universal-bridge.yaml
    r7-resj-structure-lanes-author-proofs   check_r7_resj_generator_minors.py
                                            check_r7_resj_hilbert_betti.py

The checker scripts and their notes stay in `research/general-pq-carry-20260911/`
as evidence. Reopening the legacy route means rerunning them, and the retired
entries with their exact commands remain recoverable from git history.

## 4c. Prior art: the slope-one closure is not ours (18 September)

GGV arXiv:1605.09430 Corollary 1.6 proves that no edge of `H(P)` has slope one,
for **any** Jacobian pair, with no minimality hypothesis. Their Theorem 1.5
proves it by the same mechanism we used: an explicit primitive
`J~ = Coef(Q D_x P)x^-1 + int_y [P,Q]`, exactness of
`(J~ - Q D_x P)dx - (Q D_y P)dy`, and vanishing on a Newton-Puiseux branch of
`P`. Verified at the source. They attribute the statement further back, to
Cassou-Nogues 2011 by a method of Makar-Limanov 2014, neither of which is held
here - that chain rests on GGV's citation.

Their result is also **stronger** than what the repository had: minimality-free,
and it supersedes Heitmann's minimality-dependent slope `<= 1` bound.

What survives as ours, and only pending its own prior-art check: the invariance
`Res(X dY) = J(Phi) Res(x dy)` under polynomial source automorphisms, and the
arbitrary-slope formula `Res(x dy) = -B[tau^{B-A}]X` with its three-case split.
Neither is in GGV 2016.

The R20 audit's NOT FOUND verdict was correct for its corpus of 22 papers and
wrong about the world: this paper was fetched only afterwards. Any future
novelty claim must name the corpus it searched.


## 4d. The R20 narrative, parked from the dashboard

## What R20 changed

### 1. Repeated-face geometry now removes a real universal subclass

The first mixed face is necessarily `C^r`. Under total ramification at a
nonzero root, the actual branch has a finite polynomial target limit
`q_0(p)`, so its image in the nonproper set is the graph

    {(p,q_0(p))}.

Chau's parameterization theorem forbids such a component for `r>=2`. Thus the
entire totally-ramified repeated-face class is excluded. There are **two**
geometric gaps, not one. First, a repeated cluster that **splits into several
smaller-index branches**; an explicit control shows this happens
(`R20_HGEN_GAP`). Second, and not previously named: every step of the argument
picks a **nonzero** root of `C`, so if `C = c X^h` - a pure power, no nonzero
roots - the construction is vacuous. That is not an exotic case; it is where the
monomial leading form and the monomial short edge live
(`R20_ZERO_ROOT_FACE_GAP`).

### 2. The unequal-slope Liouville obstruction is now an explicit relation

For the first `A<B` step at the stated transverse root,

    Res_gamma(x dy)
      = -B [p_1 C''-p_1' C'](alpha)/(2 C'(alpha)^3).

Keller therefore forces

    Delta(alpha)=p_1(alpha)C''(alpha)-p_1'(alpha)C'(alpha)=0.

This is instance-sensitive but not contradictory: `p_1=lambda C'` survives.
The open problem is now genuinely coupled: decide whether the full `P,Q`
recurrence plus nonzero endpoint permits `Delta=0`.

### 3. High approximate-root/Faber channels are no longer a frontier

The corrected all-rank canonical expansion is independently passed. In a
monic D-adic basis the exact digits are obtained by reducing every product
before reading its channel, and the highest canonical coefficient is known at
all ranks. The Faber calculation is stronger: for a polynomial Keller mate all
Faber coefficients are complex scalars, and every canonical D-adic digit of
index `>=r` then vanishes automatically for arbitrary scalar Faber
combinations.

Therefore **high-channel algebra cannot force the high scalars to vanish**,
and the old task "extend the carry-safe channel" is retired.

**Unresolved tension, and the retirement rests on it.** `R20_CARRY_SAFE_CHANNEL`
derives a NONTRIVIAL condition `deg_y J(D,E_{s-1}) < v` at channel `r+s-1`,
which is itself an index `>= r`. Either the automatic vanishing makes that
condition vacuous - in which case the carry-safe result line is superseded and
must be marked - or the two statements concern different objects and the
difference must be written down. Nothing on `main` resolves this. The live algebraic
obstruction is now:

    low canonical digits C_0,...,C_(r-1)
      + literal RNS pullback/support restrictions
      + legal normalization/descent.

In the resonant case `s-1=rk`, the legal target shear
`Q -> Q+cP^k` shifts the boundary scalar exactly and preserves RNS. Outside
that case, a formal/Tschirnhausen change of the approximate root is not a legal
RNS descent until support and the polynomial move are proved explicitly.

### 4. Two proposed bridges are dead

Kaliman's irreducible-fibre reduction is useful for JC2 in general and gives a
conditional denominator-removal theorem, but it is **not compatible with the
fixed RNS normalization**. The residue-pairing-rank proposal is identically
zero by a general primitive identity. Neither is a current RNS route.


## 5. Where the long history lives

Archived dashboards, in order, are in `docs/history/` (`PLAN-before-*.md`);
each was the live dashboard when the route named in its filename was replaced.
`docs/hard-blockers-20260914.md` is the controller's assessment of what the
corner machine could and could not reach. The R14-R17 packets are under
`research/general-pq-carry-20260911/r14..r16/` and `research/r17*/`. Presence
of a note on `main` preserves provenance and promotes nothing.
