# ONE-PRIME-monomial-jacobian (lane H_A / one-missing-prime chart target)

Fable/Claude worker (Opus 5), 21 September 2026, under
`docs/agent/worker-preamble.md`. AUTHOR/EVIDENCE scope. No file outside this
directory was edited. No git command was run (read-only `git rev-parse`,
`git log`, `git hash-object` only).

## Provenance

- LIVE SHA at start: `9f9e3e587f9d939827f1751b7daf046c9275ec0b` (main).
  Main moved to `8037da93d26272159931f4acec7217f89bbd418d` during the task;
  the new commits were inspected (PLAN handoff `c75e03cd` recording this
  worker; Astra's chart source guard `SF-958d25f2-astra/03`, incorporated as
  an input correction in `02-result.md`). No conflicting claim landed.
- Dependency blobs (git hash-object at start):
  `R1-embedding-E-in-Y/02-result.md` `573706a2`,
  `R1-embedding-E-in-Y/01-target-and-bridge.md` `fd03beb4`,
  `research/literature/bgv-2026-endomorphisms-dossier.md` `acc3674b`,
  `review-global-line-51b82ecf/review.md` `9137717c`,
  `BP22-6e6ff82e/source-budget-slack.md` `d0437e60`,
  `CA-663c97d4-astra/02-two-traces-and-pole-order.md` `aaf17185`,
  `C/immersed-source-extension-20260921.md` `be44ed7b`,
  `docs/literature-statements.yaml` `91c6eb73` (MOH83-DEG100, GGHV22-125,
  LANG91-EQ, ABH77-TRI, AM73-DEF entries used as registered),
  `docs/agent/worker-preamble.md` `7884479f`.
- Environment: Python 3.14.7, sympy 1.14.0, msolve 0.10.1, Singular 4.4.1,
  Sage 10.9 (not used). Scratch: `/mnt/storage/claude-scratch/jc2/one-prime/`.

## Files

- `01-target-and-bridge.md`: EXACT TARGET (restated, then sharpened by
  Lemma 1), FIRST UNSUPPORTED BRIDGE, falsification design.
- `02-result.md`: Lemma 1 (the `mu>1` clause is vacuous; every solution is a
  JC2 counterexample; exact class `K(q,n,beta)`), Corollary 2 (geometric
  scope: target <=> every smooth `X u M_j` is impossible), Lemma 2 (exact
  finite chart-ring description, two-chart model, valuative form), Section 3
  (calibrated Groebner search with solver controls), Lemma 3 (`e`-jet along
  `M`), Lemma 4 (`mu_e`-invariant descent), obstruction to invariance;
  SCOPE / CONSUMER / MUTATION CONTROLS / RESIDUAL / NON-CLAIMS.
- `chart_ring.py`: exact substitution, regular subspace (kernel over `Q`),
  Jacobians. `controls.py`: classical and `F_e` controls, transport identity.
- `keller_search.py`, `run_grid.py`: bilinear Keller search in the chart
  ring by reduced Groebner basis (msolve), with solver controls
  (`none`, `Ponly`, `Qonly`) and the degenerate calibrations.
- `kummer_jet.py`: exact check of Lemma 3 on examples, controls and a mutation.
- `receipt.txt`: commands, environment, outputs, timeouts, unrun checks.

## Handoff

    LIVE SHA: 9f9e3e587f9d939827f1751b7daf046c9275ec0b (start); 8037da93 (last refresh)
    TARGET: monomial-Jacobian chart theorem: no (Pi, beta), q>=1, e>=2,
      Jac Pi = lambda u^(e-1), nontrivial separated torsor, with
      F = Pi o theta^(-1) polynomial and mu > 1.
    STATUS: NOT proved; NOT refuted. Sharpened and exactly located
      (stopping rule 4 in the weak sense: the bridge is identified as JC2 on
      an explicit class; no strictly smaller bridge found).
    NEW RESULT (author level): Lemma 1: the clause mu>1 is vacuous; any
      polynomial F = Pi o theta^(-1) has P,Q in the proper subring
      O(Y) not containing x, so F is a Keller non-automorphism; the target
      is exactly K(q,q+e,beta) = { Keller pairs with P,Q in O(Y(q,q+e,beta)) }
      = EMPTY, and by MOH83-DEG100 no member has degree <= 100, so every
      bounded search (and the e=1 / beta=0 calibrations) is predicted empty.
      Corollary 2: target <=> (non-contracted part) every Keller
      non-automorphism has every X u M_j singular (one cyclic quotient point
      of order dividing all pole orders); in particular no simple-pole
      coordinate along a missing prime. Lemma 2: exact finite linear
      description of O(Y) cap {deg_y <= a}; deg P <= a(n+q)/q hence
      max(a,b) >= ceil(101q/(2q+e)). Lemma 3: e-jet of Pi along u=0 is a
      rational reparametrisation of the image curve. Lemma 4: mu_e-invariant
      Pi = Phi(c,u^e) gives a Keller non-automorphism Phi of degree q mu/e,
      no contradiction; invariance is not forced (obstruction = algebraicity
      of the analytic deck transformation).
    FIRST OPEN IMPLICATION: K(q, q+e, beta) = EMPTY for e>=2 (equivalently:
      no Keller pair (P,Q) with v_M(P), v_M(Q) >= 0 for the divisorial
      valuation with generic arc y = -sum b_k x^(-(n-k)/q) + c x^(-n/q)).
      This is JC2 restricted to Keller maps with a smooth affine one-prime
      extension; no sub-implication is reviewed.
    DOWNSTREAM CONSUMER: reviewed one-bad reduction + PLAN H_A (sector
      excluded iff K = EMPTY for its data); BP22 equality sector
      (irreducible support); C_20260921_CA_TWO_TRACE_ENDPOINT (smooth Y
      hypothesis); route-ledger control: e=1 / beta=0 are not automorphism
      sectors.
    EXACT CONTROLS: (x, xy^2-y) swapped frame (q,n,beta)=(1,2,-w) regular,
      chart Jacobian -2cu-1; F_e on Y(1,e+1,w) regular, chart Jacobian
      -(2e-1)c^(2e-2)u^(e-1)((e+1)cu-e) (interior factor breaks (J));
      solver: no-regularity and one-sided regularity NONEMPTY, both-sided
      EMPTY; e=1, beta=0 EMPTY; jet mutation fails at the predicted order;
      contracting monomial-Jacobian map (cu, (lambda/(e-1)+mu c^(e-1))u^(e-1))
      outside the class.
    RESIDUAL CLASS: Keller (P,Q), a=deg_y P > b >= 1, both satisfying (R_s)
      for all s on Y(q,q+e,beta), e>=2, nontrivial separated torsor,
      max(a,b) >= ceil(101q/(2q+e)); one-bad sector: mu=2e, e>=3,
      a'(e-1) = mu-2+2g+r with r>=1 (so a'>=3). Smallest open: (q,e)=(1,3),
      a>=21; calibrated search finishes (a,b)<=(4,3) for twelve torsors
      (timeouts at b>=2 for (1,3,w),(1,4,w),(1,4,w^2)); all EMPTY.
    FILES: research/unblock-round-20260920/torsion/workers-20260921/
      ONE-PRIME-monomial-jacobian/{README.md, 01-target-and-bridge.md,
      02-result.md, chart_ring.py, controls.py, keller_search.py,
      run_grid.py, kummer_jet.py, receipt.txt}
    COMMITS: none (handed to coordinator).
    REVIEW REQUEST: fresh Luna on Lemma 1 (elementary; decides whether the
      sector target should be restated as K = EMPTY) and Corollary 2 (uses
      W14 A.1-A.3 plus the Astra guard correction); no review needed for the
      search (calibration only). Coordinator decision: whether to keep
      attacking K = EMPTY directly (it is JC2 on a class) or to attack the
      equivalent "every X u M_j singular" statement through the quotient
      point constraints of dossier Section 10.
