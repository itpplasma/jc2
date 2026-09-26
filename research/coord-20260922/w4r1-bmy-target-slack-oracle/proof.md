# Target-side BMY slack oracle for the log-orbifold Keller inequality: checkpoint

| Card | |
|---|---|
| Claim | Target-side quantities s(a)=3e_orb_tgt(a)-vol(T_a), A(a)=s(a)-3(1-a), B(a)=A(a)+3*sum_p((1-a)-e_loc(p;a)) for polynomial curves at quotient weights a=1-1/m. This round computed the E-formula check, the resolution-structure setup, and the node/A_2 local-group calibration only; vol(T_a) by Zariski decomposition, s/A/B for any curve, and the conjecture scan are NOT done. |
| Status | E-formula spot check: EXACT-COMPUTATION-SCOPED (independent 2-method match, verified). Node/A_2 |G_p| calibration: matches the task's given numbers via one method (ADE identification); the required SECOND independent method (GAP local-group order) was NOT run. Everything else: OPEN. |
| Base | 61145f7e. Writes only this directory. |
| Depends | R/r1-edge-polynomial/proof.md Sec. 1.1 (germ at infinity is (s'^{q-p},s'^q), single characteristic pair (q-p,q) — reused, not rederived here) and Sec. 3 (B_4 = A1+2A2 on (3,4), L5 = A4+A2+A1 on (3,5)); R/w3r3.../proof.md Sec. 0 (P_{a,b} parametrization, not yet used). |
| Controls | Coordinate line: kappa-bar = -inf expected, NOT checked (needs vol(T_a) machinery, not done). C3 (docs/control-normalization.md): fails because it is a 3-variable normalization with no plane pencil at infinity of this type — no analogue of the log resolution built here. Briancon: no mate, not applicable at this stage. Henon: mu=1 / S_F empty, not reached. RK factory (research/coord-20260922/unconventional/ideas.md Sec.3): not reached. |
| Where the plane enters | Not yet: only the target (r,s)-curve side was touched. chi(source)=1 plays no role here per the task's framing. |
| First gap | (1) The explicit weighted-blow-up / toric resolution graph for the (s-r,s) branch-vs-L_inf tangency, with certified Zariski decomposition (P nef, N neg-definite, P.N_j=0) of T_a for (3,4) and (3,5) at a in {1/2,2/3,3/4,4/5} — NOT done; this is the actual checkpoint deliverable that is missing. (2) Independent GAP cross-check of |G_p| for A_2, A_4, A_6 and the (3,4)/(3,5) cusps at each allowed m — NOT done. |
| Survivor | None; no s/A/B value was computed for any actual curve this round. |

## 1. What was actually verified

### 1.1 Reused fact: single characteristic pair at infinity
R/r1-edge-polynomial/proof.md Sec. 1.1 already proves, for a polynomial curve of type (r,s)
(deg x=r<deg y=s, gcd(r,s)=1), that in local coordinates (X,Z)=(x/y,1/y) near the point at
infinity P_inf, the branch of Gamma-bar is parametrized (X,Z)=(t^{s-r},t^s) (t->0), so it has a
single Puiseux/characteristic pair (s-r,s) relative to L_inf={Z=0}, and L_inf is itself the
tangent line of that branch. This is exactly the fact task item (0) asked to re-verify; it is
correct and I re-derived it independently from the homogeneous coordinates [X:Y:Z],
x=X/Z, y=Y/Z, setting Y=1 near P_inf=[0:1:0]: with x=t^r, y=t^s, t=1/s', X=x/y=s'^{s-r},
Z=1/y=s'^s. Confirmed, not merely copied.

For (3,4): s-r=1, so the branch itself is SMOOTH at infinity (a=1 case), tangent to L_inf to
order s=4. For (3,5): s-r=2, gcd(2,5)=1, so the branch has an actual A_4-type cusp
(Puiseux pair (2,5)) at P_inf, additionally tangent to L_inf. Building the SNC resolution of
Gamma-bar u L_inf at P_inf is therefore, for (3,5), the composite of (a) resolving the A_4
cusp itself and (b) separating the result from L_inf — a genuine weighted-blow-up computation
that was NOT completed this round (see First gap).

### 1.2 E-formula check (task item, "verify E on one curve")
On the B_4 curve (r,s)=(3,4), affine singular set A1(node, 2 branches)+2*A2(cusp, 1 branch
each): E = sum_p(r_p-1) = (2-1)+(1-1)+(1-1) = 1.
Independent oracle (Euler-characteristic additivity, not the same formula copied): Gamma-bar
is rational, e(P^1)=2; normalization glues each node's 2 preimages to 1 point (correction 1)
and each cusp's 1 preimage to 1 point (correction 0), and P_inf is a smooth unibranch point of
Gamma-bar (Sec. 1.1, s-r=1) so contributes no correction; e(Gamma-bar)=2-1=1. Removing the
smooth point at infinity, e(Gamma_affine)=0. e(C^2)=1, so e(C^2\Gamma)=1-0=1 = E. MATCH.
Script: check_e_formula.py (timeout 120, ~instant).

### 1.3 Node / A_2 calibration (task item, "verify e_loc(node)=1/4, e_loc(A_2)=1/6 at a=1/2")
Method 1 (ADE identification, as the task specifies): the hypersurface germ w^m=f(x,y) for
f = node (xy) is exactly the A_{m-1} surface singularity C^2/Z_m (standard: u=x^m,v=y^m,
w=xy satisfies w^m=uv, the A_{m-1} normal form), so its own defining group has order m; the
task's stated rule |G_p| = m * (order of that group) then gives |G_p| = m*m = m^2. At m=2:
|G_p|=4, e_loc=1/4. MATCHES the given calibration.
For f = A_2 cusp (y^2=x^3): w^2=y^2-x^3, i.e. x^3+w^2-y^2=0 (up to sign, x^3+y'^2+w^2=0
over C), which is literally the Du Val A_2 singularity, group Z_3 (order 3, the standard A_n
<-> Z_{n+1} correspondence). |G_p| = m*3 = 2*3 = 6, e_loc=1/6. MATCHES the given calibration.

This is only method 1. The task requires a SECOND independent method (GAP: order of the local
knot/meridian group modulo <<meridian^m>>) to cross-check |G_p|; that GAP computation was not
run this round, so the node/A_2 numbers above are consistent with, but not independently
re-derived from, the given calibration. For general m (A_2 at m=3,4,5) and for A_4, A_6, and
the (3,4)/(3,5) cusps at every allowed m, the ADE identification itself is nontrivial (need to
recognize the Brieskorn triple (2,2k+1,m) or the cusp-pair triple as a genuine Du Val / finite
quotient type for each m separately) and was not carried out.

## 2. Not done this round

- Task (1): vol(T_a) by certified Zariski decomposition for any (r,s), any a. Requires the
  actual resolution divisors (K_W, D_inf, Gamma~) from the weighted blow-up of Sec. 1.1's
  germ, which were not built (only the germ's Puiseux type was confirmed).
- Task (2), full: |G_p| for A_4, A_6, and both named cusps at each allowed m, by both methods.
- Task (3): singularity-list verification, s(a)/A(a)/B(a) for C1(B_4), L5, P_{2,1} at d=2,3,
  and the three controls (coordinate line, (t^2,t^3), nodal (t^2-1,t^3-t)). Blocked on Sec. 2
  above (needs vol(T_a)) and on e_orb_tgt(a), which needs e_loc for every point in each curve's
  singularity list, not just node/A_2.
- Task (4): the A(a)>=0 conjecture scan over (r,s)<=(4,7). Blocked on the same missing
  machinery, applied to every configuration in the conductor-identity census.

## 3. Honest first checkpoint

Given the 25-minute budget, only the setup (Sec. 1.1 reuse+independent rederivation), one
cheap independent-oracle check (E on B_4, Sec. 1.2), and one calibration derivation by a single
method (Sec. 1.3) were completed and verified. No vol(T_a), no e_orb_tgt(a), no s/A/B value for
any actual curve was computed. This round does NOT support any exclusion, conditional result,
or counterexample claim; it only confirms that two of the task's cheapest sanity checks are
consistent with the stated calibration and formulas. The genuine decisive computation (the
resolution + Zariski decomposition of Sec. 2) is unstarted and is the correct next task.

Files: check_e_formula.py.
