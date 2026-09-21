# BP23 developed pilots: exact capacity duality and a dimensional guard

21 September 2026. The weak-duality argument below is an elementary author derivation for a finite matrix; its application to Keller geometry still requires the reviewed source-capacity theorem and actual source rows. The relative-boundary discussion is a proof contract, not a newly proved universal transport theorem. `pilot-receipt.json` records exactly what the adjacent script checked.

## 1. A certificate that the existing capacity rows cannot work

Let B be a finite nonnegative rational matrix with rows indexed by actual selected target points and columns by components. For the intended source application, B_yi is the number of analytic branches of component i at point y. Let a_i=1+I_i.

The reviewed capacity approach seeks

    lambda_y >= 0,
    B^T lambda >= a,
    sum_y lambda_y <= 1.                            (P)

Suppose instead that an exact vector z satisfies

    z_i >= 0,
    B z <= 1,
    a dot z > 1.                                  (D)

Then (P) cannot hold. Indeed, componentwise multiplication by z and summation give

    a dot z <= (B^T lambda) dot z
            = lambda dot (Bz)
            <= sum_y lambda_y <= 1,

contradicting (D). This is weak duality; no optimization existence theorem or floating-point solver is needed.

**Scope:** (D) proves only that the displayed finite row catalogue cannot produce the certificate. It neither constructs a source nor proves that a different geometric inequality, a new actual row, or another method cannot exclude it. Conversely, a primal certificate is a geometric exclusion only after the exact source-capacity premises and its strictness/equality cases have been checked.

### First higher-excess diagnostic

For an irreducible I=2 profile the demand is a=3. If every available selected point has at most two analytic branches, choose z=1/2. Then Bz<=1 while a z=3/2>1. The existing branch-count rows cannot close that profile through this particular certificate.

A genuinely available row b=3 would admit lambda=1 and change the result. Such a point must be forced or constructed from the actual source; inserting it as a desired combinatorial row is invalid. A multiplicity-three unibranch cusp still has branch count b=1. Multiplicity, branch count and contact order must not be conflated.

At I=1 a two-branch row admits lambda=1, but this is the equality case, not a strict contradiction. The reviewed BP22 equality classifier supplies further consequences, with globally one missing prime only under irreducible complete support.

### Two components

Rows belonging to separate source points do not share their weight for free. For demands (2,1), the single row (2,1) admits weight one, while separate rows (1,0),(0,1) have the dual witness z=(1,1). This elementary distinction captures a common false budget improvement.

The script checks these examples, negative weights, insufficient dual margin, violated dual row constraints and omitted component columns using exact rational arithmetic.

## 2. A sharply scoped relative-boundary proof contract

The current marked-transport review isolates the following unfinished geometry. Before claiming a new complex/nonabelian source theorem, produce:

1. fixed compact balls whose full labelled boundary links form a proper smooth locally trivial family over a short parameter interval, including every simultaneous contact;
2. a single boundary isotopy c_s of that full labelled link family;
3. for each distinguished analytic branch beta, an actual branch-pair isotopy f_beta,s whose boundary discrepancy with c_s is an identity-based path in the initial-link stabilizer;
4. a smooth collar extension of that path, giving branchwise maps restricting to the SAME c_s;
5. literal isomorphisms of the exterior and local covering restrictions, satisfying the overlap cocycle before gluing.

The candidate collar construction uses q_beta,s=(f_beta,s|boundary)^(-1)c_s and a cutoff q_beta,eta(r)s. Its validity depends on the actual stabilizer path and product collar; an arbitrary endpoint mapping class is not enough. Brown's groupoid van Kampen theorem (L04) can handle disconnected overlaps only after representatives and inclusion functors are supplied.

If these geometric hypotheses are established, the source's distinguished-branch orbit factorization can be used without abelianizing a singular branch. The original carrier, missing/retained cycle markings and source ledger must then be transported once through the actual covering maps. None of the sixteen pilot checks proves these analytic/topological hypotheses. The next task is to construct them on a frozen simultaneous-contact model, not to relabel this contract as a theorem.

## 3. A dimensional control for global source claims

The following primary-source example is dimension three. Set t=1+xy and

    F1 = t^3 z + y^2 t(4+3xy),
    F2 = y + 3x t^2 z + 3xy^2(4+3xy),
    F3 = 2x - 3x^2 y - x^3 z.

Source: L16, Tao's 21 July 2026 exposition, equation (1), with the related elementary construction discussed in L17. The adjacent script independently expands the Jacobian determinant and obtains -2. It also evaluates the three distinct rational points

    (0,0,-1/4), (1,-3/2,13/2), (-1,3/2,13/2)

and obtains the common image (-1/4,0,0). A coefficient mutation is rejected by the determinant test.

This is not a plane counterexample and does not settle JC2. Its purpose here is methodological: a positive inversion claim that uses only dimension-independent polynomiality, global étaleness, contractibility of affine space and an invertible coframe must fail on this example. A viable plane argument must identify its additional two-dimensional step. Restricting a three-variable example to a plane does not preserve the needed square Jacobian or invariance conditions automatically.

## 4. Executed checks and exact boundary

Command actually run in this session:

    python3 /mnt/data/jc2-bp23/check_bp23_pilots.py

For a repository replay, run the same file under its published path:

    python3 research/big-picture-20260921/BP23-2cfa527e/check_bp23_pilots.py

Environment: Python 3.13.5, SymPy 1.14.0. Result: sixteen exact checks passed, comprising ten capacity/weak-duality controls and six determinant/collision/mutation checks. The exact script hash and individual tests are in `pilot-receipt.json`.

No independent mathematical review, full repository gate, Lean execution, source-realization theorem, universal certificate-existence theorem or transport proof is claimed. The control verifies what it says: finite certificate algebra and an explicit dimensional example.
