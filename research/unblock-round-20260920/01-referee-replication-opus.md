# V-FABLE-conic-replication: adversarial replication of P-FABLE-conic-exclusion

Adversarial verifier (computational + literature lens), 20 September 2026. Target:
`P-FABLE-conic-exclusion.md` (Theorem F1, Cor. F1.1/F1.2, control 6(a)).
Read-only on `/home/ert/proj/jc2`; nothing in the repository was modified.

## 1. Verdict

**Computational check: CONFIRMED.** All 16 conjugacy classes of transitive
`rho: B_3 -> S_mu`, `mu = 2..6`, enumerated with all requested quantities.
`b_1(H) >= b` holds in every case (0 violations); `b > cbnd >= c` holds in every
case (`rho(m) != id` always, since `rho(x)=1` forces `rho(y)=1`). No
implementation error and no false half-lives-half-dies claim. The packet's own
example (`mu=3`, `rho(x)=(12)`, `rho(y)=(23)`) is reproduced exactly:
`rho(l) = id`, `b = 2`, `#Fix(rho(m)) = 1`, `c <= 1`, `b_1(H) = 2`.

**Literature: COLLIDES.** Theorem F1 and Corollary F1.1 are published, twice, and
one published proof runs through the same Lin-Zaidenberg normal form. See §5.

## 2. Method and independence

Script `V-FABLE-conic-check.py`, md5 `c85ce96f0c11d6fba0c78c7fa4a43646`;
Python 3, sympy 1.14.0, GAP 4.16dev. Enumeration is exhaustive over `S_mu x S_mu` with `aba = bab` plus transitivity,
then orbits under simultaneous `S_mu`-conjugation (no heuristic). `z = (xyx)^2 =
(xy)^3` is checked central, `l = z m^-6` checked to commute with `m` in every
representation, and `l` abelianises to `6-6 = 0`.

`b_1(H)` and `torsion(H^ab)` are computed four ways; all four agree.
(A) CW chain complex of the cover of the presentation 2-complex:
`b_1 = mu + 1 - rank_Q(d_2)`, torsion = invariant factors of `d_2` over `Z`
(valid since `ker d_1` is a free summand of `C_1`); SNF via sympy.
(B) Hand Reidemeister-Schreier: BFS transversal, `2mu` Schreier generators, `mu`
rewritten relators + `mu-1` tree relations, SNF; asserted equal to (A) each case.
(C) sympy `reidemeister_presentation` on the packet's own case: `b_1 = 2`, no
torsion. (D) **External oracle**: GAP `LowIndexSubgroupsFpGroup(B_3,6)` +
`AbelianInvariants`, independently reproducing both the *enumeration* (1,1,2,3,2,8
classes at index 1..6) and the *homology* (identical `(b_1,torsion)` multisets).

Controls. Positive: the cyclic covers match the trefoil Alexander polynomial
`t^2-t+1` for `mu=1..6` in rank *and* torsion (`Z/3`, `(Z/2)^2` = quaternionic,
`Z/3`, `0`, rank jump to 3 at `mu=6`). Mutation: relator `xyxyx^-1y^-1` (not a
knot group) yields `b_1 = 1 < b = 2` at `mu=3`, so the test is not an identity of
the bookkeeping. Faithfulness: `z` central / `l != 1` / `[l,m] = 1` are checked in
the *faithful* `B_3 -> Aut(F_3)`, not `Aut(F_2)` whose kernel is the centre.

## 3. Exact command and output

Run from the scratchpad `unblock/` directory:
`python3 V-FABLE-conic-check.py`. Output, 65 lines, complete, not truncated:

```
sympy 1.14.0 | gap: /usr/bin/gap
relator R = x y x y^-1 x^-1 y^-1   (xyx = yxy)
m = x, z = (xyx)^2, l = z*m^-6

[faithful Artin rep B_3 -> Aut(F_3) checks] {'sigma inverses': True, 'braid xyx=yxy': True, 'faithful: rep injective on <x> (x^k != 1 for k<=12)': True, 'z=(xyx)^2=(xy)^3': True, 'z central (commutes with x,y)': True, 'l = z m^-6 nontrivial': True, '[l,m] = 1': True, 'l abelianises to 0 (6-6)': True}

mu | rho(x)          | rho(y)          | cyc(rho(m)) | rho(l)     | #Fix | b | cbnd | b_1(H) | torsion
------------------------------------------------------------------------------------------------------------
2 | (1 2)           | (1 2)           | (2,)        | ()         |    0 | 1 |    0 |      1 | [3]
3 | (2 3)           | (1 2)           | (2, 1)      | ()         |    1 | 2 |    1 |      2 | []
3 | (1 2 3)         | (1 2 3)         | (3,)        | ()         |    0 | 1 |    0 |      1 | [2, 2]
4 | (2 3 4)         | (1 2 4)         | (3, 1)      | ()         |    1 | 2 |    1 |      2 | []
4 | (1 2 3 4)       | (1 2 3 4)       | (4,)        | ()         |    0 | 1 |    0 |      1 | [3]
4 | (1 2 3 4)       | (1 2 4 3)       | (4,)        | (1 3)(2 4) |    0 | 1 |    0 |      1 | [2]
5 | (1 2 3 4 5)     | (1 2 3 4 5)     | (5,)        | ()         |    0 | 1 |    0 |      1 | []
5 | (1 2 3 4 5)     | (1 3 5 4 2)     | (5,)        | (1 5 4 3 2) |    0 | 1 |    0 |      1 | [3]
6 | (3 4 5 6)       | (1 3 2 5)       | (4, 1, 1)   | (3 5)(4 6) |    2 | 3 |    2 |      3 | []
6 | (2 3 4 5 6)     | (1 2 5 6 4)     | (5, 1)      | (2 6 5 4 3) |    1 | 2 |    1 |      2 | [2]
6 | (1 2)(3 4)(5 6) | (1 3)(2 5)(4 6) | (2, 2, 2)   | ()         |    0 | 3 |    0 |      3 | []
6 | (1 2)(3 4 5 6)  | (1 3 2 5)(4 6)  | (4, 2)      | (3 5)(4 6) |    0 | 2 |    0 |      2 | [2]
6 | (1 2 3)(4 5 6)  | (1 2 4)(3 5 6)  | (3, 3)      | ()         |    0 | 2 |    0 |      2 | [2]
6 | (1 2 3 4 5 6)   | (1 2 3 4 5 6)   | (6,)        | ()         |    0 | 1 |    0 |      3 | []
6 | (1 2 3 4 5 6)   | (1 2 6 4 5 3)   | (6,)        | ()         |    0 | 1 |    0 |      1 | [2, 2, 2]
6 | (1 2 3 4 5 6)   | (1 4 3 6 5 2)   | (6,)        | ()         |    0 | 1 |    0 |      1 | [3, 3]
------------------------------------------------------------------------------------------------------------
classes: 16
(HLHD) b_1(H) >= b : violations = 0
(PKT)  b > cbnd (>= c) whenever rho(m) != id : violations = 0

[external oracle] GAP LowIndexSubgroupsFpGroup(B_3, 6): conjugacy classes
  of index-mu subgroups with AbelianInvariants, vs my enumeration+homology
  index 1: GAP 1 classes [(1, ())]
           mine 1 classes [(1, ())]   -> AGREE
  index 2: GAP 1 classes [(1, (3,))]
           mine 1 classes [(1, (3,))]   -> AGREE
  index 3: GAP 2 classes [(1, (2, 2)), (2, ())]
           mine 2 classes [(1, (2, 2)), (2, ())]   -> AGREE
  index 4: GAP 3 classes [(1, (2,)), (1, (3,)), (2, ())]
           mine 3 classes [(1, (2,)), (1, (3,)), (2, ())]   -> AGREE
  index 5: GAP 2 classes [(1, ()), (1, (3,))]
           mine 2 classes [(1, ()), (1, (3,))]   -> AGREE
  index 6: GAP 8 classes [(1, (2, 2, 2)), (1, (3, 3)), (2, (2,)), (2, (2,)), (2, (2,)), (3, ()), (3, ()), (3, ())]
           mine 8 classes [(1, (2, 2, 2)), (1, (3, 3)), (2, (2,)), (2, (2,)), (2, (2,)), (3, ()), (3, ()), (3, ())]   -> AGREE
  GAP disagreements: 0

[control +1] cyclic covers (a = b = mu-cycle): b_1 predicted by
  b_1 = 1 + #{0<=j<mu : Delta(zeta_mu^j)=0}, Delta = t^2-t+1 (roots = prim. 6th)
  mu=1: predicted 1, computed 1, torsion [] OK
  mu=2: predicted 1, computed 1, torsion [3] OK
  mu=3: predicted 1, computed 1, torsion [2, 2] OK
  mu=4: predicted 1, computed 1, torsion [3] OK
  mu=5: predicted 1, computed 1, torsion [] OK
  mu=6: predicted 3, computed 3, torsion [] OK
  control 1: PASS

[control +2] mu=1: H=G, b_1=1 (expect 1), torsion [] (expect []) PASS

[mutation] relator R' = x y x y x^-1 y^-1 (not a knot group); same l formula.
  first (mu,a,b,b_1,b) with b_1 < b under the mutated relator: (3, '(2 3)', '(1 2)', 1, 2)
  mutation control: PASS (test has teeth)

[sympy fp_groups spot check] packet case mu=3, rho(x)=(12), rho(y)=(23):
  sympy reidemeister_presentation -> (2, []) | our CW -> (2, [])

VERDICT: ALL CHECKS PASS
```

`b` = orbits of `<rho(m),rho(l)>` (boundary tori of `M`); `cbnd` = orbits of
`<rho(l)>` on `Fix(rho(m))`, an upper bound for the packet's `c` by Lemmas 2.1-2.2.

## 4. Adversarial reading of the table

1. **Zero numerical slack.** `b_1(H) = b` in 15 of 16 classes (exception: the
   regular cyclic `mu=6` cover, `b_1=3 > b=1`). The contradiction
   `c = b_1(M) >= b >= c+1` consumes Lemma 2.3 in full; the 3-manifold input
   contributes no margin, so Lemmas 2.1/2.2 are the load-bearing steps.
2. **`b > cbnd` is a genuine finite check.** With `rho(l) = 1` it degenerates to
   "a non-identity permutation has more cycles than fixed points"; with
   `rho(l) != 1` one `<a,l>`-orbit can absorb several `<l>`-orbits of `Fix(a)`, so
   it could fail in principle. Verified only for `mu <= 6`.
3. **(C5) is the cheaper filter.** (I1) forces `H^ab` torsion-free; only 5 of the
   16 classes qualify (`mu=3` (2,1); `mu=4` (3,1); `mu=6` (4,1,1); (2,2,2); cyclic).
   For a finite obstruction independent of Lemma 2.3, use (C5) - computed above.

Not verified and not claimed: (I1), (I2), (I3), Lemmas 2.1-2.2, and the reduction
of a quasi-homogeneous `S_F` to a link exterior. The trefoil tests only a
single-component `S_F`; the multi-component case needs the full link group.

## 5. Literature

Checked against primary text or an authoritative index today; none from memory.

**(L1) Direct collision with Cor. F1.1 and the irreducible case of F1.**
Nguyen Van Chau, *A remark on Vitushkin's covering*, Acta Math. Vietnam. **24**
(1999) no. 1, 109-115; Zbl 0951.14008 (review: R. Pardini); primary text read at
https://math.ac.vn/uploads/files/9901109.pdf, pp. 109-111. Theorem 1.1:
"*Let f be a polynomial map of C^2 with nonzero-constant Jacobian. Assume that
there exists a curve Gamma homeomorphic to the complex line C such that the map
f : C^2 - f^{-1}(Gamma) --> C^2 - Gamma is an unbranched covering. Then f is
bijective.*" Author's reformulation, p. 110: "*Every polynomial map of C^2 with
the exceptional value set E_f homeomorphic to the complex line C must have a
singularity.*" Stated ingredients: Lins-Zaidenberg, Abhyankar-Moh-Suzuki,
Orevkov's geometric-degree estimate - the packet's (I3) route. For a Keller map
`S_F` supplies the unbranched covering and `{u^b = v^a}`, `gcd(a,b)=1`, is
homeomorphic to `C`; so this *is* Cor. F1.1 clause 1 and the irreducible case of
F1. The repository already knew: `docs/reviews/ed7c4-audit-20260920.md` lines
23-31 cite it and call the cusp "a known-impossible polynomial calibration".

**(L2) Direct collision with Theorem F1 in essentially full generality.**
Nguyen Van Chau, *Two remarks on non-zero constant Jacobian polynomial map of
C^2*, Ann. Polon. Math. **82** (2003) no. 1, 39-44, DOI 10.4064/ap82-1-4;
preprint arXiv:math/0408048v1, p. 2 read directly. Theorem 2 verbatim: "*The
exceptional value set of a polynomial map of C^2 with non-zero constant Jacobian
can not be isomorphic to a curve composed of the images of some polynomial maps
of the form t |-> (t^k, q(t)), k in N, q(t) in C[t].*" Corollary 3 verbatim:
"*The exceptional value set of a polynomial map of C^2 with non-zero constant
Jacobian can not be a simply connected curve.*" Author's remark in between:
"*Simply connected curves are simple examples of such curves. This can be easy
deduced from Lin-Zaidenberg's theorem on simply connected curves (Theorem B in
[ZL]).*" Assessment: each component `{u^b = lambda_i v^a}` is the image of
`s |-> (s^a, c_i s^b)`, i.e. `(t^k,q(t))` with the *same* `k = a`; `{v=0}` is the
image of `(t,0)`; concurrent lines `{v = m_i u}` are images of `(t,m_i t)` after a
shear off `{u=0}`. Theorem 2 therefore subsumes Theorem F1 and all three clauses
of Cor. F1.1 and is strictly stronger (arbitrary `q`). The only configuration I
could not place inside it by an explicit automorphism is "both axes plus a
cuspidal family" - a marginal residue, not a new theorem.

**(L3) Checked, not the collision.** Orevkov, *On three-sheeted polynomial
mappings of C^2*, Izv. Akad. Nauk SSSR Ser. Mat. **50** (1986) 1231-1240 =
Math. USSR-Izv. **29** (1987) 587-596: sheet-count exclusion `mu != 2,3`.
Domrina-Orevkov, Math. Notes **64** (1998) 732-744, DOI 10.1007/BF02313031, and
Domrina, *...II. The general case*, Izv. Math. **64** (2000) no. 1, 1-33, DOI
10.1070/im2000v064n01ABEH000273 (short version Math. Notes **65** (1999) 386-389,
DOI 10.1007/BF02675082): `mu = 4` exclusions, orthogonal to F1. Chau, Ann. Polon.
Math. **93** (2008) 247-251 ("simple polynomials"): different hypothesis.
Zaidenberg-Lin, Soviet Math. Dokl. **28** (1983) 200-204: the input (I3).

**(L4) Method-adjacent; read before any topological novelty claim.**
A. G. Vitushkin, *On the homology of a ramified covering over C^2*, Math. Notes
**64** (1998) no. 6, 726-731, DOI 10.1007/BF02313030 (Crossref-verified;
Zbl 1407596, review paywalled) - branched-cover homology, same issue as
Domrina-Orevkov I. G. V. Egorov, *An example of a five-sheeted exotic covering of
C^2*, Math. Notes **71** (2002) 486-499, DOI 10.1023/A:1014875630302, and
*Branched coverings over C^2 and the Jacobian conjecture*, Math. Notes **76**
(2004) 161-169, DOI 10.1023/B:MATN.0000036754.34131.d8: exotic coverings meeting
the topological constraints without being polynomial - the controls showing
complement topology alone does not close JC2.

Three repository bibliographic corrections, all in
`research/general-pq-carry-20260911/nonproper-curve-singularities-20260913.md`:
line 102 miscites Orevkov 1987 as "Mat. Zametki 42 (1987)" (correct source in L3;
`notes/literature.md` line 46 has it right); line 108 attributes the 2004 Mat.
Zametki Jacobian paper to Bystrikov - it is **Egorov**, vol. 76, 161-169; §2.2
attaches arXiv:math/0408048 to Ann. Polon. Math. 84 (2004) - that item is
Ann. Polon. Math. **82** (2003) 39-44.

**Literature verdict: COLLIDES.** "Not finding is not novelty" does not apply: the
theorem was found, published twice, and proved through the same Lin-Zaidenberg
normal form. Cor. F1.2 (abelian complement) was **NOT FOUND** as a separately
stated theorem and may retain a little value, but for quasi-homogeneous `S_F` it
is already inside (L2). Novelty of Theorem F1: **NONE**.

## 6. Incidental finding (outside the assignment, blog-level only)
T. Tao, "A digestion of the Jacobian conjecture counterexample", 21 July 2026,
states the Jacobian conjecture is **false in dimension 3 and above** (credited to
L. Alpoge with Claude Fable 5) and explicitly that "*The conjecture remains open
in two dimensions*". Blog level only; no manuscript read, and `docs/literature.md`
does not record it. It does not affect JC2 but changes the state-of-the-art.
