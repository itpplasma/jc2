# R6(c) bad values: Galois transport of the finite-quotient verdict (F6) and the quartic orbit

    CLAIM      (F6) For F in Q[a,x,y] and a0 in C, the set of finite quotients of
               pi_1(C^2 minus {F(a0,x,y)=0}) is constant on the Aut(C/Q)-orbit of a0.
               (Q2) At the root a* ~ 8.50895142534218 - 0.73062124988242 i of the quartic
               factor Q2 of E, pi_1(A^2 minus C_a*) = Z. Hence all 4 Q2 values: every finite
               quotient of pi_1 is cyclic, and C_a is not the complete nonproper divisor
               of a Keller map with mu>1. With bb6, the 4 quadratic orbits (8 values) lose
               their orbit-uniformity gap. Open: Q3 (6 values) and Q4 (11 values).
    STATUS     F6 plus consumer transfer: AUTHOR-PROOF, unreviewed. Q2 group: EXACT-COMPUTATION-SCOPED with two oracles.
    BASE       68f61227 (clean tree; files in this directory only)
    CELL       FA/08 s.4 / FA/12 s.3 R6(c); FA/14 s.3 named RED item, s.5 attack 6
    MECHANISM  F6: an automorphism sigma of C transports finite etale covers (Riemann existence)
    DEPENDS    bb6 factorisation (E, Q1..Q7); bb5 Lemma LC + Opus IPWS scope; abelian consumer
               UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (Luna IPWS), finite-image form s.2
    CONTROLS   s.5: F6 is dimension-free and holds for every control; each fails at s.2/s.3
    FIRST GAP  Q3, Q4 orbits (17 values) uncomputed; s.2's finite-image reading of the consumer
               needs a reviewer; bb6's quadratic verdicts are still single-oracle

## 1. Theorem F6 (Galois transport of finite quotients)

*Setting.* F in Q[a,x,y]. For a0 in C put R_{a0} = C[x,y,1/F(a0,x,y)] and
X_{a0} = Spec R_{a0} = A^2 minus C_{a0}. Write Q(G) for the set of isomorphism classes of finite
groups M with a surjection G -> M.

**Theorem F6.** If a1 = sigma(a0) for some sigma in Aut(C/Q) then
Q(pi_1(X_{a0}(C))) = Q(pi_1(X_{a1}(C))). Equivalently, the profinite completions are isomorphic.
If a0 and a1 are roots of the same Q-irreducible polynomial, such a sigma exists.

*Proof.* (i) Ring isomorphism. Let sigma~ : C[x,y] -> C[x,y] act by sigma on coefficients and
fix x and y. It is a ring automorphism. It sends F(a0,x,y) to F(a1,x,y), because F has rational
coefficients. So it induces a ring isomorphism R_{a0} -> R_{a1} and a scheme isomorphism
s: X_{a1} -> X_{a0}. The isomorphism is not C-linear.
(ii) From finite quotients to covers. Let pi_1(X_{a0}(C)) -> M be onto with M finite. This gives
a connected finite Galois topological cover Y^top -> X_{a0}(C) with group M. By the Riemann
existence theorem (Grauert-Remmert; SGA1 Exp. XII s.5), Y^top is the analytification of a finite
etale X_{a0}-scheme Y = Spec B. The deck group M acts by R_{a0}-algebra automorphisms. B is a
domain because Y^top is connected, and Y is connected exactly when Y^an is connected (GAGA).
B^M = R_{a0}, and Y -> X_{a0} is an M-torsor.
(iii) Transport. Put B' = B tensored with R_{a1} over R_{a0}, using the isomorphism of (i). As a
ring B' is isomorphic to B, so it is a connected ring (no nontrivial idempotents). It is
finite etale over R_{a1}, since both properties are preserved by base change along an
isomorphism. M acts on B' with invariant ring R_{a1}, so B' is an M-torsor. Its analytification
is a connected finite Galois cover of X_{a1}(C) with group M. Therefore M is a quotient of
pi_1(X_{a1}(C)). Applying the same argument to sigma^{-1} gives equality.
(iv) Q-irreducible roots are conjugate. The Q-isomorphism Q(a0) -> Q(a1) extends to an
automorphism of the algebraically closed field C (standard, by a transcendence basis).
No topology of the embedding C_{a0} in C^2 is transported. That is exactly why F6 speaks only of
finite quotients. QED.

*What F6 does not give.* It does not give pi_1(X_{a1}) = Z: Galois-conjugate complements can be
non-homeomorphic (Serre; arithmetic Zariski pairs), and a group with G^ab = Z and every finite
quotient cyclic may have a kernel with no finite quotients. Section 2 shows this is not needed.

## 2. The consumer uses only a finite quotient

The consumer is the abelian consumer (graph node, Luna IPWS): "pi_1(A^2 minus S_F) abelian implies
mu = 1". Its recorded proof (proof-graph statement and result, and the Luna review's
reconstruction) uses the monodromy representation rho: pi_1(A^2 minus S_F) -> S_mu of the finite
etale cover F^{-1}(A^2 minus S_F) -> A^2 minus S_F. It also uses four facts: M = rho(pi_1) is
transitive (the source is connected); transfer on H_1 gives each target meridian a fixed sheet
at a retained point; "an abelian transitive permutation group is regular (free)", so each
meridian image is trivial; and target meridians normally generate pi_1. Each step is a statement
about the finite image M, together with the images of meridians in M. So the proof proves
the finite-image form:

**Consumer'.** If the monodromy group M of the Keller cover over A^2 minus S_F is abelian, then
mu = 1. In particular, the conclusion holds if every finite quotient of pi_1(A^2 minus S_F) is
abelian.

For an irreducible curve C, H_1(A^2 minus C) = Z, so "every finite quotient abelian" is
equivalent to "profinite completion = Z-hat". Residual finiteness is not needed. This reads the
IPWS proof at its actual strength. A reviewer should confirm that it uses nothing beyond M.

**Corollary.** For every a in a Q-irreducible factor's root set that contains one a0 with
pi_1(X_{a0}) = Z, every finite quotient of pi_1(X_a) is cyclic, by F6. Consumer' then shows
that C_a is not the complete nonproper divisor of a Keller map with mu > 1.

## 3. The quartic orbit Q2 (4 values)

Q2 = a^4 - 3305620/81001 a^3 + 50314300/81001 a^2 - 338142000/81001 a + 846810000/81001 is
irreducible over Q (bb6 `factors.sage`; bb5 Opus review (ii) has the same radical). Its roots
are 8.50895 +- 0.73062 i and 11.89586 +- 1.35052 i. There is no real root. Representative:
a* = root index 0 in ComplexField(200) order, a* ~ 8.50895142534218 - 0.730621249882416 i.
Curve: F = Res_T(T^4+4T-x, q_a(T)-y), monic of degree 4 in y. The model is bb6's, exactly.

*Singularity check (`sing.sage`).* At a*, the disc_y F pattern is (1,1)(1,3)(1,7)(8,2): degree 27
with 11 distinct roots. The multiplicity-7 fibre is a triple point plus a simple point. A smooth
branch passes through a cusp (D5-type, delta 3 = cusp + 2 nodes). This is a genuine
degeneration, not a projection alignment, so a second-projection Lemma-LC shortcut cannot
apply. The reading is inferred from the fibre pattern and not separately certified.

*Oracle A (certified; Sage 10.9 ZvK pipeline, run in stages to fit the 120 s cap).*
`stage1.sage`: Sage's own `discrim`, `corrected_voronoi_diagram`, `voronoi_cells` and
`geometric_basis` over the exact field Q(a*)(i). This gives 11 discriminant points, 11
geometric-basis paths and 34 segments (4 s).
`stage2.sage`: Sage's `braid_in_segment`, which uses sirocco's certified path tracking and
QQbar endpoint roots, for 22 segments. It took about 80 s per segment on a loaded machine.
`fastseg.sage`: the same code for the 12 slow segments. Only the QQbar endpoint-root step is
replaced by a certified interval-Newton isolation. Here a* is itself enclosed by interval
Newton on Q2 at 256 bits, and F is evaluated in interval arithmetic. The d = 4 boxes have
radius (separation)/8 and are therefore disjoint, and N(X) is contained in X. On segments
0, 2 and 3, fastseg reproduced Sage's braids exactly (`segments_provenance.txt`).
`assemble.sage`: composes the segment braids along the geometric basis exactly as
`braid_monodromy` does. The 11 braids have exponent sums 1, 3, 7 and 2 (eight times), for
a total of 27 = deg D. `fundamental_group_from_braid_mon(...).simplified()` gives `< x0 | >`
with abelian invariants (0) (`out_Q2.txt`).

*Group cross-check (`groupchk.sage`).* The unsimplified presentation (4 generators and 44
relators x_i^b x_i^{-1}, from the saved braids and Sage's right Artin action, with no Sage ZvK
group code) was sent to GAP Todd-Coxeter. It gives [G : <x0>] = 1, so G is cyclic, with
abelianisation Z. Hence G = Z.

*Oracle T (independent tracking; `oracleT.sage`, `oracleT_Q2.out`).* It uses no resultant and
no sirocco. The fibre over x is {q_a*(T) : T^4+4T = x}. The numpy T-roots are tracked along all
34 segments with adaptive steps (unambiguous nearest-neighbour match, y-motion below
separation/4), and braid words come from Sage's `braid_from_piecewise`. **All 34 segment braids
equal oracle A's** (left normal forms). The tracking is double precision and not certified.

**Result.** pi_1(A^2 minus C_a*) = Z. By F6 and section 2, all four Q2 values are excluded.

## 4. Consequence for the 29 bad values (bookkeeping)

* Q2 (4 values): excluded here, by the two-oracle exact computation and F6.
* Q1, Q5, Q6, Q7 (8 values): F6 replaces bb6's orbit-uniformity step. The representatives
  remain single-oracle ECS (bb6; Q6 printed a sirocco warning). Oracle T would upgrade them cheaply.
* Q3 (6 values), Q4 (11 values): OPEN and not attempted. Real roots are allowed as
  representatives (Q3: 6.4836, 11.7094; Q4: 11.8539). Per-segment staging removes the
  120 s wall. The cost of `discrim` over fields of degree 12 or 22 is untested.

## 5. Controls (where each fails)

F6 holds for any variety over a field of definition and its conjugates, in any dimension. It
holds for every control, so it carries no dimension-two information. The two-dimensional
content is the plane ZvK computation (s.3) and the consumer (s.2).
* C* x C pairs and RK maps: the source is not A^2. Fails at s.2 (the transfer/retained-sheet step).
* Danielewski A^2 -> Y_(l+1): the target is Y. Fails at s.3 (ZvK for C^2 minus a plane curve)
  and at s.2 (meridians normally generate pi_1 only for the plane).
* Fold cusp (z^3+wz, w): ramified, not etale. Fails at s.2 (there is no finite etale cover).
* Briancon: there is no Keller map, so Consumer' is vacuous.
* 3D control: F6 holds verbatim. Fails at s.3 (the nonproper set is a surface) and at the plane consumer.

## 6. Non-claims

F6 only transports a verdict computed at one member. It gives neither topological pi_1 = Z at
conjugates nor any class statement for R6(c) (other p, other types, I >= 3). No review exists.
Files: stage1/stage2/fastseg/assemble/groupchk/oracleT/sing `.sage`; `out_Q2.txt`,
`oracleT_Q2.out`, `segments_provenance.txt`; `st1_Q2.sobj`, `seg_Q2_*.sobj`, `bm_Q2.sobj`.
Every step takes under 120 s. The Q2 coefficients, from low to high degree, are
`846810000/81001 -338142000/81001 50314300/81001 -3305620/81001 1`.
