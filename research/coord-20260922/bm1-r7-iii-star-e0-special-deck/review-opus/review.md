# Fresh independent review: Theorem M* (b=-2/3, 27e0^2 in {-1,-2}), bm1-r7-iii-star-e0-special-deck

| Card | |
|---|---|
| VERDICT | **INDEPENDENT-PASS-WITH-SCOPE** for Theorem M* at both points. No bad bridge found. |
| SCOPE | Plane Keller map, any mu>=2, any excess, any unramified Y, ramified part exactly C1 u C2 (or an affine image), C1: y^2=x(x+1)^2, C2: (y-e0)^2=(x+2/3)^3, 27e0^2 in {-1,-2}. Nothing off b=-2/3. |
| DECISIVE | (OB): at any point w of W, each local orbit is moved by at most one local branch, so rho-images of meridians of distinct branches have disjoint supports. At 27e0^2=-1, (OB) at the ordinary triple point n1 plus the mutual-node relation makes rho(m1) central. At 27e0^2=-2, (OB) at the D_5 point (cusp of C2 on C1) does the same. Then the two C1 branch meridians at n1 have equal images and are disjoint, so rho(m1)=1. |
| ORACLE | Own float tracker, a different code path from Sage/sirocco: closed-form roots, rotated real order, slit-crossing Hurwitz rules. The local meridians are read directly as standard loops at a fibre 1e-4 from each critical value, with no conjugate_positive_form. Three word sets: D=-3 at 2 base points, D=-6 at 1. By hand, each gives the same conclusion. |
| CONSISTENCY | Own G (loop relations) and own G (local-model relations) have equal index profiles to 5, [1,3,5,10,7], equal to the author's. The (OB) quotient is [1,3,5,9,7]. Negative control: G has 1 rho with g0!=g1, and imposing [g1,h] leaves 0. |
| DEPENDS | [TA] Theorem A (IPWS): Z consists of disjoint unibranch curves. [S6] (IPWS). Classical affine ZvK. Lemma N (N3, Opus IPWS); used at 27e0^2=-2 only, and at -1 its content is (OB). No budget, no census. |
| CAVEATS | The braid words are float in my oracle (not certified); the author's are sirocco-certified. The geometric-basis remark in s.2 needs the local disc boundary in the canonical reduction system: true for Delta^2 and for the D_5 braid (alpha^2 = T_inner T_bdry^2); my oracle bypasses the remark. |
| CONTROLS | The argument uses the plane only through [TA] (source C^2) and plane ZvK. C*xC and RK fail [TA], so (OB) fails there. The fold cusp is not etale. Danielewski and the 3D control have no plane curve group. Briancon has no mate. |
| CONSUMER | FA/18 s.3 R7(i) "b=-2/3 only 27e0^2=-1,-2": this closes it. With Thm M (off E*) and Thm L (e0=0), the whole mixed line b=-2/3 is closed. |
| NOVELTY | Registry: no prior claim on 27e0^2=-1/-2 or D_5 (T/36 "Theorem M" is unrelated). Reviewed at HEAD 7343ea8f, with the author's files unchanged. |

## 1. (OB), reconstructed
F Keller, pi: Xbar->C^2 finite from the normalisation, Z = Xbar - C^2, and W = pi(Z) contains C1 u C2 u Y.
For a small ball B at w, pi^-1(B) is a disjoint union of U_z (z over w). Each U_z is normal and locally irreducible, so
U_z - pi^-1(W) -> B - W is a connected covering: it is one orbit O_z of L = image of pi_1(B-W).
If z is in C^2, pi is etale at z and O_z is a point. If z is in Z, then Z n U_z is one irreducible germ [TA]. Its image is one
branch W_j of W at w. Over B - W_j, U_z has no Z points, so it is finite etale (Keller), and O_z extends to a covering of
B - W_j. A meridian of a branch W_i (i != j), and every L-conjugate of one, is trivial in pi_1(B - W_j). So it fixes O_z.
Hence the supports of rho(g), for g an L-conjugate of a W_i-meridian, and of rho(h), for h one of a W_k-meridian (k != i),
are disjoint. If W_j is a Y branch, the orbit is fixed by all C1/C2 meridians. Since pi is etale over generic Y, rho factors
through pi_1(C^2 - C1uC2) ([S6]/purity), and Y does not disturb the argument. This is exactly Lemma N's (*) with any number
of branches. It holds at triple and D_5 points (two branches: C1 line and the unibranch cusp).

## 2. Geometry (exact, by hand)
At 27e0^2=-1, C2 passes through the node (-1,0) of C1, since (0-e0)^2 = -1/27 = (-1/3)^3. The C1 slopes there are +-i, and the C2 slope is
-1/(6e0) = (sqrt3/2)i. They are distinct, so n1 is an ordinary triple point.
At 27e0^2=-2, the cusp (-2/3,e0) lies on C1, since e0^2 = (-2/3)(1/9). The C1 slope there is -1/(6e0) != 0 and the cusp tangent is horizontal,
so the point is D_5. Disc multiplicities (sympy): D=-3 [1,2,3,6]: tangent 0, node -3/4, cusp -2/3, triple -1. D=-6 [1,2,2,7]: tangent 0,
self-node -1, mutual node -25/24, D_5 -2/3 (7 = mu+mult-1). This matches the author's fibres.
(x,y)->(x,-y) fixes C1 and swaps e0 <-> -e0, so one sign suffices. Complex conjugation maps the configuration to the
reflected one, so a mirror Hurwitz convention cannot change any conclusion.

## 3. Reconstruction with my own words (X1..X4 = base strands left to right, M = the C1 meridian)
D=-3, base 0.31-1.73i, curves [C2,C1,C2,C1] (my_D-3_x.log).
- Tangent: X2 = X4 =: M.
- Node -3/4: (X3, (M^X1)^(X3^-1)), so [X3, M^X1] = 1.
- Triple -1: g0 = M, h = X1^((M X3)^-1), g1 = M^((M X3)^-1).
- (OB) [g1,h] = [M,X1]^((MX3)^-1), so rho[M,X1] = 1. The node relation then gives rho[X3,M] = 1.
- So rho(M) is central, rho(g1) = rho(g0), and (OB) forces rho(M) = 1.

D=-3, base -0.43+1.37i, curves [C1,C2,C2,C1] (my_D-3_x_b2.log).
- Tangent: X4 = X1^(X3^-1).
- Node: [X1, X3^X2] = 1.
- Triple: (X1, X2, X4).
- (OB) gives [X1,X2] = 1, so [X1,X3] = 1, so X4 = X1 under rho. Then X1 = X4 are disjoint, so rho(X1) = 1.

D=-6 (my_D-6_x.log).
- Tangent: X2 = X4 = M.
- D_5: C2 X1, C2 X3, C1 X3 M X3^-1.
- Self-node -1: (M, M^((M X3)^-1)).
- (OB) at D_5 gives rho[M,X3] = rho[M,X1] = 1, so rho(M) is central. The self-node images are then equal, so Lemma N gives rho(M) = 1.

The same chain as the author's s.3/s.4 (with a,b roles relabelled). Only tangent, node and local words are used; the cusp relation
and every census are unused. gap_D-3.log confirms the free-group identities of the words (g1, h, node pair).

## 4. Minor remarks (non-blocking)
- s.2 says the node pair is "(a,n) conjugated by (m^2 b)". From bmloc_D-3_c0.log it is (a^(m^2 b), n^(a m^2 b)). This is harmless, because
  the relation is still [a,n] = 1.
- s.2 geometric-basis remark: the D_5 case needs "bdry disc is in CRS(alpha)". It holds because alpha^2 is the multitwist
  T_inner T_bdry^2 (Sage check: alpha^2 Delta^-4 is conjugate to s1^2 in B_3), so c maps bdry to bdry.
- At 27e0^2=-2 my G has profile [1,3,5,9,7] to index 5 without (OB), so the negative control does not discriminate there. The proof
  does not need it.
- The census logs are evidence only, as stated.

Files (sha256/12): mytrack.py 504cec394104, gap_D-3.g 50fde1a7070d, gap_D-6.g e2a39f1c037a; logs my_D*_x*.log, gap_D-*.log.
