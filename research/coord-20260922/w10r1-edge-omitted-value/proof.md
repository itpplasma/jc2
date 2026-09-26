# Edge M = mu/2: omitted values, the R5(ii) edge subtraction, and the lower bound as chi(V) <= 0

| Card | |
|---|---|
| Claim | (O) At the edge M = mu/2 every multibranch point of S_F is an OMITTED value (b=2, n=Delta=0), and one exists by R1_NODE_FREE_EXCLUSION, so every surviving edge datum is a non-surjective Keller map. (S) Of the 177 R5(ii) survivors exactly 3 sit at the edge: (2,2,3,1,3,4,3,6), (1,5,4,1,3,4,6,12), (3,3,4,2,3,5,5,10); a 4th edge tuple (1,13,6,2,3,5,15,30) lies outside w9r2's window g<=8. Edge <=> abs(x)((r-2)(s-2)-4) = -2 <=> (r,s,abs(x)) in {(3,4,1),(3,5,2)}. The two (3,4) tuples are EXCLUDED by the r=3 census, and for them that census needs NO T123/09 input (mu is given). (R) At the edge, Sigma <=> sum_cusps n_z = (c-1)d+1 <=> chi(V)=1; the missing lower bound <=> sum_cusps n_z <= (c-1)d <=> chi(V) <= 0. One cusp: Sigma forces #F^-1(cusp) = 1, the bound says the cusp is omitted too. |
| Status | (O), (R): AUTHOR-PROOF. (S) enumeration: EXACT-COMPUTATION-SCOPED (two code paths agree, edge_subtract.log). (S) exclusion of the (3,4) tuples: AUTHOR-PROOF on inherited ECS scans (r1-edge-polynomial, gluing-two-branch s.5; unreviewed). Uniform edge lower bound: OPEN (not proved, not refuted). |
| Base | ec756504418cc360be55d09f0b8af9a7978213618. Writes only this directory. edge_subtract.py sha256 b83443e10f6a6d5a..., runs < 1 s, exit 0. |
| Depends on | Sigma, EDGE, LM (gluing-two-branch, AP); R1_NODE_FREE_EXCLUSION (registry l.117, IPWS); r1-edge-polynomial census s.2-4 (AP+ECS); B_4 scan (ECS); w9r2 survivor list and E2/RH/B3/lens/Lemma C (AP/COND, inherited); adapter AD1 (s.2): the cell's coprime type (r,s) is the degree type of the polynomial curve C = S_F. |
| Control Danielewski | A^2 -> Y_(l+1) omits one point over a smooth target germ, so (O)'s local picture is realized; it fails at Sigma step (a) chi(C^2 minus S_F) = 1 - chi(S_F) (target not A^2), s.3 line (R1). |
| Control B_4 edge covers | pass (O), LM, EDGE; give sum_cusps n_z = (c-1)d exactly (chi(V)=0): they satisfy the bound and fail Sigma by one, s.3 line (R2). L5 at mu=6 likewise. |
| Control C*xC | sum Delta = d - chi(V) with chi(V)=0; S_F smooth, so (O) never starts (no multibranch point), s.1 line 1. |
| Control C3 | no plane curve S_F, no census, no (R): fails at s.2 (plane-curve genus formula) and s.3 (stratified count over a curve in a plane). |
| Control RK G1 | source not A^2: chi(V) != 1, so it lives on the bound side of (R); fails at s.3 line (R1) (chi(source)=1). |
| Controls Briancon / Henon | Briancon: no mate, no S_F, fails at s.1 line 1. Henon: mu=1, S_F empty, vacuous. |
| First gap | The uniform bound sum_cusps n_z <= (c-1)d for edge rho on polynomial curves (s.3 (R)). Step-1 residue: (3,5) at mu=10 on L4, L5, L7 (L5 at mu=10 is ALSO unscanned: m_L5.txt timed out, contrary to r1's "L4 and L7"), and mu=30 on all five nonabelian (3,5) curves. |

## 1. The omitted-value observation (AUTHOR-PROOF)

Notation of gluing-two-branch s.1: pi: Y -> C^2 finite normalizer (Y may be singular; only
normality and Theorem A are used), Z = Y minus C^2, S_F = pi(Z) irreducible with Gtilde = A^1,
d = mu - M, Delta_z = mu - n_z - b_z M >= 0, n_z = #F^-1(z).
At M = mu/2: for b_z >= 2, 0 <= Delta_z = mu/2 (2 - b_z) - n_z forces b_z = 2, n_z = Delta_z = 0.
n_z = 0 means z is not in F(C^2). By R1_NODE_FREE_EXCLUSION (l.117; its boundary does not need
smooth Y, w9r2 s.3) a complete irreducible A1-normalized C with only unibranch finite points is
excluded, so k := #{multibranch z} >= 1 and F omits k >= 1 points. Omitted values lie only there:
at a cusp n_z may vanish too (see (R), one-cusp case). Verified: the observation holds as stated.

## 2. Step 1: the subtraction (EXACT-COMPUTATION-SCOPED + AUTHOR-PROOF)

(2.1) Edge criterion. E2 mu = rs abs(x)/A and RH abs(x)(r+s) = eA+1 give
A(mu - 2e) = abs(x)((r-2)(s-2)-4) + 2. With M = e (hM=1, f=1) the edge M = mu/2 is
abs(x)((r-2)(s-2)-4) = -2. For 2 <= r < s coprime: r = 2 gives -4 abs(x) (never -2, and r=2 is
already dead by mu >= 2e); r >= 3 needs (r-2)(s-2) < 4, i.e. (3,4) with abs(x) = 1 and (3,5)
with abs(x) = 2. All other 174 survivors have mu > 2e: they are NOT edge data and (O) does not apply.
(2.2) Tuples. Path 1 re-executes w9r2's check_lens_match.py and filters fin by mu = 2e. Path 2
solves (2.1) in closed form, then applies A | r or s, D = (gA-1)/abs(x), B3, oriented lens
e = abs(x) mod g and Lemma C, with no window on g. They agree on the window:
(2,2,3,1,3,4,3,6), (1,5,4,1,3,4,6,12), (3,3,4,2,3,5,5,10). Path 2 also finds
(1,13,6,2,3,5,15,30) (g = 13 > 8): w9r2's window is not complete at the edge.
(2.3) AD1 (adapter, stated). The cell's C is complete, irreducible, A1-normalized, one place at
infinity with torus link T(r,s), gcd(r,s)=1. For a one-place polynomial curve with reduced degree
pair (a,b) the link at infinity is T(a,b) when gcd(a,b)=1 and an iterated torus knot with >= 2
pairs otherwise; so after a target automorphism C = (x(t),y(t)) with deg = (r,s). This is the
input format of r1-edge-polynomial s.2. Not re-reviewed here; flagged for the reviewer.
(2.4) (3,4) at mu = 6 and 12: EXCLUDED. Hypothesis check against singular Y:
- Sigma uses normality of Y and Theorem A only (gluing-two-branch card); a cyclic quotient point
  on M does not enter. EDGE(a) gives b_z = 2 at every multibranch point, replacing 09's capacity.
- The census (3 classes C1-C3 with a b=2 point and a cusp; the rest die by NODE_FREE or EDGE(b),
  since d - 1 = 2 resp. 5 > 0 needs a cusp) is plane-curve geometry of S_F: Y-independent.
- C3 and the abelian case: pi_1 = Z makes rho cyclic, the meridian a mu-cycle, d = 0 != 3, 6.
- C2: no nonabelian transitive image of index <= 12 (c2_lowindex.g, m_C2.txt).
- C1 (B_4): the edge meridian is one e-cycle plus d fixed points (hM=1, f=1, m = e). Index 6:
  no edge action; index 12: cover 3 (6-cycle) has sum Delta = d = 6, not d-1 = 5 (sigma_check.py).
- 09's mu list {4,6,12} is NOT used: mu is fixed by the tuple. So for these two tuples the
  exclusion is unconditional on T123/09 (it still inherits w9r1/w9r2's conditional cell inputs
  only through the tuple itself, and the scans are ECS, unreviewed). The w9r2 forecast for
  (2,2,3,1,3,4,3,6) (z* = pi(z_s) a nonabelian cusp) is moot.
(2.5) (3,5) at mu = 10 (and 30): not excluded. Abelian classes L1,L2,L3,L6 die (d = 5 > 0).
L8, L9: no edge-type image of index 10 (m_L8.txt, m_L9.txt, idx <= 10 completed). L4, L5, L7:
the idx <= 10 runs timed out (m_L4/L5/L7.txt read "exit 124"; m6_* are idx <= 6 only). Edge type
at mu = 10 is a 5-cycle plus 5 fixed points. At mu = 30 (outside window) all five curves are open.

## 3. Step 2: the edge lower bound as an Euler-characteristic bound (AUTHOR-PROOF; bound OPEN)

Let rho be any transitive edge datum on a polynomial curve S_F (Gtilde = A^1, k >= 1 multibranch
points, all b = 2, n = 0 by s.1, c cusps), Y its normal cover, V = Y minus Z the part lying in the
source (for a Keller pair V = C^2). Over C^2 minus S_F the fibre of V has mu points; over the
smooth part of S_F it has d points (A is closed there: at smooth points of S_F the Y-germ at Z is
cyclic and pi^-1(S_F) is Z only, gluing s.1), so V over S_F^reg is finite etale of degree d; over
a singular z it has n_z points. With chi(S_F) = 1 - k:
  chi(V) = mu chi(C^2 - S_F) + d chi(S_F^reg) + sum_z n_z
         = mu k + d(1 - 2k - c) + sum_cusps n_z = d(1 - c) + sum_cusps n_z.            (3.1)
At a cusp Delta_z = mu - n_z - M = d - n_z, so sum_cusps Delta_z = d - chi(V) (general Sigma).
(R1) Sigma (chi(V) = chi(C^2) = 1)  <=>  sum_cusps n_z = (c-1)d + 1.
     The target plane enters exactly in the first term: chi(C^2 - S_F) = chi(C^2) - chi(S_F) = k.
(R2) Edge lower bound sum_cusps Delta_z >= d  <=>  chi(V) <= 0  <=>  sum_cusps n_z <= (c-1)d.
Consequences. n_z <= d at each cusp (an F-point over z is a sheet fixed by the whole local group,
in particular by a local meridian, which fixes exactly d sheets). c = 0 gives chi(V) = d >= 2:
this is EDGE(b). c = 1: Sigma says the cusp has EXACTLY ONE F-preimage; the bound says the cusp is
omitted as well. So the one-cusp edge is: "F omits every node of S_F and hits the cusp once".
Controls on (3.1): B_4 covers 1-3 (c = 2): sum n_z = d, chi(V) = 0. L5 at mu = 6 (c = 2, d = 3):
n = 1 + 2 = 3 = d, chi(V) = 0. Both sit exactly on the bound, i.e. fail (R1) by one.
Danielewski: phi: A^2 -> Y_(l+1) omits one point, but chi(Y_(l+1)) = 2 (fibration by y: C over
y != 0, two lines x = 0, 1 over y = 0), so the first term of (3.1) changes and (R1) does not
hold in its plane form; the local omitted-point germ is realized, as the task predicts.
The fold W = (z^3 + wz, w) (not an edge: meridian a transposition, M = 2 > 3/2) shows why group
data alone cannot give (R2): there Y = C^2, Z = {3z^2 + w = 0} is a smooth A^1 (Theorem-A shaped),
and V = Y - Z has chi(V) = 0 while the cover space Y is the plane. The Keller datum differs only
in that V, not Y, must be the plane. So a proof of (R2) must use a global property of V = C^2
beyond chi(V) = 1 (which is (R1) itself): pi_1(V) = 1, H_2(V) = 0, kappa-bar(V) = -infinity, or the
nowhere-vanishing Keller 2-form (K_Y = pi^*K + sum (m_i - 1) Z_i). Which of these is decisive is
not settled here. Not attempted as a local germ argument (Danielewski blocks that).

## 4. Literature (Zotero ~/Zotero/zotero.sqlite, read-only, immutable mode)

The library holds 8884 items, essentially plasma physics. Title and author queries (Keller,
Jacobian, surjectiv, omitted, nonproper, etale; authors Chau, Jelonek, Borisov, Kaliman, Orevkov,
Lin, Zaidenberg, Danielewski, Domrina, Abhyankar, Moh, van den Essen) returned no JC item.
- Chau (image / surjectivity of Keller maps): NOT FOUND in Zotero.
- Jelonek (nonproper set; 2022 note "smooth nonproperness set implies surjectivity"): NOT FOUND in
  Zotero. The repo records Jelonek 2022 Thm 1.1-1.2 as read (docs/literature.md l.483); not
  re-checked by me. It is consistent with (O): a non-surjective edge map has singular S_F.
- BGV Remark 25.5: NOT FOUND in Zotero; the repo's reading is in danielewski-general (reviewed
  by Luna for the construction scope only).
No citation above is used as a proof step.

## 5. Novelty, non-claims, first gap, next step

Atlas/registry: Sigma, EDGE, LM, the census and the B_4 / L5 scans are reused unchanged. New here:
the closed-form edge criterion (2.1) for R5(ii) with its 4-tuple list (including the out-of-window
mu = 30 tuple), the observation that the (3,4) census needs no 09 input when mu is fixed, the L5
at mu = 10 gap in r1's bookkeeping, and the reformulation (3.1)/(R1)/(R2) of the edge gap as
chi(V) <= 0 with the one-cusp form. Non-claims: no uniform edge exclusion; no (3,5) exclusion.
FIRST GAP: prove sum_cusps n_z <= (c-1)d for every edge rho on a polynomial curve, i.e.
chi(V) <= 0, using a global plane property of V (s.3 last paragraph).
NEXT STEP (cheapest decisive): (a) one-cusp case c = 1 on (3,5)-type curves with one cusp: decide
whether "exactly one F-point over the cusp" contradicts pi_1(V) = 1 via the retained curve A
(its places E lie over the nodes with all d sheets); (b) targeted GQuotients scans of L4, L5, L7
into transitive groups of degree 10 containing a (5-cycle, 5 fixed) meridian, replacing the
timed-out LowIndexSubgroups run (idx <= 10), under timeout 120.
