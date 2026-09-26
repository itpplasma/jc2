# Review: (2,3) h=3 mu=12 unions, generic and generic-cusp strata (r2-union23-t1)

| Card | |
|---|---|
| Object | `../proof.md` (sha256 c7b21ab7b4d93a75...), scripts and logs in `..`. HEAD at review time: 5f389169. Author base: 4bbd1504 |
| Verdict | INDEPENDENT-PASS-WITH-SCOPE for (i), the W_0 kill, and for the four pi_1 computations. The W_c kill as written FAILS at one step. A reviewer repair is below. It is reviewer-authored, so the W_c exclusion is CONDITIONAL until a fresh reviewer checks it |
| First bad bridge | Section 4, W_c bullet: "Gamma_1 and Gamma_2 meridians act trivially, so S_F is contained in Gamma_3, contradicting (E4)". The first clause of (E4) (a_j != 1) FAILED review (`unions/review-opus`, scenario N=1). A trivial meridian is compatible with unramified missing curves (m_i = 1, drop-sites Lemma 1.2), and S_F = pi(Z) still holds |
| Repair | rho factors through pi_1(C^2 \ Gamma_3) = B_3. Gamma_3 is triangularly equivalent to v^2 = u^3. Counting b_1 against boundary tori gives c_3 + 1 <= b <= b_1(M) <= c_3 (Section 3). The repair needs no (E4) and no unions-realize Section 6 |
| Oracle | My own code: explicit root tracking y = f s + k +- sqrt(s)(b s + g), with a Hurwitz action written directly in GAP. It does not use sirocco or Sage. It reproduces Z^3 (A, B) and Z^2 x B_3 (Ccusp, Dcusp), with the same component labels |
| Dependencies | IPWS: abelian-complement theorem (fixed-sheet lemma re-derived here) and the quasi-homogeneous rederivation (its method is reused). Standard: ZMT, Thom isotopy, half-lives-half-dies. (E4) is not needed after the repair |
| Controls | Punctured plane: the repair fails exactly at b_1(source \ Sigma_3) = c_3 + 1 (the C* factor). RK G1: rho = D_4, and neither meridian is central. Briancon and Henon: vacuous |
| Scope | Two positions per stratum, transferred by the equisingular connectedness argument (standard; sketch accepted). Nongeneric strata remain OPEN, as the author states |
| Reviewer | Fresh Opus reviewer, not the author. No subagents. All runs took under 1 s (Python) and under 10 s (GAP) |

## 1. Computations (independent oracle)
`oracle_bm.py` takes the 3 branch points x = e_j, the self-nodes x = e - a g/b, and the mutual crossings
(numpy roots of exact sympy resultants in y). It tracks the 6 explicit strands adaptively along
straight rays from x0 = -7.3-9.1i, with a small counterclockwise circle around each critical value,
and records adjacent real-order swaps as signed sigma_i. `oracle_zvk.g` pushes the generators
forward letter by letter and imposes x_j = beta(x_j) (raw ZvK). Results (`oracle_zvk.log`):
- A, B: 24 braids. The exponent sums are 21 x (-2) and 3 x (-1), i.e. the 18+3 nodes and 3 tangencies (mirror
  convention; the group of the conjugate curve is isomorphic). H_1 = Z^3, the subgroup counts of index <= 5
  are 1,7,13,35,31, and the Tietze image is <f1,f2,f3 | all commute>. The two strands of each component
  are identified.
- Ccusp, Dcusp: 23 braids, with one cusp of exponent -3. The Tietze image has the Gamma_1 and Gamma_2 generators central and
  f3 f4 f3 = f4 f3 f4 (Ccusp), or f1 f6 f1 = f6 f1 f6 (Dcusp). The index counts are 1,7,14,37,32.
- Robustness (`bp2/bp2_zvk.log`): base point 4.1+11.7i for B and Ccusp gives the same groups. Reversing the
  composition order also leaves these particular groups unchanged, so it does not discriminate here.
The oracle agrees with the author's P1/P2/P3 tables and labels.

## 2. Stratum transfer and the W_0 kill
The census and closure argument were checked by hand. f_j = (y - f s - k)^2 - s(bs+g)^2 with s = (x-e)/a.
In P(1,2,3) each closure meets z = 0 once, transversally (6*1/6), at the point a^3 y^2 = b^2 x^3. That point is smooth
in P(1,2,3), and the three such points are distinct when the kappa_j are distinct. So the family on W_0 (and on W_c) is equisingular in a fixed compact
surface, with constant behaviour at infinity. W_0 and W_c are Zariski-open in irreducible parameter spaces, so they are connected.
Topological triviality (Thom isotopy) is standard. I accept it at sketch level.
On W_0, G is abelian, so the IPWS abelian-complement theorem applies directly: mu = 1 and S_F is empty,
which contradicts S = S_F being nonempty. No (E4) is used. PASS.
The fixed-sheet lemma was re-derived: F_* tau = mu on H_1. H_1(source \ Sigma) is spanned by the meridians of Sigma. So some
component of Sigma dominates each h_i, the local isomorphism at that retained point gives a fixed sheet,
and a central element of a transitive group with a fixed point is 1. PASS.

## 3. W_c: the failing bridge and the repair
Failure. Centrality gives rho(gamma_1) = rho(gamma_2) = 1. Over a generic point of Gamma_1, every point of the
finite normalizer X is then unramified (m_i = 1). That does not remove Gamma_1 from S_F = pi(Z). The only
statement that would exclude it is the (E4) first clause, which the unions review marked FAIL exactly in this case
(N = 1, all m_i = 1 over Gamma_j). The author reads (E4) as "every component carries a missing curve".
That is true, but it does not contradict a trivial meridian.

Repair (reviewer-authored, needs a fresh check). Set T = target, X_s = source C^2, and X = X_s u Z the finite
normalizer. Let Sigma_3 = F^{-1}(Gamma_3) in X_s, with c_3 components.
1. rho kills the normal closure of the Gamma_1 and Gamma_2 meridians, so it factors through G' = pi_1(T \ Gamma_3). The connected
   cover it defines is Y' = pi^{-1}(T \ Gamma_3) in X. Y' is normal, and it is smooth because it is etale over T \ Gamma_3. By ZMT,
   X_s \ Sigma_3 is open in Y', and its complement is the curve Z n Y'.
2. pi_1(X_s \ Sigma_3) -> pi_1(Y') is onto, because a closed analytic curve is removed from a manifold. So b_1(Y') <= c_3.
3. Gamma_3 has g = 0. The map u = (x-e)/a, v = (y - f u - k)/b is a triangular automorphism taking Gamma_3 to
   v^2 = u^3. So T \ Gamma_3 retracts onto the trefoil exterior E(K), and Y' is homotopy equivalent to the compact cover M of E(K).
4. The boundary tori of M correspond to the circles of pi^{-1}(K) in X, with K = Gamma_3 n S^3_R for R large. At that radius K avoids Gamma_1 and Gamma_2
   (distinct fibres). Each component D of Sigma_3 has a place at infinity over the place at infinity of Gamma_3, so it contributes at least 1
   circle. Gamma_3 is contained in pi(Z), and Z_i -> Gamma_3 is finite, which gives at least one more circle. So b >= c_3 + 1.
5. Half-lives-half-dies gives b_1(M) >= b >= c_3 + 1 > c_3 >= b_1(Y') = b_1(M). This is a contradiction.
Dimension two enters in step 2: H_1 of a plane curve complement is free on its components. The punctured-plane
control gives c_3 + 1 in step 2, and the inequality closes without contradiction. The argument is label-free, so it
also kills the strata with exactly one cusp on Gamma_1 or on Gamma_2, provided their groups have the same product form (not computed).

## 4. Consequence
Scoped: no Keller rho exists on W_0 (IPWS). On W_c it is excluded, CONDITIONAL on a fresh check of Section 3.
No T1-T3 pass and no counterexample candidate exist on these strata. The nongeneric strata (a)-(d) are OPEN. Minor points:
the Status row of the card cites (E4) and unions-realize Section 6. After the repair, neither is needed. The T2 hand check
was not reproduced. It is not used.
