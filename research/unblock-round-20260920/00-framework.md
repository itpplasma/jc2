# Framework note for the unblocking round (read first)

Author: coordinator (Fable), 20 September 2026. Everything here is either classical, proved in the repository at the cited node, or marked (F) = derived by the coordinator today and UNREVIEWED. Agents must not treat (F) items as established: test them, prove them, or refute them.

## 1. Setting

P,Q in B = C[x,y], J(P,Q) = 1 (over C, J nowhere zero iff J constant, so "etale" = "Keller"). F = (P,Q): X = A^2 -> T = A^2. A = C[P,Q], K = Frac A, L = Frac B, mu = [L:K] (generic fibre cardinality; NOT a polynomial degree). Write deg P = K r, deg Q = K s with gcd(r,s) = 1, r < s or r = s = 1 (r = s = 1 iff deg P = deg Q); Heitmann: K = gcd(deg P, deg Q) >= 16 for a counterexample.

Cbar = integral closure of A in L, Y = Spec Cbar. Zariski: Spec B -> Y is an open immersion; pi: Y -> T is finite of degree mu. Y minus Spec B = union of the missing divisors E_1..E_s (affine rational curves, since they lie in the boundary of a completion of A^2). E_j -> h_j := pi(E_j) is finite of degree f_j (residue degree) with ramification index e_j along E_j. The nonproper set S_F = union of the h_i (i = 1..k). Missing weight over h_i: m_i = sum_(j: h_j = h_i) e_j f_j; retained degree d_i = mu - m_i. Sigma := F^(-1)(S_F) in X.

Classical facts (repository registry ids in brackets):
- Jelonek 1993 [JEL93-T15]: S_F is empty or a curve whose components are polynomial curves (images of nonconstant polynomial maps A^1 -> A^2). So h_i^nu = A^1 and h_i has one place at infinity.
- Chau 1999/2004 [CHAU04-T1, C1, C2]: each h_i is parametrized as xi -> (a xi^(m'_i r) + lower, b xi^(m'_i s) + lower) with one integer m'_i >= 1; all components share ONE point at infinity, the point [0:1:0] of the Q-axis direction when s > r. Consequently deg_P(h_i) := degree of P|_(h_i^nu) = m'_i r and deg_Q(h_i) = m'_i s.
- No curve is contracted by F (if g=0 maps to a point then g | J). Every component of Sigma dominates some h_i.
- F is a local analytic isomorphism; Sigma -> S_F is a local isomorphism onto its image, so Sigma has, over each point p of S_F, n_p points each locally isomorphic to (S_F, p).
- Automorphism iff mu = 1 iff S_F empty iff F proper iff F injective (Ax) iff no missing divisor.
- Every fibre component C of P = c is a smooth affine curve (dP nowhere zero) and Q|_C is unramified (dP wedge dQ nowhere zero).
- Suzuki 1974 / Ha-Le 1984 (registry at bibliographic depth; treat as imported hypothesis and cite): for any polynomial P in two variables with finitely many critical points, chi(generic fibre) = 1 - mu_tot - lambda_P, where mu_tot is the total Milnor number of the affine critical points (zero for Keller P) and lambda_P = sum_c (chi(F_c) - chi(F_gen)) >= 0, summed over atypical values.
- (E2) [R30_Y2_GLOBAL_MISSING_SHEET_EULER_IDENTITY, INDEPENDENT-PASS with scope]: if the E_j are disjoint smooth affine lines and the h_i have normalization A^1, then mu - 1 = sum_j e_j f_j + sum_q epsilon_q with local excesses epsilon_q >= 0; hence sum_i m_i <= mu - 1. Per component m_i <= mu - 1 [R30_Y2 budgets].
- Residue theorem [R17_LIOUVILLE_RESIDUE_INVARIANT, INDEPENDENT-PASS]: Q dP + x dy = dR is exact, so Res(x dy) = 0 at every puncture of every fibre branch.

## 2. The passport

For a hypothetical counterexample record: k; for each i: m'_i, m_i, d_i = mu - m_i, the singularities of h_i and the intersections between components; the special points Sp (singular points of S_F together with points over which the fibre count n_p differs from the generic d_i of the component through p), with branch counts b_(i,p) and beta_i = sum_p b_(i,p); the components of Sigma with their genera and degrees; for each fibre P = c: the components C, chi(C), d_C = deg(Q|_C), escape multiplicity E_C.

## 3. Identities (F) to prove, test or refute

(E1) Hypothesis-free Euler identity. chi(X minus Sigma) = mu chi(T minus S_F) (finite etale cover), chi(Sigma) = sum_i d_i (1 - beta_i) + sum_(p in Sp) n_p, chi(S_F) = sum_i (1 - beta_i) + |Sp|. Hence

    sum_(p in Sp) (mu - n_p) = (mu - 1) + sum_i m_i (beta_i - 1).

General version for a dominant polynomial map that is a finite covering over T minus S' (S' containing the nonproper set and the discriminant): same formula with d_i = generic number of DISTINCT preimages over the component (cycles of the local monodromy), and n_p the number of distinct preimages. This general version is testable on non-Keller controls such as (x, y^2), (x, xy^m + y), (x, y^3 + xy).

(FIB) Fibrewise Riemann-Hurwitz. For every c and every component C of P = c, with g the genus of the smooth completion, n_inf the number of punctures, e_p the ramification index of Q at a puncture p:

    d_C = chi(C) + E_C,   E_C = sum_(p: Q(p) finite) e_p,   chi(C) = 2 - 2g - n_inf.

Proof: 2g - 2 = -2 d_C + sum_p (e_p - 1), ramification only at punctures, sum over Q-poles of e_p equals d_C.

(ESC) Escape identity for every fibre (F). For every c and generic d, |F^(-1)(c,d)| = mu (the line P = c meets S_F in finitely many points). Summing (FIB) over the components of P = c:

    mu = chi(F_c) + E(c),  E(c) := sum_C E_C.

Local computation at a point q of h_i on the line P = c, q a smooth point of h_i not on another component, with local intersection multiplicity I of the line and h_i at q: on Y near a point y of E_j over q, the fibre curve is z^(e_j) = s^I (units suppressed), which has g = gcd(e_j, I) branches each with Q-ramification e_j/g, total e_j. So each such q contributes m_i to E(c) regardless of I. Hence, away from singular points of S_F,

    E(c) = sum_i m_i nu_i(c),  nu_i(c) := number of distinct points of h_i on the line P = c,

and for generic c, nu_i(c) = deg_P(h_i) = m'_i r, so

    mu = chi(F_gen) + r W,  W := sum_i m_i m'_i,      and symmetrically  mu = chi(F'_gen) + s W

for the generic fibres of P and of Q. Corollaries (F): s (mu - chi(F_gen)) = r (mu - chi(F'_gen)); mu = chi(F_gen) mod r; with Suzuki-Ha-Le, mu - 1 = r W - lambda_P = s W - lambda_Q, so lambda_Q - lambda_P = (s - r) W >= 0, and the atypical values of P are contained in the critical values of P restricted to the components h_i together with the values at singular points of S_F, with jump chi(F_c) - chi(F_gen) = sum_i m_i sum_(q on h_i, P(q)=c) (I_q - 1) plus corrections at singular points of S_F. Since P|_(h_i^nu) is a polynomial of degree m'_i r on A^1, its total affine ramification is m'_i r - 1, so away from singular points of S_F: lambda_P = sum_i m_i (m'_i r - 1) + corr, and then mu - 1 = sum_i m_i - corr, which must be compared with (E2): corr = -sum_q epsilon_q <= 0. The singular-point corrections are the part to be worked out exactly.

If all fibres of P are irreducible (Kaliman form), chi(F_c) <= 1 for every c, so E(c) >= mu - 1 for every c: every fibre must carry escape multiplicity at least mu - 1. Taking c a value where the P-lines meet S_F in the fewest distinct points gives sum_i m_i nu_i^min >= mu - 1.

(TOP) Monodromy formulation. rho: G = pi_1(T minus S_F) -> S_mu transitive; the meridian of h_i acts with cycle type (1^(d_i), e_j^(f_j) for j over i) where the fixed points include the retained sheets (missing unramified sheets are also fixed points); H = rho^(-1)(Stab(1)) = pi_1(X minus Sigma); filling Sigma kills pi_1, so H is normally generated by the lifts g m_i g^(-1) of meridians at fixed points with rho(g)(1) fixed by rho(m_i). Necessary condition (weakest form): the normal closure in H of {g m_i g^(-1) : rho(g)(1) in Fix(rho(m_i))} is all of H. For S_F a single coordinate line this forces mu = 1 (Z acts transitively only as a full cycle; then Sigma is empty and A^2 would cover C* x C). For S_F = {x^a = y^b}, gcd(a,b)=1, G = <u,v | u^a = v^b>; for the cusp x^2 = y^3, G is the braid group B_3 = <x,y | xyx = yxy> with u = xyx, v = xy and meridian m = x = v^(-1) u.

## 4. Filter for ideas (apply before executing)

An idea is admissible only if: (a) its conclusion is not equivalent to JC2 for the pair (no "force the primitive", "force O = 0", "force SV", "force TR-Keller"); (b) it uses the Keller hypothesis in a named place (etaleness, non-contraction, dP wedge dQ nowhere zero, exactness of Q dP + x dy, constancy of the Jacobian); (c) it has a finite decisive test (an identity to verify on explicit controls, a finite enumeration, a proof of bounded length) that an Opus agent can run today; (d) it is not already refuted in docs/route-ledger.md or docs/proof-graph.yaml blocked_inferences (grep the mechanism words). P-only arguments are killed by Briancon's polynomial; fixed-jet arguments by the arbitrary-depth shadow family (r24 note 09); rational or localized J=1 pairs are controls, not sources.

## 5. Standing controls

Identity (x,y); shear (x, y + x^N); non-Keller quasi-finite F_m = (x, xy^m + y) with J = 1 + m x y^(m-1); G_N = (xy, y^N); Briancon's critical-point-free polynomial (top form x^4 y^6); Kummer rational pairs P = C^r, Q = C^s + Z/(rC^(r-1)) with C = x(1+xy), Z = y/(1+xy); the common-power pair P = H^3, Q = H^5 (J = 0); the Kulikov surface (unramified degree-3 map from a factorial simply connected rational affine surface to A^2; see R30_SOURCE_COHOMOLOGY_GLOBAL_CONTROL) as the only known etale non-finite map onto A^2 from a surface with constant units.

## 6. Output contract for every packet

Header: title, author route, status (PROVED-HERE / EXACT-COMPUTATION / REFUTED / OPEN), what is new, what it does NOT claim. Then: exact statement with quantifiers; proof or computation; controls run (positive, negative, mutation); first unsupported step if any; literature comparison (which classical theorem this is or refines; mark memory-based statements "verify at theorem level"). Scripts go next to the packet in the scratchpad with their exact output pasted. Never exceed 300 lines per tool call or per response; write files in sections. Never modify the repository.
