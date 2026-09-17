# R16-C0 terminal mathematics

17 September 2026. Checkpoint 15: native weighted moments, fibre torsion and
Faber transport. Existing branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `387d3453c83afe9a001f51610177f8728b943557`.
Reconciled main: `b0a2a84b425aea1a269a9e94a2414a60df9cf380`, which contains
checkpoint 13 and the complete slope-one packet. The concurrent checkpoint 14
is retained as the first merge parent and copied verbatim under `checkpoint-14-preserved/`.

## Terminal contract

The unrestricted theorem still requires arbitrary polynomial Keller input,
polynomial A,B and all four inverse identities, or an explicit characteristic-zero
polynomial counterexample with an exact noninvertibility certificate. Neither
has been obtained. Earlier independently passed results keep their scopes;
checkpoints 13-14 remain in the parent history and their preserved files. The
approximate-root ring statement requires r invertible, not merely characteristic
zero; our application is over C[X], where that requirement holds.

## New mathematical checkpoint

Complete proofs: `execution-20260917/01-native-moments-and-fibre-torsion.md`.
New results are AUTHOR-PROOF, pending independent review.

Write delta=J(P,-), A=C[x,y], M_P=A/delta(A). For an actual normalized place
of P=c, define Lambda_gamma(F)=Res_gamma((integral_0^x F(u,y)du)dy).

1. **Native weighted annihilator.** For every h in C[T] and every polynomial Q,
   Lambda_gamma(h(P)delta Q)=0. The explicit polynomial primitive proves this
   with unrestricted mate degree. The functional transports under a polynomial
   source automorphism by its nonzero constant Jacobian factor.
2. **Exact moving-input law.** On a simultaneous normalization stratum, the
   derivative of a centred weight (P-c)^m, m>=1, retains
   m(P-c)^(m-1)(Pdot-cdot)F+(P-c)^m Fdot. Its endpoint vanishes but Pdot does not.
   At m=0 the endpoint returns. This is not a fixed-P divisibility induction.
3. **Exact fibre torsion.** For f=P-c,

       0 -> ker(delta)/f ker(delta)
         -> ker(delta_bar on A/(f)) -> M_P[f] -> 0,

   with connecting map [G] -> [delta G/f]. For a nonsingular primitive pencil
   with n_c components, M_P[P-c]=C^(n_c)/C. This is the first torsion layer,
   not a bound on higher torsion or a finite-generation theorem.
4. **Constructive denominator removal.** If every P-c is prime, then

       {R in C(x,y): delta R in A}=A+C(P),
       delta(C(x,y)) intersection A=delta(A),

   and M_P embeds into its generic-fibre localization. A rational pole must
   be vertical. Repeated scalar remainder subtraction along factors P-c
   terminates by strict decrease of denominator degree. This uses no Keller
   inverse and supplies no rational primitive. The latest repeated-face worker
   independently registered the same theorem at `5f677251...`; overlap is
   recorded, not counted as independent review or novelty.
5. **Exact Faber high-channel obligation.** In the legal native shear
   x=X+Y,y=Y, set g=u+v, D=rg, E=sg and Phi_m=(P_hat^(m/D))_+. The actual mate
   has scalar coefficients c_m. With D_g=Phi_g and c_E=beta,

       deg_Y(Q_hat-beta D_g^s)<=E-g
       iff c_m=0 for E-g<m<E.

   No proof of the channel vanishing or the stronger total-degree inequality
   is claimed.

## Discriminating checks, not another sparse campaign

For P=x^4 y^6+x-y the steep branch has Lambda(1)=0 but Lambda(P^7)=-7.
The same native oracle annihilates all 70 full rectangle columns and all 16
transported Faber columns. The all-index monomial formula is proved by
Lagrange inversion, not extrapolated from this finite replay.

For P_e=x+x^(e+1)y, the selected special-fibre place gives
Lambda(P_e^(e-1))=1/e. The polynomial q_e=((1+x^e y)^e-1)/e satisfies
J(P_e,q_e)=P_e^e, recovering Ann([1])=(P_e^e). Thus the native moment detects
the global torsion that generic localization removes. An initially proposed
extra denominator in q_e failed at e=1 and was corrected explicitly in the
prediction record before acceptance.

The denominator algorithm also passes on the noncoordinate integral-fibre
pencil x^2+y^3, and rejects the D1 scalar-remainder failure. That elliptic
pencil simultaneously proves why vanishing of every place residue is NOT
unrestricted exactness: every normalized fibre has one place at infinity,
but evaluation at its critical origin detects [1]!=0. It is not Keller.

## Current terminal equation and integration boundary

The remaining native/Faber producer is

    sum_(m=0)^E c_m J(P_hat,Phi_m)=kappa,

with the exactly transported full native support constraints. A nonzero
weighted residue witness excludes it, but no universal witness producer or
complete repeated-block obstruction transport has been supplied. All-integral
fibres remove rational-to-polynomial primitive torsion on the Kaliman lane;
they have NOT been shown compatible with degree-minimal RNS. The two routes
remain separate until that bridge is proved. Conductor unit, arbitrary finite-end
unramifiedness and an actual bracket-one pair remain unproved, not newly assumed.

The latest main programme and literature constraints were preserved, including
its numerical exclusions and its unresolved approximate-root gap. No new
bounded support enumeration, main rewrite or sibling edit was performed.

## Executed evidence

`python execution-20260917/verify_native_moments.py`: 226 exact assertions PASS.
Both script hashes, versions and scope are in `execution-20260917/verification.json`.
The checker includes independent binomial/branch-integral oracles, repeated
polynomial denominator cancellation, rational-input refusal, the exact
projection-versus-total-degree control, and four inverse identities for the
explicit known automorphism only.

Shell Git could not resolve github.com. The full repository gate, Lean build,
and independent mathematical review were not run. API ancestry/readback and
local packet checks are not represented as those missing checks. The worker
commit is a mathematical checkpoint awaiting the main controller's review and
central graph/frozen-gate integration; it is not a promoted terminal theorem.

OPEN
