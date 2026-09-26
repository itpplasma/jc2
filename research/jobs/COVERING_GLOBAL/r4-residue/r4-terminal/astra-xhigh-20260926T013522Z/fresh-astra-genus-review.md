VERDICT: PASS

REVIEWED SCOPE: Independent review of the uniform tangent-fibre genus theorem
for COVERING_R4_RESIDUAL, conditional on the explicitly imported C3 source
inputs. The exact analytic type, genus bound, common-level additivity, and
hostile controls pass. The special carrier's claimed current status needs
editorial correction; its separate exclusion is outside this review.

FREEZE: Base `8d79d4c75b1371c08145689836c485408e20c8ab` plus declared input patch.
Candidate: `research/jobs/COVERING_GLOBAL/r4-residue/r4-terminal/astra-xhigh-20260926T013522Z/result.md`.
Candidate SHA256: `f63f22d0379c4c38ad5efd833116c8acbaf654b7dd0f2d5706f873c3177d7708`.
Read all 204 candidate lines from the immutable snapshot, in bounded pieces.
Snapshot root: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-2/genus-review/inputs`.
All eleven input hashes, both output hashes, and the input-patch hash match;
the ten declared committed inputs also match the exact base bytes.
Input patch SHA256: `8aa371eeeea655d0dbeb20ddb84986a8416c4299778f2040ed87da0110b0d1b4`.
Its addition reconstructs the declared worktree input exactly.
Output patch SHA256: `9c986c67cf41ca49c4f2b9204d90a7acd1dca3c707a8d43d76c0d7850f7eda7a`.
The output-patch recipe reproduces with `git diff --no-index --abbrev=8`;
the default abbreviation outside the repository differs. The freeze is usable.

FIRST BAD BRIDGE: None in the uniform theorem. No mathematical replacement
lemma or stronger hypothesis is required. The stale carrier application is
separate from the implication proved in candidate §§1–3.

INDEPENDENT RECONSTRUCTION:

1. Same-source germ. C3 §1 and §§4–5 concern the full finite normalizer of
the original complex polynomial Keller pair, with its original plane open.
C3 calls this normalizer X; the candidate calls it Y. At the unique residue
critical point of an actual (e,f)=(3,2) prime, those sections supply a smooth
rank-zero point, k=2, and l=2m-1≥3. No surrogate germ is being substituted.
Choose a generic affine-linear target coordinate f and a complementary
affine-linear coordinate g0, both translated to vanish at the image point.
C3 gives exact analytic source coordinates with f=ab and
E: a=H(b), H(b)=c b^l+O(b^(l+1)), c≠0. The Jacobian identity becomes
`(b∂b-a∂a)g0=(a-H(b))² A0(a,b)`, with A=A0(0,0)≠0.

2. Linear tangent function. Subtract the convergent diagonal series d(f)
from g0 and write g=g0-d(f). Convergence follows from the coefficient bounds
of the convergent two-variable series for g0. With weights (l,1), the Euler
operator multiplies a^i b^j by j-i. Its diagonal kernel has been removed,
so the first weighted part is exactly
`A[-a²/2 - 2c ab^l/(l-1) + c² b^(2l)/(2l)]`, of weight 2l.
On E its coefficient is `-A c²(l+1)²/[2l(l-1)]≠0`.
Thus f|E has order l+1 and g|E has order 2l.
Write the fixed global linear tangent function as w=αg0+βf.
The tangent direction forces β+αd'(0)=0, and α≠0 because f is transverse.
Consequently `w=αg+h(f)` with h(0)=h'(0)=0.
Every term in h(f) has weight at least 2(l+1)>2l.
This verifies the actual linear function's leading term after C3's nonlinear
target subtraction; the function w has not been replaced by g.

3. Exact analytic type. Put A'=αA. The full germ satisfies w_aa(0)=-A'≠0.
The implicit-function theorem and the weighted remainder give the critical
section `a*(b)=-2c b^l/(l-1)+O(b^(l+1))`.
Substitution yields `q(b)=w(a*(b),b)=C b^(2l)+O(b^(2l+1))`, where
`C=A'c²[2/(l-1)²+1/(2l)]=A'c²(l+1)²/[2l(l-1)²]≠0`.
There is no exceptional allowed m: l≥3, c≠0, A'≠0, over C.
Taylor expansion gives `w=q(b)+(a-a*(b))² U(a,b)`, U(0,0)=-A'/2≠0.
Set `z=(a-a*(b))sqrt(U(a,b))` and
`s=b [q(b)/b^(2l)]^(1/(2l))`, choosing local analytic roots of units.
Their Jacobian at the origin is nonzero, and exactly `w=z²+s^(2l)`.
These are source coordinate changes only: neither multiplication of w by
a unit nor a change of its level parameter occurs. The zero fibre therefore
has type A_(2l-1)=A_(4m-3), with two branches.

4. Local smoothing. Choose a sufficiently small closed s-disc and then
ε≠0 sufficiently small that all 2l roots of s^(2l)=ε lie in its interior.
Both z-values over this disc lie inside the chosen source chart after
shrinking the disc. The resulting compact surface in w=ε is a connected
double cover with 2l simple branch points. Riemann–Hurwitz gives Euler
characteristic 2-2l. Boundary monodromy is trivial because 2l is even, so
there are two boundary circles. Hence its genus is l-1=2m-2.

5. Same global geometric generic fibre. Put P=w∘F and complete w to a
linear target pair (w,v); then J(P,v∘F) is a nonzero constant.
Here is why generic connectedness holds even if this tangent direction is
not generic relative to other boundary images. Let k' be the algebraic
closure of C(P) inside C(x,y). Its affine normalization B over C[P] is
contained in C[x,y] by integrality. The smooth affine curve Spec B is
rational: a general affine line in the source maps nonconstantly to it.
Its units inject into C[x,y]^*=C*, so its rational completion has exactly
one omitted point. Thus B=C[H], P=p(H), and
`J(P,v∘F)=p'(H)J(H,v∘F)` forces deg p=1.
In characteristic zero this proves geometric integrality of the generic
fibre. This reconstructs the consumed part of Lemma 1.1 without using that
document's additional generic-direction convention.

Resolve a projective compactification of Y and the rational map w to obtain
a smooth projective surface mapping to P1, preserving the smooth affine
neighborhood of p. Away from finitely many values, its fibres are smooth
connected projective curves of genus g_w. Exclude also the images of Y's
finite singular set and the finitely many boundary components on which w
is constant. Each remaining Y-fibre contains the U-fibre as a dense open
with finite complement and has the same smooth projective completion.
Choose ε arbitrarily close to zero outside this finite exceptional set.
The local smoothing in item 4 then embeds in this very compact fibre.
Its intersections with the missing boundary are filled points of the
completion of U_ε; they are not removed from the compact curve.
The 2(l-1) interior handle cycles have a nonsingular intersection pairing
which remains unchanged in the ambient curve. They are therefore independent
in ambient homology, proving `g_w≥l-1=2m-2`.

6. Additivity. For finitely many distinct such points p_i of one fixed w
with the same value c, choose pairwise disjoint charts for w-c. One small
generic ε works for all charts in the single global fibre w=c+ε.
Their handle intersection matrices form a nonsingular block diagonal matrix,
so `g_w≥Σ_i(2m_i-2)`. No boundary-circle gluing assumption is needed.
Points with different values provide separate lower bounds; the argument
does not make their handle classes simultaneously independent in one fibre.

7. Hostile controls and sharpness. For every m≥2, l=2m-1, the frozen control
has `s=UV`, `r=U²-2UV^l/(m-1)-V^(2l)/l` and
`J(r,s)=2(U+V^l)²`. The triangular source automorphism
`T=U-V^l/(m-1)` gives
`r=T²-κ V^(2l)`, `κ=m²/[(m-1)²(2m-1)]≠0`.
For r=t≠0 the double cover of the V-line has 2l simple finite branch
points and two unramified points at infinity. Its compact genus is l-1,
so the bound is sharp on this full finite non-Keller family.
For the transverse function s, s=t≠0 is C*, with compactification P1.
This is a direct countercontrol to any claim for all linear directions.
Neither control constructs an original Keller source or realizes the
special degree-eleven contract.

REPLACEMENT ARGUMENT: None required for the theorem; items 1–7 reconstruct it.

CONDITIONAL SOURCE INPUTS: C3 supplies the same-source smoothness, rank zero,
residue index two, and the exact Jacobian germ used above. Its QS/QSE/ZC and
original-plane endpoint/normalization inputs retain their frozen conditional
status. I did not recertify their Orevkov/Borisov source adapters or the full
C3 dependency bundle, including boundary-budget and PF/IB results.
The genus deduction consumes no global budget or μ≥11 bound once this germ
is given. The generic-fibre connectedness argument was reconstructed above.

NECESSARY EDITORIAL REPAIRS: Apply the user's scope correction to the opening,
§4, and closing paragraphs: the exact μ=11, r=4 three-polar carrier is already
excluded, including its three node-only passports. Remove statements that
those passports currently survive and the proposed v-infinity investigation
on that carrier. Its arithmetic `2g_v+k_v=9`, combined with g_v≥2, gives the
three displayed pairs only as a conditional historical calculation; it
does not identify live residual cases. This review accepts the supplied scope
correction without auditing the separate archived exclusion.
The author must redirect next work to broader actual (e,f)=(3,2) sources,
applying the fixed tangent-direction bound and common-level restriction
while retaining all missing/retained primes and the same source completion.

CONDITIONAL SUFFIX THAT SURVIVES: The uniform theorem and common-level sum
remain available independently of the retired special carrier. Nothing here
promotes an upstream conditional source theorem or authoritative project state.

UNNECESSARY DEPENDENCIES: The special carrier, its three-polar adapter,
directional numerical ledger, R4/R6/R7 comparisons, and a degree cutoff play
no role in the uniform genus proof. Analytically, the exact C3 germ suffices;
globally, only its presence on the same algebraic source with connected
geometric generic fibre is needed for the genus transfer.

ORACLE EVIDENCE: Ran only the frozen oracle.py from the snapshot root: exit 0.
It verifies the symbolic coefficient, seven controls (m=2,…,8), derivative
ideals, and seven rejected coefficient mutations. The sample checks support
the reconstruction; they do not prove uniformity or the global embedding.
Logs: `/tmp/jc2-astra-xhigh-20260926T013522Z-_xuc4uq9/lead-2/genus-review/`
contains `hash-verification.json` and `oracle-output.json`.

NON-CLAIMS: No source realization, exclusion of all (3,2) primes, remaining
R4 closure, unrestricted JC2 consequence, or historical novelty is proved.
No sum across different levels or transverse-direction bound is asserted.
No audit of the separate carrier exclusion or upstream source proofs is claimed.
REOPENING CONDITION: None for this conditional genus implication; a changed
C3 germ/source adapter requires renewed review. Live applications must use
a broader source contract and the specified actual tangent function.
