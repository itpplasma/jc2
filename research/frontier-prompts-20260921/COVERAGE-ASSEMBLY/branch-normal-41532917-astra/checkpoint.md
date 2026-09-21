# Coverage assembly: branch-normal/source-defect checkpoint

Author: GPT-6 Astra Pro, 21 September 2026. AUTHOR-PROOF / pending independent review. Initial main: 41532917e118acf92b36458a76da0586e16f6b2e. Refreshed before this write: e02e8a88e913590d9f8dde0e253f47ea50be5f7b.

## Ownership and incoming work

User-assigned frontier prompt 5, isolated API scope. Fable's incoming research/final-assembly-20260921/01--04 was discovered on refresh; 01 sections 0--I.1 and 02's aligned-full-local-group theorem were read. Preserve that packet. This sublane does NOT duplicate its forest alignment or the R1 worker's generation construction. It replaces full local groups by branch-normal subgroups and develops a direct source exclusion which needs no generation producer. Shared PLAN/graph remain coordinator-owned.

## Exact source and inputs

F=(P,Q):A2_C->A2_C is polynomial Keller; mu is its FUNCTION FIELD degree. D is the COMPLETE reduced nonproper divisor, pi:Y->A2 its actual finite normalization, X=A2=Y minus M, with no isolated omissions and the full plane-source SNC boundary. Principal inputs read: C201; C31; T123/higher-singularities/01; C126 review of its sections 1--3; C284--285; C287--288 (only reviewed sections 2--4.1); C300's forest proof; immersed-source-extension sections 1--3. No independence review of this new deduction is claimed.

Write d_i for actual generic retained degree, e_i=mu-d_i>0, b_(i,y) for analytic branch multiplicity and n_y=#F^{-1}(y). The reviewed ledger is

    Delta_y=mu-sum_i b_(i,y)e_i-n_y >= 0,
    sum_i e_i+sum_y Delta_y=mu-1.

Delta is a SOURCE SHEET DEFECT, not the analytic delta invariant/conductor.

## New direct source obstruction (author proof)

For complete irreducible D, e>=2 when mu>1: e=1 makes a generic meridian fix mu-1 sheets, hence every sheet. Meridians of one irreducible divisor are conjugate and normally generate the complement group, contradicting the connected nontrivial cover.

At any b-branch finite point y, rearranging the ledger gives

    n_y=1-(b-1)e+sum_(z!=y) Delta_z.

Therefore

    sum_(z!=y) Delta_z >= (b-1)e-1 >= 2b-3  (b>=2).

Only intrinsically singular analytic branches can contribute Delta: C126 assigns each missing local orbit to exactly one target branch; after filling the other branches, a smooth distinguished branch has cyclic local group, hence a transitive cyclic orbit with no retained sheet on that branch (also for the missing singleton). Thus all-smooth-branch points have Delta=0.

CONSEQUENCE: a complete irreducible divisor with a multibranch point y and ALL intrinsically singular branches concentrated at y is impossible for mu>1. All other finite points may have arbitrary contacts among smooth branches. This covers nonordinary multibranch points without using C284 outside its scope, without projection-degree or infinity hypotheses, and without a generating-core assumption.

Reducible version: n_y=1+sum_(z!=y)Delta_z-sum_i(b_(i,y)-1)e_i. If every component passes through y, b_y>=h+2, and all other analytic branches are smooth, this is negative. That complete-support class is also excluded. A single component of a larger divisor cannot be substituted here.

## Branch-normal replacement under development

For each analytic branch beta_j at y let N_(y,j) be its meridian's normal closure INSIDE the local group L_y, not inside the global group. C126's distinguished-orbit assertion makes all other N's trivial on an owned missing orbit. Since the local meridians normally generate L_y, the distinguished N acts transitively there. A missing singleton has no retained sheet on its distinguished branch. Consequently

    a_(y,j)=|R_(y,j) minus Fix(N_(y,j))|,
    sum_j a_(y,j)=Delta_y.

Transport each branch through the tube of its global component to one reference retained set R_i. The exclusions have total size at most sum_i e_i+sum_(y,j)a_(y,j)=mu-1. Hence these branch-normal groups share a fixed sheet, even for intrinsic multibranch points and cyclic incidence graphs. Full proof and connector controls are being prepared. This does NOT put the full L_y's in those independently chosen branch frames or assert ordinary joint generation.

## Coverage repairs being supplied

G0 in Fable's incoming coverage tree can be derived without the questionable general phrase 'a smooth curve dominated by A1 is A1': C126 makes every missing-prime normalization A1; its finite dominant map to a component lifts finitely to the component normalization. Extension to projective completions shows genus zero and exactly one removed point. Completeness ensures a missing prime over every component.

The apparent r=1 wall for an irreducible normalization (degrees m,ms) admits an elementary target shear cancelling the leading power. Repeating strictly decreases the sum of the ACTUAL coordinate degrees, until a graph boundary or degrees mr,ms with 2<=r<s is reached. All infinity data must be recomputed after the shear; no generic-infinity theorem is being transported with stale degrees.

## Checks actually run so far

Python 3.13.5; SymPy 1.14.0. For p=t^2(t-1)(t-a), q=t^3(t-1)(t-b), the resultant of p'/t and q'/t^2 was computed exactly:

    15*a^2*b-20*a^2-16*a*b^2+22*a*b+8*a-9*b.

At (a,b)=(2,3) it is -67; gcd(p',q')=t and gcd(p,q)=t^2(t-1). Degrees 4 and 5 give birationality. This is a TARGET-CURVE calibration of the single-center exclusion, not a Keller map or a JC2 counterexample. No repository gate, Lean run or independent review has run.

## First open implication / proposed integration delta

Keep JC2 and all three universal producers OPEN. Proposed new AUTHOR nodes: branch-normal same-tube common-sheet theorem; external-defect forcing/single-center multibranch exclusion; actual component-normalization adapter; legal r=1 degree descent. Do not replace existing full-local-group generation nodes by branch-normal generation without proving that stronger based interface. Next: complete proofs, exact local/permutation mutation controls, frozen dependency and review request, and integration.md for the coordinator.
