# (2,3), h=3, mu=12 unions at finite distance: the generic and generic-cusp strata have central meridians

| Card | |
|---|---|
| Claim | Let S = Gamma_1 u Gamma_2 u Gamma_3 be three (2,3) polynomial curves with a common weighted end and distinct kappa_j. (i) In the generic all-nodal stratum W_0 (18 transverse mutual nodes, 3 self-nodes), pi_1(C^2\S) = Z^3. (ii) In the generic stratum W_c where Gamma_3 has an A_2 cusp (18 mutual nodes, 2 self-nodes, 1 cusp), pi_1 = Z^2 x B_3, and the meridians of Gamma_1 and Gamma_2 are central. Hence no Keller rho exists on either stratum, for any mu and any meridian classes. In particular the unions/ Section 3 survivor has no realization there. |
| Status | EXACT-COMPUTATION-SCOPED for the four groups: positions A and B in W_0, Ccusp and Dcusp in W_c, each cross-checked by two or three presentations. AUTHOR-PROOF for the transfer from two positions to the whole strata (Section 3) and for the central-meridian kill (Section 4). Not reviewed. |
| Base commit | 4bbd1504. Only this directory was written. No git writes. |
| Depends on | UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (IPWS): every meridian image fixes a retained sheet. unions/ Theorem E (E4): every component of S_F is active (AP). unions-realize Section 6: cusps on Gamma_1 and Gamma_2 are already killed there (AP). |
| Kill line | Every meridian image fixes a sheet. A central element of a transitive group acts semiregularly. So a central meridian acts trivially, which contradicts (E4). The branch rule, T2, criterion 6.3 and T1 are never reached. |
| Control: punctured plane | u=z^m+w^2+w^3, v=w has pi_1(C^2\S) = Z, and the m-cycle meridian is central. The kill fails at the fixed-sheet step, because the source is C* x C with chi=0: (B) leaves ledger <= mu, and the transfer finds no affine source component. |
| Control: RK G1 | rho = D_4. The 4-cycle on Gamma_1 is fixed-point-free because Omega != C^2 ((B) fails, r1-rk-controls-t123 card). The (2,1,1) meridian is not central in D_4. T1 is not used. |
| Control: Briancon, Henon | Briancon has no mate, so there is no rho. Henon maps have mu=1 and S empty. The result is vacuous for both. |
| Control: C3 | The fixed-sheet input is a surface statement (transfer plus the plane source). The group input is a plane-curve braid computation. The semiregularity step is dimension-free. The C3 control's meridians were not examined, and nothing is claimed about them. |
| Regression | On the unions-realize (3,4) E6 u E6 group, every fibre meridian is non-central in some transitive quotient of index <= 5 (`regress34.log`). The central kill does not fire there, so it does not conflict with Theorem K. |
| First gap | The nongeneric strata are OPEN: mutual tangencies, triple points, and a mutual crossing through a self-node, alone or together with the Gamma_3 cusp. Degeneration can make pi_1 nonabelian, so these strata need the same pipeline. |

## 1. Admissible position family

Take a (2,3) polynomial curve and reparametrize t -> t + c so that the t-linear term of p is removed. It becomes
Gamma_j = (a_j t^2 + e_j, b_j t^3 + f_j t^2 + g_j t + k_j) with a_j b_j != 0 and kappa_j = b_j^2/a_j^3.
Parameters t and -t have the same x. They have the same y iff b t^2 + g = 0, so Gamma_j is nodal iff
g_j != 0, and it has an A_2 cusp at t = 0 iff g_j = 0. In P(1,2,3), f_j has weighted degree 6. The
leading forms a^3 y^2 - b^2 x^3 have no common zero when the kappa_j are distinct. So each pair meets in
exactly 6*6/6 = 6 affine points, counted with multiplicity, and nothing is lost at infinity. The generic
stratum W_0 therefore has 18 transverse mutual nodes and 3 self-nodes, 21 singular points in all. The
projection to x has one vertical tangency per nodal component. Each f_j is monic of degree 2 in y, so
there are no vertical asymptotes.

Positions (`curves23.sage`, `census.log`, with (a,e,b,f,g,k) per component):
- A = (1,0,1,0,-1,0), (1,3,2,1,-2,1), (2,-1,1,-1,3,2), with kappa = 1, 4, 1/8.
- B = (1,1,1,2,-3,1), (3,-2,1,0,2,-1), (1,2,-3,1,1,3), with kappa = 1, 1/27, 9.
- Ccusp and Dcusp are A and B with g_3 = 0, and k_3 changed in Ccusp to avoid a tangency.

Census: each pair meets with length 6 at 6 points. There are 21 singular points with 21 distinct x. The
square-free discriminant has degree 24 in W_0, which is 21 + 3 tangencies, and degree 23 in W_c. Each
f_j is irreducible. A first try of Ccusp with k_3 = 2 had a mutual tangency (length 6 at 5 points). It
was discarded as nongeneric.

## 2. pi_1 and generator labels (`pi1_23.sage`, `pi1_*.log`, `analyze.log`, `xcheck_*.log`)

Sage 10.9 braid_monodromy (sirocco) with arrangement labels took about 3 s per position. There are 6
strands. Each braid was conjugated to s0, s0^2 or s0^3 with `conjugating_braid`, and the local meridians
are x_i * c^-1 for i = 0, 1, as in unions-realize/local.sage. Every local meridian word was abelianized.
Each one is a unit vector, which gives its component label. The census of braids is exactly 3
tangencies (one per component, both strands on that component), 6+6+6 mutual nodes with the right
label pairs, and 3 self-nodes (in W_c: 2 self-nodes, 1 cusp labelled (3,3), and 2 tangencies).

Presentations. P1 is the local-relation presentation: tangency w0 = w1, node [w0, w1] = 1,
cusp w0 w1 w0 = w1 w0 w1. It is equivalent to ZvK because each braid is conjugate to its model.
P2 is Sage's raw ZvK presentation (x_i^b = x_i). P3 is Sage's Puiseux-simplified presentation.

| position | presentations | H_1 | subgroups of index 1..5 | GAP-simplified |
|---|---|---|---|---|
| A | P1, P3 | Z^3 | 1, 7, 13, 35, 31 | <f1,f2,f3 : all commute> |
| B | P1, P2 | Z^3 | 1, 7, 13, 35, 31 | <f1,f2,f3 : all commute> |
| Ccusp | P1, P3 | Z^3 | 1, 7, 14, 37, 32 | f1, f2 central, f3 f4 f3 = f4 f3 f4 |
| Dcusp | P1 | Z^3 | 1, 7, 14, 37, 32 | f2, f3 central, f1 f6 f1 = f6 f1 f6 |

The counts 1, 7, 13, 35, 31 are those of Z^3. The simplified groups are GAP Tietze images, so they are
exact isomorphisms. The images of the six fibre meridians are `gens->` in `analyze.log`, and the two
strands of each component become equal. Labels:
- In A and Ccusp, f2 is Gamma_1 (strands 2 and 5), f1 is Gamma_2, and f3, f4 are Gamma_3.
- In Dcusp, f2 is Gamma_1, f3 is Gamma_2, and f1, f6 are Gamma_3.

So G = Z^3 on W_0 and G = Z^2 x B_3 on W_c. In both, the Gamma_1 and Gamma_2 meridians are central.

## 3. From two positions to the strata (author argument)

The parameter space of the family is a Zariski-open subset of C^18, which is irreducible. W_0 and W_c
(the latter inside {g_3 = 0} ~ C^17) are the complements of proper algebraic conditions: coincident
kappa, g_j = 0, a mutual tangency, a triple point, a node lying on another component, or a coincidence
of x-coordinates. So each is connected. Along W_0 or W_c the singularities keep their type and number,
and no intersection escapes to infinity, because the weighted leading form prod_j (a_j^3 y^2 - b_j^2 x^3)
keeps an isolated singularity at the origin. So the pair (C^2, S) is topologically locally trivial over
the stratum, with a trivialization near infinity supplied by the weighted C*-action. Hence G and its
component labels are constant on each stratum. Any relabelling of the three components is realized by a
path in the connected stratum. Two random positions per stratum agree, which is the consistency check.
Status: author-level. The Thom isotopy step was not written out in detail.

## 4. The kill

Let rho: G -> S_mu be a Keller rho. By the IPWS abelian-complement theorem (proof-graph line 13562),
the image of every meridian fixes a retained sheet. This follows from transfer and needs neither (B)
nor the ledger, although unions/ Lemma 1 gives the same conclusion. Let gamma be central in G. Then
rho(gamma) commutes with the transitive group rho(G). If rho(gamma) fixes the sheet i, it fixes
rho(g)(i) for every g, so it fixes every sheet. So rho(gamma) = 1.
- On W_0, every meridian is central. So rho is trivial and mu = 1. This is also a direct instance of
  the IPWS theorem, because G is abelian.
- On W_c, the Gamma_1 and Gamma_2 meridians act trivially. So S_F would be contained in Gamma_3, which
  contradicts S_F = S. (E4) says every component of S_F carries a missing curve.

Consequence for the survivor. With unions-realize Section 6, where cusps on the 6-cycle and 3-cycle
components are killed, the two strata named in the task contain no realization of the (2,3) h=3 mu=12
end. The cases are Gamma_1 and Gamma_2 nodal, with Gamma_3 nodal or with a cyclic A_2 cusp, all in
general position otherwise. This is stronger than the task asked: no Keller rho exists on these curves
at all, whatever the classes.

T2 check (hand computation, recorded only as a consistency check). If G were nonabelian, the branch
rule at nodes would give sum_p n_p = 6(3+4+7) + 0 + 6 + 8 = 98 = 1 - 12*chi(C^2\S) + 13*(6+9+10). So
T2 would hold automatically on W_0, as (B) with zero excess predicts. The kill does not use this.

## 5. What is not done, and the next step

Not reached: branch-rule enumeration, T2 per rho, 6.3 with s=3, and T1. The kill precedes all of them,
so no T1-T3 pass exists on W_0 u W_c, and there is no counterexample candidate.

OPEN strata:
- (a) a mutual tangency of order k between Gamma_i and Gamma_j, i.e. contact A_{2k-1};
- (b) triple points;
- (c) a mutual crossing through a self-node;
- (d) any of (a)-(c) with the Gamma_3 cusp.

Degeneration gives a surjection pi_1(special) -> pi_1(generic), so these groups may be nonabelian. The
next step is to run `pi1_23.sage` on one position of each stratum. The models are s0^(2k) for
tangencies and the triple-point full twist, which would need a local.sage model extension. Then test
centrality of each component meridian first; only noncentral cases go to the branch rule and T1.
