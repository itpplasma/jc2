# Review: scope of Neumann-Norbury (M) (r3-nn-scope)

- Object: `r3-nn-scope/proof.md` sha256 `d5b32a7e755cc1cf...`, `notes.md` `53de43a62f454914...`, uncommitted, base 8f83f7ee.
- Verdict: **INDEPENDENT-PASS-WITH-SCOPE, after a repair.** The claim is true: (M) fails for polynomial curves whose link has weights (2,3),(2,3). The author's bridge to that is wrong (see the next line), and this review supplies an explicit curve that replaces it.
- First bad bridge: proof.md §1 and notes.md (1) say that NN p.12 plus Abhyankar-Moh/Sathaye-Stenerson make every weight system satisfying (1)(i)-(iii) realizable by a *polynomially parametrised* curve. NN p.12 says those conditions give a non-empty moduli space "of curves (not necessarily rational)". NN Lemma 5.3(i) also allows the polynomial moduli space to be empty.
- Repair (ECS, two code paths): the rational curve x = t^6+2√2 t^2, y = t^9+3√2 t^5+3t satisfies y^2 - x^3 - 2√2 x = t^2. Its splice weights at infinity are exactly (2,3),(2,3), so d_2 = -1 < 5 = p1q2 - 1. A Q-model is x = t^6+2t^2, y = 2t^9+6t^5+3t, with y^2-4x^3-4x = t^2.
- n=1 lemma (§2): PASS. For n=1, (M) reads p1+q1 >= p1-1.
- Positive braid is also lost: PASS. By NN Prop 5.5 (an iff), d_n > p1q2...qn fails, so Orevkov's unconditional route is unavailable too.
- Consequence (§4): PASS as a scope statement. It narrows no reviewed result, because the frontier line already carries the "splice-path inequality". It does NOT show that O(S_F) is non-abelian (see §4 below).
- Chau item (5): the pointer is right (CHAU04-C2, docs/literature-statements.yaml:267, QUOTED-CHECKED). But no-A^1 is DERIVED from C2/T1 plus AMS. It is not the quoted text.
- Minor: "smallest" is false. Weights (2,3),(3,2) (degree 6, d_2 = 1 < 3) are realized too (Groebner dim 3). NN's (M) applies at d_n per component, not "at every splice node".
- Reviewer: a fresh Opus, not the author, with no subagents and no git writes. NN PDF sha256 `9754547840d422d8...`, the same as the zero-excess review.

## 1. Quotes checked against the PDF (helpy_pdf text)
Conditions (1)(i)-(iii) (p.6) are verbatim. NN introduce them as "necessary and sufficient conditions on the weights of a splice diagram of a knot at infinity" of a plane curve; rationality is not mentioned. Eq. (7), d_k = q_k d_{k-1} + Δ_k with d_1 = p1+q1, is verbatim, and so is Thm 5.2. The p.12 sentence ends "(not necessarily rational) to be non-empty". The author's inference to polynomially parametrised curves is therefore unsupported as written. NN's own worked example (x = t^12+t, y = t^8+t^2, weights (2,3),(9,2),(31,2)) fixes the convention: deg x = q1...qn, deg y = p1 q2...qn, and deg_t y_k = p_k q_{k+1}...q_n.

## 2. The arithmetic (checked by hand)
For (2,3),(2,3): Δ_1 = -1, Δ_2 = 2-18 = -16, and p2 = 2 lies in N3+N2. Then d_1 = 5, d_2 = 3·5-16 = -1, and (M) needs d_2 >= 2·3-1 = 5, so (M) FAILS. In AM terms this is the δ-sequence (6,9,2): n_1δ_1 = 18 ∈ <6>, n_2δ_2 = 6 ∈ <6,9>, and 18 > 2.

## 3. Realization oracle (my own code, differing from the author's hand arithmetic)
- (a) `reduced_decomposition.sing`. deg_t y_2 = 2 puts t^2 in C[x,y]. The semigroup <2,6,9> then forces the degree-6 coordinate to be P(t^2), and after a triangular shear the other coordinate is tB(t^2). The existence question becomes s(B^2-1) = R(P(s)) with deg B = 4 and deg P = deg R = 3. The Groebner basis over Q is 0-dimensional with vdim 4, and b0^2 = 9. A solution is B = s^4+3√2 s^2+3 and P = R = u^3+2√2 u. I checked this identity by hand in u = s^2.
- (b) `check_explicit_curve.py` (sympy, independent of (a)):
  - Y^2 - R(X) = t^2 exactly.
  - The implicit f = P(v^2-R(u)) - u vanishes on the curve, with deg_v f = 6, deg_u f = 9 and total degree 9 = q1q2, as NN predicts.
  - The unique approximate cube root of f is v^2 - u^3 - 2√2 u. Its value on the curve is t^2, so δ_2 = 2.
- (c) `check_nodes.sing`: f is irreducible over Q(√2), and the total affine Tjurina number is 4. The curve has 4 ordinary nodes, at t = ±√s with B(s) = 0. Arithmetic genus = μ/2 = 4, so the curve is rational, as its parametrization requires.
- Conclusion: a real polynomially parametrised curve violates (M), and the author's "first gap" is closed.
- (d) `check_weights_23_32.sing`: weights (2,3),(3,2) with the constraint deg_t y_2 = 3 exactly (Rabinowitsch) give a Groebner dimension of 3, so that variety is non-empty. d_2 = 2·5+(3-12) = 1 < 3. This is a smaller violator.

## 4. Scope limits (what does NOT follow)
- If (M) fails, NN Thm 5.2 is silent. Failure of (M) is not a proof that the moduli space is disconnected or that O is non-abelian.
- The example curve is nodal, so O(Σ) = π1(C^2 \ Σ). Nori's Lemma 5.4 needs d > 1 and fails as well.
- A Sage Zariski-van Kampen run on the Q-model (`pi1_hint.sage`, projection monic in y, 26 s) returns π1 = Z. This is a HINT only: my second run, with a sheared projection, timed out, so there is no second code path. If it holds, this S_F-type component is harmless for Theorem 1 by itself. The live risk is unions and components whose O is actually non-abelian, i.e. the author's items (3)/(4), which are not reached.
- The n=1 lemma is about the path length in the splice diagram of the *whole* link L. Components of a union that agree past the first pair (NN §5.1, "agree along an initial iterated cabling") get extra separation nodes. §2 does not cover them. The reviewed (2,3)^3 application uses distinct κ, so it is unaffected.
- Actual-source applicability: NN §1, already QUOTED-CHECKED in the zero-excess review, says S_F components are polynomially parametrised. CHAU04-T1 then gives degrees (mr, ms). The example has degrees (6,9) = 3·(2,3), so it is not excluded by Chau's frame. Such a component is a priori admissible, but nothing here realizes it inside a Keller S_F.

## 5. Controls
The result is a statement about plane curves with no Keller input, so it proves no exclusion that a control could falsify. The 3D control and the C*xC pairs are correctly marked N/A. The Vitushkin line is harmless: NN's moduli space is defined only for algebraic Σ.

## 6. Required edits
- proof.md §1/§3 and notes.md (2): replace the Sathaye-Stenerson realizability sentence with the explicit curve from §3.
- Drop "smallest possible".
- Say "(M) at d_n of each component path".
- Mark the Chau no-A^1 step as DERIVED (CHAU04-C2/T1 + AMS, d,e >= 2).
