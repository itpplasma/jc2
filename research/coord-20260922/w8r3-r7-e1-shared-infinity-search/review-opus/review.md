# Review: R7, E = 1, shared infinity, cusp u (2,5)-nodal (w8r3-r7-e1-shared-infinity-search)

| Card | |
|---|---|
| Verdict | **INDEPENDENT-PASS-WITH-SCOPE** (EXACT-COMPUTATION-SCOPED): for the two explicit W, pi_1(C^2 \ W) = Z x B_3 with the Gamma_1 meridian central. Theorem P (IPWS) therefore excludes every E = 1 Keller datum with this W, for every mu, not only mu = 5..7. The result is not an exclusion of the shared-infinity stratum. The "claimed-exclusion" flag holds only at these two points. |
| Object | proof.md sha256 `573a4d4d5818...`, algebra.sage `da613a03b38b...`, pi1.sage `a9d6dd738fc4...`, pi1_raw.sage `3a290ff615bc...`, pi1_choice2.sage `5339c8693a6a...`. Base HEAD bb12a918. The files are untracked. |
| Decisive step | The Gamma_1 meridian is central in pi_1(C^2 \ W). I reproduced it with my own braid monodromy (numpy root tracking + Zariski-van Kampen + GAP Tietze), which does not use Sage or sirocco. |
| Oracle (mine) | review-opus/bm_oracle.py, analyse.g, control.g. G1, G1b (choice 1, two base points) and G2 (choice 2) all simplify exactly to <f1,f2,f3 \| [f1,f2],[f1,f3], f2f3f2=f3f2f3>. Both Gamma_1 fibre generators map to f1. |
| Consumer | Theorem P / P.4 (w7r1, IPWS by w7r1 review-opus). The hypothesis [rho(N_0), rho(N')] = 1 holds for every rho because N' is central. |
| Defects (non-fatal) | (1) The section 3 Python brute force has no file in the directory, so it cannot be reproduced. My GAP enumeration replaces it. (2) The explanation "nodes merge the meridians" is wrong: the half-twist at Gamma_1's branch point x = a1 identifies them. (3) "gcd(f0,f0_x,f0_y)=1" does not show the singular point is unique; that fact is trivial for y^2 = x^3. (4) In choice 1 the branch point (1,1) of Gamma_1 lies on Gamma_0, a transverse, non-generic fibre that the proof does not notice. It is harmless (see section 2). |
| Controls | C* x C: fails at P.4, because without (B1) b need not fix a sheet. In section 3 this is the step "a transposition fixes mu-2 >= 3 points", whose meridian type comes from (B1). C3: there is no plane-curve complement, so the pi_1 computation does not exist (section 2 does not apply). Briancon and Henon: no rho (vacuous). RK: no single-cycle a (P.1). Validation of my own oracle: see section 3. |
| Scope | Two rational parameter points of one equisingular type. Nothing is claimed for the stratum, equal kappa, or other types. Whether this W occurs as the ramified locus of any Keller map is not addressed. |
| First gap | The whole shared-infinity class remains OPEN (author's section 5; w7r1 section 4 survivor mu = 6). Suggestion: my extra test (cusp u the parabola y = x^2/4 + 1/3, also through [0:1:0]) also gives Z x B_3. Centrality may be forced whenever Gamma_1 has y-degree 2, via the branch-point identification. That is a candidate lemma, not proved here. |

## 1. Algebra (reconstructed by hand)

Gamma_1: x = t^2 + a1, y - b1 = t(t^4 + p t^2 + q), so f1 = (y-b1)^2 - (x-a1) g(x)^2 with
g = (x-a1)^2 + p(x-a1) + q. My oracle asserts f1(param) = 0 symbolically, and f1 is monic in y
(so is f0), which makes the projection to x proper and affine Zariski-van Kampen applies with no
relation at infinity. The parametrization is immersive (y'(0) = q != 0). The only fibre coincidences
are t' = -t with t^4 + p t^2 + q = 0: t = +-1, +-2 (choice 1) and +-2, +-3 (choice 2). These nodes are
transverse because y'(t) = -6, 24 and -40, 90 are nonzero, and slopes at t and -t are opposite.
At infinity Gamma_0 is smooth with a flex, z = x^3, and the Gamma_1 branch is (x,z) = (s^3, s^5 + ...),
so the contact is 5 and Bezout gives 15 = 10 + 5, as claimed. A simple root of Res_y (both curves
monic in y) means intersection multiplicity 1, so the squarefree check does certify transversality.
I reran algebra.sage and got deg Res = 10, gcd = 0 for both choices.

## 2. pi_1 (independent oracle)

bm_oracle.py computes the discriminant exactly in sympy (13 points for choice 1, because x = 1 is both
Gamma_1's branch point and an intersection at (1,1); 14 for choice 2). It builds straight-segment
lassos from a random base point. These are admissible: each segment's clearance from the other points
is checked, and distinct directions give a free basis. It tracks the 4 fibre roots adaptively,
requiring step displacement < 0.2 x root separation, and reads the braid words off the real-part
order, with a positive half-twist when the right strand passes above. The relations beta(g_i) = g_i
come from the Artin action. A global mirror or composition-order convention does not matter, because
the curves are real.

GAP (IsomorphismSimplifiedFpGroup, an exact Tietze transformation) gives, for G1, G1b and G2 alike,
Z x B_3, with the images of the fibre generators [f1, f2, f3, f1] and labels [Gamma_1, Gamma_0,
Gamma_0, Gamma_1]. So the Gamma_1 meridian is exactly central. The author's sirocco output (I reran
pi1_choice2.sage: x0 central, x1/x2 braided, (0,0)) agrees.

Limitation: the tracking is floating point, not interval-certified. Sirocco is interval-certified,
and the two code paths agree exactly on three runs, which is sufficient for EXACT-COMPUTATION-SCOPED.

## 3. Consequence and my own enumeration

analyse.g checks every transitive permutation representation of index <= 6 (53 of them). The Gamma_1
meridian commutes with every generator in all of them (0 violations). For mu = 3..7, the number of
transitive tuples with all four meridians sent to transpositions is 0 for all three presentations.
Positive control: with Gamma_1 sent to () and Gamma_0 to transpositions there are 6 transitive S_3
tuples, so the relation evaluator is not vacuous. The low-index counts equal those of an explicit
Z x B_3 presentation: 53 (index <= 6) and 67 (index <= 7).

Oracle validation (bm_oracle_test.py, WTEST=...):
- y(y - x^2), a tangency, gives (ab)^2 = (ba)^2, which is nonabelian and correct. So the oracle
  does not manufacture commutation.
- The cusp together with the generic line y = x + 3 gives Z x B_3, as Oka-Sakamoto predicts.

The structural argument (a central element of a transitive group is semiregular, and a transposition
fixes points) is P.4 itself. It is valid for all mu >= 3. The mu = 5..7 enumeration adds nothing.

## 4. Applicability and dependency closure

The consumer is Theorem P (IPWS, w7r1 review-opus; its S1/S3 inputs are AP, as that review
records). The computation removes Theorem P's only hypothesis for these W. The Keller content is
unchanged: P.1 (single-cycle a) and P.4 ((B1) fixed sheet). No new bridge into an actual Keller pair
is claimed, and the two W are test curves, not derived from a Keller map. The result therefore
certifies two P*-kills only. The R7 shared-infinity cell stays OPEN.

Reproduce (each run under 10 s): `python3 bm_oracle.py {1|2} G{1|2}.g [seed]`, then in GAP
`Read("G1.g"); Read("analyse.g");` and `Read("control.g");`.
