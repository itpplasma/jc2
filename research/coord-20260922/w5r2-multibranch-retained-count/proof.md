# Multibranch retained COUNT: n_x <= b_x d-(b_x-1)mu, with equality for smooth branches

| Card | |
|---|---|
| Claim | At every finite point x of an irreducible S_F=C with b_x analytic branches, n_x=#F^-1(x) = b_x d-(b_x-1)mu-rho_x, where rho_x=sum_{y in Z over x} r_y >= 0 (COUNT). If the branch carrying the missing germ at each y is smooth, then r_y=0: n_x = b_x d-(b_x-1)mu exactly (all tacnodes A_{2j-1}, ordinary/tangential multiple points with smooth branches). Hence class (II) reduces to class (I): sum_cusps n_i >= (k-1)d+1+sum_x rho_x. |
| Status | AUTHOR-PROOF (self-contained re-derivation). NOT NEW: the inequality is C/288 section 1 (IPWS via C126 (L) + C31); the exact defect Delta=sum r_y and smooth-branch vanishing are T123 higher-singularities/01 sections 4-5 (author only; C126 reviewed sections 1-3); the class-(II) consumer is contained in C/300 forest theorem (IPWS, star graph, unselected Delta >= 0). Exact label check: EXACT-COMPUTATION-SCOPED (A3 k<=6, D4 k<=5). |
| Base | ce9f7006 (main), no local edits outside this directory |
| Depends on | C201-202 (finite normal Y, X=A2=Y\M, no isolated omitted points); C31 (etale stratified source Euler, constant retained degree d); separation: C126 section "Separation of finite missing branches" (IPWS) or genus-drop-attack (A) (AP); normality -> orbit/point bijection (C126, IPWS) |
| Control W fold cusp, PP | No multibranch point: COUNT vacuous; fail at the Euler line (3.1) (source C2 minus parabola, resp. chi(C*xC)=0 != 1) |
| Control RK D4 factory | Local COUNT (section 2) can hold verbatim; fails at (3.1): Omega != A2, chi(Omega) != 1 |
| Control C3 | No plane branch curve; fails at section 1 (no S_F in a plane, no b_x) |
| Control Briancon | No mate: no Keller pair, section 1 does not apply |
| Control Henon | mu=1, S_F empty: vacuous |
| Label control (no separation) | Omega={1,2,3}, a=b=(12), R_1=R_2={3}: n=1 > 2d-mu=-1; fails at (L) in step 2b (sheets 1,2 missing for both branches) |
| First gap | None for the COUNT. The class-(II) blocker is unchanged: Gen_P (joint generation by cusp groups in same-tube frames); also k=0 (no unibranch singular point) is outside the consumer. |
| Files | proof.md, check_multibranch_count.py (sha256 e76e8cb3f23af8e4...), check.log |

## 1. Setting

F: A2 -> A2 polynomial Keller, generic degree mu > 1, complete nonproper divisor
S_F = C irreducible with normalization A1. Singular points: k unibranch points
y_1..y_k (cusps of any type) and multibranch points x with analytic branches
beta_1..beta_b (b=b_x >= 2), of arbitrary type. Let pi: Y -> A2 be the finite
normalization (C201-202): Y normal, A2 = Y \ M open, M = Z the missing curves,
no isolated omitted points. d = generic retained degree over C^o (C31), the
same for all branches of C because C is irreducible and C^o is connected.
n_x = #(pi^-1(x) cap A2).

## 2. Local COUNT at a point x

Take a small ball B at x, base point b in B \ C, fibre Omega, |Omega|=mu, local
group L = image of pi_1(B\C, b). For each branch choose a path in B\C from b to
a normal circle over a smooth point of beta_j and let R_j be the transported
set of sheets whose radial limit lies in A2; |R_j| = d (C31 count at a point of
C^o; transport only relabels).

(a) Orbits = points. Shrinking B, pi^-1(B) is a disjoint union of germs (Y,y),
y over x. A normal germ is irreducible, so (Y,y) minus pi^-1(C) is connected:
L-orbits O_y correspond bijectively to y (C126). If y in A2, pi is etale at y,
so |O_y| = 1 and O_y is contained in every R_j.

(b) Missing points, (L). If y in M, separation (C126, or (A)) says exactly one
missing analytic germ passes through y, and it is unibranch; its image is one
analytic branch beta_{j(y)}. For l != j(y), every sheet of O_y over a nearby
smooth point of beta_l has radial limit on a curve germ at y that is not M,
hence in A2: O_y is contained in R_l for all l != j(y). This is (L); it is a
statement about whole orbits, so independent of the chosen paths. Put
r_y = |R_{j(y)} cap O_y|; this is the number of retained sheets of O_y over
beta_{j(y)}, i.e. retained source curves over the SAME branch whose closures pass
through y (the flagged loophole). Retained curves through y over OTHER branches
are simply part of R_l and cause no double count.

(c) Count. Let m_l = sum_{y in M, j(y)=l} |O_y| and rho_l = sum_{j(y)=l} r_y.
Then mu = n_x + sum_l m_l and, orbit by orbit,
    d = |R_l| = n_x + (sum_{l'} m_{l'} - m_l) + rho_l = mu - m_l + rho_l.
Summing over l: sum_l m_l = b(mu-d) + rho_x, hence

    n_x = b d - (b-1) mu - rho_x,     rho_x = sum_{y in M over x} r_y >= 0.   (2.1)

Equivalently N_l = Omega \ R_l lies in the union of O_y with j(y)=l, so the
N_l are pairwise disjoint; |cap R_l| = bd-(b-1)mu; the common retained fixed
sheets are the singleton orbits in A2 (a singleton missing orbit is not in
R_{j(y)}), and the rho_x extra common retained sheets lie in nonsingleton
missing orbits, so they are not fixed. This is C/288 (1) specialized to h=1.

(d) Smooth branch => r_y = 0. Let beta = beta_{j(y)} be smooth. Points of (Y,y)
over B \ beta are not on M (M maps into beta near y), so they lie in A2 where F
is etale: (Y,y) minus pi^-1(beta) -> B \ beta is a connected finite etale cover.
pi_1(B \ beta) = Z, so in coordinates with beta={v=0} it is (u,v) -> (u,v^e);
(Y,y), being normal and finite over B, is the normalization of B in this cover,
hence smooth with pi^-1(beta) = {v=0} = M near y. No retained curve over beta
passes through y: r_y = 0, and O_y is one e-cycle of the beta-meridian.
Only branches of other types may still be singular: (d) needs smoothness of
beta_{j(y)} only. Therefore, when all branches at x are smooth,

    n_x = b_x d - (b_x - 1) mu,   and n_x >= 0 forces mu - d <= mu/b_x.     (2.2)

For an intrinsically singular branch r_y > 0 is not excluded (T123 01 section 4
formula |O_y| = e_y f_y + r_y); (2.1) still gives the COUNT inequality.

## 3. Consumer: class (II) reduces to class (I)

chi(C^o) = 1 - sum_x b_x - k, chi(A2 \ C) = sum_x (b_x - 1). C31 stratified
source Euler with chi(A2) = 1 (the only plane entry; (B) pointwise):

    1 = mu sum_x (b_x-1) + d (1 - sum_x b_x - k) + sum_x n_x + sum_i n_i.   (3.1)

Insert (2.1): the mu and b_x d terms cancel and

    sum_i n_i = (k-1) d + 1 + sum_x rho_x >= (k-1) d + 1.                  (3.2)

With T_i = R cap Fix(rho(K_i)) in the C/284 same-tube frame (C/284 (3.1)),
|cap_i T_i| >= sum |T_i| - (k-1)d >= 1 + sum_x rho_x >= 1, exactly the C/284
Theorem (4.1), now for arbitrary multibranch points (smooth branches: (3.2)
holds with equality). So a noninvertible class-(II) S_F with k >= 1 requires the
cusp groups K_i, in same-tube frames, NOT to generate a transitive group
(Gen_P over cusps fails). The multibranch groups stay out of the generating set:
including x with |T_x| = n_x in the union bound would need
sum_i n_i + sum_x n_x - (k + #x - 1) d >= 1, i.e. 1 - sum_x (b_x-1)(mu-d) >= 1
(rho=0), false whenever some b_x >= 2 and d < mu. This is the same as C/300
with the star incidence graph (one component, selected points = cusps).

## 4. Exact label-level check (check_multibranch_count.py, log check.log)

Local groups generated by branch meridians: A3 tacnode <a,b | (ab)^2=(ba)^2>,
all homs to S_k, k <= 6 (68146 homs); D4 triple point <a,b,c | abc=bca=cab>,
k <= 5 (20426 homs). For every choice R_j subset Fix(a_j), |R_j| = d >= 1, the
oracle counts directly the singleton orbits contained in all R_j and compares
with bd-(b-1)mu. Result: with the separation axiom (every orbit contained in
all R_l but at most one) there are 0 COUNT failures and 0 equality failures
(1299 A3, 94 D4 admissible labelings), confirming (2.1)+(2.2) at label level
(smooth branches: one-generator orbits are single cycles). Without separation
every labeling with a doubly-missing orbit violates the COUNT (e.g. k=2,
a=b=(01), R_1=R_2={0}: n=1 > 0). A first run with the weaker axiom "each orbit
in SOME R_j" produced D4 failures (a=b=(04), c=(13)): for b >= 3, (L) must be
used in its full form "in ALL R_l, l != j(y)"; this is what step 2b proves.
The label check is a consistency oracle for the combinatorial step (c)-(d),
not evidence for the geometric inputs (a), (b).

## 5. Explicit counterexample direction

A germ with n_x > b d - (b-1) mu needs a sheet missing for two branches, i.e. a
point y of Z with two missing germs over two branches, contradicting separation
((A): Z smooth, disjoint, unibranch). No local counterexample exists under the
stated actual-source hypotheses; the label control in the card shows exactly
where separation enters.
