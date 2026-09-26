# RK control G1 = tau_2 o S o tau_2: exact S_G, rho_G, normalization, and where Theorem A / (B) break

| Card | |
|---|---|
| Claim | G1 = ((4x^4+y^2)^2/(16x^4), xy/(4x^4+y^2)) on Omega = C^2 \ {x(y^2+4x^4)=0}. S_G1 = {s(16 s t^4 - 1) = 0} = Gamma_1 u Gamma_2, Gamma_1 = {s=0} = A^1, Gamma_2 = C^*, disjoint, no singular points. rho_G1 = D_4; meridian types (4) on Gamma_1, (2,1,1) on Gamma_2. X_G1 = V((x^2+4st^2)^2 - s), smooth; Z = Z_1 (A^1, m=4) u Z_2 (C^*, m=2); chi(X_G1)=1. Theorem A fails ((A2) at genus-drop-attack/proof.md line 128, (A3) at line 104); (B) fails, 3 != 6, at line 171. T1 and T2 fail for all 3 retained sets. Lemma R: T1 fails for every RK map at every R inside Omega. |
| Status | EXACT-COMPUTATION-SCOPED (S_G, rho, X_G1, chi); AUTHOR-PROOF (failure lines, Lemma R). Not reviewed. |
| Base commit | bbe041be (inputs: research/coord-20260922/genus-drop-attack/proof.md, pi1-covering/proof.md, both at cd1684eb) |
| Depends on | C_20260922_KELLER_GENUS_DROP_BUDGET (Theorems A, B); C_20260922_PI1_COVERING_OBSTRUCTION (Theorem 1 (F1)-(F4), Theorem 2); torsion note 19 (T1-T3); Jelonek non-properness |
| Controls | PP u=z^m+w^2+w^3, v=w: reproduced (Section 4), fails (B) by one at line 171 and (F4) f_j>=1 at pi1-covering line 166, exactly like Gamma_1. mu=1 (automorphism, Omega = C^2): S = empty; nothing here asserts a failure. C3 control, Briancon, Henon: no universal implication is claimed except Lemma R, which is used only on RK maps with Omega != C^2 (Henon: Omega = C^2, excluded by hypothesis; Briancon has no cover; C3 is not planar). RK factory: this note is its first calibration entry. |
| First gap | Theorems 4, 5, 6.1-6.3 and E are not yet run on G1. G2 (S_4/S_6 word) not computed. By Lemma R, an RK map can pass T1-T3 only through a retained unramified missing curve of X_G (m_i = 1, outside Omega); G1 has none, so it is a calibrated control, not a candidate. |

## 1. The map and its normalization (exact)

tau_2(x,y) = (x^2, y/(2x)), S(a,b) = (a+b^2, b). Composition (sympy, `g1_algebraic.py`):

    G1(x,y) = (s,t) = ((4x^4+y^2)^2/(16x^4), xy/(4x^4+y^2)),   Jac G1 = 1 identically.

It is defined and etale on Omega = C^2 \ D, D = {x=0} u {y=2ix^2} u {y=-2ix^2}: three smooth curves
through the origin, meeting only there. So chi(D) = 3 - 2 = 1, chi(Omega) = 0, H_1(Omega) = Z^3,
b_2(Omega) = 2 (b_3 = b_4 = 0 for an affine surface).

**Model.** Put p = x^2 + 4st^2 and f = p^2 - s = (x^2+4st^2)^2 - s. The Groebner elimination of y from
the graph of G1, saturated by x(4x^4+y^2), returns exactly f; the same basis gives
y = 4tx^3 + 16st^3x = 4txp. Hand check: on V(f), y = 4txp gives 4x^4 + y^2 = 4x^2 p, hence
G1(x,y) = (p^2, t) = (s,t). So Omega -> V(f), (x,y) -> (s,t,x), is an open immersion with image
V(f) n {xp != 0}. V(f) is smooth (Sage: (f, f_x, f_s, f_t) is the unit ideal), f is monic of degree 4
in x, so V(f) -> A^2 is finite, and V(f) is irreducible (f irreducible, geometric monodromy
transitive, Section 2). Hence **X_G1 = V(f)**, the normalization of C^2 in C(x,y) via G1.

**Missing curve.** Z = V(f) n {xp = 0}. On x = 0, f = s(16st^4 - 1); on p = 0, f = -s, which forces
x = 0 and s = 0. So

    Z_1 = {x = 0, s = 0}  (the t-line, A^1),      Z_2 = {x = 0, 16 s t^4 = 1}  (C^*, via t),

disjoint. f_s = -1 on Z_1 and f_s = +1 on Z_2, so s is a local function of (x,t) there, and
f(x, 0) = x^4, f(x, 1/(16t^4)) = x^2(2t^2x^2+1)/(2t^2). Therefore m_1 = 4, m_2 = 2, each Z_i maps
isomorphically onto Gamma_i, and d_x = m_i at every point of Z (no excess).

**S_G1.** disc_x f = 256 s^3 (16st^4 - 1). Over a point off {s(16st^4-1) = 0} the four roots are
simple with x != 0 and p != 0 (p = 0 forces s = 0), so all four lie in Omega and G1 is finite there.
Over Gamma_1 the fibre in Omega is empty; over Gamma_2 it has 2 points. Hence

    S_G1 = {s (16 s t^4 - 1) = 0},   Gamma_1 = {s = 0},   Gamma_2 = {s = 1/(16 t^4)}  (= C^*, t != 0).

The projective closure has degree 1 + 5. Gamma_2 has two places at infinity (t -> 0, t -> infinity).

## 2. rho_G1 by two independent methods

*Method 1 (algebraic, local).* From the model: over a general point of Gamma_1 the fibre of X_G1 is
one point of local degree 4 (Newton polygon of f in (x, s): segment (0,1)-(4,0), lattice length 1).
Over Gamma_2 it is the ramified point x = 0 (degree 2: segment (0,1)-(2,0)) and two points
x = +-i/(sqrt 2 t) of degree 1. So the meridian types are (4) on Gamma_1 and (2,1,1) on Gamma_2.
There are no singular points of S_G1 in A^2, so no further local groups. Galois group: the tower
Q(s,t)(sqrt s, sqrt(p_+ - 4st^2), sqrt(p_- - 4st^2)) bounds the splitting-field degree by 8, and the
specializations (s,t) = (2,1/3), (5/7,3), (-3,2/5) give Galois group D_4 of order 8 over Q
(Sage `galois_group`, `g1_sage_check.log`). So the generic group is D_4.

*Method 2 (numerical path lifting, `g1_pathlift.py`).* Uses only G1 itself: preimages found by
random-start Newton on G1(x,y) = target, then continuation along loops in a random complex line L
around each point of L n S_G1 (the S_G equation is used only to place the loop centres). On three
random lines (seeds 11, 17, 23) there are 6 points: the one with s = 0 has a 4-cycle, the five on
Gamma_2 have a transposition; the generated group has order 8 and is transitive (D_4, the
transpositions are the two diagonals of the square). Seeds 3, 5, 7, 13, 19 gave no result (seeding
found fewer than 4 preimages, or step control failed); they are failures of the numerics, not data.
Both methods agree: **rho_G1(m_Gamma1) ~ (4), rho_G1(m_Gamma2) ~ (2,1,1), image D_4**.

Fixed sheets: only over Gamma_2, the two curves A, B = {x = +-i/(sqrt 2 t)} in V(f); both lie in
Omega and each is its own Gamma-orbit (they are distinct components of the preimage of Gamma_2).
Over Gamma_1 there is no fixed sheet (f_1 = 0).

## 3. Theorem A and (B) on X_G1: which line breaks

chi(X_G1) by two routes: chi(Omega) + chi(Z_1) + chi(Z_2) = 0 + 1 + 0 = 1; and the Euler integral
mu chi(C^2) - sum (m_i - 1) chi(Gamma_i) = 4 - 3*1 - 1*0 = 1.

| Statement (file: line) | On X_G1 | Line where "open set = C^2" is used |
|---|---|---|
| (A1) QHS links | holds (X_G1 smooth) | genus-drop-attack/proof.md:109 `H^1(D) -> H^2_c(C^2) = 0` is false for Omega (H^2_c(Omega) = Q^2), but the conclusion survives |
| (A2) H^1_c(Z;Q) = 0 | **fails**: H^1_c(Z_2) = H^1_c(C^*) = Q | :128 `H^1_c(X) -> H^1_c(Z) -> H^2_c(C^2)`, "its two outer groups vanish": the right one is H^2_c(Omega) = Q^2, and H^1_c(Z) = Q injects into it (H^1_c(X_G1) = H_3 = 0) |
| (A3) Z_i = A^1, chi(X) = 1+s | **fails**: Z_2 = C^*; chi(X) = 1, not 3 | :137 and :141 consume (A2); :144 chi(X) = chi(C^2) + chi(Z) = 1 + s |
| (A3) disjoint, unibranch | holds | (no failure) |
| (B) mu-1 = sum m_i + excess | **fails**: 3 vs 4 + 2 + 0 = 6 | :171 "substitute chi(X) = 1 + s from (A3) and chi(C^2) = 1" |
| general form, :194 | holds: 0 = 4 - chi(Omega) - (4*1 + 2*0) | (it keeps chi of the open set) |
| Theorem 1 (F1) one place at infinity | **fails** for Gamma_2 | pi1-covering/proof.md:147, taken from (A3) |
| Theorem 1 (F4) f_j >= 1 | **fails** for Gamma_1 (type (4)) | pi1-covering/proof.md:166 |
| Theorem 2 / Cor 2.1 (no transitive G_P) | **fails**: G_P = <4-cycle> transitive on Gamma_1 | pi1-covering/proof.md:212-213 use (B); :216 names chi(C^2)=1, chi(Z_i)=1 |

The defect of (B) splits exactly into the two C^2 inputs: 6 - 3 = (1 - chi(Omega)) + m_2 (1 - chi(Z_2))
= 1 + 2. The first term is the PP defect; the second (a missing curve with two places, weighted by its
ramification) is absent from PP, which never breaks (A2).

## 4. Regression: the punctured-plane control

u = z^m + w^2 + w^3, v = w on C^* x C (RK after (z,w) -> (z, m z^{m-1} w), ideas.md section 3 item 1).
X_PP = C^2_(z,w), Z = {z = 0} = A^1, m_1 = m, S = {u = v^2 + v^3}; Sage: disc_z = -4(v^3+v^2-u) (m=2),
-27(v^3+v^2-u)^2 (m=3), and z = 0 lies exactly over S. Meridian type (m), no fixed sheet, image Z/m.
Theorem A: (A2) and "Z = A^1" hold; chi(X) = 1 is not 1 + s = 2 (line 104, via chi(C^* x C) = 0).
(B): m - 1 vs m, defect 1 = 1 - chi(C^* x C), at line 171; the general form at :194 holds. (F4) fails
(f = 0) and Theorem 2 fails (transitive G_P), exactly as on Gamma_1 of G1. This reproduces the
recorded PP failure (genus-drop-attack/proof.md:358-361; pi1-covering/proof.md:216-219).

## 5. T1 and T2 on G1 over all retained sets, and Lemma R

Retained sets compatible with rho_G1: R in {{A}, {B}, {A,B}} (Section 2). X_(H,R) = G1^{-1}(C^2 \ S) u R
is an open subset of Omega (all fixed sheets lie in Omega), and X_(H,{A,B}) = Omega.
T2: chi(X_(H,R)) = 4 chi(C^2 \ S_G1) + sum_{R} chi(C^*) = 4 (1 - 1 - 0) + 0 = 0 != 1 for every R.
T1: Omega \ X_(H,R) is a closed curve (or empty), so pi_1(X_(H,R)) -> pi_1(Omega) is onto and
H_1(X_(H,R)) maps onto H_1(Omega) = Z^3. T1 fails for every R. (T3 not needed.)

**Lemma R (AUTHOR-PROOF).** Let G: Omega -> C^2 be an RK map, Omega = C^2 \ D affine with D a curve
with k >= 1 components. For every retained set R whose sheets lie in Omega, H_1(X_(H,R)) maps onto
Z^k, so T1 fails. *Proof:* as above; H_1(C^2 \ D) = Z^k. QED.
Consequence for calibration: on RK, T1 is exactly the line "source = C^2"; it is not blind, but it
tests only through Omega. A T1-T3 pass from an RK map requires R to contain an unramified missing
curve of X_G (a component of Z_G with m_i = 1, outside Omega); then X_(H,R) is not inside Omega.
G1 has no such curve (m = 4, 2), so G1 is a calibrated positive control, not a candidate.
Mu = 1 check: for an automorphism Omega = C^2, k = 0, and Lemma R says nothing.

## 6. First gap and next step

Not yet done: Theorem 4 (Sigma QHS, simply connected negative-definite core), Theorem 5 p-rank,
Theorem 6.1-6.3, Theorem E on G1 (the end of G1 is computable from the model V(f): Gamma_2 has two
places, so the end at infinity of S_G1 is not the one-place Seifert type Theorem E assumes; check).
G2 = tau_2 o S o tau_3 (script word "G2", not yet run): compute S_G2, rho_G2, whether the image
contains S_4 or S_6, and above all whether Z_G2 has an m = 1 component (the only way past Lemma R).

## 7. Reproduction (each run < 30 s)

    timeout 120 python3 g1_algebraic.py         # G1, Jac, elimination -> f, disc, Z, m_i  (g1_algebraic.log)
    timeout 120 sage g1_sage_check.sage         # Sing V(f) empty, f irreducible, Galois D4, PP discs
    timeout 120 python3 g1_pathlift.py G1 11 4  # also seeds 17, 23  (g1_pathlift.log)
