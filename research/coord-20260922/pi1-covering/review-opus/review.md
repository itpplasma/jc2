# Independent review: pi_1 covering packet (Theorems 0, 3(mu=3), 4, 5)

Fresh Opus reviewer (not author). Base `cd1684eb`, `proof.md` sha256 `d1dac492...`.
Own `indep_check.py` (sha256 `0b43dc7d...`, written without reading author code;
only the Sage pair presentation reused, regenerated identically) -> `indep_check.out`.

## Card

| Item | Verdict | Scope / first issue |
|---|---|---|
| Checkpoint 0 (cusp mu<=8, pair mu<=7) | ECS confirmed | 33/8/0 and 93/12/0 reproduced; cusp extended to mu<=11 (106/29/0) |
| Theorem 0 (conical branch curve, all mu) | INDEPENDENT-PASS-WITH-SCOPE | conical curves only; minor repair: use a smooth weighted norm |
| Theorem 3, mu=3 closing (A) | INDEPENDENT-PASS-WITH-SCOPE, conditional on Chau 2003 Cor. 3 (QC) or Lin-Zaidenberg | the audit's Abhyankar-Moh route has a real gap (audit items 2 and 4) |
| Theorem 4 (simply connected core, neg. definite, Sigma QHS) | INDEPENDENT-PASS-WITH-SCOPE | setup repair (SNC vs "iso over X_reg"); standard-level content |
| Theorem 5 (p-rank inequality) | INDEPENDENT-PASS-WITH-SCOPE | valid necessary condition; dominated per rho by note-19 T1-T3; B_4 data conditional on braid identifications |

## Theorem 0

Correct line by line: Gamma contains 0, is smooth off 0, C^2 \ Gamma = (S \ L) x R_{>0};
the vertex group is the whole (transitive) image, so o (degree mu) is never in
X_R; a nontrivial meridian gives a ramified circle in K'; half-lives-half-dies
gives b_1 >= |K'| >= 1.
Minor repair: |u|^{1/a}+|v|^{1/b} is not smooth on the axes; take the norm N with
|u|^2 N^{-2a} + |v|^2 N^{-2b} = 1 (real-analytic off 0, strictly increasing on
orbits), making S smooth and L a smooth transverse link. Applicability to an
actual Keller normalizer: each component of pi^{-1}(Gamma \ 0) is a smooth
connected curve, locally equal to Z or disjoint from it (local model (z^m,w)),
so C^2 = X_R for some R; hence H_1(C^2;Q) != 0, contradiction.
Scope: the Keller consequence is known (Chau Cor. 3; conical curves are
contractible); new is the topological form for every transitive rho (settles
P-S03's cusp conjecture). Checked: every cusp rho with a fixed sheet, mu <= 11,
has b_1(filled) >= #ramified peripheral circles.

## Theorem 3, mu = 3 (A)

Steps 1-2 are correct given IPWS Theorem A and (B): s = 1, m = 2, no excess;
fibre degrees 2+1 make pi|Z a finite continuous bijection, so Gamma = S_F ~ C.
Closing (a), Chau 2003 Cor. 3 (quoted verbatim in the audit; E_f = A_f for
Keller), applies directly. Closing (b): Lin-Zaidenberg correctly stated; conical
Gamma has a transitive vertex group, one point of degree 3, contradicting Step 2.
Sources not re-read by me. Audit claim confirmed: audit Sec. 2.3 item 2 reads
Theorem A (Z has normalization A^1) as subsuming Orevkov 5.1-5.2 (smooth branch
germ), and item 4 concludes pi(Z) = A^1 abstractly. False inference: a finite
bijection A^1 -> Gamma may have cuspidal image (t -> (t^2,t^3)), so Abhyankar-Moh
does not apply as written. The frontier QC line "mu=2,3 from (B)+Abhyankar-Moh"
should cite Chau Cor. 3 / Lin-Zaidenberg (or Orevkov 5.1-5.2) for mu=3.

## Theorem 4

(a) H_*(Y,D) = H^{4-*}(C^2) gives H_1(Y) = 0, H^1(D;Z) = 0 (D is a tree of
rational curves), H_2(D) = H_2(Y) with the components as a Z-basis. Lefschetz
duality gives H_2(X~) = ker(H^2(Y) -> H^2(D_inf)) = D_inf^perp, of rank
s + #Exc. H = f^*(l_inf) has H^2 = mu > 0 and support D_inf. H_2(Y) is spanned
by algebraic curves, so NS = H^2 and Hodge index makes H^perp, which contains
D_inf^perp, negative definite. (b) The complement of a curve does not change pi_1
surjectivity, so pi_1(X~) = 1. (c) H_1(Sigma) = coker M by the pair sequence.
All correct. Non-decisive repairs: (i) a Z_i may be a unibranch cusp at a smooth
point of X, so "iso over X_reg" and "SNC" can conflict; drop SNC, since only
H^1(Exc_x;Z) = 0 is used (Theorem A (A1) injectivity, integrally) and blowups over
smooth points give L_x = S^3; (ii) Sigma connected follows from (F6); the
Hartshorne III.7.9 citation assumes a nonsingular ambient; (iii) choose Y as a
resolution of Xbar so Y -> P^2 is a morphism. Content is standard-level Hodge
index; excludes 0 of 28 covers.

## Theorem 5

Correct: Exc classes are part of a Z-basis of H_2(Y), so Lambda_E is primitive
of corank s in D_inf^perp; M_E is a principal block, so d_p coker M <= s +
sum_x d_p coker Lambda_x; Lambda_x presents H_1(L_x) (neighbourhood retracts to a
tree of spheres; L_x is the local branched cover by (F3)). s-bound: each Z_i ~ C
meets Sigma in one circle, ramified circles are missing, (B) gives sum m_i <= mu-1.
(i) Hodge index is not used (only H_1(X~) = 0 and the integral basis).
(ii) Per rho it is dominated by note 19: T1-T3 characterize actual sources and
Theorem 5 is necessary for a source, so it excludes nothing T1-T3 accept; all 13
B_4 exclusions are T1 exclusions already. Value: a framing-free, label-free
prefilter. (iii) Notes 01/02/12/17 and P-S03 treat Z_can or the curve plumbing,
not Sigma; no repository result implies Theorem 5. Orevkov 1990 not read at
theorem level: outside novelty unassessed.

## Independent computation (`python3 indep_check.py`, about 1 s, exit 0)

Own low-index enumeration, canonical relabelling, cellular chain complex of the
cover, ranks over F_p and exact rank over Q (no SNF/GAP/Fox). Controls: RP^3,
S^1xS^2, L(3,1), quaternion space, S^3 as classical. Cusp 33/8/0, pair 93/12/0
(none branched on both). B_4 (index <= 10, s1 fixes a sheet): 28 covers, all
Sigma QHS, p-ranks of H_1(Sigma) equal `full_end_gap.out` cover by cover
(p = 2,3,5,7); Theorem 5 or budget excludes 13, all at p = 2; covers 13-15 match
the text. B_4 rows stay conditional on the author-level braid identifications
(<s1,s2> cusps, <s1,s3> node, x = s1s2s3s1, y = s1s2s3), which I reused.
