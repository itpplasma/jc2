# SI-crossed-corridor: pi_1(A^2 \ C_{lam=3}) = Z at presentation level, and the Nori inequality on the m'=2 deepest family

Worker: Fable/Claude frontier worker (special-infinity residual lane), 21 September 2026.
Live main at the start of this instance: `12444d69346a8a12d6fef9303cebfd412ac47248`.
Predecessors: W2 = `../SI-deepest-residual/02-result.md` (sections 3--6) and the first instance of
this worker (`01-target-and-bridge.md`, `pi1_sirocco.sage`, `pi1_lam3.out`, `si_pl_certificate.sage`,
`cert_*.out`, all kept). Evidence only: computation + author-level derivation. No status edits, no Git.
All commands and decisive outputs: `receipt.txt`.

## 0. Summary

1. **(A) The lam = 3 member has pi_1(A^2 \ C) = Z, at hand-checkable presentation level given the
   certified braid factorization.** From sirocco's braid monodromy (x-projection, B_4, 10 factors,
   exponent sums summing to 19 = deg Disc), each factor is exactly (braid-group equality, left normal
   form) a conjugate `w sigma_i^k w^-1` with k = 3 for the cusp value, k = 1 for the two fold values,
   k = 2 for the seven node values. The affine Zariski--van Kampen group is then presented by ONE
   relation per factor (section 2.3; equivalence with the 40-relation form checked both ways in GAP),
   and four of the ten relations already force x_0 = x_1 = x_3 =: g and [x_2, g] = 1; the cusp
   relation then gives x_2 = g. So G = <g> = Z (section 2.4, each step verified in GAP; TzGoGo
   transcript: `x3 = x0`, `x1 = x0`, `x2 = x0`, no relators).
2. **Cross-validation.** The y-projection (fibre coordinate x, B_10, 16 factors, Disc degree
   25 = 3 + 14 + 8) independently gives Z. The product of the x-projection factors has permutation a
   4-cycle and its 4th power has pairwise signed crossings −2 on the two core pairs and +20 on all
   cross pairs, exactly as predicted by the exact Puiseux data at infinity
   (`y = x^{5/2} + 3x^{3/2} − 2x^{1/2} − 18 + 4x^{−1/4} + ...`).
3. **(B1) Nori's inequality never applies in W2's residual.** Exact embedded resolution of the branch
   at infinity gives, for lam = 3, the multiplicity sequence [6,4,2,2,2,2,2,2,2,1,1], delta_inf = 28
   (genus check exact), C~^2 = 18 before and 12 after resolving the A_2, against 2·nodes = 14: Nori
   number N = −2. Uniformly, for deg p = 4, m' = 2, one place at infinity: N = 3 − e − E_fin, where
   x^{−e/4} is the sheet-pair separation term (e odd) and E_fin the finite resolution cost
   (>= 4 per bad point). W2's residual has e >= 1 and E_fin >= 4, so N <= −2 always; on the three
   W2 members N = 3 − s (−2, −4, −6). Controls: every known nonabelian curve tested has N <= 0.
4. **(B2) Uniform mechanism that does work (conditional import).** The s = 5 family q_lam is
   equisingular (7 ordinary nodes at distinct points, one A_2, constant infinity resolution
   combinatorics) for all lam outside an explicit set of at most 23 algebraic values (exact
   polynomials, section 3.3); C \ S is connected, so, given the topological triviality of
   equisingular families of projective plane curves (NOT in the literature registry; flagged),
   pi_1(A^2 \ C_lam) = Z for every complex lam outside S. Spot checks by sirocco at
   lam in {1, 5, 0, 100, −7} and at the exceptional members 10/3, 80/9, and at W2's s = 7 and
   s = 9 members, all give Z.

## 1. EXACT TARGET (restated) and FIRST UNSUPPORTED BRIDGE

Member: `p = t^4 + 4t`, `q = t^10 + 10t^7 + 3t^6 + 30t^4 + 18t^3 − 2t^2 + 20t` (lam = 3 in
`q_lam = t^10 + 10t^7 + 30t^4 + 20t + lam(t^6 + 6t^3) + (6lam − 20)t^2`), C = image, irreducible
(F = Res_t(p − x, q − y) irreducible, degree 10, monic of degree 4 in y).

(A) Claim: pi_1(A^2 \ C) = Z, with an explicit affine Zariski--van Kampen presentation from the
braid factorization and a hand-checkable Tietze reduction; second computation by a different
projection. Consumer: UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (INDEPENDENT-PASS-WITH-SCOPE;
cross-model review verdict (A)): an abelian complement group of the COMPLETE nonproper set forces
mu = 1. Alternative consumer C/267: with G = Z every meridian generates, so the A_2 local group
surjects trivially. Statement made unnecessary on success: W2's residual item (R1) for lam = 3
(the corridor/tree question is moot for this member).

(B) Claim to test: a Nori-type inequality proves abelian complement for the whole m' = 2 deepest
family. Imported statement: NORI83-P327 exactly as QUOTED-CHECKED in `docs/literature-statements.yaml`
(nodal form: smooth projective X, nodal D transverse to E, every component C of D with
C^2 > 2·#nodes on C, then ker(pi_1(X \ (D u E)) -> pi_1(X \ E)) is abelian) and its reviewed
application C/02 (resolve infinity to an SNC boundary meeting C~ transversally; finite non-nodal
points resolved, at cost sum m_i). Nori's cusp-weight form is NOT imported.

FIRST UNSUPPORTED BRIDGE. (A): the bridge is the braid factorization itself; everything after it is
exact (section 2.5 states precisely what is certified-numeric). (B): the bridge would be
"C~^2 > 2·#nodes after resolution"; it is exactly FALSE on the residual (section 3), so (B) is
answered negatively with an exact formula, and the uniform statement is obtained instead by an
equisingular-deformation argument that carries an explicit, flagged import.

## 2. Result (A): the presentation and its reduction

### 2.1 Frame and conventions

Projection to the x-line, fibre coordinate y; F monic in y (degree 4), so the x-projection of C is
proper and the affine Zariski--van Kampen theorem applies without a relation at infinity:
`pi_1(A^2 \ C) = < x_1..x_4 | x_j · b = x_j for all j and all factors b >`, x_j the meridians of the
four punctures of a regular fibre, b ranging over the braid monodromy of a geometric basis of
loops around the 10 discriminant values. Sage convention (checked on generators, receipt [2]):
right Artin action, `x_i · sigma_i = x_i x_{i+1} x_i^-1`, `x_{i+1} · sigma_i = x_i`,
`x · (ab) = (x·a)·b`. The relation set {x·b = x} is invariant under b -> b^-1 and the group is
invariant under the mirror sigma_i -> sigma_i^-1 (conjugate curve; checked: Z, receipt [4]).

Discriminant of F in y: degree 19, factor pattern [(1,3),(2,1),(7,2)]: the cusp value x = −3
(multiplicity 3), the two fold values (roots of x^2 + 3x + 9, multiplicity 1), seven node values
(degree-7 factor, squared). Numeric roots in `pi1_lam3.out`.

### 2.2 Braid factorization (sirocco, `pi1_lam3.out` = `zvk_lam3.out`, identical words)

Ten factors in B_4 (Tietze words, positive integer i = sigma_i), with the exactly verified
conjugate form b = w · sigma_i^k · w^-1 (`conjugate_positive_form`, equality tested in B_4):

    b0 = (1,2,1,3,2,2,3,1,2,-3,2,2,3,-2,-3,-1,-2,-2,-3,-1,-2,-1)   = w0 s2^2 w0^-1, w0=(2,1,3,2,2,1,3,2,1,1,2,1,3,2)   node
    b1 = (1,2,1,3,2,2,1,3,2,-3,-2,-1,3,-2,-3,2,3,1,2,1,-2,-1,-2,1,-2,-3,-1,-2,-1) = w1 s2^3 w1^-1, w1=(2,1,3,2,2,1,3,2,1)  CUSP
    b2 = (1,2,1,3,2,-1,2,1,2,2,-1,-2,1,-2,-3,-1,-2,-1)               = s3^2                                       node
    b3 = (1,2,1,3,2,-1,2,2,1,-2,-3,-1,-2,-1)                         = w3 s2^2 w3^-1, w3=(1,2,1,3,2,2,1,3,2,1)     node
    b4 = (1,2,1,3,2,3,2,-3,-2,-3,-1,-2,-1)                           = w4 s3 w4^-1,   w4=(1,2,1,3)                 FOLD
    b5 = (1,2,1,3,2,3,-2,-3,-1,-2)                                   = s1^2                                       node
    b6 = (1,-2,-1,-2,-1,-3,-2,3,2,-3,1,1,3,-2,-3,2,3,1,2,1,2,-1)     = w6 s2^2 w6^-1, w6=(1,3,2,1,1,2,1,3,2,2,1,3,2,1) node
    b7 = (1,-2,-1,-2,-1,-3,-2,3,2,2,-3,2,1,3,2,1,2,-1)               = w7 s1^2 w7^-1, w7=(1,3,2,1,2,1,3,1,2,3,2,1) node
    b8 = (1,-2,-1,-3,2,3,1,2,-1)                                     = w8 s3 w8^-1,   w8=(1,3,1,2,3,2,1)           FOLD
    b9 = (1,-2,-1,-3,-2,3,2,3,1,2)                                   = s1^2                                       node

Exponent sums 2,3,2,2,1,2,2,2,1,2 (sum 19 = deg Disc); permutations: b1 (1 3), b4 (1 4), b8 (2 4),
all others trivial. Local types match the discriminant multiplicities factor by factor (k = 3, 1, 2).

Product at infinity (left-to-right product in Sage's order): permutation [3,4,2,1] (a 4-cycle),
exponent sum 19; its 4th power is pure with signed pairwise crossings
{1,2}: −2, {3,4}: −2, all cross pairs: +20. Exact prediction from the Puiseux expansion at infinity
(worker derivation, verified by series in `family_equisingular.out`):
`q = p^{5/2} + lam·p^{3/2} + (6lam − 20)·p^{1/2} − 6lam + (40 − 12lam)·t^{−1} + 10t^{−2} + ...`
(Laurent tail exact), and t^{−1} = x^{−1/4}(1 + ...); at lam = 3 this is
`y = x^{5/2} + 3x^{3/2} − 2x^{1/2} − 18 + 4x^{−1/4} + ...`: sheets in the same core pair differ at order x^{−1/4} (winding −1/4 per turn, 4 turns:
−1 turn = −2 crossings), sheets in different pairs differ at order 2x^{5/2} (5/2 per turn: +20).
Both the within-pair and the cross-pair numbers, and the 4-cycle, match.

### 2.3 One relation per factor (exact reduction of the relation set)

For b = w c w^-1 with c = sigma_i^k, the normal closure N_b of {x·b·x^-1 : x a generator} equals
(N_c)·w^-1, the image of N_c under the automorphism w^-1 (N_b is basis-independent; substitute the
basis z_m = x_m·w^-1). With y_m := x_m · w^-1 the relation set of the factor is therefore ONE relation:

    k = 1 (fold):  y_i = y_{i+1};   k = 2 (node):  [y_i, y_{i+1}] = 1;   k = 3 (cusp):  y_i y_{i+1} y_i = y_{i+1} y_i y_{i+1}.

(Using x_m·w instead of x_m·w^-1 is a genuine mutation: it produces a non-equivalent 10-relator
group with abelianization Z^3; the two-way homomorphism check below catches it. receipt [3].)
The ten relations (generators x0..x3, `hand_relations.out`):

    R0 (node):  [x3^-1 x2^-1 x1^-1 x0^-1 x2 x3 x2^-1 x0 x1 x2 x3 , x3^-1 x2^-1 x1^-1 x0^-1 x3^-1 x2^-1 x0 x2 x3 x0 x1 x2 x3] = 1
    R1 (cusp):  A B A = B A B  with  A = u^-1 x0 u,  B = x3^-1 x2^-1 x1^-1 x0^-1 x2 x3 x2 x3^-1 x2^-1 x0 x1 x2 x3,  u = x0 x1 x2 x3
    R2 (node):  [x2, x3] = 1
    R3 (node):  [x3^-1 x2^-1 x1^-1 x0^-1 x1 x0 x1 x2 x3 , B] = 1
    R4 (fold):  x3 = x3^-1 x2^-1 x1^-1 x0 x1 x2 x3
    R5 (node):  [x0, x1] = 1
    R6 (node):  [u^-1 x3^-1 x1 x3 u , u^-1 x3^-1 x1^-1 x0 x1 x2 x1^-1 x0 x1 x2^-1 x1^-1 x0^-1 x1 x3 u] = 1
    R7 (node):  [u^-1 x1 x0 x1 x2 x3 , u^-1 x1^-1 x0 x1 x2 x1^-1 x0^-1 x1 x3 x1^-1 x0 x1 x2^-1 x1^-1 x0^-1 x1 x0 x1 x2 x3] = 1
    R8 (fold):  x3^-1 x2^-1 x3 x2 x3 = x3^-1 x2^-1 x1^-1 x0^-1 x1 x0 x1 x2 x3
    R9 (node):  [x0, x1] = 1

GAP check (receipt [3]): the identity on generators induces homomorphisms both ways between
<x0..x3 | R0..R9> and <x0..x3 | all 40 relations x_j·b_i·x_j^-1>: the two presentations define the
same group.

### 2.4 Hand-checkable reduction to Z

Write u = x0 x1 x2 x3. Only R2, R4, R5, R8 and R1 are used; each step is also verified in GAP
(`hand_relations.out`, receipt [3]).

Step 1 (R4, R2, R5 => x3 = x0). R4 says x0 = (x1 x2 x3) x3 (x1 x2 x3)^-1 = x1 (x2 x3 x2^-1) x1^-1
= x1 x3 x1^-1 by R2. Then R5 ([x0, x1] = 1) gives x3 = x1^-1 x0 x1 = x0.
   [GAP: F/(R2,R4,R5) is a 3-generator group and adding x3 = x0 does not change it.]
Step 2 (R8, R2, R5 => x1 = x3). Freely reduced, R8 is
x3^-1 x2^-1 x3 · x1^-1 x0^-1 x1^-1 x0 x1 · x2 x3 = 1. By R5, x0^-1 x1^-1 x0 = x1^-1, so the middle
block is x1^-1; by R2, x2^-1 x3 = x3 x2^-1, so R8 becomes x2^-1 x1^-1 x2 x3 = 1, i.e.
x3 = x2^-1 x1 x2, hence x1 = x2 x3 x2^-1 = x3 by R2.
   [GAP: F/(R2,R5,R8): 3 generators; F/(R2,R4,R5,R8) = <x0, x2 | [x0, x2]> = Z^2.]
Step 3. With g := x0 = x1 = x3 and h := x2, R2 gives [h, g] = 1, so G is abelian, generated by g, h.
Step 4 (R1 => g = h). In an abelian group the braid relation A B A = B A B reads A = B. The
exponent vectors of A and B in Z^4 are (1,0,0,0) and (0,0,1,0) (receipt [3]), i.e. A = g, B = h.
Hence G = <g> and G = H_1 = Z (abelian invariants (0,): the curve is irreducible).
   [GAP: F/(R1,R2,R4,R5,R8) = <x0 | >; the full TzGoGo transcript eliminates x3 = x0, x1 = x0,
   x2 = x0 and leaves no relator.]

Load-bearing checks (receipt [4]): dropping R1 gives Z^2; dropping R4 and R8 gives Z^3 (four
generators, commutators only); dropping R8 alone gives Z^2; dropping R2 still gives Z (another node
relation substitutes). So the cusp relation and both fold relations are load-bearing.

### 2.5 Second computation, and what is exact versus certified-numeric

Second projection (receipt [5], `zvk_lam3_swap.out`): G(x, y) := F(y, x), monic of degree 10 in the
new fibre coordinate (the old x), i.e. the projection of C to the old y-line (the point at infinity
(0:1:0) of C is not the centre of this projection). Discriminant degree 25 = 3 (cusp value) +
2·7 (nodes) + 8 (the eight simple critical values q(t_i), q'(t_i) = 0, t_i != −1). Sixteen factors in
B_10, exponent sums summing to 25, product permutation a 10-cycle (one place at infinity). The
same pipeline (own Artin action agreeing with Sage on all 160 relations, GAP TzGoGo) gives
<x0 | >, abelian invariants (0,). Both projections are computed by the same software, so this is
an independent computation, not an independent implementation of braid monodromy.

Exact: F and its discriminant; the factor pattern; the Artin action and the 40 relations given the
braid words (independent implementation, agreement with Sage's); the conjugate forms
b = w sigma_i^k w^-1 (braid-group equality via normal forms); the product braid, its permutation
and the crossing matrix of its 4th power; the Puiseux tail of q; all GAP Tietze reductions and
homomorphism checks; the hand derivation of section 2.4.
Certified-numeric: the ten braid words (sirocco's validated homotopy continuation of the four
roots along Sage's chosen geometric basis). Independent evidence that they are the true monodromy:
each factor's exponent sum and permutation match the local type of its discriminant value
(3/transposition for the cusp, 1/transposition for the folds, 2/pure for the nodes), the exponent
sums add to deg Disc, and the product at infinity reproduces the exact Puiseux crossing data.
Not done: an own interval-arithmetic braid monodromy (the previous instance's PL certificate
scheme, `si_pl_certificate.sage`, times out on this member at depth 46; kept as record).

## 3. Result (B): the Nori inequality on the m' = 2 deepest family, and the uniform statement

### 3.1 Exact resolution of infinity and the Nori number (`nori_infinity.sage`, receipt [6])

Setting: C = image(p, q) birational, one place at infinity, d = deg q = deg C. In the chart
(X, Z) = (x/y, 1/y) at (0:1:0) the branch at infinity is (p/q, 1/q)(u), u = 1/t, and the line at
infinity is {Z = 0}. The script blows up the parametrized branch exactly (power series over Q),
tracking which boundary components ({A = 0}, {B = 0}) pass through the current centre, until the
strict transform is smooth and meets exactly one boundary component transversally (SNC boundary,
non-corner point). It records all multiplicities m_i, including the multiplicity-one blowups
required for transversality. Finite singularities come from the double-point scheme
(P1, P2) = ((p(t1) − p(t2))/(t1 − t2), (q(t1) − q(t2))/(t1 − t2)) of length 2·delta_fin; reduced
off-diagonal points are ordinary nodes; diagonal points (bad points) are resolved by the same
routine at cost E_fin = sum m_i (no boundary). Checks built in: delta_inf from the blowups equals
(d − 1)(d − 2)/2 − delta_fin (genus 0), 2·nodes + 2·delta_bad = 2·delta_fin, and the identity
N := C~^2 − 2·#nodes = 3d − 2 − sum_inf m_i − sum_fin m_i (C~^2 = d^2 − sum m_i^2 over all blowups,
sum m_i^2 = 2·delta + sum m_i).

lam = 3: infinity sequence [6, 4, 2, 2, 2, 2, 2, 2, 2, 1, 1] (sum 26, sum of squares 82,
delta_inf = 28; genus check 0); C~^2 = 18 after resolving infinity only; double-point scheme of
length 16, delta_fin = 8: seven nodes and one unibranch point at t = −1 with sequence [2, 1, 1]
(A_2, cost 4, C~^2 drops by 6 to 12). **N = 12 − 14 = −2.** The nodal Nori criterion (registry
form) does not apply, although pi_1 = Z by section 2. (Nori's own cusp form 2n + 6k < C^2 would
give the same 14 + 6 = 20 > 18 and is not imported.)

Controls (`nori_controls.out`): the coprime nodal (2,3) curve (t^2 + t, t^3): C~^2 = 6 = rs,
N = 4 = r + s − 1 (matches C/02). Nonabelian curves: cuspidal cubic N = 0; monomial (3,4)
(<a, b | a^3 = b^4>) N = 0; the (3,4) two-cusp one-node quartic (t^3 − 3t, t^4 − 2t^2) N = −2
(torsion/06: nonabelian). The (3,4) one-cusp quartic (t^3 − 3t, t^4 − 4t): N = 2 > 0 (torsion/06:
Nori applies, Z). No tested nonabelian curve has N > 0. Mutation: omitting the finite cusp cost on
the two-cusp quartic would give N = 6 > 0 and wrongly predict an abelian complement, so E_fin is
load-bearing; the infinity part is controlled by the exact genus identity at every run.

### 3.2 Uniform formula for deg p = 4, m' = 2

First block. Euclid on (d − 4, d) = 2·(s − 2, s), gcd(s − 2, s) = 1 (s odd): multiplicities
2·mu_j with sum mu_j = 2s − 3, sum mu_j^2 = s(s − 2); so the first block has sum m = 4s − 6,
sum m(m − 1) = 4s(s − 2) − 4s + 6. Second block (multiplicity 2, exactly one further Puiseux pair
because the two sheets of a core pair separate at an odd power x^{−e/4}, e odd): k_2 twos and
two ones, sum m(m − 1) = 2k_2, and no extra transversality blowups (verified on every run:
[6,4,2^{2+k_2},1,1] for s = 5, k_2 = 5, 6, 0; [10,4,4,2^{2+7},1,1] for s = 7; [14,4,4,4,2^{2+9},1,1]
for s = 9). Hence sum_inf m_i = 4s − 4 + 2k_2, and from 2·delta_inf = (2s − 1)(2s − 2) − 2·delta_fin:

    k_2 = 3s − 2 − delta_fin,        N = 2·delta_fin − 4s + 6 − E_fin.

With the separation exponent: k_2 = s + (e − 1)/2 (e = 1: lam != 10/3; e = 3: lam = 10/3;
e = −9: the generic member t^10 + t^9 + ...), so delta_fin = 2s − 2 − (e − 1)/2 and

    N = 3 − e − E_fin,    E_fin = sum over bad points of (sum of resolution multiplicities) >= 4 each.

Consequences. (i) Any member with at least one bad point and e >= 1 has N <= −2: the Nori
criterion never applies to W2's residual (which has delta_bad = beta >= 1 and, being "deepest",
e >= 1); on W2's three members with one A_{s−3} point (E_fin = s − 1, delta_fin = 2s − 2):
N = 3 − s. (ii) An all-nodal member has N = 3 − e: Nori applies iff e <= 1, i.e. for the
deepest-level all-nodal members (e = 1, N = 2) and for all shallow ones (e < 0); e.g. the generic
member has N = 12. (iii) In general N > 0 iff e <= 2 − E_fin; with one A_2 (E_fin = 4) this means
e <= −3 (sheet-pair separation at x^{3/4} or higher), with one A_4 (E_fin = 6) e <= −5.
Falsification check of the formula's direction: every nonabelian control above has N <= 0.
The general (m', r, s) case is left as the algorithm (the script takes any p, q).

### 3.3 The uniform statement for the s = 5 family (`family_equisingular.sage`, receipt [7])

Family: p = t^4 + 4t, q_lam as above, lam in C. Exact conditions under which the profile is
constant ("7 ordinary nodes at 7 distinct points, one A_2 at t = −1, no other bad point, infinity
sequence [6,4,2^7,1,1] with the same boundary flags at every step"):

    (a) infinity: the x^{−1/4} coefficient 40 − 12lam != 0 (lam != 10/3); tracing the generic
        resolution over Q(lam) records the nonvanishing of lam, lam − 10/3, lam^2 + 12lam/5 − 8,
        lam^3 + 6lam^2 − 20lam + 10/7 (over-approximation; direct runs at lam = 0, 1, −1, 2, 10,
        9731/5000 reproduce the sequence);
    (b) A_2 at t = −1: q'(−1) = 0 identically, q'''(−1) + 2q''(−1) != 0 (lam != 80/9; at 80/9 the
        point is A_4 with 6 nodes: direct run);
    (c) no other bad point: Res(q', t^2 − t + 1) = lam^2 − 10lam/3 + 100/9 != 0;
    (d) finite double points: Res_{t2}(P1, P2) has t1-degree 16 with leading coefficient
        −24(lam − 10/3); after removing (t1 + 1)^2 the off-diagonal part has degree 14, must be
        squarefree in t1 (no node collision, no triple point, no shared parameter:
        discriminant of degree 50 in lam, factors listed in the output) and nonzero at t1 = −1
        (no node through the cusp: (lam − 80/9)(lam^2 − 58lam/9 + 97/9)).

Exceptional set S: roots of lam − 10/3, lam − 80/9, lam^2 − 10lam/3 + 100/9, lam^2 − 58lam/9 + 97/9,
a quartic and a septic (17 points; real ones 3.0903..., 10/3, 4.1332..., 80/9, 24.70...), plus at
most 6 from the tracing over-approximation in (a): |S| <= 23. lam = 3, 1, 0, 2 are not in S.

Statement (conditional). For lam in C \ S the reduced projective curves C_lam u L_inf form an
equisingular family (constant local topological type at each of the 7 nodes, the A_2, and the
point at infinity, the latter by the constant embedded-resolution combinatorics of branch + line).
IMPORT (not in `docs/literature-statements.yaml`; flagged for the coordinator): an equisingular
family of reduced plane projective curves over a connected base is topologically locally trivial
as a family of pairs, hence the complements are homeomorphic and pi_1 is constant (classical:
Zariski/Teissier equisingularity theory; mu-constant families of plane curve germs are
topologically trivial, Le--Ramanujam; globalised by Thom's isotopy lemma). Then
pi_1(A^2 \ C_lam) = pi_1(A^2 \ C_3) = Z for all lam in C \ S, real or complex.
Evidence beyond the import: sirocco at lam = 1, 5, 0, 100, −7 (all Z, `pi1_family_spot.out`);
also Z at the exceptional members 10/3 and 80/9, and at W2's s = 7 (A_4 + 10 nodes, 13 factors)
and s = 9 (A_6 + 13 nodes, 16 factors) members (`pi1_s7_s9.out`).

## 4. SCOPE, CONSUMER, MUTATION CONTROLS, RESIDUAL, NON-CLAIMS

**SCOPE.** (A) closes ONE example: the lam = 3 member of W2's s = 5 residual family (W2's residual
item (R1)), at the level "certified braid factorization + exact presentation + hand-checkable
reduction", i.e. evidence/author level, not independent review. (B1) is an exact negative result on
an infinite class: the nodal Nori criterion fails for every deg p = 4, m' = 2, one-place-at-infinity
member with a bad point and sheet-pair separation at a non-positive power of x (N = 3 − e − E_fin
<= −2), in particular on all of W2's residual and on its s = 5, 7, 9 members (N = 3 − s).
(B2) covers a parameter family: all lam in C \ S (|S| <= 23, exact) of the s = 5 family, conditional
on the flagged equisingular-triviality import; without the import it is the finite list of
sirocco-computed members lam in {3, 1, 5, 0, 100, −7, 10/3, 80/9} plus W2's s = 7, s = 9 members.

**CONSUMER.** UNBLOCK_20260920_ABELIAN_COMPLEMENT_AUTOMORPHISM (INDEPENDENT-PASS-WITH-SCOPE):
pi_1(A^2 \ C) abelian for the COMPLETE nonproper set C => the Keller map is an automorphism (mu = 1).
Composition: if the complete irreducible nonproper divisor of a degree-mu > 1 Keller map were the
lam = 3 member (or any member covered by (B2)), its complement group would be Z, contradiction.
Alternative: C/267 with the A_2 local group, which surjects trivially since any meridian generates Z.
The result feeds the same consumer that W2's corridor certificates feed, and removes the need for a
corridor/tree system for these members.

**MUTATION CONTROLS.** (A): wrong conjugator direction (x·w in place of x·w^-1) gives a
non-equivalent presentation with abelianization Z^3, caught by the two-way homomorphism check;
dropping the cusp relation gives Z^2, dropping both fold relations Z^3, dropping one fold Z^2
(the load-bearing relations are exactly the cusp and the two folds); the mirror factorization
gives Z (invariance). (B): the cuspidal cubic (N = 0), the monomial (3,4) curve (N = 0) and the
(3,4) two-cusp quartic (N = −2) are nonabelian and all violate the inequality, as they must;
omitting the finite resolution cost on the two-cusp quartic (N = 6) would wrongly predict abelian;
the genus identity delta_inf + delta_fin = (d − 1)(d − 2)/2 is verified on every run; the
exceptional-set computation is checked by direct runs at lam = 10/3 (node escapes to infinity,
delta_fin = 7, sequence gains a 2) and lam = 80/9 (A_2 -> A_4, 6 nodes).

**RESIDUAL.** After this packet the surviving special-infinity residual (relative to W2 section 6)
is: (R1') none of W2's s = 5 family outside S, conditional on the import; unconditionally the
s = 5 members not individually computed; (R2)--(R5) of W2 unchanged (several bad points, p not
affinely equivalent to t^4 + 4t, the no-fold sub-stratum), except that the real-q restriction (R4)
disappears for the s = 5 family under (B2) (the deformation argument is over C). The Nori
inequality cannot be the uniform mechanism for any member with a bad point and e >= 1; as a
formula, the Nori-covered class among deg p = 4, m' = 2 members is exactly {e <= 2 − E_fin}, i.e.
the shallow members (separation above x^0), plus the deepest-level all-nodal members (e = 1).

**NON-CLAIMS.** No uniform-in-s theorem (s = 7, 9 are single computed members; the s >= 7
strata have their own parameters and exceptional sets, not computed). No proof of the
equisingular-triviality import; (B2) is conditional on it and on the correctness of the exceptional
set S (an over-approximation is harmless, an omission would not be). No independent implementation
of braid monodromy: both projections use sirocco through Sage; the exact checks (exponent sums,
local types, product at infinity versus Puiseux data, two projections) are consistency evidence, not
a certificate that the software's paths were followed correctly. Nori's cusp-weight form is not
imported. Nothing about m' >= 3, r >= 3, multibranch or several bad points, reducible nonproper
sets, or the completeness of W2's normal form for the s = 5 residual. No promotion, no JC2 closure.
