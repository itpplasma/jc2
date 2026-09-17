# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 21: R23 simple-cluster divisibility and pre-parameter nonsplitting audit.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `bd51012164073da43622d562796cf91ae9506ddb`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian, and independently verified noninvertibility. No audited delta below meets either contract.

Every result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads immediately before publication gave `main=23017138b9b7b71a880e78a8e00c6c78bdd06359` and controller head `bd51012164073da43622d562796cf91ae9506ddb`. Main is 20 commits ahead of the checkpoint-20 observed main `18a290853931e5d507b33031a4a6d47ccb9498ad`. The substantive new files are `research/r23-frontier/01-terminal-synthesis-and-divisibility.md` and `02-preparameter-nonsplitting.md`; the remaining commits reconcile the R23 dashboard/proof graph and merge checkpoint 20 by ancestry.

The live non-controller refs are unchanged: coupled repair `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b`, low Faber `961d55701526920d4316a4fbd4688de90e4dd375`, split cluster `c209b79407654e58c3c1cdae44de76f63ab55626`, and zero root `e40decb0f37822121254073da448972c53ad28c6`. Fresh compare calls show all are strict ancestors of current main.

All ten requested R16/R15/one-shot producer refs remain absent live. Their integrated pins and the supporting R15-P1/P2/X1, R14-X2 and HC2 inputs are unchanged from checkpoint 20 and are DUPLICATE for this delta.

## Toric residue and simple-cluster first-row divisibility

**INDEPENDENT-PASS — current main `research/r23-frontier/01-terminal-synthesis-and-divisibility.md`, exact stated scope.**

Work in the primitive `(1,2)` chart
`x=t z`, `y=t^(-2) z^(-1)`, with `v>u>0`,
`delta=2v-u`, and
`t^(r delta) P(tz,t^-2 z^-1)=C(z)^r+sum_(j>=1) p_j(z)t^j`.
Let `alpha!=0` be a simple root of `C`. Consume the independently reviewed simple-root classification from checkpoint 20: the cluster has exactly `r` source branches, all of source index one.

For an index-one branch
`z_i(t)=alpha+a_i t+O(t^2)`,
the exact original-plane one-form is
`x dy=-2 t^-2 dt-t^-1 dz/z`,
so
`Res_(gamma_i)(x dy)=-a_i/alpha`.
The polynomial primitive
`dR=Q dP+kappa x dy`
forces each individual fibre-branch residue to vanish. Hence every `a_i=0`, so every root satisfies
`z_i(t)-alpha=O(t^2)`.

In the local Weierstrass factorization
`F(t,z)=V(t,z) product_i(z-z_i(t))`,
with `V(0,alpha)!=0`, choosing one shifted factor costs at least `t^2`. Therefore the coefficient of `t^j` is divisible by at least
`(z-alpha)^(r-floor(j/2))`.
Thus
`ord_alpha p_j >= max(0,r-floor(j/2))`
for `1<=j<2r`, in particular
`ord_alpha p_1>=r`.
The fibre parameter occurs only at order `r delta`; since `delta>=3`, it is absent in the displayed range.

I independently reconstructed this factor-counting argument. As a regression, I expanded products with `r=2,3,4,5`, arbitrary nontrivial `O(t^2)` root shifts and a nontrivial analytic unit; every coefficient through `j<2r` attained or exceeded the claimed valuation.

The global support consequence also passes at its stated guards. For a maximal-span squarefree `(1,2)` face, write `d=floor(u/2)` and
`C=z^(u-v-d) F_d(z)` with `deg F_d=d`, `F_d(0)!=0`.
The row-one support has
`p_1=z^(r(u-v)-L)R_1`, `deg R_1<=L`, `L=floor((ru-1)/2)`.
Every root of squarefree `F_d` is simple and nonzero, hence `F_d^r | R_1`.
If `u=2d`, then `L=rd-1<rd`, forcing `p_1=0`.
If `u=2d+1`, then with `k=floor((r-1)/2)`,
`p_1=C^r z^(-k)T`, `deg T<=k`.
Repeated roots, shorter faces, other primitive slopes, and later-row propagation remain outside this theorem.

## Low rows reconstruct a common approximate-root prefix

**INDEPENDENT-PASS — current main `research/r23-frontier/02-preparameter-nonsplitting.md`, exact even-u/maximal-squarefree `(1,2)` scope.**

After the preceding theorem gives `p_1=0`, the exact toric Jacobian recurrence has
`E_k=sum_(i+j=k)((r delta-i)p_i q_j'-(s delta-j)p_i' q_j)`,
with endpoint `K=(r+s)delta-1`,
`E_k=0` for `k<K`, and `E_K=-kappa/z`.

Row 1 gives
`delta C q_1'-(s delta-1)C' q_1=0`.
At a simple root, a nonzero regular solution would have order `s-1/delta`, nonintegral because `delta>=3`, hence `q_1=0`.

At row 2, setting
`D_2=r q_2-s beta C^(s-r)p_2`
gives exactly
`E_2=C^(r-1)(delta C D_2'-(s delta-2)C'D_2)`.
The same regularity argument gives `D_2=0`, hence
`q_2=(s/r) beta C^(s-r)p_2`.

Locally `p_2=C^(r-1)h`. The nonlinear row-4 `(2,2)` forcing is canceled identically by
`D_4^part=beta*s*(s-r)/(2r) C^(s-2)h^2`,
where `D_4=rq_4-s beta C^(s-r)p_4`.
Thus raw row 4 is not a new obstruction; it reconstructs the quadratic common-root correction. Homogeneous resonances at row indices divisible by `delta` remain.

I independently rederived the row-2 identity and row-4 cancellation symbolically; both residuals reduce identically to zero.

## Pre-parameter nonsplitting

**INDEPENDENT-PASS — current main `research/r23-frontier/02-preparameter-nonsplitting.md`, conditional only on the already independently passed simple-root target-orbit classification.**

Let `K=C(p)` and consider the local degree-`r` Weierstrass cluster of
`F_p(t,z)=C(z)^r+sum_(j>=1)p_j(z)t^j-p t^(r delta)`.
Checkpoint 20 supplies that all `r` source branches have index one and each finite target value `q_i(p)` generates a degree-`r` extension of `K`.

Assume the first genuine source split occurs at root order `nu<delta`. Before that scale all common prefix coefficients are constants, and the fibre parameter term has weighted order `r delta>r nu`. The characteristic polynomial governing the split therefore lies in `C[W]` and has at least two distinct roots. Hensel factorization over `K[[t]]` then decomposes the degree-`r` cluster into proper factors of degrees `k_j<r`.

For any branch in a degree-`k_j` factor, the corresponding complete valued-field extension over `K((t))` has degree at most `k_j`; its residue-field degree is therefore at most `k_j`. The finite target limit lies in that residue field, so
`[K(q_i):K]<=k_j<r`,
contradicting the reviewed degree-`r` target orbit. Hence no split occurs before `delta`.

Therefore all branches have a common prefix
`z_i(t,p)=z_*(t)+O(t^delta)`,
with the coefficients of `z_*` through order `delta-1` in `C`. The conclusion is local. The recentering `z->z-z_*(t)` is not thereby a polynomial source automorphism or a global approximate root.

## Remaining unreviewed/new claims

**AUTHOR-PROOF — R23 high-degree scalar-Faber vanishing band.**
Main additionally claims that for a full scalar-Faber/native-rectangle combination,
`s*max(u,v)<=m<=s(u+v)` and `h not| m` imply the actual scalar coefficient `c_m=0`.
This is stronger than the independently passed associated-graded leading-index theorem. The synthesis note states the band but does not supply a complete all-index triangular proof there. I did not promote it. Targeted small-parameter linear-algebra tests found no counterexample, but finite tests are not a universal proof.

**EXACT-COMPUTATION — pre-parameter checker.**
`research/r23-frontier/preparameter-verification.json` reports 6/6 PASS for the row-2 identity, common-root row-2 solution, row-4 forcing factorization, row-4 particular solution, and the two coordinate Jacobians. These checks supplement, but do not replace, the arguments above.

**OPEN — terminal Newton transverse step.**
After the common prefix, the proposed scaling
`z=z_*(t)+t^delta W`
has source-coordinate determinant `t^(delta-2)/z` and therefore
`J_(t,W)(P,Q)=kappa t^(delta-2)/z`.
The intended limiting pair `A(W),B(W)` of degrees `(r,s)` and the first nonzero transverse coefficient have not yet produced a target-degree drop, a legal polynomial descent, or a counterexample. A bare immersion/Bezout relation is nonterminal.

## Requested terminal compositions

U3 coverage + U4 divisibility + strict termination remains OPEN: no universal RNS exclusion or terminating JD descent. G1 + P1 remains OPEN at universal finite-end unramifiedness. D1 zero different remains OPEN. P3 + P2 remains OPEN with the selected finite-image and `c_E>=2` guards unchanged. HC3 + U4 remains OPEN in the composite/two-root regimes; JD remains intended output, not premise. X3 + X2 remains OPEN because no actual bracket-one pair exists.

The new R23 results significantly narrow the strongest simple-root `(1,2)` sector: for maximal squarefree even `u`, `p_1=q_1=0`, row 2 is forced into the common-root form, raw row 4 supplies only the expected quadratic correction, and all `r` source roots share one complex prefix until the fibre parameter scale `delta`. The unresolved implication is global: convert that local common prefix into original-ring divisibility/support or a legal decreasing move, then extract more than immersion from the terminal Newton transverse equation.

No explicit polynomial Keller counterexample and no unrestricted four-identity inverse were published.

## Execution boundary

Fresh authorized GitHub refs and exact files were used. The simple-cluster residue/divisibility argument, native support count, low-row recurrences, and pre-parameter field-degree contradiction were independently reconstructed. Independent exact symbolic checks verified the row-2 and row-4 identities; a separate root-product regression checked the valuation staircase for `r=2..5`. The producer's 6/6 checker artifact was inspected, not adopted as proof. Producer-wide suites, repository-wide gate, Lean and formal verification were not run.

OPEN
