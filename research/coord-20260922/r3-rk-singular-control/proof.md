# R3: search for a singular unibranch RK control with nonabelian local monodromy

| Card | |
|---|---|
| Claim | Among the 5 RK words checkpointed (G1 = tau_2 S tau_2; G2 = tau_2 S tau_3; G3 = tau_3 S tau_2; G4 = tau_2 S tau_2 S' with S'=(x,y+x^2); G5 = tau_2 S tau_2 S'' with S''=(x+y^3,y)), none has a singular point on S_G. Each S_G is a disjoint union of one A^1 (from the outer tau_k, uniform order-k collision) and one C^* (from the inner tau_j, order-j collision at x=0 plus j simple roots elsewhere), both smooth, and G4/G5 are literally G1 precomposed with a source automorphism, hence have the *same* S_G and rho as G1. No word reaches a singular unibranch point, so the nonabelian-local-monodromy control is not built at this checkpoint. |
| Status | OPEN (search negative on the listed candidates); EXACT-COMPUTATION-SCOPED for the 5 individual (Jac=1, S_G, sing-locus) computations, each cross-checked by direct substitution (Method A: groebner elimination + sympy discriminant/solve; Method B: direct factorization of f restricted to each candidate component, Section 3). Not reviewed. |
| Base commit | c17f5687 (inputs: research/coord-20260922/unconventional/ideas.md section 3, base d68ae960; research/coord-20260922/r1-rk-controls-t123/proof.md, base bbe041be; research/coord-20260922/zero-excess-orevkov/proof.md, base 4bbd1504) |
| Depends on | RK factory (unconventional/ideas.md sec. 3); R1's G1 normalization method (r1-rk-controls-t123/g1_algebraic.py); Lemma 2, zero-excess-orevkov/proof.md (smooth branches force abelian local images) |
| Controls | C3 (docs/control-normalization.md): not planar, not engaged. Briancon: no mate, not engaged. Punctured-plane C*xC: cyclic local monodromy by construction (matches what we find: all local images here are cyclic too, consistent, not yet a discriminator). Henon: Omega=C^2, excluded by RK hypothesis (Omega subset C^2 proper open). RK factory itself (r1 G1): reproduced structurally as a special case (G4, G5 literally equal G1 up to source automorphism, Section 2). |
| First gap | No word tried produces a genuinely singular S_G (node/cusp/tacnode where two branches or a self-intersection occur); Section 4 gives the structural reason (shear/automorphism precomposition never changes S_G; the two tau_k branch components {s=0} and {c(s,t)=0} stayed disjoint in every word tried) and names the next words that could force an intersection, none of which were computed under the time budget. |

## 1. Method

For each word G, compute G(x,y) exactly (sympy `simplify`/`factor`), verify Jac G = 1 identically, then
eliminate y from the graph {S = G(x,y)} by a lex Groebner basis saturated by the inverted non-properness
locus (the `w*(...)-1=0` trick used in R1's `g1_algebraic.py`), giving the normalization model
f(x,s,t) = 0, monic in x. S_G is (up to non-branch extraneous components, checked absent below by direct
substitution) the reduced curve {disc_x f = 0} in the (s,t)-target plane. Singular points of S_G are
solved for directly (`solve([D, D_s, D_t], ...)`) and cross-checked by substituting each candidate
component into f and refactoring in x (Method B), since disc_x f can carry spurious even-power factors
from the elimination that are not really branch loci; every factor found here was confirmed genuine
(Section 3).

## 2. G1 (reproduced from R1) and the automorphism-invariance fact

G1 = tau_2 S tau_2 (S = shear (x+y^2,y)): S_G1 = {s(16st^4-1)=0}, both factors to the first power, two
disjoint smooth components (r1-rk-controls-t123/proof.md). G4 = tau_2 S tau_2 S' precomposes G1's source
with the automorphism S'=(x,y+x^2) of C^2; G5 = tau_2 S tau_2 S'' precomposes with S''=(x+y^3,y), also an
automorphism. Direct computation (`g4_algebraic.py`, `g4_branch.py`) gives f_G4(x,s,t) identical to
f_G1(x,s,t); the same substitution argument (Section 4 of `notes.md`) shows f_G5 is f_G1 with x replaced
by u=x+y^3, a source change of variables that cannot move S_G or rho, since these live purely in the
target (s,t)-plane. **Fact (recorded for reuse): precomposing an RK word with a polynomial automorphism
of the source C^2 changes neither S_G nor rho.** Only precomposing/inserting a genuine tau_k (a
non-automorphism, degree-k etale map) changes the branch data.

## 3. G2 = tau_2 S tau_3 and G3 = tau_3 S tau_2 (new computations)

**G2.** f = 16 s^2 t^4 + 8 s t^2 x^3 - s + x^6 (deg_x = 6 = 3*1*2, matching deg(tau_3)*deg(shear=1)*deg(tau_2);
the shear is a source automorphism, degree 1, not 2 — it contributes ramification structure but no sheet
count). disc_x f = 46656 s^5 (16st^4-1)^2. Direct substitution: at s=0, f = x^6 (order-6 collision, one
point, matches the s^5 disc order = 6-1); at s=1/(16t^4), f factors as x^3(2t^2x^3+1)/(2t^2) — a genuine
triple root at x=0 (disc order 3-1=2, matching the squared factor) plus 3 distinct simple roots. Both
disc factors are genuine branch loci, none spurious. Reduced S_G2 = {s=0} u {16st^4-1=0}: an A^1 and a
C^*, disjoint (s=0 forces t undefined on the second component), **both smooth**. `Sing V(f)` (the
3-fold, not S_G2) is empty. No singular point of S_G2.

**G3.** f = x^6 + 729 s^4 t^6 - 243 s^3 t^4 + 27 s^2 t^2 - s = x^6 + c(s,t), a pure power, so disc_x f is
proportional to c(s,t)^5 (roots are the 6th roots of -c; all six coincide iff c=0, nowhere else). c
factors as s*(9st^2-1)^3 (sympy `factor_list`). Reduced S_G3 = {s=0} u {9st^2-1=0}: again an A^1 and a
C^*, disjoint, **both smooth** as plane curves. (The 3-fold V(f) itself is singular along the whole curve
{s=1/(9t^2), x=0} because c carries the cube (9st^2-1)^3 — but that is a non-reduced-scheme artifact of
the normalization model in (x,s,t)-space, not a singularity of the reduced target curve S_G3; the task
asks about S_G, the target branch curve.)

## 4. Verdict and next words

No word tried has a singular S_G, so no word tried can violate Theorem A / (B) / C/284's fixed-sheet
identity at a *singular* point (those all still apply verbatim to smooth points, as R1 already recorded
for G1). This checkpoint neither confirms nor refutes the RK-singular-control conjecture; it narrows it.
By Section 2's automorphism-invariance fact, no source automorphism inserted anywhere in a tau/shear word
can create a singularity of S_G. A singular point of S_G can only come from the two tau_k branch loci
themselves acquiring a common point, i.e. {s=0} meeting {c(s,t)=0} for some word, or a single tau_k
branch locus self-intersecting under composition with a further tau. None of G1-G5 achieves this ({s=0}
and the second component are disjoint in every case checked). Next candidates for the covering lane
(not computed here): three-tau words such as tau_2 S tau_2 S tau_2 (degree 8, more room for the branch
components to meet), or tau_2 applied twice on the *same* side (tau_2 tau_2 S tau_2, degree-4 outer
factor), where the outer tau_2's branch locus {s=0}-type equation is no longer a bare coordinate line but
a nontrivial curve that could cross the inner one.

No word here seemed to pass T1-T3 (torsion note 19) — T1-T3 were not run, since no singular unibranch
point was produced to test them on; flag not raised.
