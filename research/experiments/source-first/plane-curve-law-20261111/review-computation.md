# Computation review: one level curve and a mixed-sign missing prime

Independent hostile review, computation lens. Base 51d06110a plus the
untracked packet. No author script was imported; every polynomial was rebuilt
from the stated formulas, with python-flint, PARI/gp and Singular instead of
Sage, at primes 1000003, 2147483647, 1002121, 1005481, 32003 and in
characteristic 0. Every run took under 25 s and well under 1 GiB.

## Verdict: REPAIR

Every number in the packet reproduces exactly. Two statements must change.

1. **The controls do not carry every single-curve Keller datum (P2 and the
   headline).** Row A2, the reviewed target-infinity gap, holds for a Keller
   counterexample in *every* polynomial source frame. Its source says so
   ("In ANY polynomial source frame (x,y)", target-infinity-source-gap
   section 0), and the frame-independence also follows because F∘σ is again a
   counterexample for every automorphism σ. A2 reads only the curve: the
   pole order m_p = max(-v_p(x), -v_p(y)) of the frame coordinates at each
   target-infinity place p of C, and the pole order e_p of T there. The
   flagship meets A2 only in the shear frame X = x+y^2. In the frame (x,y)
   where it was built, the same curve gives m_W = 7 < 2e_W+2 = 10 and
   d = 24 < 2mu+5 = 29. So the law "A2 in every polynomial frame" reads one
   level curve and excludes the flagship. The shear X = x+y^2 adds avoidable
   pole data (m_W from 7 to 14, d from 24 to 45). The project rules say such
   data should be minimized, not added.

   No member of the controls survives frame-universal A2 together with
   mu >= 5 (rows B2-B3, readable on C as the degree of T|C):

   | control | mu | frame (x,y): m_W vs 2e_W+2 | d vs 2mu+5 |
   |---|---|---|---|
   | Family II, m0 = 1 | 3 (fails B2) | 4 vs 4 | 15 vs 11 |
   | Family II, m0 = 2 (flagship) | 12 | **7 vs 10** | **24 vs 29** |
   | Family II, m0 = 3 | 21 | **10 vs 16** | **33 vs 47** |
   | Family I (3,3,3) | 6 | **3 vs 6** | **15 vs 17** |
   | Family I (4,4,4) | 12 | **4 vs 8** | **24 vs 29** |
   | Family I (4,3,3), (5,3,3) | 9, 12 | **13 vs 20**, **17 vs 26** | **20 vs 23**, **25 vs 29** |
   | x + x^k y | k-1 | **k vs 2k** | **k+1 vs 2k+3** |

   For general m0, Family II has m_W = 3m0+1 and 2e_W+2 = 6m0-2 in the frame
   (x,y). These differ exactly when m0 >= 2, which is also when mu >= 5.

   Repair. Restrict Proposition 2 and the verdict to laws whose hypotheses are
   read in one fixed frame, with A2 imposed only in that frame. The control
   does refute "(8) follows from curve data in one fixed frame". It does not
   refute a curve law that uses A2 in all frames or minimizes over frames.
   PLAN section 6, step 3, stops on "an exact construction compatible with
   all reviewed restrictions". That condition is not met, because the
   construction frame violates A2. "Decisive refutation of a serious bridge"
   therefore holds only for the fixed-frame form of GM-03. A full refutation
   needs a control whose minimal frame already satisfies m_W >= 2e_W+2 with
   mu >= 5.

2. **The pair has four missing primes, not one (F2-fibre wording).** With
   u = (x^3-1)^m0 y + 1 and s = xu, the flagship pair factors as
   h1 = s^3 - u^3 and T1 = F(s,u) = u^(3m0-2) R(s/u). Here F is a binary
   form, the Jacobian of (s^3-u^3, F) is 3u^(3m0-1), and C[s,u] is the full
   normalization. The image of C^2 meets the lines {u = 0} and
   {s = zeta^k u} (zeta^3 = 1) only in points. So the pair has four affine
   missing primes:
   - E = {u = 0}, with image 27H^4 + 64T^3 = 0 for m0 = 2;
   - E'_k = {s = zeta^k u}, k = 0,1,2, each mapping onto the line {h = 0}.
     The images and the missing lines were computed (Singular elimination).
     The following values were derived by hand on C[s,u]. Along E'_k,
     h = s^3 - u^3 vanishes to order 1, so e = 1, and J = 3h^m0 gives
     v(J) = m0. The restriction T = F(zeta^k u, u) = R(zeta^k) u^(3m0-2) has degree
     3m0-2 in u, so f = 3m0-2. From x = s/u and
     y = (u-1)u^(3m0)/(s^3-u^3)^m0 one gets v(x - zeta^k) = 1 and
     v(y) = -m0, so each E'_k is mixed in the frame (x - zeta^k, y).

   A generic member C_t meets only E. Repair: write "exactly one missing
   prime meets the generic member". Name the E'_k in the located term, since
   the controls pay there as well as through the Jacobian zeros.

## Per-claim results

| claim | verdict | what was reproduced |
|---|---|---|
| L1 | PASS | 60 random exact instances of J(y^c G, yRPi) = -y^c G L (k <= 3 roots, c <= 5, a_i <= 6); a sign-flipped formula is rejected. |
| F2-construction | PASS | R obtained by linear algebra, not by the recursion. It is the unique solution of 3R'(x^3-1) - 3(3m0-2)x^2 R = -3. Degree 3m0-3 has no solution (negative control); degree 3m0-2 has one (positive control), and it equals the recursion. R(zeta) = 1/((3m0-2)zeta^2) holds for m0 = 1..7. J(h0,T0) = 3h0, J(h1,T1) = 3h1^m0 and J(h2,T2) = 3h2^m0 hold exactly over Q for m0 = 1..4 and mod 1000003 for m0 = 5..7 (the author checked m0 <= 5). Perturbing R breaks the identity. |
| F2-fibre | REPAIR (wording, item 2) | All six places were parametrized explicitly from the Fermat model and checked at two primes, for m0 = 1, 2, 3 (the author's limit was m0 = 2). Each table value agrees, in both frames: genus 1 (from deg div omega = 0), r = 6, mu = 3(3m0-2), B = 9m0, E: (M,a,e) = (1,3m0,3m0), W: e_W = 3m0-2, m_W = 2(3m0+1) in (X,Y). Also checked: dT = -phi(t) omega as a series identity, Hurwitz, sum m_p = d, adjunction, and the Keller conductor rule at every place. Independently, Singular gives a delta of 945 at [1:0:0] for the degree-45 curve, in characteristic 0 and mod 32003 at t = 2 and 5, with genus p_a - 945 = 1 and Theta = 1884 = d(d-3)+mu-B. The positive control (the line Q = P+2 of an automorphism) gives delta 3 as expected. |
| F1 | PASS | All 10 triples (c,n,m), including the six shear depths, at prime 1002121, and (3,3,3) also at 1005481. Reproduced: d, g, r, mu, B, the E_inf profile (1,m,n), the E_zeta valuations (v(x-zeta), v(y)) = (c, -1) with e = c-1 = a-M, and the W counts, e_W and m_W, matching the author's tables and logs. Delta_inf for (3,3) in the frame (x,y) is 90. |
| P2 | REPAIR (item 1) | Theta and the reduced form of (8), B - mu = 2g-2+r = 6, are confirmed. In addition, T|C_t has a polynomial representative of degree 22 <= 24 in (x,y) and 41 <= 45 in (X,Y), so the datum "deg T <= d" also holds on the curve. Row A2 fails in the frame (x,y), as shown above. |
| L3 | PASS | Elementary. Checked: T is constant on both components of h1 = 0 (it equals R(zeta) on x = zeta and 0 on u = 0). Lemma 3(c) cannot apply to the E'_k, because h is constant on them. The seed has y_old = u^(3m0+1)/t^m0, hence (1, 3m0+1, 3m0) with e = a-M. |
| S5 | PASS | J = (k-1)h^(k-1) for k = 3..8. The identity (h_x - 1)^k = (ky)^k h_y^(k-1) certifies that (h_x, h_y) is the unit ideal. Places for k = 3..6: g = 0, r = 2, E = (1, k-1, k-1), W with e_W = k-1. The unlogged search of section 5 is reproduced for h = x + x^k y^c, c = 2..6, k = 2..7, deg T <= 10: no nontrivial T exists when the genus is >= 1. A kernel computed mod p bounds the kernel over Q, so this is exact. Positive control: c = 1 finds T = (1+x^(k-1)y)^(k-1). |
| OPEN1 | PASS | Correctly stated as open. The E'_k are mixed with f > 1, but they are not sharp and J vanishes on them, so OPEN1 is unaffected. |

## Further observation

Family II is the pullback of the homogeneous map (s^3 - u^3, F(s,u)), whose
Jacobian is 3u^(3m0-1), along the affine modification (x,y) -> (xu, u).
Hence C_t is the Fermat cubic s^3 - u^3 = t minus the six points with u = 0
or u = infinity, for every m0 and every t != 0. This proves the fibre data
for all m0 directly. The Limits remark that the genus-one families are not
weighted-homogeneous is true only in source coordinates.

## Not checked

- Row A2's third clause and identity (7)/L_local, which the author also left
  out.
- The 553-seed search.
- Whether some other frame-universal curve law, beyond A2 and mu >= 5, also
  excludes the controls.

## Files

| file | content |
|---|---|
| review_computation_jac.py / .log | Lemma 1, R by linear algebra, Jacobians for m0 = 1..7, the homogeneous factorization, Family I and S5 identities |
| review_computation_places.gp / .log | Family II: all six places, both frames, m0 = 1..3, two primes |
| review_computation_delta.sing / .log | Singular delta at infinity of the degree-45 curve, with a positive control |
| review_computation_extra.sing / .log | minimal degree of T restricted to C_t; the four missing primes and their images |
| review_computation_family1.gp / .log | Family I (10 triples) and the x + x^k y places |
| review_computation_submersion_search.py / .log | reproduction of the section-5 search, with a positive control |
