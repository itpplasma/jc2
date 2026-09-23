# (RT1) source-plane homology identity; step (i) holds; step (ii) of Theorem 0' fails (sign of the bound)

- Claim: (RT1) for a noninvertible Keller map, b_1(U~) = c(D), b_2(U~) = h^1_c(D), b_3 = b_4 = 0; group form
  h_1(G; V_0) = c(D) - c(S_F), V_0 = Q^mu/Q, i.e. c(D) = c(S_F) + sum_{V != 1} mult(V) h^1(G;V). Step (i) HOLDS
  (= (F6), Zariski-Lefschetz; the Stein-handle route does NOT give it). Step (ii) FAILS as an implication: (i) gives
  h^1(G;V) <= h^1(pi_1 N;V), an UPPER bound. Balancing term: kappa := dim ker(H_1(N~;Q) -> H_1(U~;Q)) = e(D)+s-c(D) >= s >= 1,
  which is 0 exactly in the conical case (Theorem 0) and is otherwise supplied by the compact core. Theorem 0' OPEN.
- Status: (RT1) AUTHOR-PROOF; control values W, PP EXACT-COMPUTATION-SCOPED (Fox calculus vs factorization + duality);
  step-(ii) refutation AUTHOR-PROOF (bookkeeping identity below). No exclusion claimed.
- Base commit: 9ff330f9. R/ = research/coord-20260922/.
- Depends on: R/pi1-covering/proof.md Theorem 1 (F1),(F4),(F6) and Theorem 4(c) (Sigma QHS, used only for b_1(N~)=|K~|);
  genus-drop Theorem A (Z_i ~ A^1). Sigma / (4.2) / (B): the Euler half of (RT1) reduces to them (section 2).
- Controls: fold-cusp W fails (RT1)-with-retained by 1 at line (R2) (b_1(C^2 \ parabola) = 1); PP C* x C fails at (R2)
  by b_1(C*) = 1; RK G1 fails at (R2) via b_1(Omega) = 3 > b_2(Omega) = 2 (Lemma R); Henon mu=1: (RT1) reads 0 = 0,
  vacuous; Briancon: no cover, (RT1) undefined. C3 control: the ANALOGUE OF (RT1) HOLDS in A^3 (duality in C^n gives
  H_1 = Z^{c(D)} for any hypersurface), so (RT1) is NOT a dimension-two step; the plane enters only via (B)/Sigma.
- First gap: any contradiction must bound kappa (equivalently h_1(G;V_0)) from BELOW by Keller data at finite
  distance; homology of the end plus (RT1) plus Euler is a consistent system realized by the hypothetical space itself.

## 1. (RT1): statement and proof

Setting: F: A^2 -> A^2 Keller, mu >= 2, Gamma = S_F with components Gamma_1..Gamma_c (c = c(S_F)), G = pi_1(C^2 \ Gamma),
rho: G -> S_mu transitive (F1). D = F^{-1}(Gamma) subset A^2 (source), U~ = A^2 \ D, the connected mu-sheeted cover of
U = C^2 \ Gamma. X = normalizer, Z = X \ A^2 = Z_1 u ... u Z_s (all missing components, ramified or not).

**Lemma (duality).** For a closed subset D of an oriented n-manifold M, H_i(M, M \ D) = H^{n-i}_c(D) (Cech,
compact supports; check M = R^2, D = R: H_1(M, M\D) = Z = H^1_c(R)). Take M = A^2 = R^4, D an affine curve.
Since A^2 is contractible, H_i(U~) = H_{i+1}(A^2, U~) = H^{3-i}_c(D) for i >= 1. Hence
  (R1) H_1(U~;Z) = H^2_c(D) = Z^{c(D)}, one generator (the meridian) per irreducible component,
  (R2) b_1(U~) = c(D) = #R, the number of retained components (R = D),
  (R3) b_2(U~) = h^1_c(D), b_3(U~) = h^0_c(D) = 0 (no compact component), b_4 = 0.
**Transfer (Shapiro).** H_1(U~;Q) = H_1(U; Q[G/H]) = H_1(G; Q^mu) (H_1 with local coefficients only sees pi_1), and
Q^mu = Q + V_0, H_1(G;Q) = Q^c. Permutation constituents are rational, hence self-dual, so h_1(G;V) = h^1(G;V). So
  (RT1) c(D) = c + h_1(G; V_0) = c + sum_{V nontrivial irreducible} mult(V, Q^mu) h^1(G; V).
For c = 1 this is the task's "plus 1"; in general the constant is c(S_F), not 1. For mu = 1: V_0 = 0, c(D) = c. QED.
**Orbit form.** Irreducible components of pi^{-1}(Gamma_j) <-> orbits of G_j = rho(pi_1(punctured tube of Gamma_j^o))
(X normal, generic local model (z^m,w)); so sum_j #orbits(G_j) = c(D) + s. Thus (RT1) is the decidable test
  h_1(G; V_0) = #R - c(S_F),   #R := number of retained generic orbits (meridian fixed, kept in the source),
computable from (rho, R) by Fox calculus. Relation to note 19: T1 => H_1(X_R;Q) = 0 => retained meridians span H_1(U~;Q)
=> "<=". The "=" needs additionally that the classes of the D-components span H^2(X_R;Q) (Gysin sequence
H^2_D(X_R) = Q^{#R} -> H^2(X_R) -> H^2(U~)); for X_R = A^2 this is automatic, and T1+T2+T3 imply it (Ramanujam).
General form used for the controls: for any connected oriented 4-manifold X_R containing U~ with complement a
closed curve with #R components, b_1(U~) = #R - rank(H_2(X_R;Q) -> Q^{#R}) + b_1(X_R).   (R2')

## 2. What (RT1) adds, and what it does not

Euler half: chi(U~) = 1 - chi(D) (from (R1),(R3)) and chi(U~) = mu chi(U) = mu(1 - chi(Gamma)); with each Gamma_j a
polynomial curve this is chi(D) = 1 - mu + mu chi(Gamma). Writing chi(D) = chi(D^nu) - sum_P n^A_P (r_P - 1)
(n^A_P = source points over P, r_P branches; F etale so D ~ Gamma locally) gives chi(D^nu) = 1 - mu + mu chi(Gamma)
+ sum_P n^A_P (r_P - 1): the Riemann-Hurwitz form of (B)/Sigma (mu - n^A_P = sum of d_x over Z). Nothing new.
Betti half: b_1 = c(D) is the new equation. In terms of the full normalizer it is automatic: for X (b_1(X) = 0,
H_2(X;Q) = Q^s) formula (R2') reads c(D) = (c(D)+s) - rank(H_2(X) -> Q^{c(D)+s}), i.e. H^2(X;Q) -> H^2(U~;Q) is zero,
which holds because it factors through H^2(A^2) = 0. So (RT1) is a consequence of "retained filling = A^2" only;
it is a prefilter on (rho, R), not a new constraint on an actual map.

## 3. Controls for (RT1) (exact values: check_rt1_controls.py)

| control | computation | result | failing line |
|---|---|---|---|
| W = (z^3+wz, w), mu = 3, Gamma = cusp, G = B_3, rho -> S_3 | Fox: b_1(U~) = 2; oracle: F^*(27u^2+4v^3) = (w+3z^2)^2 (4w+3z^2), c(D) = 2 = b_1(C^2 \ D) by (R1) | retained R = residual parabola, #R = 1; b_1(U~) = 2 != 1 | (R2): defect = b_1(X_R) = b_1(C^2 \ crit parabola) = 1 in (R2') |
| PP u = z^m+w^2+w^3, v = w on C* x C | Fox, G = Z, rho = m-cycle, m = 2,3,5: b_1(U~) = 1 | D empty, #R = 0 | (R2) by b_1(C*) = 1 |
| RK G1 (Omega = C^2 minus 3 curves) | H_1(Omega) = Z^3, b_2(Omega) = 2 (R/r1-rk-controls-t123 card) | (R2') gives b_1(U~) >= #R + 3 - 2 | (R2) = Lemma R rationally |
| Henon (mu = 1) | V_0 = 0 | 0 = 0 | vacuous |
| C3 control | complement of a hypersurface in A^3: H_1 = Z^{#comp} by the same duality | analogue HOLDS | none: (RT1) is not 2-dimensional |
| Briancon | no mate, no cover | undefined | step (F1) |

W satisfies every group-level input used here except (RT1)-with-retained: transitive rho, Keller-type meridian
(transposition, one fixed retained sheet), (i) (pi_1 at infinity = B_3 onto), Sigma = S^3 a QHS. Consistent with
excess-cost: W passes all group tests and fails only where the source (C x C*) enters.

## 4. Step (i): pi_1(S^3_R \ L_inf) -> G is onto (holds; already (F6))

For R large, (C^2 \ B_R) \ Gamma deformation-retracts to S^3_R \ L_inf (Gamma transverse to large spheres).
Surjectivity is R/pi1-covering Theorem 1 (F6): a line l' close to l_inf lies in a tube T of l_inf with
T n A^2 = A^2 \ B_R and is generic for closure(Gamma) u l_inf (the generic lines form a dense open subset of the
dual plane, and lines near l_inf form an open set); Zariski's Lefschetz-type theorem gives
pi_1(l' \ (Gamma u l_inf)) ->> pi_1(P^2 \ (closure(Gamma) u l_inf)) = G. No one-place hypothesis is needed.
(This supplies item (3) that the sibling literature packet w5r1-lit-libgober-twisted-divisibility did not locate;
the citation is the repository's (F6), author level, not a checked page reference.)
The suggested Stein-handle route does NOT prove it: C^2 \ Gamma is built from its END by handles of index >= 2, but
the end of the Stein manifold C^2 \ Gamma contains the punctured tube of Gamma at finite distance (finite meridians),
not only (C^2 \ B_R) \ Gamma. So transitivity at infinity rests on (F6).
Consequence: rho_inf := rho|pi_1(N), N = S^3_R \ nu(L_inf), is transitive; N~ is connected.

## 5. Step (ii) fails: the bound goes the wrong way; exact balancing term

(a) Direction. A surjection pi_1(N) ->> G gives H_1(pi_1 N; V) ->> H_1(G; V) (five-term sequence) and
H^1(G;V) -> H^1(pi_1 N;V) injective. So (i) yields h^1(G;V) <= h^1(pi_1 N;V): an UPPER bound for the left side of
(RT1). A lower bound "h^1(G;Q^mu) >= non-retained circles" does not follow; in Theorem 0 it held only because
there pi_1 N = G (cone), so equality h_1(G;Q^mu) = b_1(N~) was available.
(b) Exact bookkeeping at infinity. Sigma (Fox completion of N~) is a QHS (Theorem 4(c)), so b_1(N~) = |K~|, the
number of preimage circles; each circle is a place at infinity of a component of pi^{-1}(Gamma). With Z_i ~ A^1
(Theorem A): |K~| = e(D) + s, e(D) = places at infinity of D, e(D) >= c(D). Put
  kappa := dim ker(H_1(N~;Q) -> H_1(U~;Q)) = |K~| - b_1(U~)      (surjective by (a))
         = e(D) + s - c(D) >= s >= 1                              by (RT1).
Conical Gamma: U~ = N~ x R_{>0} up to the cone point, so U~ is homotopy equivalent to N~ and kappa = 0; with
s >= 1 this is the contradiction of Theorem 0 (s = number of circles not in R). So Theorem 0 is exactly the
statement "kappa = 0 for cones".
(c) General Gamma: U~ = U~_core u (N~ x [R,inf)), and kappa is the rank of the classes of N~ killed in U~_core
(Mayer-Vietoris / pair sequence of (U~_core, N~)). Nothing at infinity bounds kappa: the whole system
{(RT1), (F6), Sigma QHS, Euler/(B)/Sigma} is satisfied identically by the hypothetical Keller space, because every
quantity in it is a Betti number of the actual pair (A^2, D) or of its end. Hence Theorem 0' cannot be derived from
(RT1) + (i) + (ii) + (B)/Sigma alone, for class (I) or in general. The first term that can balance is kappa, i.e.
the finite-distance part of h_1(G; V_0) = c(D) - c(S_F): (RT1) in group form, h_1(G;V_0) = #R - c(S_F), is a genuine
test on (Gamma, rho, R) but it needs the full G (braid monodromy at finite distance), not the knot group at infinity.
(d) W check: W is conical, kappa(W) = 0 (b_1(N~) = 2 = b_1(U~)), whereas the Keller formula with retained data
(e(D)=1, s=1, c(D)=1) demands kappa = 1: W fails at (b), the same defect as (R2).
(e) C3 control: (a)-(c) are dimension-free (duality in C^n, Shapiro, conic structure at infinity), so no step here
separates C^2 from the C3 control; the dimension-two input must come from (B)/Sigma or a finite-distance plane fact.

## 6. First gap (checkpoint reached; stop)

Needed: a LOWER bound on kappa-complement, i.e. on h_1(G; V_0), in terms of Keller data at finite distance, strong
enough to give h_1(G;V_0) > #R - c(S_F) (or an upper bound < it) for class (I) (nodes + cusps). Candidate inputs:
the Mayer-Vietoris over the nodes/cusps of Gamma (local groups G_P with the (4.2) counts) computing the twisted
Alexander-type rank h_1(G;V_0) from braid monodromy; the sibling scan w5r1-class2-nonabelian-rt1-scan is the
natural consumer of the group form of (RT1). Without such a finite-distance lower bound, (RT1) is a prefilter of
the strength "rational T1 plus span", not an exclusion.

## 7. Reproduction

`timeout 120 python3 check_rt1_controls.py` (sympy, exact; < 5 s). Method 1: Fox-calculus chain complex of the
permutation module (right-module convention, d2*d1 = 0 asserted). Method 2 (independent): factorization of the
pulled-back discriminant and Alexander duality (R1). They agree for W (2 = 2); PP values are Fox only, matched by
the geometric fact b_1(C* x C) = 1 (D empty).
