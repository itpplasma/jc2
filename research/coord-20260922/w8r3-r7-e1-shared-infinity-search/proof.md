# R7, E = 1, shared infinity: explicit cusp/(2,5)-nodal pair confirms Theorem P (no counterexample found)

Card:
- Claim: for two explicit rational shared-infinity polynomial pairs W = Gamma_0 u Gamma_1
  (Gamma_0 a translated cuspidal cubic y^2=x^3, Gamma_1 an immersed (2,5)-type nodal curve),
  the honestly computed pi_1(C^2\W) is Z x B_3 with the Gamma_1 meridian CENTRAL. No
  transitive rho:pi_1->S_mu (mu=5,6,7) with both meridians of type 2 1^{mu-2} exists.
  Both pairs are P*-KILLS, confirming Theorem P/Lemma T (w7r1) on genuine curves, not new
  counterexamples. No survivor found.
- Status: EXACT-COMPUTATION-SCOPED (2 parameter choices, Sage/sirocco pi_1 + Python brute
  force enumeration, both under 4s / cheap).
- Base commit: bb12a918f4ed9d42160ce456efbe814567e0234a. No git writes.
- Depends on: Theorem P, Lemma T (w7r1-r7-e1-reducible-w/proof.md, IPWS); (B1); Oka-Sakamoto
  (QC, used only as consistency reference, not invoked here).
- Controls: C*xC (z^2,w^2) survives P but fails (B) budget -- not tested here (abelian by
  construction, no cusp). RK factory (unconventional/ideas.md s.3): no Theorem A input, not
  applicable (this pair has both S1 single-cycle and (B1) inputs). Danielewski: target not
  A^2, n/a (both curves here are plane polynomial). Briancon: no mate, n/a (both components
  exist and meet). C3 (control-normalization.md): no plane-curve complement, n/a (this IS a
  plane-curve complement, computed directly). Henon: mu=1, n/a (mu=6 here).
- First gap: only 2 exact parameter choices tested (both give the SAME qualitative pi_1
  structure); the general shared-infinity (2,3)-vs-(2,5) stratum, and other coprime-type
  pairs (e.g. (2,3) vs (3,4), or matched kappa), are not yet certified to always give a
  central Gamma_1 meridian. No proof is offered that this holds for the whole stratum.

## 1. Curves (exact, over Q)

Gamma_0: (x,y) = (t^2, t^3) [cusp at origin, deg 3, standard A_2 cusp].
Gamma_1, choice 1: (x,y) = (t^2+1, t^5-5t^3+4t+1) [deg 5].
Gamma_1, choice 2: (x,y) = (t^2+2, t^5-13t^3+36t-1) [deg 5].
Both parametrizations have y-degree 5 > x-degree 2 in t, so both curves approach the same
point at infinity [0:1:0] as t->infty, matching Gamma_0's single point at infinity there
(homogenizing y^2z-x^3: at z=0, x=0, point [0:1:0]).

Certified exactly (`algebra.sage`, Sage 10.9, <1s):
- Gamma_0: Jacobian of f0=y^2-x^3 vanishes only at (0,0); gcd(f0,f0_x,f0_y)=1 elsewhere:
  one cusp, no other singularity.
- Gamma_1 nodes: for x=t^2+a1 (2:1), a self-intersection needs t'=-t (only nontrivial fiber
  coincidence of the degree-2 map); y(t)=y(-t) forces t(t^4+pt^2+q)=0. t=0 is not a node
  (single preimage). Roots of u^2+pu+q=0 (u=t^2) give the 2 node parameters. Choice 1:
  u^2-5u+4=(u-1)(u-4), disc=9 -> nodes at t=+-1,+-2 (2 distinct nodes). Choice 2:
  u^2-13u+36=(u-4)(u-9), disc=25 -> nodes at t=+-2,+-3 (2 distinct nodes). Both q != 0,
  discriminant != 0, so exactly 2 nodes, matching the (2,5) nodal type of the task.
- Mutual intersections: gcd(f0,f1)=1 (no shared component, deg checked); resultant
  Res_y(f0,f1) has degree 10 in x for both choices (=Bezout 3*5=15 minus 5 lost to the
  shared point at infinity, consistent with a degree-5 contact there); gcd(Res,Res')=0, i.e.
  all 10 affine mutual points are simple roots -> all transverse, no extra tangency or
  triple point in either choice. Both choices pass step (1)'s certification.

## 2. pi_1(C^2\W) (sirocco, `pi1.sage`/`pi1_raw.sage`/`pi1_choice2.sage`)

`fundamental_group(f0*f1, simplified=False, projective=False)`: raw output has 4 meridian
generators x0,x1,x2,x3 (matching deg_y(f0)=deg_y(f1)=2, so 4 generic-fiber points), 14
relations, computed in 2.65s (well under the 120s cap). Among the relations is the direct
identity x0=x3: sirocco's own braid-monodromy sweep already forces the two raw meridians of
Gamma_1 to coincide as one group element (a purely 2-sheeted, nodes-only local monodromy
merges its two meridians, the same phenomenon that makes an irreducible nodal double cover's
own complement group cyclic).

Simplified presentation, both choice 1 and choice 2 (identical structure up to labeling):
  G = <x0, x1, x2 | [x0,x1]=1, [x0,x2]=1, x2 x1 x2 = x1 x2 x1>  =  Z x B_3,
with x0 the (merged) Gamma_1 meridian and x1, x2 conjugate Gamma_0 cusp meridians (the
known trefoil-group generators of the cuspidal cubic's own complement). Abelianization is
Z^2 for both choices (matches the required abelianization cross-check). A second generic
linear change of coordinates (x,y)->(x+2y,y-3x) on choice 1 reproduces the identical
presentation shape (x0 central, x1/x2 braided), 3.9s: independent cross-check passed.

x0 is literally CENTRAL in G, not merely commuting with the Gamma_1-normal-closure -- a
strictly stronger statement than Theorem P's hypothesis.

## 3. Admissible rho (GAP-equivalent brute force, Python, `<60s`)

For mu in {5,6,7}: enumerate all pairs of transpositions (x1,x2) in S_mu satisfying the braid
relation, and all transpositions x0 commuting with both x1 and x2 (the literal image of the
presentation's relations), and test transitivity of <x0,x1,x2>. Independent oracle: brute
force over all transposition triples (no group-library shortcuts), matching check_P.g's
method in spirit but keyed to this presentation instead of the general Theorem-P lemma.

Result: 0 admissible transitive triples at mu=5, 0 at mu=6, 0 at mu=7. The empty set is
forced structurally: the centralizer of a nontrivial central element in a transitive group is
the whole group only if that element is semiregular (fixed-point-free or identity); a
transposition in S_mu (mu>2) fixes mu-2>=3 points, so no transitive image can carry x0 to a
transposition while x0 stays central. This is exactly Theorem P's P.4 conclusion, reproduced
here from an honest curve computation rather than from the general lemma.

## 4. Checkpoint verdict

Both certified pairs are P*-KILLS: no admissible rho exists at mu=5,6,7 with the required
meridian types, for either parameter choice tested. This is consistent with, and an
independent computational instance of, Theorem P (w7r1, IPWS) applied to a genuine
shared-infinity configuration outside its previously *proved* scope (types (2,3) vs (2,5) are
not the same coprime type, so Corollary R does not directly cover it; Lemma T's "disjoint at
infinity" hypothesis also does not hold here). No survivor was found in either parameter
choice; the admissible-rho set is empty for both.

This is NOT a counterexample candidate: it is additional exact evidence FOR P*/Theorem P on a
class the general proof did not explicitly certify, and it does not by itself extend Theorem
P's proof to the whole (2,3)-vs-(2,5) stratum (only 2 points tested, no genericity argument
given here for other coprime types, matched kappa, or the (3,0)/(2,0)-type strata mentioned
in r2-r5-pencil-generation s.4).

## 5. Next step (not started)

Try a pair with EQUAL kappa or a non-(2,5) coprime type (e.g. (2,3) Gamma_0 vs (3,4) Gamma_1)
to see whether centrality of the merged Gamma_1 meridian is a general feature of any
2-sheeted-nodal-vs-cuspidal shared-infinity pair, or an artifact of Gamma_1 having y-degree 2.
A Gamma_1 with y-degree >=3 (so its own complement group is nonabelian, e.g. type (3,4) or
(3,5)) would be the genuine next test, since there the "merge to one central generator"
mechanism seen here need not occur.

Files: algebra.sage, pi1.sage, pi1_raw.sage, pi1_choice2.sage (all under 4s runtime,
timeout 120 applied, no polling).
