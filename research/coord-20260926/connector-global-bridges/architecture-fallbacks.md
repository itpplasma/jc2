# W16 completion architecture and source-preserving fallbacks

26 September 2026. Author synthesis and new elementary lemmas. Initial read base 3d641c57abd426759caa1b9f87088205f6c3f9c3. Independent mathematical review is required for new claims. This is a handoff attached to existing queue capsules, NOT a second status registry or scheduler. docs/proof-graph.yaml remains authoritative. No theorem is promoted here.

## A. Exact terminal contract: do not add unnecessary AND obligations

Fix an arbitrary original polynomial pair F=(P,Q), J(P,Q)=kappa in C*, source S=C[x,y], target subring R=C[P,Q], source field L=Frac(S), finite normalization Y=Spec(A), source open X=A2 and actual missing primes M_1,...,M_r. Use the reviewed per-prime chart construction and common source frame; do not reconstruct them merely to fill a queue. A hypothetical noninverse has r>0.

For each ACTUAL prime keep its own record

    (same P,Q, M_i, q_i,e_i,beta_i, source inclusion L->E_i,
     chart map, all finite/singular/infinity branches, retained markings).

A source-complete contradiction needs one of the following alternatives:

    OR
    +-- For every such F, at least ONE actual record satisfies the
    |   hypotheses of a reviewed chart-exclusion theorem.
    +-- For every such F, a direct whole-source invariant is contradictory.
    +-- Exclude F with r=1 AND exclude F with r>=2, retaining mixed q_i.

The first alternative can itself use a finite OR of mechanisms on a record. Proving EVERY chart excluded is sufficient but stronger than necessary. No theorem r>=2 is required for the prime-count split. Source polynomials are hypothetical throughout; proving an implication about them does not require constructing a counterexample first.

Two possible terminal suffixes must stay separate:

    actual chart/source excluded -> no hypothetical noninverse -> inverse;
    literal-R integral reciprocal -> retained-pole contradiction -> inverse.

Direct exclusion does NOT additionally require reciprocal integrality. Conversely chart regularity does not produce a literal-R monic equation. The global coverage assertion is a real mathematical theorem, not completed by writing a list of predicates. No proof of that assertion is supplied here.

## B. Selected delta-one: one exhaustive assembly instead of more profiles

The selected source remains q_chart=1,n=3,beta=s, I=C[s,t] intersect C[u,chi], u=1/s, chi=s^3*t+s. Keep the SAME finite P,Q, every R/E/H identity, kappa!=0, coprime h,k>=2 and the actual degree filter. The reviewed rational ODE is 2*S*Z'+S'*Z=eta!=0, deg S<=6, with root-order divisibility ord_a(S)=2*ord_a(r)/d. Its exhaustive shape list, not the number of completed jobs, owns this assembly.

| ODE shape | Exact exclusion input to review/consume | Residual boundary |
|---|---|---|
| constant S | Reviewed constant-slope square-profile argument | Keep the original high t-degree hypotheses. |
| degree-one S | Reviewed local simple-root Newton/residue theorem | Same finite arrays, not line jets. |
| [3] | delta-one-and-chart-adapters.md section 2 | New all-degree cubic argument; both source and termination reviews pending. |
| [4] | Reviewed square-quartic argument | Same chart transport and degenerate equilibria. |
| [3,1] | Section 1 local-unit corollary at the SIMPLE root | Applies regardless of nonzero c2; adapter review required. |
| [5] | Independently reviewed quintic-root theorem | Preserve its h,k,d range and endpoints. |
| [6] | Reviewed sextic classification plus Fisher constant-field obstruction | The two reviewed inputs must concern the same pair. |
| [5,1] | Local-unit corollary at the simple root; existing separate proof is also available | No transfer of pure-power coefficients. |
| [3,3] | two-cubic-all-weights-exclusion.md | New all-weight elimination; replaces neither the old (2,5) review nor source admission without review. |
| [4,1,1] with its ODE root-position condition | Local-unit corollary at either simple root | Retain symmetry but do not assume vanishing epsilon. |

Degree two and partitions with a forbidden multiplicity-two residue are already removed by the reviewed ODE classification. The same classification enforces the [4,1,1] symmetry. Odd d and the source gcd bound impose further restrictions; they cannot add a new ODE shape. Preserve those restrictions in each row rather than infer them from a similarly named queue job.

**Conditional assembly theorem.** If every input in this table, including the newly supplied all-weight [3,3] result and the simple-root/cubic adapters, passes at its exact scope, then no selected q_chart=1,n=3,beta=s, delta=1 pair exists. Proof: construct S from that same pair using the reviewed exact system; its shape is one table row; its unchanged local orders and endpoints satisfy that row's exclusion. The contradiction is uniform in the original pair degrees because each consumed theorem is uniform.

This fills the logical assembly conditional on the explicit reviews. It does not prove the remaining selected cases by decree. It also does not exclude other q=1 chart parameters, higher delay, q>1, or supply a selected-chart entrance theorem.

**Review fallback.** A failed row reopens only its exact scope. For the simple-root transfer, check ord G0=m(hk-h-k)+1 and cancellation of local units in lambda before extending a coefficient row. For cubic, isolate source-chart compression versus the equilibrium/termination lemma. For two-cubic, isolate endpoint admission versus one of the four field-degree strata. Keep the older (2,5) certificate. Do not return to a generic P,Q degree census when the failed condition is already a finite field-parameter condition.

## C. A genuine fallback beyond the Fermat-Hamiltonian model

The earlier proofs.md provides a rational-slice criterion and the explicit Fermat-Hamiltonian family. A new profile need not fit that particular family. The following elementary complete-curve test makes the more general fallback finite and exact.

### C1. Pole-bounded exactness theorem

Let Cbar be a smooth connected projective complex curve, K=C(Cbar), and omega a rational differential. At each pole p write m_p=-ord_p(omega)>0 and set

    D_omega=sum_p max(m_p-1,0)*p.

Then

    omega=df for some f in K  iff  omega belongs to d L(D_omega),
    L(D)={f in K: div(f)+D>=0} union {0}.                    (EX)

Proof. A pole of f of order n>0 gives a pole of df of order exactly n+1 in characteristic zero. Thus f has no pole outside the poles of omega and has order at most m_p-1 at each such pole; it belongs to L(D_omega). The converse follows immediately from membership. The kernel of d on L(D_omega) is C. This is an exact finite-dimensional linear membership problem once the complete curve and differential are known. It is NOT a finite ansatz for the original P,Q and does not impose a guessed degree cutoff.

Immediate fast exits: a nonzero residue at any place rules out exactness; a nonzero holomorphic omega has D_omega=0 and is not exact. Vanishing residues alone is NOT sufficient on a positive-genus curve. Example: on y^2=x^3-x, omega=x*dx/y has only a double pole at infinity and zero residue. Exactness would require a rational f with at most a simple pole there. The affine coordinate ring is C[x,y]/(y^2-x^3+x); its nonconstant elements A(x)+y B(x) have pole orders 2*deg A or 3+2*deg B, with different parity, so none has pole order one. Thus L(infinity)=C and omega is not exact.

### C2. No rational slice and finite covers

For a nonzero rational derivation delta on K, define omega by df=delta(f)*omega. Then delta(u)=1 is exactly du=omega. The previously supplied rational-slice theorem consequently gives

    K(T)^(delta+partial_T)=C  iff  omega is not rationally exact.

A finite separable extension cannot manufacture a rational primitive: if M/K is finite and delta(v)=1 in M, differentiation commutes with trace and delta(Tr(v)/[M:K])=1 in K. Equivalently, if a finite cover pulls omega back to an exact differential, trace descends a primitive. This is a field statement; every place of the BASE curve used to establish nonexactness must still be included.

### C3. Executable certificate, without new framework options

Within the existing capsule result.md, supply:

1. The normalization/smooth projective function field, its defining relations and ALL places where omega may have a pole (including every infinity branch).
2. Exact local orders/residues and the derived D_omega.
3. A proved complete basis of L(D_omega), not just functions found by a search.
4. The exact matrix of their differentials in a common rational-function basis, and a linear inconsistency certificate for omega or an exact primitive f.

If the field parameters vary, provide valid parameter patches and treat all zero leading coefficients and discriminant strata. A generic Riemann-Roch basis is not a uniform certificate on a singular degeneration. A successful primitive refutes THIS no-slice adapter, not JC2 or all constant-field methods. Save it as the decisive control and move to a genuinely different source mechanism.

## D. Full-source equations before fitting a global field model

The temptation to choose a convenient vector field first is the main risk. Derive it from the same P,Q first.

In source coordinates (s,t), assume the exact common-leading-form input

    deg_t P=p=d*h, deg_t Q=q_out=d*k,
    lc_t P=alpha*r(s)^h, lc_t Q=beta*r(s)^k,
    alpha*beta!=0, r(s)!=0, lambda=beta^h/alpha^k.

Let L0=hk-h-k and let W=Q^h-lambda*P^k have degree w in t with nonzero leading coefficient g0(s), w<d*h*k. Put ell=w-d*L0. These are hypotheses of this compression; common leading forms are not inferred from the two numerical degrees alone. The exact identity

    Q^(h-1)*(h*P*Q_t-k*Q*P_t)=P*W_t-k*W*P_t

gives for U=(h*P*Q_t-k*Q*P_t)/kappa

    deg_t U=ell-1,
    lc_t U=-(d*h*k-w)*alpha*g0/(kappa*beta^(h-1)*r^L0).

These follow from the noncanceling leading term w-k*p and polynomial exact division. In particular ell<1 is already impossible. For ell=2 one recovers the affine-in-t field used by the selected delta-one arguments. For larger ell, write U=sum_(j=0)^(ell-1) a_j(s)t^j. The exact divergence identity determines the other component as

    V_t=c(s)+(h+k)*t-sum_(j=0)^(ell-1) a_j'(s)*t^(j+1)/(j+1).

This is a full polynomial-field compression with one undetermined bottom function, not a theorem bounding ell. Impose actual chart membership on these same coefficients before looking for an energy curve or an all-support obstruction. Do not silently extrapolate ell=2 equilibrium formulas to higher delay.

For an actual q_chart,e,beta chart use A=P composed with lambda_i, B=Q composed with lambda_i and j=J_(u,c)(A,B)=-q_chart*kappa*u^(e-1). The polynomial derivation

    Dhat=(h*A*B_c-k*B*A_c) partial_u
         +(k*B*A_u-h*A*B_u) partial_c

satisfies Dhat(A)=h*j*A, Dhat(B)=k*j*B, div Dhat=(h+k)*j, and Dhat(A^k/B^h)=0. When e>1 the output cofactors are not constant eigenvalues. Rational time change preserves constants, not eigenvalues or divergence. Keep the original-source inclusion into this actual Kummer field, and distinguish q_chart from q_out and residue degree.

## E. Precise fallback ladder for the global q>1 task

The same existing q2/q3 field-transfer capsule owns the following tests; these are alternatives within a task, not new lane quotas.

**Primary:** derive exact generators realizing the complete source derivation, up to a nonzero rational multiplier, in the previously supplied Fermat-Hamiltonian family. Prove the field extension is finite and the original source ratio is retained. After its independent review, apply the accepted family theorem at its exact scope.

**Fallback 1:** if the full field does not have the Fermat form, test an exact stable curve field K and coordinate T with D|K=delta and D(T)=1. Use (EX), not genus or residues alone, to decide rational exactness of the actual dual differential. A faithful finite extension transfers the constant-field contradiction to A^k/B^h.

**Fallback 2:** if no curve-field model is forced, return the exact first unforced coefficient or missing stability equation. Feed that equation, with its full same-array source derivation, to the existing general-q membership/Jacobian owner. Seek an actual one-output-zero curve or injective source LINE only if the polynomial equations force it; no line/curve existence is assumed. The full source-array contradiction is a different route and needs no constant-field model.

**Fallback 3:** if a single chart retains compatible parameters, test the already-owned beta-bearing coupling of TWO ACTUAL primes on the same arrays. The hypothesis r>=2 is legitimate for this branch; the singleton must be treated separately. Do not choose unrelated chart solutions and call their product a source.

**Stop conditions:** one failed adapter and one substantive repair with the same obstruction end that adapter, not the W16 lane. An exact primitive ends the no-slice attempt for that curve. A passing finite prefix, consistent necessary field, or unavailable basis is a precise unresolved block, not a source witness. A completed countercontrol never justifies a new proof status by itself.

## F. Coverage and genuinely independent backups

The all-prime-adapter-coverage owner must prove the source-quantified disjunction in section A. For a theorem excluding only q=2,e=1,pure-beta, list all other actual q,e,beta predicates as residual. Even complete selected-delta-one exclusion leaves other q=1 parameters/higher delay and q>1 open. A mixture of excluded charts is enough if EVERY noninverse supplies at least one; the theorem selecting such a chart remains open.

The degree-upper-bound proposal in proof-paths/w16-assembly.md is a possible alternative global producer, not a consequence of the infinity lower budget. Do not infer the upper bound from the lower one, generic finite-degree formulas, or an r=0 automorphism. The original source-polynomial step must be identified before increasing its priority.

The covering finite-retention backup has a known disjointness-only countercontrol in proofs.md section 4. Its repair must use a hypothesis that that exact example fails (original X=A2, smooth A1 boundary, or an explicit r>=2 condition), and then prove complete retained-fibre divisibility at EVERY jump stratum. The Euler congruence alone is not the missing producer. It remains a scoped backup to covering, not an extra prerequisite of W16.

UFC and the full covering programme retain their own global sign/admission obligations. An m7/m9 improvement cannot be used as a universal W16 or R4-R7 theorem without its separate source adapter. No additional competing strategy registry is introduced.

## G. Execution order and completion receipts

Both W16 consumers already have leverage_prior=5; no priority change is justified merely by adding this note. Keep automatic 7x7 consumer scheduling and preserve existing running packets. Inside the dispatched consumers:

- Finish the frozen local-unit/cubic reviews and the now-supplied all-weight two-cubic review before extending those profile prefixes.
- Assemble the ten-row selected-delta-one scope table only after its inputs pass; return a source-specific theorem and uncovered chart predicates.
- In parallel, pursue the q>1 source-field adapters and the finite exactness fallback. Do not rerun the completed sextic field as discovery.

Every result records one exact implication, all hypotheses actually used, first hostile falsifier, complete exceptional branches, and what downstream consumer it satisfies. PASS of an algebraic checker is not independent mathematical review. If an application fails, preserve the proved conditional lemma and name the missing source implication. None of these instructions authorizes promotion of W16 or JC2.
