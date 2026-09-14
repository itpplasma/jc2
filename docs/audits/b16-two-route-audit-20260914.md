# External audit of the two B16 routes (14 September 2026)

Provenance: an independent frontier-model audit supplied by Chris on 14
September 2026 (snapshot `main@ac0f7aff7025aea8ba5c8394dcbc7f16724cccac`,
after the H3 integration, before the equality-order endgame and the ODE
certificate repair landed). Recorded verbatim below as a control on the
PLAN; it changes no status by itself. Controller's reconciliation with the
state of `main` after the snapshot follows the audit text.

---

Audit verdict

Neither route currently proves NoB16 or B>20. The first unsupported implications are different:

* Route A: the full descended chart system does not yet imply uniform r-collapse on the GGV family. Even assuming collapse, the equality-order pole endgame on that family remains independently open.
* Route B: the correctly normalized ODE system does not yet have an all-degree polynomial nonexistence theorem. The correction to the initial conditions is justified; the missing implication is the subsequent universal exclusion, not that correction.

Snapshot: main@ac0f7aff7025aea8ba5c8394dcbc7f16724cccac. I read AGENTS.md, PLAN.md, the relevant proof notes and reviews, and checked the primary-source interfaces. main advanced during the audit; the intervening H3 result still assumes descent and r-collapse and does not supply an emptiness theorem. It therefore changes neither first gap. Repository unchanged.

The classifications below concern the precise statements with their hypotheses retained. A proved implication with r-collapse as a hypothesis is not evidence that r-collapse itself has been proved. I independently re-derived the ODE's low-order consistency conditions; I did not perform a new clean-room replay of every stored certificate.

## 1. Fix the theorem being claimed

Here B must mean GGV's invariant B = min gcd(deg P, deg Q) over polynomial Keller pairs (P,Q) that are not invertible, with B = infinity when there is no counterexample. Their dichotomy is B = 16 or B > 20. Consequently, excluding B = 16 gives the desired milestone. It does not prove unrestricted JC2.

The word counterexample cannot be omitted. For example, P = x + y^16, Q = y + P^2 is an automorphism with Jacobian 1, degrees 16, 32, and degree gcd 16.

There are also two unrelated uses of d: d_source = gcd(p,q) = 4 versus d_ODE = deg q_1. For Route A, p = 4m, q = 4n, (deg P, deg Q) = (16m, 16n), whereas the adapted chart has total degrees (4m, 4n). These distinctions must remain visible in the paper.

## 2. Route A: arrow-by-arrow audit

All rows below retain the actual Keller hypothesis and all previously established support, descent and nonzero conditions.

| Implication | Classification | Audit finding |
|---|---|---|
| B=16 -> a GGV-normalized gcd-minimal pair with the specified corner and faces | QUOTED-CHECKED | An existential choice of a suitable representative; not a statement that an arbitrary pair is already in those coordinates. |
| Literal corner hypotheses -> (m,n)=(2j+1,3j+1) | PROVED HERE | The reviewed literal replay checks the Section 8 hypotheses and tracks the transformations. The older "does not transfer" objection is repaired at this scope. |
| Actual literal pair, with the family restriction -> adapted d=4 polynomial chart and descent | PROVED HERE | Valid through the reviewed active-gcd split and separate g=1, g=2 arguments. Not a consequence of polygon shape alone. |
| Descended chart system -> exhaustive root-projection normal form | PROVED HERE | Polynomiality of the projections, completeness of the high-row solution space, the finite cutoff and the resonant constants are established. |
| Full chart system/root-projection form -> uniform r-collapse on the family | OPEN | First unsupported implication. The reviewed small-m collapse results are not a theorem uniform in j. |
| r-collapse -> finite-moment equations and cubic triple-root necessity | PROVED HERE | Proved for every m at the stated scope. Collapse remains its hypothesis. |
| Collapsed moment system -> the leading-order restrictions used in the endgame | PROVED HERE | The reviewed valuation argument, including the inserted integrality bridge, is valid. |
| Leading-order restrictions -> contradiction on the GGV family | OPEN | The family survives inside the exact residual set. Its equality-order equations have not been excluded. |
| Emptiness for every required family member -> B != 16 | CONDITIONAL | The bridge implication is proved; its universal emptiness premise remains open. |
| B != 16 -> B > 20 | QUOTED-CHECKED | Immediate from the GGV dichotomy. |

The controlling records are the literal-family review, the repaired bridge, the uniform projection theorem, and the reviewed general-m endgame.

### A.1. The family restriction really does transfer, at its full scope

The valid statement includes K = C, 1 < m < n, gcd(m,n) = 1, the actual nonzero constant Jacobian, and the verified corner and upper-face hypotheses. Coprimality alone is insufficient. The replay uses the tracked flip and Laurent shear, verifies the hypotheses required by GGV's Section 8, and obtains the endpoint relation 2n - 3m + 1 = 0, giving m = 2j+1, n = 3j+1. The finite table of examples is not the proof; the endpoint calculation is uniform. Two restrictions are essential. First, the auxiliary Laurent transformations are not being declared polynomial automorphisms of the original plane; they establish the numerical restriction, and the descended chart argument must use the appropriately tracked original polynomial pair. Second, the literal corner theorem distinguishes C = (A_p^{1/p})_+ from A_p = C^p; the latter equality is false for some earlier leading-coefficient strata and cannot be inserted as a premise.

### A.2. Descent is established, but it has substantial dependencies

The actual substitution is r = x y^3 - c y, w = 1/y, x = w^2 (c + r w), and J_{r,w}(F,G) = -kappa w. The relevant ring is A_c = C[x,y] cap C[r,w] = C[r, rw, w(c+rw), w^2(c+rw)]; it is neither all of C[r,w] nor the unshifted monomial semigroup ring. For a negative-weight slice w^h phi_h(rw), exact descent requires (t+c)^{ceil(h/2)} | phi_h(t); these are necessary and sufficient conditions. The coverage argument needs the actual-source chain g | 4, g < 4, g in {1,2}: g < 4 uses the Makar-Limanov two-characteristic-pair exclusion through the repository's actual polynomial-key applicability proof (one cannot substitute a reduced degree ratio for that construction); g = 1 uses the integral finite-source model; g = 2, Type I, uses the separate pole-exclusion theorem. These are load-bearing dependencies of Route A. After legitimate nonzero scalings, c = lambda_0 = 1. The fixed chart shear w_old = w + r changes the top forms to (-r w^3)^m, (-r w^3)^n and the Jacobian target to -kappa (r + w); descent constraints must be transported through this shear.

### A.3. The minimality problem is repaired, not assumed away

The invalid shortcut "the degree-sum minimizer has gcd different from 16 => B != 16" has no justification by itself. The repaired bridge assumes B = 16, chooses a gcd-minimizing GGV representative, obtains the necessary polygon and normalization from that representative, and checks that the integrality and descent arguments do not require degree-sum minimality. No immersed reduction or comparison with a smaller Keller pair is needed. There is no remaining minimality-adapter gap on the reviewed B16 bridge.

### A.4. The equality-order gap is genuine

Under collapse, s = M(w) r + T_0(w), F = s^m + sum_{i<=m-2} D_i(w) s^i; the finite moments give I_1' = b, I_2' = a, I_j' = 0 (3 <= j <= m-1), a = -kappa/M^2, b = -kappa (w/M - T_0/M^2). The rational-primitive condition forces M = -(w-alpha)^3; with v = w - alpha, I_2 = kappa/(5 v^5) + C_2, a necessary condition, not a contradiction. On the GGV family with j >= 2 the reviewed leading-order analysis leaves lambda = 5/(n+m-2) = 1/j and the tied local polynomial f_loc(z) = z^{2j+1} + u z^{j+1} + v_0 z; writing X = v_0/u^2, nu = n/m, the required cancellation includes binom(nu,2) X^2 + 3 binom(nu,3) X + binom(nu,4) = 0. There are two distinct admissible leading roots, and the corresponding next coefficient is nonzero. The leading-order compatibility therefore really survives. The missing theorem must exclude the complete next-order system with all lower modes, integration constants, polynomial reconstruction and descent constraints retained.

## 3. Route B: arrow-by-arrow audit

| Implication | Classification | Audit finding |
|---|---|---|
| B=16 -> the tracked GGV reduced polynomial normal form, with mu_0 != 0 | QUOTED-CHECKED | Use the actual normalized representative and the correct source version/degree orientation. The reduced pair is not itself a constant-Jacobian pair. |
| That normal form -> equation (3.8) with the corrected necessary conditions | PROVED HERE | The corrected condition follows directly from the four polynomial equations. |
| Correct normalized system -> monic q_1, with d = 0, 1 separately handled | PROVED HERE | The scaling is explicit and preserves mu_0 != 0. The zero polynomial must also be handled separately. |
| Correct normalized system -> no polynomial solution with mu_0 != 0, for every d | OPEN | First remaining unsupported implication. Residue identities and nonresonance do not establish this. |
| Universal nonexistence -> B != 16 | CONDITIONAL | The necessary direction of the normalization theorem suffices. |
| B != 16 -> B > 20 | QUOTED-CHECKED | Same final dichotomy as Route A. |

### B.1. Use the corrected necessary system, not the printed "iff" wholesale

The equation to exclude is (3.8) with q(0) = mu_3, q'(0) = 0, A(0) = -mu_3^2/4, A'(0) = mu_2, mu_3 A''(0) = -6 mu_1, and mu_0 != 0. The printed third condition includes an additional term -2 mu_3 q''(0); as the asserted polynomiality condition that formula is FALSE-AS-STATED and may not be imposed. From the four equations and A = y p_1 - q p_2 + (3/4) q^2, the residue obstruction to polynomiality of p_0 is Res_{y=0}(p_0' dy) = -(mu_3 A''(0) + 6 mu_1)/12; no extra q''(0) term. This repairs the necessary forward implication; the NoB16 paper needs only "B = 16 => a solution of the corrected necessary system".

### B.2. The nonzero strata are not interchangeable

Coefficient extraction at y^2, y^3 gives mu_0 = mu_2 A''(0)/6 and mu_3 mu_0 = -mu_1 mu_2. They imply mu_0 != 0 => mu_2 != 0, A''(0) != 0. But mu_3 != 0 => mu_1 != 0, while mu_3 = 0 => mu_1 = 0 and this branch does not imply mu_0 = 0. A proof that divides by mu_3, or saturates by mu_1 mu_2 mu_3, discards a required branch. Monicity is legitimate through q -> q/c, A -> A/c^2, mu -> (mu_0/c^4, mu_1/c^3, mu_2/c^2, mu_3/c). Translating y to remove its next-highest coefficient is not automatically legitimate: y = 0 is the marked point carrying the initial conditions.

### B.3. What the accepted computations actually establish

The reviewed record establishes the corrected d <= 4 cases and the d = 5 charts with [y^4] q = 0; the first outstanding fixed-degree chart is d = 5, [y^4] q != 0. It also proves the all-degree leading-coefficient/cascade structure, including the exceptional resonance at d = 3. Neither nonresonance nor an excess of equations over variables implies emptiness. The d = 5..8 characteristic-zero results and the degree dictionary are in review and not part of the accepted theorem set; "first remaining d = 9" must not be reported as an established milestone. The dictionary d_ODE <-> (m,n) = (2 d_ODE - 1, 3 d_ODE - 2) is not needed for an all-degree ODE proof.

## 4. Exact remaining gaps, ranked by severity

| Rank | Remaining theorem | Severity and scope |
|---|---|---|
| 1A | Uniform collapse on the required GGV family: the complete shifted, descended chart equations imply deg_r F = m. | First terminal blocker on A. Uniform in j, every permitted coefficient stratum and lower mode retained. |
| 1B | Uniform corrected-ODE nonexistence: every polynomial solution of the normalized system has mu_0 = 0. | First terminal blocker on B. Every degree, both mu_3 = 0 and mu_3 != 0 branches. |
| 2A | Equality-order family endgame under collapse: the surviving exact Laurent moment system is inconsistent for kappa != 0. | Independent terminal blocker on A. |

A needs 1A and 2A; B needs 1B. A successful B proof does not require either A theorem. Below those are publication-interface obligations: explicitly stating the family hypotheses, retaining the active-gcd literature dependency, stating corrected ODE necessity rather than an unchecked "iff", and separating reviewed results from work in review.

## 5. Minimal theorem list for a NoB16/B>20 paper

Route A: A1 B16 family coverage (available by assembling the reviewed bridge and family replay, with the named external inputs; must expose the Makar-Limanov applicability/key construction and the g=1/g=2 descent split); A2 exhaustive finite normal form (PROVED HERE); A3 family collapse theorem (OPEN); A4 collapsed moment and pole reduction (proved necessary reduction, not emptiness; needs the joint no-gap lemma and its integrality bridge); A5 family equality-order exclusion (OPEN); A6 conclusion (conditional). For a shorter paper, GGHV's checked small-degree result disposes of j = 1, 2 (ordinary degrees (48,64), (80,112)), so the uniform A3/A5 statements may start at j >= 3; this does not certify emptiness of every enlarged intermediate algebraic system used in computations.

Route B: B1 corrected necessary reduction (available); B2 universal polynomial exclusion, every degree, mu_0 = 0 (OPEN; may use mu_2 != 0 on the forbidden branch, may not assume mu_3 != 0); B3 conclusion. Neither the reverse implication of Theorem 2 nor the d <-> j dictionary is needed.

## 6. Duplicate or unnecessary lemmas to remove from the paper

For A: off-family case development (the uniform m = 2 theorem, the (2,3), (2,5), (2,7) certificates, the (3,5) development, and with the quoted small-degree exclusion the special (3,4) endgame) are regression controls or supplementary examples, not mandatory stages. Do not reproduce the full outside-R classification merely to return to the GGV family; keep the valuation, no-gap and pole-reduction lemmas actually used. The older special-profile coefficient-nonvanishing lemma and the newer joint no-gap lemma should not both be presented as indispensable. Choose the cubic moment/triple-root theorem; the H3 generalization and H4-H6 beyond the B16 chart are unnecessary here. Remove minimality adapters, immersion requirements and cusp-only arguments; the exact descent-ring theorem remains necessary. For B, finite-degree batches and the reverse reconstruction/dictionary are optional supplements. What must not be removed: lower fractional-power modes, resonant constants, zero strata, polynomial descent constraints.

## 7. Proposed final paper proof order

Paper using A: definition of B and quoted dichotomy -> precise GGV representative and literal family transfer -> active-gcd split and polynomial descent -> chart normalization and exhaustive projections -> uniform family collapse -> finite moments and triple root -> exact equality-order family exclusion -> NoB16 and B > 20. Place the bridge hypotheses before the algebraic exclusion.

Paper using B: definition of B and quoted dichotomy -> GGV polynomial normal form -> independent derivation of (3.8) and corrected necessary conditions -> zero/constant/linear cases and monicity -> residue identities and parameter split -> all-degree polynomial exclusion -> NoB16 and B > 20. Put the correction before any computation or theorem using the initial conditions.

## 8. Hostile controls each remaining lemma must survive

Uniform r-collapse: the Abhyankar pair (J(C,D) = C) defeats unqualified perfect-power arguments; the (32,48) near-Keller example fails J_11 = 0, a proof using fewer rows must not silently exclude it; Jacobian-zero compositions retain nonzero resonant tails and show why kernel constants cannot be dropped. Equality-order endgame: keep both roots of the family's leading quadratic, lower modes that re-enter below leading order, all moment integration constants, and the separate H != 0, H = 0 != alpha, H = alpha = 0 cases. All-degree ODE exclusion: retain mu_3 = mu_1 = 0, mu_2 != 0; both leading-coefficient branches; the d = 3 resonance; every weighted-projective chart; the known mu_0 = 0 homogeneous and d = 3 families must remain solutions. ODE normalization: GGV's example q = y^3 + 2, A = 1 - y^3 - y^6/4 satisfies the equation with mu_0 = 2, not the printed 1, but violates the required A(0) condition; any argument proving equation-only emptiness would be false. Literal coverage and descent: full polygon/face data with a nonconstant Jacobian must not be treated as a Keller pair; a chart polynomial need not descend; the completion control with Jacobian proportional to w has the wrong top form/descent data. Finite certificates and cross-route transfer: a unit ideal modulo one prime is not a characteristic-zero certificate; a characteristic-zero result needs the exact encoded system and normalization cover; an ODE degree result does not transfer through an unstated or unreviewed degree dictionary.

One especially important collapse control is the descended n = 5 witness A = r (r-w)^3 - (w-r)^2, B = r (w-r) + 1/3, F = A^2 + B, G = [F^{5/2}]_+ - (5/24) A. It has the prescribed leading/descent data and J(F,G) = (5/8) r^2. Every positive w-row vanishes, yet the remainder condition used in the n = 3 argument does not follow. It is an exact falsifier of the proposed reuse of that intermediate implication.

Bottom line: the reviewed literal transfer and B16 bridge are not the present holes. Route A has two specific obligations: uniform collapse and the surviving equality-order family exclusion. Route B has one: universal polynomial nonexistence for the corrected normalized ODE system. The shortest publishable dependency structure is B, but that is a statement about proof dependencies, not evidence that its remaining theorem is easier.

---

## Controller's reconciliation with `main` after the snapshot (14 September, 13:50)

- 2A (equality-order family endgame): after the snapshot an Opus worker
  delivered `h2ii-family-equality-endgame-opus-20260914.md` (in review):
  AUTHOR PROOF under r-collapse that the residual systems at (5,7) and
  (7,10) are empty (exact fixed computations, both leading roots kept,
  lower modes retained as the free parameters, the source coefficient
  kappa/3 at [v^-3] I_1 closing), plus for all j the regularity at
  infinity, the grading, the mode count, and the reduction "emptiness
  follows from (Piv_j) + (Res_j)", two fixed-j polynomial properties
  verified at j = 2, 3 with no closed form yet. 2A is therefore reduced
  to those two properties uniform in j, not closed.
- 1A (uniform collapse): still OPEN; an Opus worker is on the uniform
  family statement with the audit's controls (the n = 5 witness, the
  (32,48) near-Keller control, the Abhyankar control) added to its packet.
- 1B (all-degree ODE): still OPEN; an external worker holds the packet
  `packets/ggv-ode-all-d.md`, amended with the audit's branch warning
  (mu_3 = 0 must not be divided away; y-translations are not free).
- The d = 5..8 fixed-degree results and the dictionary stay "in review /
  evidence" in PLAN, as the audit requires; no milestone is reported from
  them.
- Paper skeleton: PLAN section 1 now carries the audit's minimal lists
  A1-A6 and B1-B3 as the B16 proof skeleton and the "not mandatory"
  list as the paper's dependency policy (also the load-bearing filter for
  the Lean track).
