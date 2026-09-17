# R16-C0 hostile terminal referee

17 September 2026. Checkpoint 20: R23 reconciliation, Chau frame adapter, coupled-proof repair, and Faber scope correction.
Assigned branch: `worker/r16-c0-terminal-referee-20260916`.
Previous controller checkpoint: `cd6c98db69fcdcb1e460f78c2109544686dfd12a`.

## Terminal contract

PROOF requires arbitrary `P,Q in C[x,y]`, `J(P,Q)=kappa in C*`, polynomial `A,B in C[U,V]`, and all four identities `A(P,Q)=x`, `B(P,Q)=y`, `P(A,B)=U`, `Q(A,B)=V`. COUNTEREXAMPLE requires explicit characteristic-zero polynomial `P,Q`, exact constant nonzero Jacobian and independently verified noninvertibility. No audited delta below meets either contract.

Every result below receives exactly one label from INDEPENDENT-PASS, AUTHOR-PROOF, CONDITIONAL, EXACT-COMPUTATION, NEGATIVE-CONTROL, INVALID, DUPLICATE, OPEN.

## Fresh provenance

Fresh authorized GitHub reads immediately before publication gave `main=18a290853931e5d507b33031a4a6d47ccb9498ad` and controller head `cd6c98db69fcdcb1e460f78c2109544686dfd12a`. Live non-controller workers are unchanged from checkpoint 19: coupled repair `4b3911bfa8bd16f6e5f7a8c55aafc692609d5d6b`, low-Faber `961d55701526920d4316a4fbd4688de90e4dd375`, split cluster `c209b79407654e58c3c1cdae44de76f63ab55626`, and zero-root `e40decb0f37822121254073da448972c53ad28c6`.

Current main is five commits ahead of checkpoint-19 observed main `e8aee4507fb35c8caf69ec57bce2eba7931e06cd`. The mathematical delta is the R23 reconciliation at `18a290853931e5d507b33031a4a6d47ccb9498ad`, which selectively integrates the already-audited R22 packets and publishes three material scope repairs. The worker SHAs themselves have not moved.

All ten explicitly requested R16/R15/one-shot producer refs remain absent live. Their integrated mathematical pins and supporting R15-P1/P2/X1, R14-X2 and HC2 inputs are unchanged from checkpoint 19 and are DUPLICATE for this delta.

## Chau frame adapter closes the checkpoint-19 caveat

**INDEPENDENT-PASS — current main `research/r23-frontier/00-branch-ingest-review.md`, consuming CHAU04-T1.** Let an RNS pair have ordinary top corners `x^(ru)y^(rv)` and `beta x^(su)y^(sv)`. The linear source automorphism

`S(X,Y)=(X+Y,Y)`

has determinant one. Every lower RNS support point has strictly smaller total degree than the omitted northeast corner, so

`deg(P o S)=deg_Y(P o S)=r(u+v)`, with Y-leading coefficient 1,

`deg(Q o S)=deg_Y(Q o S)=s(u+v)`, with Y-leading coefficient beta.

Thus Chau 2004 Theorem 1 applies literally in this frame. Precomposition by the proper source automorphism S leaves the nonproper set `A_f` and the coprime degree ratio `(r,s)` unchanged. I independently checked the primary theorem statement: under these degree/monic hypotheses every irreducible component of `A_f` has a polynomial parameterization of degrees `(mr,ms)`.

If such a parameterization has generic degree `a` onto the normalization, both displayed degrees are `a` times the normalization coordinate degrees. Since `gcd(r,s)=1`, `a|m`; therefore the normalization coordinate degrees are again `(m' r,m' s)`. For a split local target limit field `C(p,q_i)`, its first-coordinate degree `ell_i` is consequently a positive multiple of r.

Combining with the independently passed local bound `ell_i<=r mu`, a simple face root (`mu=1`) forces

`ell_i=r`.

Hence its r local target limits form one full degree-r orbit. A source subbranch of ramification index `e>1` would repeat the same finite target limit among its tau-conjugates, contradicting the r distinct conjugate target values supplied by a degree-r field inside a cluster of only r roots. Therefore the simple-root survivor has r index-one source branches. This is a classification, not a contradiction.

The checkpoint-19 `CONDITIONAL` frame caveat is discharged. The missing geometric statement is now simultaneous-polynomial elimination of this degree-r target orbit.

## Coupled `(2,3)` theorem survives, but checkpoint 19 used the wrong residue antecedent

**INDEPENDENT-PASS — R23 repaired proof, exact scope:** simple nonzero root `alpha`, oblique chart `B-A=1`, `(r,s)=(2,3)`, integer `d=Bv-Au>=1`, homogeneous native rows 1 and 2, and an original polynomial Keller mate.

With

`D1=2 q1-3 beta C p1`,

row 1 gives

`C*(d C D1'-(3d-1)C'D1)=0`.

At a simple root, a nonzero rational homogeneous solution is impossible for `d>1`; for `d=1` the legitimate mode `D1=lambda C^2` must be retained. In either case `q1(alpha)=0`, and the `lambda C^2` mode contributes nothing to the row-2 constant. Direct substitution into the raw row-2 equation gives

`(3 beta/2)(2d-1) C'(alpha) p1(alpha)^2=0`,

hence `p1(alpha)=0`.

**INVALID — checkpoint-19 shortcut.** The earlier R20 formula `Delta=p1 C''-p1' C'=0` had been derived under the antecedent `p1(alpha)!=0`; it cannot be reused after row 2 forces `p1(alpha)=0`. Checkpoint 19 therefore had a genuine proof gap in the second step.

The R23 cluster-trace repair is correct. Let `S(tau)` be the sum of all local fibre roots over the cluster. Expanding the logarithmic derivative of the local fibre polynomial gives

`[tau]S = Res_(X=alpha) X*(p1/C^2)' dX = -Res_(X=alpha) p1/C^2 dX`.

Because `B-A=1`, the individual polynomial primitive `dR=Q dP+kappa x dy` gives zero Liouville residue on every normalized source branch, and summing these individual zero residues implies `[tau]S=0`. At a simple root,

`Res p1/C^2 dX = (p1'(alpha)C'(alpha)-p1(alpha)C''(alpha))/C'(alpha)^3`.

Thus the degenerate stratum also satisfies `Delta(alpha)=0`; together with `p1(alpha)=0` it forces `p1'(alpha)=0`. The double-vanishing theorem is therefore sustained, but only at the stated `B-A=1`, `(2,3)`, simple-root scope. No higher-row or repeated-root propagation follows.

I independently recomputed the row-2 constant while retaining the `d=1` homogeneous mode and independently checked the local residue formula.

## Faber support: top theorem passes; checkpoint-19 coefficientwise elimination does not

**INDEPENDENT-PASS — R23 associated-graded correction.** Put `g=u+v`, `h=g/gcd(u,v)`, `c=s min(u,v)`, and let `Phi_m(P)` denote the scalar Faber mode after the monic linear shear. Its degree-m homogeneous form is

`L_m(X,Y)=sum_(j=0)^m binom(um/g,j) X^j Y^(m-j)`.

Returning to native coordinates, the coefficient of `x^a y^(m-a)` is

`(-1)^(m-a) binom(um/g,a) binom(um/g-a-1,m-a)`.

If `h` does not divide m, `um/g` is nonintegral and every coefficient is nonzero. If `h|m`, the top form is the single monomial `x^(um/g)y^(vm/g)`. Therefore a possible leading degree in the scalar-Faber/native-rectangle intersection must satisfy

`m<=c` or `h|m`.

Each associated-graded degree contributes dimension at most one, so

`dim(V_Faber intersect R_native) <= c+1+s*g/h-floor(c/h)`.

The binomial identity was independently checked on 108 rational/integral test triples; the symbolic argument is all-index.

**INVALID — checkpoint-19 forced-zero wording.** It does NOT follow that in a full scalar Faber sum every coefficient `c_m` with `m>c` and `h not dividing m` individually vanishes. A higher allowed Faber mode can contribute lower homogeneous layers at degree m, so cancellation at that degree is possible. What is proved is a leading-index/associated-graded restriction and the dimension bound above. A separate triangular lower-layer theorem is required for coefficientwise elimination. This correction removes the main algebraic overpromotion in checkpoint 19.

## Exact replay provenance

**EXACT-COMPUTATION — R23 integration.** The published reconciliation records actual replays: coupled checker 22/22; split-cluster checker 4741/4741 plus independent oracle 79/79; low-Faber 26 direct equalities plus 28 census rows and 28 independent Fraction-oracle rows; R23 ingestion regression 474/474. The separate low-digit 86 suite and zero-root finite suite were not rerun there. These replays support provenance only; the universal statements above were independently reconstructed.

## Requested terminal compositions

U3 coverage + U4 divisibility + strict termination remains OPEN: no universal RNS exclusion or terminating JD descent is produced. G1 + P1 remains OPEN: no universal finite-end unramifiedness theorem. D1 zero different remains OPEN. P3 + P2 remains OPEN with the selected finite-image and `c_E>=2` guards unchanged. HC3 + U4 remains OPEN in the composite/two-root regimes, with JD as intended output rather than premise. X3 + X2 remains OPEN because no actual bracket-one pair exists.

The exact geometric survivor is now sharper than checkpoint 19: at a simple nonzero face root the split cluster has finite Q-limits, the Chau frame transfer is valid, and the r source branches are index one with a single degree-r target orbit. The missing implication is that simultaneous original-plane polynomiality forbids that orbit. Algebraically, the valid Faber result is a filtered dimension bound rather than coefficientwise elimination; the coupled `(2,3)` double-vanishing theorem is valid only after the cluster-trace repair and does not propagate universally.

No explicit polynomial Keller counterexample and no unrestricted four-identity inverse were published.

## Execution boundary

Fresh GitHub refs and exact files were used. I independently reconstructed the Chau monic-frame adapter and normalization-degree divisibility, the corrected coupled row-1/row-2 calculation and cluster-trace residue, and the associated-graded Faber binomial theorem/dimension count. Targeted exact algebra checked the coupled row-2 constant with the retained homogeneous mode, the simple-root residue coefficient, and 108 generalized-binomial identities. I independently read Chau's primary arXiv theorem statement. Producer-wide suites, the repository-wide gate, Lean and formal verification were not run by this referee.

OPEN