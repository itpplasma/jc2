# Independent Astra Low proof audit

22 September 2026. Frozen base `dd6f65e5a781ef523952dc18635db448064e4171`;
`frozen.patch` SHA-256 `0dff00f3c39ef92ff1e7afad4b64262f10bc972528c566d9468b7fd210a261c1`.
Reviewed proof SHA-256 `8eaefe63d3f523abc9b1b7900dc154dd905addbd8dc7656354df73c430765245`.
Hashes verified by the independent oracle. No authority or index edits.

VERDICT: PASS

REVIEWED SCOPE: On the smooth complex surface x²w=v(v−1), a regular
submersion F in C[x,w] with x-degree at most two has deg F(0,w) at most
one (including constant or zero restrictions). No bound on w-degree.

FIRST BAD BRIDGE: none.

EVIDENCE: I reconstructed the following steps without assuming a classification
of polynomial plane submersions.

1. In z=2v−1 coordinates the relation is z²=1+4x²w. The surface is smooth:
on z=0 its x and w coordinates are nonzero. Off z=0 projection to (x,w)
is etale; on z=0 the image of its tangent map is precisely the tangent
line of D=0. Thus the two necessary and sufficient tests in the proof are
correct. A plane critical point lifts because projection is surjective.
On D=0, x is a global C* coordinate. A Laurent derivative with no C* zero
is a single nonzero monomial; its exponent is not −1. Integration gives
exactly R=A x^n+B with n nonzero.

2. For F=ax²+bx+c, its odd Laurent part is x b(−1/(4x²)); its even
part is c−a/(4w). If R has even exponent, b=0, and every root of c'
yields a critical point at x=0. If its exponent is odd, the even part is
constant, hence a=4w(c−B); the odd part forces b=βw^k with k≥0.
This includes every degenerate coefficient possibility under deg c≥2.
The exponent of the odd monomial is 1−2k, never zero. For k≥1,
p'(0)=0 gives an actual boundary critical point, so the remaining case
has ord_0 p equal to zero or one.

3. Completing the square for p+4wp x²+βw^k x gives stationary value
H=p−(β²/16)w^(2k−1)/p at x=−βw^(k−1)/(8p).
The chain rule proves H'=F_w on this section. At every allowed w this
is a genuine plane critical point with x nonzero, not merely a
localized ideal solution.

4. For k=0, the cleared derivative has degree 3d+1. At zero its order
is r=ord_0 p: p+wp' has leading coefficient (r+1) times that of p,
whereas the first summand has larger order if r>0. If r=0 its constant
term is nonzero. At a nonzero root of multiplicity e, the wp' term
has order e−1, strictly below the other summands. The forbidden total
is at most d, so a permitted root exists.

5. For k≥1 put m=2k−1. The degree formula is valid: equality of the
two candidate degrees would require m=2d, forbidden by parity. If the
second dominates, m>2d, so its coefficient γ(d−m) cannot vanish.
At every nonzero root the order is e−1. For m≥3 the zero orders are
0 and 2 for r=0 and r=1, respectively; no leading cancellation is
possible because the γ terms start at order at least 3 in the latter
case. Their totals are below degree 3d−1.

6. The m=1 exceptional bounds also hold under arbitrary cancellation.
For r=0 the numerator of H−H(0) has degree exactly 2d, so the order
of H' at zero is at most 2d−1. For r=1, p=wq, the corresponding
numerator has degree exactly 2d−1, hence ord_0 H'≤2d−2 and
ord_0 N≤2d. The remaining forbidden multiplicity totals are at most
d−1 and d−2, respectively. Thus both totals are at most 3d−2,
strictly below deg N=3d−1. Neither numerator is identically zero.

7. Both displayed chart maps really cover the required points and are
local isomorphisms there. For x≠0 their rational inverses are immediate.
At x=0, the first chart has w=−u and the second w=q, with w_x=0;
therefore a boundary plane critical point is critical in both relevant
retained-line charts. The surface argument alone already suffices.

COMPUTATION: The author checker replayed with exit 0. The new oracle.py
uses the defining equation and all 2-by-2 minors of the ambient Jacobian
of (G,F), rather than the author's chart substitutions or rational critical
value formula. Exact Groebner ideals over Q verify two positive controls,
six negative controls (including a higher-order zero of p when k=0), and
the deliberate plane-submersion/branch-failure mutation w²+x. It exited 0.
Proper ambient ideals imply actual complex critical points because G is
smooth; unit ideals certify their absence. These finite checks are not the
proof of the unbounded theorem.

REPLACEMENT ARGUMENT: none needed.

CONDITIONAL SUFFIX THAT SURVIVES: The existing reviewed retained-line
consumer excludes a nonzero-constant-bracket regular pair containing such
an F, since each member of such a pair is a submersion and each retained
restriction must have degree at least two. This uses that unchanged scoped
review; it is not an arbitrary-pair exclusion.

UNNECESSARY DEPENDENCIES: No Keller normalization, rational-mate theorem,
classification of plane submersions, or affine-separation hypothesis is
used. The explicit chart replay corroborates the intrinsic differential
argument but is not a separate load-bearing theorem.

NON-CLAIMS: No assertion for x-degree above two or genuine v-dependence;
no normalization of arbitrary outputs into this class; no unrestricted
submersion theorem, JC2 solution, or novelty certification. The double-cover
and quadratic stationary section are specific hypotheses, so there is no
dimension-free inference purporting to invert the C3 hostile control.

REOPENING CONDITION: A changed degree bound, carrier, or decisive map
requires fresh review. For higher x-degree the stationary locus can have
multiple components and the present rational derivative count supplies no
control of all its missing points.
