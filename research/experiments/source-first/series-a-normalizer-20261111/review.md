# Independent review: series A normalizer and the reduction to (I),(II)

2026-11-11. Proof audit of [`result.md`](result.md) as frozen at 11:25
(SHA256 `eda15cc77e5ac0f8abcb457ab9a428caf530e320ade77fb9ff40c4f541127602`,
read base `7dc359372`), with `check_model.py`, `verify_reduction.py`,
`system.sage`, `elim.sage`, `newton_check.sage`, `check.log`, `compute.log`.
All quotations and section numbers refer to that text. `result.md` was
revised at 12:13; the revision and the files it links (`literature-check.md`,
`scope-notes.md`, `higher-n/`) are not reviewed here. Every step was
re-derived by hand and with scripts written for this review (`review_*`); the
author's scripts were rerun only at the end and reproduce both logs.

```text
AUDIT KIND: proof
VERDICT: REPAIR. No invalid step. One missing line (S5), one missing lemma
  (S7.1, supplied with proof), two wrong statements about evidence (S7.2, S7.3),
  one factual slip without consequence (S2).
FIRST UNSUPPORTED INFERENCE: "deg beta = n = (R-1)/2" (Verdict item 2 and the
  end of section 5), needed to apply Proposition 6 to R = 3, 5, 7. True; proof in S5.
WHAT SURVIVES: every proposition. The conclusion about series A stays
  conditional on items 1-3 of S3, which no review has examined.
```

| Scope | Part of the packet | Verdict |
|---|---|---|
| S1 | sections 1-2, Proposition 1, reductions alpha2 = 0, alpha3 = 1 | PASS (row C1 taken as cited) |
| S2 | section 3, Proposition 2, Lemma 3 | PASS |
| S3 | section 4, fibre degrees (3,2), deg_r P, deg_r Q | PASS as a conditional derivation; the input (3,2) is unverified |
| S4 | section 5, Proposition 4 | PASS |
| S5 | section 6, Theorem 5 | REPAIR: one missing line |
| S6 | section 7, Proposition 6 | PASS |
| S7 | Verdict, BEFORE/AFTER, sections 9-10 | REPAIR: one lemma supplied, two statements to correct |

Notation of the packet: X = x^3 y - x, z = x^2 y, s = X^2 - z,
j0 = r v^4 + v^2 - 1, theta = r d/dr, t = 1/x, E the missing prime.
"Pole-count packet" is
`../../cross-library/orevkov-family-pole-count-20261110/`; its tree builder
is `family.py`, its rules 1-3 are the three items of its section 2.

## S1. Proposition 1 and the entry reductions: PASS

Script: `review_s1_s2.sage`.

- Ring. The generators become t^2 + w t^3, t + w t^2, 1 + w t, w. For
  wt x = 1, wt y = -2 the weight-n part of C[x,y] is x^n C[z] (n >= 0), and
  x^n g(z) is regular on E iff (z-1)^n divides g; for n = -m < 0 it is
  x^(-m) z^ceil(m/2) C[z], regular on E, equal to y^k C[z] (m = 2k) or
  x y^(k+1) C[z] (m = 2k+1). This is the packet's description. Brute force
  to total degree 16: the polynomials with v_E >= 0 and the monomials in the
  four generators both span dimension 113.
- Embedding. The kernel of C[u0..u3] -> C[x,y] is the ideal of the minors,
  prime of dimension 2, with empty singular locus; the matrix has no zero on
  it, and its rows have ratio x in the first chart and t in the second, which
  inverts the map chart by chart. So the glued surface is closed in C^4:
  affine and smooth.
- Bundle. The gluing has class x^-2 != 0 in H^1(P^1, O(-3)). Hence the
  completion is the plane blown up once, and the boundary section is
  (negative section) + 2 (fibre), of self-intersection 3 and ample: the
  conic through the centre, index 3.
- For all (alpha2, alpha3): dx^dy = -t dt^dw. So e = 2 follows from the
  valuation. "Residue degree one" is never used.
- alpha2 != 0 gives v(x) = -1, v(y) = 1. Row C1 points to
  `balanced-missing-prime-exclusion-20261007`, whose statement (T) is
  "v_E(X) = -M < 0 implies v_E(Y) != M" for every missing prime and every
  polynomial frame, e = 1 included, with a recorded review PASS. The citation
  says what is needed. I did not re-audit that proof.
- alpha2 = alpha3 = 0. The packet's direct argument is complete: P, Q are
  regular on the surface glued by w = x^3 y, the closure of y = 0 is a
  complete curve, so P(x,0), Q(x,0) are constant and J vanishes on y = 0.
  Row C2 (Theorem B of `unconditional-realization-20261021`: e > a - M) is
  also violated, since here e = 2 = a - M with (M,a) = (1,3); it is not needed.

Dependency note. The normal form needs only "one missing prime E with
v_E(x) = -1 in some polynomial frame": t is a uniformizer,
y = sum c_i t^i + w t^m with constants c_i, the Jacobian order m - 2 = e - 1
gives m = e + 1, and the terms with i <= 0 go away by y -> y - p(x).

## S2. Proposition 2 and Lemma 3: PASS

Script: `review_s1_s2.sage`. Closed forms found in this review:

    r = ((z-1)^2 - y)(xX - 1)^2,   v = x/(xX - 1),   x = v/j0,   y = j0^2((1 + r v^2)^2 - r),
    in the chart (t,w):  r = (w^2 - w t - 1)(w - t)^2,   v = 1/(w - t).

- (a) r has degree 16 and equals rho + 1 for the rho of `pencil_A.log`.
  (b) The round trip is the identity. (d) dx^dy = +j0 dr^dv.
- (c) y = (z-1)^2 - (r v^2) X^2 + 2 (r v) X - r and
  x y = X (z-1) - (r v^2) X + r v, so the rings are equal. On the image of
  the (r,v)-plane w - t = 1/v, so the image misses E' = {w = t}, and r, v are
  regular off E'. Hence Y minus E' is the (r,v)-plane.
- The fibre r = 0 of Y is G + 2E', G = {w^2 - w t - 1 = 0} plus the point
  (x,y) = (0,1), disjoint from E'. Every fibre r = c != 0 avoids E' and is
  the line with coordinate v; E meets it in the four roots of j0
  (discriminant -16 r (4r+1)^2).
- Lemma 3. A is graded for wt r = -2, wt v = 1 because its generators are
  homogeneous (the proof uses this silently). With the parameter u = w - t
  along E', r = u^2 (w u - 1) and v = 1/u, so v^k Phi_k(r v^2) is regular iff
  (tau+1)^k divides Phi_k(tau). A linear-algebra check with deg_r <= 4
  returns exactly f3(0) = f2(0) = 0, f3'(0) = f1(0). The conditions are also
  sufficient, which Theorem 5 uses.

Slip without consequence: {s = -1} is E' together with {z = 1}; only E' lies
outside the chart.

## S3. Section 4: PASS as a derivation, input unverified

Derived inside the packet, and checked:

- On Z(3,4), parametrized by x = eps^3, x^4 y = 1/(1 + theta eps^4) as in
  `pencil_A.py`: r = -theta^3 + ..., and v has a simple pole. theta^3 is the
  coordinate of that curve, so r is a coordinate on it: Z(3,4) is the section
  at infinity of the fibration, and deg_v P, deg_v Q are the pole orders of
  P, Q on it.
- At the line at infinity r^i v^j has leading form x^(12i-3j) y^(4i-j), and
  j <= 3 determines (i,j) from 4i - j. So nothing cancels and
  deg P = 4 max(4i - j). For R odd the top monomials are r^((3R-1)/2) and
  r^R, and deg_r P = (3R-1)/2, deg_r Q = R.

Taken from the pole-count packet (author-only):

1. exactly one missing prime;
2. v_E(x) = -1 in the frame (its rule 1);
3. pole orders (3,2) of (P,Q) on Z(3,4);
4. the degrees (8(3R-1), 16R) of series A, from its enumeration of Orevkov's
   integer solutions.

Items 1-3 are properties of a hypothetical realization. Item 3 is computed
by `family.py` from an assumed boundary tree at [0:1:0] (rule 2) and an
assumed distribution of the branches of P = c and Q = c (rule 3), by a linear
solve. That packet compares its rules with Orevkov's figures only for the
(600,90) member of series B. For series A no member, R = 3 included, was
compared with a source; the builder's internal checks (unimodularity,
degrees, canonical class, three determinants) are all there is. Orevkov's
paper is not in `literature/`; I did not check his formulas (15), (16) or
Fig. 6.

Consistency found in this review, which is not a derivation
(`review_tree_consistency.sage`). The Newton polygons that Proposition 4 and
Lemma 3 force, with vertices (0,0), (0,1), (1,3), (3n+1,0) for P and (0,0),
(1,2), (2n+1,0) for Q, give the builder's pole orders on every boundary
curve of its tree (15, 16, 17 curves for R = 3, 5, 7). The normal form also
has the branches that rule 3 assumes: 3 and 2 on the last toric curve, one
branch of Q = c on Z(1,2) and none of P = c, degrees 4(3n+1) and 4(2n+1)
on E. The normal form and the tree data describe the same object; neither
proves the other. I found no way to get (3,2) from items 1, 2, 4 alone.

## S4. Proposition 4: PASS

The v^4 coefficient is 2 A3' B2 - 3 A3 B2' = kappa r. With A3(0) = B2(0) = 0
the leading terms give deg A3 = deg B2 = 1 or (deg A3, deg B2) = (3k, 2k).
This equation alone does not exclude the second case:
A3 = r^3 + c r^2 + (c^2/6) r, B2 = r^2 + (2c/3) r gives kappa = -c^3/9.
So the Newton polygon step is needed. It is correct:

- For generic positive weights the leading vertices are nonzero, since P and
  Q are not constant, and are either linearly dependent or sum to (2,5); the
  latter forces heights 3 and 2, hence the top right vertices.
- Consecutive vertices of one chain are independent. If only P changed at
  some direction, two independent vertices of P would be parallel to one
  vertex of Q. If both change, from p = lambda q, p' = lambda' q' and
  p' - p = c (q' - q) follows lambda = lambda' = c, because q, q' are
  independent. So the ratio is 3/2 throughout, and the last vertices give
  2 deg_r P = 3 deg_r Q.
- Case A3 = a r, B2 = b r. A change of one chain alone needs a vertex
  (i, 2i) of P or (i, 3i) of Q with i >= 2, above the v-degree. A common
  change leads to proportional vertices with parallel edges. For j' = 1 these
  two conditions give i' = 1 or i' = 0, but a next vertex has i' >= 2. So
  j = j' = 0 and 2(i - 1) = 3(i' - 1). If no change occurs,
  deg_r P = deg_r Q = 1, then B1 = 0 and beta = 0, excluded by Theorem 5,
  whose forward direction does not use Proposition 4.

The packet words the last item differently (it lists (0,1) and "the direction
(1,0)" as the outcomes of j' = 1); the content agrees. Membership enters only
through A3(0) = B2(0) = 0, and no degree beyond the stated hypothesis.

Attack with artificial polynomials (`review_s4_artificial.sage`). The proof
uses of (K) only that r v^4 is the leading form of J for all positive
weights, so it proves the same statement for every right side supported in
i <= 1, j <= 4 that contains r v^4. I imposed only that, for deg_r P <= 4,
deg_r Q <= 3. This problem has solutions in both cases (3 nonemptiness
controls), and each of 34 consequences of the proposition holds on all of
them: for A3 = a r, B2 = b r the r-degrees are (1,1) or (4,3), the supports
lie under the two edges and both vertices on the r-axis occur; for
(deg A3, deg B2) = (3,2) all r^4 coefficients of P and r^3 coefficients of Q
vanish; no other degrees of A3, B2 occur. I could not build a counterexample
to the logic.

## S5. Theorem 5: REPAIR (one missing line)

Script: `review_s5_reduction.py`. With undetermined functions of r, the v^3
coefficient of (K) is a(1 - 3 theta)B1 + 2b(theta - 1)A2, with r-coefficient
-2a B1'(0) and constant term a B1(0) - 2b A2(0). In the coordinate
w = v + beta the coefficients of w^3, ..., w^0 of J - kappa j0(r, w - beta)
are the four equations of the packet, and those of w^0, w^2 are a b times the
defects dI, dII of (I), (II). So both directions hold. The two linear
equations are solvable because beta(0) = 0 and then A2~(0) = 0. On 12 random
integer triples (deg beta = 1..4) the pair rebuilt in the v-chart has
J - kappa j0 = a b (dI + dII (v + beta)^2), A3 = a r, B2 = b r,
A2(0) = B1(0) = 0 and A1(0) = a U(0); (II) at r = 0 gives U(0) = 1, so
Lemma 3 holds and membership in A is automatic. Degrees: deg U + deg V =
4 deg beta + 1 by (I), and in (II) the largest of deg U, deg V + 1,
2 deg beta + 1 must occur twice. beta = 0 is impossible. (III) follows.

Defect. Proposition 4 defines n by deg_r Q = 2n + 1; Theorem 5 uses n for
deg beta; the packet writes "deg beta = n = (R-1)/2" without argument.
Proposition 6 excludes deg beta <= 3. For R = 7 this needs deg beta <= 3,
while deg B1 <= deg_r Q only gives deg beta <= 6.

Repair: deg_r Q = 2 deg beta + 1 for every solution of (I), (II). Let
m = deg beta >= 1 and let c, u, w0 be the leading coefficients of beta, U, V.
Then B2 = b r, deg B1 = m + 1, and B0 = C0 + b r beta^2 with C0' = -b V has
r^(2m+1)-coefficient b (c^2 - w0/(2m+1)). If it vanished, (I) would give
u = -c^2/(2m+1), and the leading term of (II),
(4m+1) u + 3 w0 + 6 c^2 = 0, would give (3m+2)(m+1) = 0 (script, part 3).
So deg B0 = 2m + 1, and with deg_r Q = R from section 4, m = (R-1)/2.

Minor: the hypothesis A2(0) = 0 follows from B1(0) = 0.

## S6. Proposition 6: PASS

Set up from the statement of (I), (II), not from the author's scripts.

- `review_s6_system.sage`, Singular `std` over Q, full form and a form with
  V eliminated by (II): unit ideal for n = 1, 2, 3. The ansatz
  deg beta <= n, deg U <= 2n+1, deg V <= 2n contains every solution with
  deg beta <= n. Controls: without the constant term of j0 the system has
  the solution (U,V,beta) = (1,0,0) and is reported consistent; so is a
  system with a planted random solution.
- `review_s6_maple.mpl`, Maple's exact F4 (`method=maplef4`): unit ideal for
  n = 1, 2, 3.
- n = 1 by elimination: u1 = u2 = -3, u3 = -(3 beta_1^2 + 36)/5, and the
  coefficients of r^4, r^5, r^6 then require beta_1^2 = 87/4, beta_1^2 = 48,
  beta_1^4 = 54. The packet's u4 = 9(4 beta_1^2 - 87)/35 and
  u5 = 2(11 beta_1^2 - 276)/7 are the series coefficients without u4 = 0
  imposed; they are reproduced and have no common zero.
- Directly from (K), without sections 5-6 (`review_s6_direct.sage`): all A_i
  of degree <= 4, all B_j of degree <= 3, the conditions of Lemma 3, kappa
  invertible, no normalization: unit ideal. This covers n = 1, the case
  deg_r = (1,1), and the proportional case with deg_r (P,Q) = (3,2).
  Control with j0 replaced by r v^4 + v^2: consistent.

The range of the elimination form is right: if u_k = 0 for
2n+2 <= k <= 4n+2, every product in the recursion for k >= 4n+3 has a factor
of index above 2n+1.

Remarks. `newton_check.sage` sets the top coefficients of A0 and B0 to 1,
which presupposes deg A0 = 4, deg B0 = 3; it is not "the conditions of
Lemma 3 only". The run above has no such normalization. The direct equation
for deg_r (P,Q) <= (6,4), (7,5), (10,7) did not finish in 115 s; no result.

Beyond the packet, and not a result (`review_n4_n5_modular.mpl`,
`review_n4_modstd.sage`): modular engines return the unit ideal for n = 4
(Maple FGb, Singular modStd) and n = 5 (Maple FGb) in seconds; the exact
engines (Singular std, slimgb; Maple F4) did not finish n = 4 in 110 s.
Modular evidence does not decide characteristic zero.

## S7. Verdict, BEFORE/AFTER, limits, archive search: REPAIR

What is excluded, and on what condition.

- Unconditional: A = C[y, xy, x^2 y, x^3 y - x] contains no pair (P,Q) with
  constant nonzero Jacobian such that P has degree 3 and Q degree 2 in v,
  2 deg_r P != 3 deg_r Q and deg_r Q <= 7. For deg_r P <= 4, deg_r Q <= 3
  the condition 2 deg_r P != 3 deg_r Q can be dropped. The first bullet of
  section 9 says this correctly.
- Conditional: Keller pairs "with the boundary data of series A" for
  R = 3, 5, 7 are excluded provided a realization of those data has
  properties 1-3 of S3. These rest on the author-only tree builder alone,
  and this review does not upgrade them. Against library row B7, R = 3 and
  R = 5 are already excluded by degree, so R = 7 is the only case the packet
  could add; its literature check was pending and is not done here.

Repairs.

1. Verdict item 2, "exists if and only if". The "if" direction needs that a
   pair built from a solution has A as its full normalization, so that E is
   its only missing prime. The packet does not prove this. It is true:

   **Lemma F.** Let (P,Q) be as in Theorem 5 with (K) and n = deg beta >= 1.
   Then A is integral over C[P,Q]. Since A is normal (S1) with fraction
   field C(x,y), it is the full normalization of C[P,Q].

   *Proof.* By the degrees in Theorem 5 every monomial r^i v^j of P has
   i + n j <= 3n+1 and every one of Q has i + n j <= 2n+1; r^(2n+1) occurs in
   Q (S5). Write the terms on these two lines as r^(3n+1) p(th) and
   r^(2n+1) q(th), th = v/r^n. The part of (K) of weight 4n+1 for
   wt(r,v) = (1,n) is (3n+1) p q' - (2n+1) p' q = kappa th^4, and q(0) != 0,
   so p, q are coprime. The integral closure of C[P,Q] is the
   intersection of the valuation rings of C(r,v) that contain it. So let nu
   be a valuation with nu(P) >= 0, nu(Q) >= 0, and put al = nu(r), ga = nu(v).
   (i) al >= 0. Assume al < 0. If ga > n al, every monomial of Q other than
   r^(2n+1) has value above (2n+1) al, so nu(Q) < 0. If ga < n al, r v^2 has
   value al + 2 ga, the monomials r^i v (1 <= i <= n+1) exceed it by
   (i-1) al - ga > (i-1-n) al >= 0 and the r^i (i <= 2n+1) by more than
   (i-1-2n) al >= 0, so nu(Q) < 0. If ga = n al, then nu(th) = 0, the
   terms off the two lines have values above (2n+1) al and (3n+1) al, and
   from 1 = g p + h q one of nu(p(th)), nu(q(th)) is 0; so nu(Q) = (2n+1) al
   or nu(P) = (3n+1) al, both negative.
   (ii) Let al >= 0; for ga >= 0 nothing is left to prove, so let ga < 0.
   If al + 2 ga < 0, the monomial r v^2 alone has the least value in Q
   (B1(0) = 0, so every other monomial is r^i v with i >= 1 or r^i),
   so nu(Q) < 0. Hence nu(r v^2) >= 0 and
   nu(r v) > 0. Since A2(0) = 0 and A1(0) = a, the polynomial
   P - a (r v^3 + v) = A2 v^2 + (A1 - a) v + A0 has value >= 0, and so has
   r v^3 + v.
   So r, r v, r v^2, r v^3 + v have nu >= 0 for every such nu, which is
   integrality. QED

   Lemma F is new in this review. One fresh checker, given only the
   statement and this proof, re-derived every step and found no gap; no
   other review of it exists. The proof does not use the Jacobian beyond the
   coprimality of p and q.
   Spot check on explicit pairs without constant Jacobian
   (`review_finiteness.sage`): for three pairs with the hypotheses (n = 1, 1,
   2) the four generators have monic minimal polynomials of degree 9, 9, 15
   over C(P,Q); three specific pairs that violate one hypothesis each are not
   integral (the hypotheses are sufficient, not necessary). With Lemma F the "if and only if" of Verdict item 2 holds for
   the data "one missing prime with the valuation of section 1, fibre
   degrees (3,2), degrees (8(3R-1), 16R)".
2. Section 9, first bullet: "validated there only through Orevkov's
   determinant relations for R != 3". For series A this holds for every R,
   R = 3 included (S3).
3. Section 10. `grep -rIl -i -E 'danilov|gizatullin'` from the repository
   root hits five files outside this folder, not one. Two concern rulings of
   the normalizer: `research/coord-20260922/bb1-r8c-bezout-size-dup/proof.md`
   (A^1-fibration arguments on Y; it leaves open the case of trivial
   Makar-Limanov invariant, "Gizatullin", and this surface is such a case) and
   `research/coord-20260922/bp1-normalizer-ruling-pilot/` with
   `docs/full-normalization-ruling.md` (a linear source coordinate extends to
   Y -> P^1 with the plane over the affine line; x: Y -> P^1 is an instance).
   So "no earlier packet uses the A^1-bundle structure of the normalizer" is
   too strong. The explicit ring, the chart (r,v) and the system (I), (II)
   are not in those files.

Not audited: section 8 except the mixed volume 6n + 3 (correct); the remark
that (III) alone has polynomial solutions; the timing remark on n = 4; the
proof of row C1; Orevkov's paper.

## Unnecessary dependencies

Row C2; e = 2 and residue degree one as hypotheses; A2(0) = 0 in Theorem 5;
B1(0) = 0 in Proposition 4; Pic Y, the canonical class and the translation,
announced as "used below" and not used in sections 3-7.

## What would close the open items

A derivation of items 1-3 of S3 for series A from a source or from general
theory; an exact, non-modular computation or certificate for n >= 4; a proof
that (I), (II) has no solution for every n.

## Files of this review

| Script | Content |
|---|---|
| `review_s1_s2.sage` | ring, embedding, chart (r,v), Lemma 3, Z(3,4) |
| `review_tree_consistency.sage` | polygon pole orders and branches against the tree builder |
| `review_s4_artificial.sage` | Proposition 4 with artificial right sides |
| `review_s5_reduction.py` | Theorem 5, both directions, degrees |
| `review_s6_system.sage`, `review_s6_maple.mpl` | (I), (II) for n = 1, 2, 3, two exact engines, controls |
| `review_s6_direct.sage` | (K) directly, deg_r (P,Q) up to (4,3), control |
| `review_finiteness.sage` | Lemma F on explicit pairs, controls |
| `review_n4_n5_modular.mpl`, `review_n4_modstd.sage` | modular observation for n = 4, 5 |

Each script has a log of the same name, except that the two modular scripts
share `review_n4_n5_modular.log`. All completed runs are exact over Q unless
marked modular and took under 10 s each (`review_finiteness.sage` about
40 s); the runs that did not finish are named in S6 and are not results.
