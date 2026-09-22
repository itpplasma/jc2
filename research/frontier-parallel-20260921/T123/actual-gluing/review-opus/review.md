# Opus review: T123 actual-gluing packets 01 and 02

- Reviewer: fresh Opus, no subagents, no git writes. Base 83a763ac (packets committed, unmodified).
- Inputs (sha256 prefix): 01 `0dcbd2c4838d3ec4`, 02 `eb3940f6d883622c`, oracle.py `24ccadb7637464f7`.
- 01 verdict: INDEPENDENT-PASS-WITH-SCOPE (closed 3-manifold topology; no Keller input).
- 02 verdict: INDEPENDENT-PASS-WITH-SCOPE for an ACTUAL Keller map with source A^2, given Borisov Prop. 2.10/2.11
  (statement QUOTED-CHECKED at PDF p.8 in this review); Section 2 collar step needs the repair in R2.
- Ramanujam/Fujita: NOT used by either packet (01 is pure topology; 02 starts from actual A^2, so Z_can=S^3 is automatic).
- Oracle: `python3 oracle.py` -> 2728 cap cases, 4000 filling cases, 0 failures, 3/3 negative controls detected.
- Neither packet supplies the actual collar matrix U or (v,f), or shows that (7) is nontrivial when mu>1.
- The 10+12k family is excluded only by combining CUSP (conditional on Lin-Zaidenberg) with 09 capacity; see Residual.
- Universal T123 node and JC2: OPEN.

## Packet 01 (actual-complement rigidity)

Reconstructed: (i) Incidence: the graph of spaces has 1+c vertices and b edges, and pi_1(S^3)=1 surjects
onto F_(b-c). So b=c and each complementary piece meets exactly one torus. (ii) pi_1(W_j)->Q_j is a
well-defined surjection from the pushout: kill the C_l groups, which is compatible because their torus images
are killed in Q_j. A solid torus has cyclic pi_1, so W_j is not one. Alexander's torus theorem (tame embedding)
then makes C_j the solid torus. (iii) Seifert quotients (3): for b>=2, killing T_l for l!=j kills h and every
d_l with l!=j, and the product relation eliminates d_j. This is correct, and C_A*C_B with A,B>=2 is noncyclic.
The coarse obstruction also checks: the capped group is trivial, giving g=0, s<=2, and gcd(A,B)=1 for s=2.
(iv) Criterion (5):
a fibre slope gives quotient C_A*C_B (other d_l->1 is compatible with their fillings); |a_j|>1 adds a third
cone; regular fillings give a Seifert space over S^2 with two cones, i.e. a lens space, and the 3x3 determinant
-(AB sum u+B beta_1+A beta_2) is |H_1|. I recomputed it. The trefoil-exterior control is also correct:
longitude h m^-6 is null-homologous, and <m,ell>=Z^2 injects.
Scope: M is an actual tame Seifert submanifold of the actual S^3 with planar base and two cones. In the Keller use,
M must be the WHOLE lifted exterior M_tilde. That happens only for irreducible S_F with one place at infinity
and one Puiseux pair (torus-knot exterior); graph-manifold exteriors get only 02(7). For actual sources, 02
already identifies every complement as a solid torus, so 01 Section 1 is a consistency check there. The
load-bearing content is (5) with the sign normalization.

## Packet 02 (minimal plane-source caps and meridians)

R1 Arm shape. Borisov p.8, Prop. 2.11, verbatim content: for E of type 3, adjacent to the type-2 curve
E_0, "the tree on the other side of E is a line E-E_1-...-E_k, where E_1,...,E_k are of type 4". So each
type-3 curve has ONE arm and sits at its end. Section 3 needs exactly this: two arms would give a Seifert cap
with two cones, which is not a solid torus. Prop. 2.10 keeps the same source A^2, because only boundary curves are
contracted. The same shape is Orevkov Lemma 2.1 as used in docs/ramification-controls-normalization-singularities.md
(not re-read). One type-3 curve per finite component follows from disjoint Z_i and the tree property.
R2 Collar/exhaustivity (compressed in the packet; valid after repair). Let rho be the pulled-back
1/(1+|w|^2). It is real-analytic near the connected infinity subtree T = phi^-1(L_inf) (types 1 and 2) and vanishes exactly on T.
Durfee's rug-function theorem makes phi^-1(|w|>=R) a regular neighbourhood of T for large R. Adding
plumbed neighbourhoods of the (disjoint) finite arms gives a regular neighbourhood of E, whose boundary is S^3
because S\E=A^2. At p = M cap T the chart is (x,y) with M={x=0}, and rho ~ |y|^k|unit|. So the level is
{|y|~delta}: the lifted tube is {|x|<=eps,|y|=delta}, and the cap replaces it by {|x|=eps} over M_trunc plus
the arm. M meets phi^-1(L_inf) in exactly one transverse point. So missing tubes correspond 1:1 to type-3 curves,
and every other tube component lies around a source curve, where F is etale (e=1). Therefore (7) holds as stated.
R3 Cap topology and meridian. The disc/annulus bundles plumb to a solid torus. Relations (2) are the plumbing
relations with d = the normal circle to the adjacent infinity curve at p, so d is intrinsic rather than an
arbitrary section. Back-solving gives h_i = cont(b_(i+1..s))g, h_0=alpha g, d=c g; gcd(alpha,c)=gcd(alpha,beta)=1.
The meridian alpha d - c h_0 (3) is correct. (6) is correct: det of (5) is e*|f|.
Oracle (independent of the continuant derivation): glue the cap to the solid torus of an extra vertex -b_inf.
|H_1| of the linear plumbing is |det| of its intersection matrix (Bareiss), and it must equal |alpha-c*b_inf| for
ten values of b_inf, which pins (alpha,-c) up to sign. Smith form of the cap presentation is Z.
Packet 01's formula is checked against |det| of the full abelianized filled presentation.
Scope: actual Keller map with A^2 source; Borisov minimal resolution; statements are about the ACTUAL
decomposition. U and (v,f) are still unexported, so (4)/(6) are consumers, not producers.

## Residual after 01+02 (exterior level: trivial deck, planar tree boundary, coprime cones)

1. Packets 01 and 02 make T3 an exact actual criterion: every cap is a regular solid torus with meridian
   alpha*d-c*h_0, and S^3 holds iff |AB sum u+B beta_1+A beta_2|=1. The criterion is satisfiable (08), so end data alone cannot close the case.
2. Unibranch S_F: irreducible, one place at infinity, every finite point unibranch, so S_F ~top C. Lemma CUSP
   (w16 dictionary 7.2: one point over the cusp with d=mu, then budget (B) fails) excludes it, conditional on the
   Lin-Zaidenberg quote only. An alternative route, not written up: lift the weighted C^* action,
   linearize it on the source A^2 (Gutwirth), and a quasi-homogeneous Keller map is proper, hence invertible.
3. 10+12k family: M=6+7k > mu/2=5+6k. A b>=2 point violates b*M<=mu (09), and a unibranch S_F falls under CUSP.
   The family is therefore excluded, conditional on CUSP/LZ and on the unreviewed 07-09 chain.
4. What remains: irreducible coprime S_F with a finite b-branch point, b>=2, M<=mu/b, and b(p+q)<=pq (below
   09's threshold, e.g. (3,7), b=2). This includes the edge M=mu/2 (b=2, n_z=Delta_z=0), plus
   m'>1, several Puiseux pairs, and reducible S_F outside this scope.
Next step: primary quote-check of Lin-Zaidenberg (the statement for irreducible simply connected plane curves), which
unlocks CUSP. Then attack the b=2, n_z=Delta_z=0 edge with CUSP's local-monodromy mechanism at that point.
