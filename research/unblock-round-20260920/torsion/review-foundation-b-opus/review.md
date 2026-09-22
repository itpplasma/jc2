# Fresh review of the note-47 foundation, items 4-7 (torsion/27, 28 s.1, 28 s.2, 29)

- Object: the proposed items 4-7 in `PROPOSED-STATUS-20260921.md`, i.e. torsion/27 (`pi_1(X^(r,d))=Z`, d>=2), 28 s.1 (Theorem 1, cusp cells), 28 s.2 (Theorem 2, ordinary members), 29 (fixed-p strata). Lemma S, the two ZvK presentations and Lemma L are inputs.
- Item 4 (27): INDEPENDENT-PASS-WITH-SCOPE, conditional only on Lemma S.
- Item 5 (28 s.1): INDEPENDENT-PASS-WITH-SCOPE, conditional only on Lemma S (graph-dual `B_(r+1)` taken from note 25 s.2).
- Item 6 (28 s.2): INDEPENDENT-PASS-WITH-SCOPE, conditional on Lemma L (generic-direction form) and the presentations. One step needs a repair; the repair is supplied below.
- Item 7 (29): CONDITIONAL / partial FAIL. The mechanism passes. Two of the six certified rows certify a different stratum from the one named: `tacnode35` and `E6_57`.
- Scope: coprime `1<r<s`, finite singularities only, one fixed type. Items 4 and 5 hold for every `(r,s)`. Items 6 and 7 need `gcd(r,s)=1`. Nothing here is a Keller or source statement.
- First bad bridge: torsion/29 s.2 table rows 1 and 6 and the s.3 member list: `sage/strata_slice_certificate.sage` never checks the conditions on `p` (`p'(xi_i)!=0` for a tacnode, `p'(x0)=p''(x0)=0` for `E_6`).
- Dependencies still unreviewed here: Lemma S, Lemma L, and the presentations (reviewed in parallel). Also not reviewed: the SIROCCO `Z` for `cusp_D5_34` (29 s.4), the joint-strata rows I did not replay, and the abelian-complement consumer.
- Residual list (graph duals, non-ordinary, m'>1, reducible): complete as a partition, with two provisos. Import I1/G0 must hold. The `r=1, m=1` leaf (smooth graph `y=q(x)`) is outside items 4-7 and is closed by C/242. See s.5.
- Reviewer: fresh Opus agent, not the author. Base `1aba0f70`. Blobs: 27 `6f5a1438`, 28 `4453ca51`, 29 `4cfa153c`, strata script `ac4a7bcc`, all clean in the worktree.

## 1. Item 4: torsion/27, `pi_1(X^(r,d)) = Z` for d>=2

I rebuilt the proof. `p_0 = xi^r - 1` is fixed. `Q_b(p_0)` is linear in `b`. The slice over the base line `b_0 + t xi` is therefore `C^2` minus the `r` lines `v = A_j + t B_j`, where `v_j = -Q(omega^j)`. That formula is simply `Res(p_0, Q+v) = prod (Q(xi_j)+v)`.
- `B_j = -r omega^j/(r+1)`: the slopes are distinct, so no two lines are parallel.
- For d=2 the points `(B_j, A_j)` lie on the irreducible parabola `A = kappa B^2`, so no three are collinear. For d>=3 the collinearity determinant is affine in the parameter, and its leading coefficient is that parabola determinant. For r even, `j` and `j+r/2` give the points `+-B` on the parabola. These are distinct, so the argument still holds.
- The projective closure is r+1 lines, the line at infinity included, with only double points. Its complement has `pi_1 = Z^r` (Zariski/Hattori).
- Lemma S applies because the slice contains whole fibres and the base line leaves `Bif` for generic `t`. `H_1 = Z` because the incidence variety `{(b,p,xi): p(xi)=0}` is irreducible.
- The `d=1` control is correct: every `B_j = p_0(0)`, so all lines are parallel. The group is `B_(r+1)` via `X^(r,1) = X_xi x C` (the shear in `b_0`) and `L_B = Poly_(r+1)`.
- The corollary is Lemma L as stated in note 26. Item 6 supersedes it for ordinary members.

Independent oracle: `oracle_cells.py`. It does exact arithmetic in `Q(omega)` modulo `Phi_r`. It computes the punctures by integrating `w(b_0 + t m)` directly and never uses the note's closed forms.

## 2. Item 5: torsion/28 s.1, every non-graph-dual cell has group Z

I rederived the witness. Take `w = xi^c` and `a = r xi^(r-1-c)`, so `p = xi^r - 1`.
- The exponents are admissible. For `c<=r-2`: `k = r-2-c` lies in `[0, e-1]`, and `k' = r-c <= e-1` when `s>=r+2`. For maximal cells, `k=1` and `k'=2`.
- `B_j = -omega^(j(r-1))/(r-1)` are distinct.
- For `s=r+1` the points lie on the hyperbola `xy = 1/((r-1)(r+1))`.
- Otherwise the gamma-coefficient of each triple determinant is that hyperbola determinant. The determinant is affine in gamma, because the formula is linear in the `A`-coordinates.

Every step checks out, including the non-coprime `(r,s)` for which Theorem 1 claims `Z`. Oracle results: `python3 oracle_cells.py 9 15` gives 368 cells, 0 failures (the author's count); `oracle_cells.py 12 22` gives 1034 cells, 0 failures.

Two controls confirm that the oracle can fail: including the graph duals (`e=1`, `m=1`), all 5 with `r<=6` FAIL because their slopes coincide; a deliberately bad witness `k' = 2r-2-c` (`A1` proportional to `B`) gives 98 failures. The claim that graph-dual cells have group `B_(r+1)` is note 25 s.2 (d=1). It is classical. I checked only the identification `Y^(r,r+1,r-1) = X_xi x C`.

## 3. Item 6: torsion/28 s.2, Theorem 2 (ordinary members)

The (a) coprimality step is correct. A whole `u'`-line inside `Bif` would force a non-birational parametrization, which is impossible when `gcd(r,s)=1`.

The (b) generic-direction step is correct. For `alpha != 0`, `beta p - alpha q` has degree s with constant leading coefficient. `Res_xi(u' - l_1, v' - l_2)` is then a nonzero constant times a polynomial monic of degree s in `v'`, so no puncture escapes. The base `(w,a,b)` stays affine.

**Repair of the count step.** The note asserts that "the generic member of the cell has the same singularities and count". The note does not prove this, and the proof does not need it. Replace it with an upper bound that holds for every member of the cell.
- Every singular point has `delta>=1`. The affine delta is `(r-1)(s-1)/2` for every coprime member, because the branch at infinity is `(tau^(s-r), tau^s)` with `gcd(s-r,s)=1`. So there are at most `delta` singular points.
- Tangency points at smooth parameters are roots of `beta a - alpha b`, which has degree `s-1-c`.
- Hence every member has at most `delta + s-1-c` distinct `Bif` points on its `u'`-line.

An ordinary member attains this bound for a generic direction. An `A_2` point forces `gcd(p',q')` to vanish to order exactly 1, and only at cusp parameters, so `w = gcd`. Then `a` and `b` are coprime, the generic pencil member is squarefree and avoids the cusp and node parameters, and finitely many bitangents and bad directions are avoided.

The number of distinct `Bif` points is lower semicontinuous, so the generic count equals this maximum. The member is therefore off `Sigma_(alpha,beta)`, and Lemma L gives the equality of groups. This also covers members whose singular points share a `u`-coordinate.

Sanity oracle: `oracle_count.py` takes random ordinary members of the cells `(3,4,1)`, `(3,5,1)`, `(3,5,2)`, `(4,5,2)` and `(3,4,0)`. Using the `v'`-discriminant of the exact resultant in a random direction, it finds 5, 7, 6, 8 and 6 singular fibres. That is exactly `delta + s-1-c` in each case.

Theorem 2 overlaps the reviewed `C_20260921_ORDINARY_COPRIME_EXCLUSION` (C/127-128). It is a second proof of the group statement and adds no new excluded class.

## 4. Item 7: torsion/29, fixed-p strata

The mechanism is correct: the conditions are affine-linear in `q` for fixed `p`, `Y_L` is monic in `v`, `H_1 = Z` (the incidence `L x C_xi` is irreducible), and Hattori gives the rest. I checked each condition formula; the `A_4` condition is the vanishing of the `e^3` coefficient, `q'''p'' - q''p'''`.

The member identification (s.3) holds with the same upper-bound repair as item 6. The prescribed closed conditions force `delta >= delta_0` at the prescribed point. They also force `beta p' - alpha q'` to vanish there to a fixed order (1 for a cusp or `A_4`, 2 for `E_6`), so the tangency bound is uniform over `L`.

`oracle_strata.py` replays the six logged certificates with 50-digit numerics and checks `m in L_0` and `q_0 in L` exactly. All pass by wide margins: the smallest triple determinant is 5.9. The certificates are therefore genuine for the spaces `L` that the script actually builds. The problem is that two of those spaces are not the named strata.

- **`tacnode35`:** `p = xi^3 - 3xi` and the pair `(2,-1)`. Here `p'(-1) = 0`, which violates the note's own hypothesis `p'(xi_i) != 0`. The tangency condition becomes `9 q'(-1) = 0`. The space built is a cusp at `xi=-1` with the branch from `xi=2` passing through it, which is `D_5`-type with `delta 3`. It is not a tacnode.
- **`E6_57`:** `p' = xi(xi-1)^2(xi+1)`. The double critical point is 1, not 0. At 0, `p''(0) = 1`, so the space built is an ordinary cusp whose tangent is parallel to `u`. It is not `E_6`.
- Consequently the s.3 claims "(3,5) with one tacnode" and "(5,7) with one `E_6` and nine nodes" are not certified at fixed p. The tacnode count is also wrong: `delta(3,5) = 4`, `delta(A_3) = 2`, so the member has 2 nodes, not 3.
- Two joint certificates (s.5) cover these gaps for their named data. `oracle_joint.py` replays `E6_joint_57`: `p'(0) = p''(0) = 0` holds and the slice is in general position (smallest determinant 527). It also replays `tacnode_joint_35_lam2`: `p'(0) = 2/3` and `p'(1) = 1/3`, both nonzero (smallest determinant 1.5e3).
- **Repair:**
  - Relabel `tacnode35` as the fixed-p `D_5`-type stratum on `(3,5)`, a valid new `Z` certificate.
  - Relabel `E6_57` as a cusp sub-stratum, already implied by item 6.
  - Add assertions for the conditions on `p` to `conds()`.
  - Rerun a genuine fixed-p tacnode on `(3,5)` and a genuine `E_6` at `xi=1` on `(5,7)`.
- The `triple45`, `E6_45`, `A4_35` and `A4_47` rows are correctly labelled and certified. The dimension-2 failures (`E6cusp45`, `cusp_node_same_u_34`) are only "no certificate", not evidence of a nonabelian group.

## 5. Is the residual list complete?

I used the exhaustiveness split of final-assembly/01 s.3. The components are `A^1`-normalized with birational degrees `(mr, ms)` and `gcd(r,s)=1`; this is import I1, whose passage is Gap G0.

- **Reducible D:** in the list. **Irreducible, m>=2:** "m'>1". This must include the `r=1` wall `(m, ms)`. There, ordinary members can be nonabelian: C/146 gives `(t^2, t^4+t^3)` with a `B_3` complement.
- **Irreducible, m=1, r>=2 (coprime):**
  - Singularities ordinary: covered by item 6, which gives `Z` and exclusion via the abelian-complement consumer, except the cell `c = r-1`, `s = r+1`, which is exactly the graph duals.
  - Otherwise: "non-ordinary". This includes coincidences such as a cusp with a branch through it (`D_5`).
- **`r = 1`, `m = 1`:** a smooth graph whose complement is `C x C^*`. None of items 4-7 covers it, and none of the four labels names it. It is closed separately by C/242 (coordinate-disjoint exclusion).

So the four labels, together with that one trivial leaf, partition all admissible divisors. The list is COMPLETE in that sense.

Item 7 does not shrink any label. It covers only finitely many certified sub-strata of "non-ordinary", and only for fixed p or fixed moduli. The finer note-47 E-list (R1 rigid heavy, decomposable p, exceptional monodromy, deepest special infinity, union levels) refines the non-ordinary, m'>1 and union labels. I did not review it.
