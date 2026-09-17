# R17-G2 conductor / normalization / gluing working packet

Date: 17 September 2026. Assigned branch: worker/r17-conductor-gluing-20260917.
Terminal verdict: OPEN. PLAN.md remains the sole live project dashboard.
This requested working packet is not a parallel project status system.

## Provenance and claim boundary

The branch was created from the actual live last-row head
f7847086c1bced4256bab30366d9df0bdf971b2e, not the supplied older e4369555.
Its root tree is ff4bcf374227d1af54c17c0f997e3d07c07da989.
Main was fetched at b895864b5c5b5189b9f1c0e55a553522dedbd8c9.
The comparison has common ancestor 8176093bf1f9687b69b1d4e2d674e2fcad58d0c3;
main adds only three PLAN status lines. This checkpoint preserves main as
an additional parent and takes its exact PLAN blob, without modifying main.

Other observed heads: Astra synthesis c7b5936fe66879c9f5bb8be32f7290d38776475a;
RNS terminal initially 0c3b33e3126935197732ad97655ffbb682ab3008, then
04f6385e443863f3c6355feabf7e213dabdaac77 at the pre-checkpoint refresh;
RNS CAS union cf5c8e3b2774c1e473e03100f7a6f15fee3b6a95;
constructive worker 190f2384a92868d7dea15e771c042b59792f03d8.
R15-P1, R15-P2 and R16-P3 are read from their integrated packets on main.
No sibling result is promoted by this branch. New written proofs are
AUTHOR-PROOF pending independent review, not PROVED-HERE.

## Frozen working contract

TERMINAL CLAIM: for every polynomial plane Keller pair, the last-row index
I is a unit, hence B=C[x,P,Q]=A=C[x,y], followed by the checked Formanek
consumer and all four polynomial inverse identities; alternatively exhibit
a genuine characteristic-zero noninvertible polynomial Keller pair.

ESTABLISHED INPUT: the monic last-row packet supplies finite free orders
C[x,p] subset B subset A, the common fraction field, the monic relation R,
the index I, and H with R_X=kappa H, R_U=-Q_y H, R_V=P_y H and Norm(H)=I^2.
These inputs retain their recorded AUTHOR-PROOF scope.

FIRST GAP: exclude actual finite branch identifications, using global
polynomiality on the whole source plane rather than local unramifiedness.

FALSIFIER: a nonnormal finite order with the displayed determinant and
trace identities; especially one satisfying the full Keller identity on a
principal open source. Such an example defeats a local inference, but is
not a polynomial-plane counterexample.

FORBIDDEN INFERENCES: unramified normalization implies normal; a different
creates a componentwise polar obstruction; conductor implies a missing
boundary branch without a map; nonconstant index implies sparse RNS or
literal U2 row divisibility; sampled identities imply universal closure.

CHECK: derive the conductor ideal by trace-dual lattices, identify H by a
finite divided-difference resultant, give the exact completed gluing model,
then test componentwise and boundary consequences against explicit controls.

## Predictions recorded before computation

E1. For monic P and primitive Q, set
DeltaP=(P(x,z)-P(x,y))/(z-y), DeltaQ=(Q(x,z)-Q(x,y))/(z-y).
Predict Res_z(DeltaP,DeltaQ)=H and conductor(B,A)=H A. Compare a
multiplication-matrix oracle, resultants, and direct conductor membership.

E2. Polynomial control P=x+y^5+y, Q=y^3 should have J=3y^2,
(P_y,Q_y)=A, scalar Faber expansion Q=Phi_3, a nonunit conductor,
and Norm(H)=I^2. It is expressly not Keller. Determine the first
constant-Jacobian tail identity it violates instead of discarding it.

E3. On C[x,y,y^-1], predict P=y^2, Q=y^3-x/(2y), J=1,
c=p-x/(2p), R=V^2-p*c^2, I=H=c and Norm(H)=c^2.
Predict finite etale degree two over C[p,p^-1,Q], with gluing over c=0.
This tests whether even the full local Keller identity forces normality
or forces conductor images to be nonproper values. Q has a genuine pole
on y=0, so this is not a polynomial-plane counterexample.

E4. In a split completed Keller fibre, predict smooth inverse sheets
X=f_i(U,V), y=g_i(U,V), and branch conductor product
product_{j!=i}(f_i-f_j). Test that finite-conductor principal parts of
P,Q are zero and that equal residues alone do not impose all gluing jets.

## Execution constraints

Shell GitHub access failed DNS. Repository reads and history-preserving
writes use the authorized GitHub connector. Python/SymPy exact computations
can run locally, but a full checkout is unavailable. The repository gate
script was read; neither its fast gate nor the full graph/proof-map gate
has been run or passed. No independent review or formal promotion is claimed.
A status/provenance checkpoint is not mathematical completion.
