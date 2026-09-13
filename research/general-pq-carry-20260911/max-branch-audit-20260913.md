# Audit of `origin/max` (a7a4d2e) against `main` (1f414a9)

Route/handoff record subordinate to `PLAN.md`; it promotes nothing. Its
symbolic verifications (a7a4d2e control and variant, sparse Magnus-tail
control, first-nonscalar row, criticality point) were re-run at integration.

Date: 2026-09-13. Read-only audit; nothing in `/home/ert/proj/jc2` was modified.
Sources: `git diff main origin/max`, `git show origin/max:<path>`, an extracted
read-only copy of `origin/max` (hash-checked: every differing file is
byte-identical to `origin/max`), and `main` content read from the repository.

Rating scale used below: none / low / medium / high, for
(i) the g*Delta>2 universal producer G0/G1, (ii) the cuspidal cubic strata at
g*Delta=2, (iii) value as a hostile control the next wave must respect.

## 0. Branch topology and global facts

- Merge base is `6e089ad`. `main` has one commit past it (`1f414a9`, the two
  immersed-source Keller reductions). `origin/max` has 69 non-merge commits
  dated 2026-09-12 (`04998b2` .. `1782b75`), thirteen merges from main, and
  `a7a4d2e` (13 Sept, "Record opposite-boundary hostile control").
- The four `D` entries in `git diff --name-status main origin/max`
  (`immersed-source-cyclic-keller-reduction.md`,
  `nonmonic-immersed-squarefree-keller-reduction.md` and their checkers) are
  NOT max deletions: they were added on main in `1f414a9` after the merge
  base. max is simply behind main by that commit (its PLAN.md and proof graph
  lack the "Constructed Keller quotients for immersed source curves" section
  and the two `direct-immersed-*` nodes).
- Every one of the 69 max-only commits edited `PLAN.md` and
  `docs/proof-graph.yaml`, yet the tip differs from main in those files only by
  a7a4d2e's three lines. The merges from main overwrote max's own dashboard
  integration. Consequence: none of the 20 max-only notes has a PLAN entry or
  a proof-graph node on EITHER branch (verified by grep on `origin/max`). They
  are orphaned research files.
- main already ported seven max control clusters (PLAN "Retained controls and
  allocation": canonical Euclidean carry and the p=6,q=9 endpoint image;
  marked-factor divisibility; boundary-rho gluing withdrawal; full-Magnus chain
  rule before positive-part projection; moving spectral Kummer nonsquares;
  first-order balanced tangent/cokernel; fixed (8,12) carry-mode ideal
  control). Those files are byte-identical on both branches and do not appear
  in the diff. main's PLAN also states: "Endpoint-only E-ideal, one-step,
  valuation/count and unreviewed extra max claims are not promoted."
- Two main notes cite max-only notes by name (dangling on main):
  `balanced-scalar-invariant-factor-cut.md` ("read on max ad405fc ...
  second-bracket-resonance-control.md ... All formulas needed from that branch
  are restated below; importing or merging its other claims is unnecessary")
  and `polynomial-chart-keller-endpoint-divisibility.md` (applies its theorem
  to `two-ended-endpoint-normal-plane-jet-control.md`).
- main results that supersede large parts of max, all PROVED HERE and
  independently audited on main: the full primitive saturated 2:3 system
  (S),(J),(L),(D) is impossible; all coprime p,q and all Delta=1 pairs are
  excluded; the actual minimal counterexample has kappa0=0 and MONOMIAL
  endpoints Ahat(0,w)=w^(beta*p), Bhat(0,w)=w^(beta*q); alpha>1 or g>1 forces
  pure opposite leading edges. main's `polynomial-chart-keller-endpoint-
  divisibility.md` (AUTHOR PROOF, review pending) proves G^(a-i)|A_i from the
  full chart Keller equation for coprime a,b.
- All 27 max-side checkers (22 new, 5 modified) were run from the extracted
  copy; every one reaches its final "passed" line. Several are weak oracles
  (see D5 below).

## 1. Executive summary

### (A) Results on max worth porting to chris/main

1. The a7a4d2e opposite-boundary control, but with corrected scope and in a
   strengthened form. The recorded pair `P0=r^p, Q0=x-r^q` satisfies
   `C(r,P0,Q0)=C(r,x)`, an index-3 subfield of `C(x,y)`, so it does NOT
   satisfy the field identity `C(R,P,Q)=C(x,y)` that main has already proved
   for the actual cubic model; the live route is therefore not constrained by
   it. The variant `P0=r^p+r*w=(xy^3-cy)^p+(xy^2-c)`, `Q0=x-r^q` keeps
   A-membership, the leading forms `(xy^3)^p,(xy^3)^q`, `(P0^(1/p))_+=r`,
   integrality over `C[x,r]`, the same finite-Q branch with `v(r)=-3`,
   `v(y)=q-1`, `v(x)=-3q`, AND `C(r,P0,Q0)=C(x,y)`; it is still non-Keller
   (sympy-verified). Port the variant, and fix the broken PLAN sentence.
2. `two-ended-first-defect-transform.md` sections 1 and 5: the exact chart
   shear `Einf=-tau^(M+Mbar-1)E(1/tau,zeta/tau)` (infinity filtration is the
   zero-chart total degree, not the row index), exhaustively replayed. This is
   universal bookkeeping any two-ended G1 argument must respect. Relabel its
   Keller controls with coprime (a,b) before porting (see D3).
3. `first-nonscalar-hatted-row.md`: the general first-defect operator (11)
   with its retained zero/negative/exceptional strata, and the parameter
   countercontrol of section 5 (same endpoint, source, descent and scalar data,
   different first nonscalar rows). Exact checkers; symbolically re-verified.
4. The residue-type obstructions (`signed-strip-mixed-residue-obstruction.md`,
   `signed-strip-post-scalar-residue-obstruction.md`) as examples of
   determinant-sensitive tools, provided the "Keller residue certificate"
   premise is sourced to a main theorem first.
5. The nonprimitive delayed-row collision and all-c cancellation controls, only
   if the nonprimitive c_*>1 lane is ever reopened (main's audit says not to).

None of these advances G0/G1 or the cubic strata; all are controls or
bookkeeping lemmas.

### (B) Hostile controls worth keeping in view

- a7a4d2e control and its strengthened variant (A1): ring membership,
  bidegrees and the finite-Q/polar-R/polar-x valuation pattern do not force
  degree loss; determinant input is essential.
- `original-plane-nonprimitive-scalar-hostile-family.md`: endpoint powers at
  both ends, source invariance, coefficientwise descent and the exact scalar
  diagonal `F=w` all pass, yet the pair is non-Keller.
- `first-nonscalar-hatted-row.md` section 5 parameter countercontrol.
- `nonprimitive-all-c-delayed-jet-cancellation.md`: the pure fixed-mode
  lattice has identically zero weighted bracket (rank-zero formal branch).
- `nonprimitive-first-retained-mode-valuation.md` 4.1 and
  `nonprimitive-all-c-first-detector-cancellation.md`: delayed negative
  columns cancel the first retained-mode detector exactly.
- `second-bracket-resonance-control.md` sections 2, 4, 5: square identity plus
  every normalized bracket row admit degenerate one-variable, zero-Jacobian
  solutions.

### (C) Content already superseded on main

- `keller-forces-constant-magnus-tail.md`: duplicate of main's
  `finite-magnus-transverse-packet.md` section 2 (constants of d/dz, character
  zeta^Delta kills the integration constant), which is independently reviewed.
- `signed-strip-keller-chart-application.md` rewrite: main's unrestricted
  front end supplies the chart hypotheses and the stronger monomial endpoints.
- `two-ended-endpoint-normal-plane-jet-control.md`,
  `endpoint-transverse-normal-discriminator.md`,
  `endpoint-normal-original-plane-obstruction.md`: main's polynomial-chart
  theorem already shows no Keller completion retains those first jets.
- Every primitive 2:3 square-core item (`attained-infinity-slope-reduction.md`,
  `two-ended-normal-defect-support.md` section 8,
  `balanced-square-congruence-survivor.md`,
  `second-bracket-resonance-control.md`,
  `higher-band-wronskian-classification.md`, the
  `one-step-intermediate-bracket-transport.md` extension): the full primitive
  system is excluded on main; these remain valid but unused.
- `two-ended-nonprimitive-equivariant-saturation.md`: main's
  `cstar-kummer-endpoint-theorem.md` is the repaired statement.
- `endpoint-gcd-root-compression.md` sections 6-10, `quotient-hankel.md`
  section 6: endpoint-only/Euclidean lane that main's PLAN declined.
- `first-transverse-endpoint-tail-control.md`: fixed (6,9,Delta=1); Delta=1 is
  excluded.

### (D) Errors found

- D1. max `PLAN.md` line 537-541: a7a4d2e's insertion splits a sentence,
  leaving the orphan fragment "does not address the separate `g*Delta>2`
  producer."
- D2. a7a4d2e control: `C(r,P0,Q0)=C(r,x)` has index 3 in `C(x,y)` (the
  polynomial `xT^3-cT-r` is irreducible), so the control violates
  `C(R,P,Q)=C(x,y)`; it also has `Q0` identically zero on the branch, so it
  does not realize the recorded relation `(p-1)r+2b+l=0`. The claim "ring/
  valuation data alone do not force degree loss" is true but weaker than the
  PLAN wording suggests; see A1 for the repair.
- D3. `two-ended-first-defect-transform.md` sections 3 and 8 label the Keller
  controls `P=X+Y^2, Q=P^k+Y` with non-coprime `(a,b)=(2,4)`, `(2,8)`, `G=w`.
  Under the coprime normalization the theorem actually uses, they are
  `(a,b,d)=(1,2,2)`, `(1,4,2)`, `G=w^2`, where `G^(a-1)=1` and tangent
  divisibility holds vacuously. Section 8's "kills the unrestricted claim that
  bracket identities and two-chart polynomiality force common-root tangent
  divisibility" refutes a mis-normalized statement, not main's theorem.
- D4. `two-ended-nonprimitive-equivariant-saturation.md` section 2 re-derives
  the retracted positive-part endpoint mode lattice `r in (d/c_*)Z` from
  "UFD polynomiality" of a single endpoint symbol (AGENTS.md: do not reopen
  the old positive-part mode-lattice queue; main's c_* theorem: "does not
  recover an endpoint mode lattice from positive parts").
  `nonprimitive-all-c-delayed-jet-cancellation.md` lists that lattice under
  ESTABLISHED.
- D5. Checker degradation on max: `check_nonprimitive_beta5_e2_first_tail.py`
  replaced a sympy induction replay with vacuous dictionary assertions;
  `check_nonprimitive_first_retained_mode_valuation.py` replaced sympy pole
  checks with tautologies; `check_higher_band_wronskian_classification.py`,
  `check_keller_forces_constant_magnus_tail.py`,
  `check_two_ended_nonprimitive_equivariant_saturation.py` are arithmetic
  bookkeeping only; `check_signed_strip_post_scalar_residue_obstruction.py`
  assigns the residues it claims to verify; the added endpoint replay in
  `check_signed_strip_keller_chart_bridge.py` checks sufficiency while its
  comment says "forces".
- D6. `endpoint-gcd-root-compression.md` section 7 refers to "the hostile
  control above"; there is none in that file.
- D7. `first-transverse-endpoint-tail-control.md` calls `R_1=0` at row
  `x^(3(beta+1))` "pre-scalar"; for beta>=4 that row is at or beyond the scalar
  order `(p+q)Delta=15`. The conclusion survives because `R_1=0` is required at
  all orders, but the wording is wrong.
- D8. `signed-strip-mixed-residue-obstruction.md` asserts "the full Keller
  residue certificate requires the mixed residue (3) to vanish" without a
  source; residue invariance between descending (X,Y) expansions and formal
  (P,Q) expansions of fractional powers is the load-bearing step.
- D9. `attained-infinity-slope-reduction.md` assumes the leading relation
  `B_*^2=A_*^3` (8) rather than deriving it; because `B=(A^(3/2))_+` discards a
  negative part whose sigma_c-weight can equal the leading weight, (8) is a
  genuine extra hypothesis (the note admits this in section 4 only).
- D10. Process: max's dashboard integration was lost in merges; the review
  header of max's proof graph is behind main; max has no node for any of its
  own 20 notes.

## 2. PLAN.md and docs/proof-graph.yaml

### PLAN.md (max)

1. Claims: identical to main-at-merge-base plus one inserted sentence in the
   P1 section: "it must use the determinant: an explicit `A`-valued non-Keller
   control has the same source bidegrees and a finite-`Q` polar branch, so
   ring/valuation data alone do not force degree loss." No status label.
2. main: lacks this sentence; main additionally has the immersed-source
   section and updated P1 allocation row (1f414a9), which max lacks.
3. Scope: triple-root cubic model, g*Delta=2.
4. (i) none; (ii) low (a caution for the opposite-boundary classification);
   (iii) medium (see A1/D2).
5. Error D1 (broken sentence). The "Retained controls" list on both branches
   still says "boundary-rho gluing" although what was ported is its
   withdrawal (`chart-boundary-rho-countercontrol.md`); wording only.

### docs/proof-graph.yaml (max)

1. One string edit in `direct-dc2-full-moment-boundary-transfer.boundary`
   adding "an explicit A-valued non-Keller control shows ring/valuation data
   alone do not force degree loss". Parses (59 nodes).
2. main: lacks the sentence; has two extra nodes (`direct-immersed-source-
   cyclic-reduction`, `direct-immersed-squarefree-keller-reduction`) and their
   dependency edges, plus the `immersed_cubic_exclusion` field.
3./4. as PLAN.
5. No node exists for any max-only note (D10).

## 3. `dc2-full-moment-boundary-transfer.md` (M, a7a4d2e) -- the opposite-boundary control

1. Claim as written: "The descent ring and this valuation branch alone do not
   force a degree drop." For any q>p, `P0=r^p`, `Q0=x-r^q`,
   `x=w^2(c+rw)` lies in `A`, has r-degrees p,q, has a branch of `Q0=0` with
   `v(r)=-3, v(w)=-(q-1), v(y)=q-1, v(x)=-3q`, Q0 finite there, and
   `J_(r,w)(P0,Q0)=p r^(p-1)(2cw+3rw^2)`, so it fails the Keller equation.
   "Reusable hostile control against any argument using only A-membership,
   source bidegrees and finite-Q branch data; determinant-sensitive input
   remains essential." No evidence label is attached to the paragraph (the
   file header is PROVED at transfer scopes).
   Reproduction and verification (sympy, scratchpad `verify_a7a4d2e.py`):
   `r=xy^3-cy`, `w=1/y` give `x=w^2(c+rw)` and
   `A=C[r,rw,w(c+rw),w^2(c+rw)]=C[x,xy,xy^2,xy^3-cy]`, the affine-modification
   ring already audited on main. `J_(r,w)` matches for (p,q) in
   {(2,3),(2,5),(3,4),(4,7),(3,8)}; the plane Jacobian equals
   `-J_(r,w)/w` and is nonconstant. On `cw^2+rw^3=r^q` with `r=s^(-3)`,
   `w=u s^(-(q-1))` the leading balance is `u^3=1`, giving exactly the listed
   valuations (non-normalized when 3|(q-1); harmless).
2. main: no equivalent. main's PLAN already records "Regular R forces polar Q;
   finite Q leaves polar R and polar x"; the control adds the "no automatic
   degree loss" warning. Newer than main, not superseded.
3. Scope: triple-root cubic model `R=xy^3-cy` (alpha=1, beta=3, g*Delta=2),
   arbitrary q>p; universal in (p,q) inside that stratum.
4. (i) none: it says nothing about the g*Delta>2 producer. (ii) medium: it
   forbids one tempting shortcut in the live cuspidal triple-root task.
   (iii) medium, after repair: what it forbids precisely is inferring a
   proper right factor, a smaller Keller pair, or a contradiction from
   {P,Q in A, r-degrees (p,q), leading forms (xy^3)^p,(xy^3)^q, existence of a
   place with v(y)>0, v(Q)>=0, v(R)<0, v(x)<0} without using the Jacobian
   determinant.
5. Adversarial findings (D2): (a) `C(r,P0,Q0)=C(r,x)` has index 3 in
   `C(x,y)` (irreducibility of `xT^3-cT-r`, linear in r), so the control does
   not satisfy `C(R,P,Q)=C(x,y)`, which main proved for the actual model from
   global minimality; an argument using that identity is untouched by it.
   (b) `Q0` vanishes identically on the branch, so there is no "contributing
   Q term of order l"; the control does not realize `(p-1)r+2b+l=0`. (c) It
   is a composition through r (`P0=r^p`), a degenerate shape the actual model
   cannot have. Repair (A1): `P0=r^p+rw`, `Q0=x-r^q` fixes (a) and (c):
   `rw=xy^2-c` is an original polynomial and an A-generator, `rw` satisfies
   `Z^3+cZ^2-xr^2=0` over `C[x,r]`, `(P0^(1/p))_+=r` for p>=2, the branch is
   unchanged, and `J_(r,w)` is nonconstant (sympy-verified for (2,3),(3,4),
   (4,7)). (b) cannot be repaired by a non-Keller pair, since the relation is a
   consequence of the trace identity; the control should be scoped
   accordingly.

## 4. Modified notes

### `endpoint-gcd-root-compression.md` (sections 6-11 added; +204 lines)

1. Claims (file label AUTHOR PROOF; review pending): (16) the complete
   canonical tail vanishes at x=0, `R_k(0,w)=0`; (17) the aggregate marked
   condition `H^d+P == 0 mod y^m` has rank `min(N,m)` in the d-1 digits;
   (18) first transverse equation `d*Delta*G*Phi'+(s-q*Delta)*G'*Phi=0` with
   `Phi=C*G^(b-s/(d*Delta))`; (19) first tail row is the fixed fractional-
   power tail `a_(q-k)(G^((q-k)/d))_-^H`; (20)-(21) radical criterion: if the
   first p-1 canonical H-rows of `F=G^(ell/d)` vanish then `F-K=O(w^(-L))`,
   `L=(p-1)beta+1`, and `L>=deg rad(G)` forces `K^d=G^ell`, hence
   `G=J^(d/gcd(d,ell))`; p>d always satisfies this, p=d needs the stated
   marked-multiplicity conditions; section 10 upgrades the gap to
   `O(w^(-(p*beta+1)))` using `Rhat_p=x^((q+p)Delta)(eta*w+rho)`.
2. main: version ends at section 5 + Scope. main's PLAN declined "Endpoint-only
   E-ideal ... valuation/count" claims. Not superseded by an equivalent, but
   the lane is parked (AGENTS.md: do not reopen endpoint-only queues).
3. Scope: general p=da, q=db; hypotheses "isolated first active column",
   "no earlier nonlinear forcing", normalized no-pole columns. The file's
   sections 1-5 are (72,108)/(8,12) flavored.
4. (i) low: an isolated-column/fixed-row argument, the class main records as
   refuted for production; (ii) none; (iii) low.
5. Arithmetic of (20)-(21) and the borderline bounds re-derived by hand and
   correct. Section 7 cites "the hostile control above" that is not in the
   file (D6). The isolation hypothesis of sections 9-10 is exactly what max's
   own 4.1 collision controls show can fail; the note says "conditional" but
   the criterion's input is still missing. No checker covers sections 6-10.

### `nonprimitive-first-retained-mode-valuation.md` (section 4.1 added)

1. Claims (AUTHOR PROOF; review pending): same-row collision (18)-(19) of the
   m-column linear term and the top-column quadratic binomial term; two exact
   c=2 controls with `K=w^3+w`: `Ahat=K^4+x^2K^2`,
   `Shat=Ahat^(3/2)+x^5Ahat^(1/4)-(1/4)x^7Ahat^(-1/4)` has all negative rows
   through x^7 zero although `C_2=K^2` misses the raw bound, with first
   uncancelled row `[x^8]Shat=(3/128)K^(-2)` (still pre-scalar for p=4,q=6,
   Delta=1); `Ahat=K^4+x^3(w-K)` cancels the simple pole but not the double
   pole. Conclusion: earlier normal-slice vanishing cannot justify triangular
   isolation.
2. main: has section 4.2 (formal chain-rule nullspace, ported as
   `direct-formal-magnus-chain-rule-projection`) but not 4.1. Newer.
3. Scope: nonprimitive 2:3, c=2 explicit controls at (4,6,Delta=1) (Delta=1
   excluded on main); (18)-(19) for general c.
4. (i) low; (ii) none; (iii) medium (exact refutation of triangular
   isolation by delayed negative columns).
5. Checker replays the first control through x^8 exactly; the second control
   and the bounds `deg C_s<9` are asserted by fixed numbers only.

### `one-step-intermediate-bracket-transport.md` (+(11))

1. Claim: for `D=T^2E^2, S=1, L=E`, coprime nonconstant T,E, delta=4M, the
   first intermediate row `M_row=7D((3delta-5h)ET'+(delta-2h)TE')` is nonzero
   for every positive h (poles at roots of T and E cannot both cancel).
2. main: lacks (11); "one-step" claims explicitly not promoted.
3. Scope: primitive square-core pure-monomial one-step family (closed system).
4. (i) none; (ii) none; (iii) low.
5. Argument sound; checker extension (h=1..12) genuine.

### `quotient-hankel.md` (section 6 added)

1. Claims: `rem_D(LJ+F)=mu*W` solvable iff `gcd(D,L) | (mu*W-F)` (12); a
   stricter degree bound needs the external condition (13); exact control
   `D=(t+1)^3, L=t^2+t-2` with `deg H0=deg C0-1` and a J with
   `rem_D(LJ)=t^2`.
2. main: 11 Sept version without section 6.
3. Scope: fixed small example; Euclidean-quotient lane.
4. (i) none; (ii) none; (iii) low.
5. Exact checker; no error.

### `signed-strip-keller-chart-application.md` (rewritten)

1. Claims (AUTHOR PROOF; review pending): hatted chart polynomiality from the
   signed-strip rectangle; NEW: common endpoint powers `Ahat_0=G^a, Bhat_0=G^b`
   are forced by the x=0 row of the full hatted Keller equation (3)-(5), not
   assumed; Keller normalization `eta=(p*Delta)^(-1)`; chart-theorem
   divisibilities; remaining gaps listed.
2. main: superseded by the unrestricted front end, which supplies the chart
   hypotheses and the stronger monomial endpoints `Ahat(0,w)=w^(beta*p)`.
3. Scope: universal p=da, q=db.
4. (i) none; (ii) none; (iii) none.
5. (3)-(5) correct (x=0 row gives `A0^q=B0^p`, monic UFD gives G). Checker's
   added endpoint replay only verifies that `G^a,G^b` satisfy the row
   (sufficiency), while its comment says the row "forces" the powers.

### `two-ended-normal-defect-support.md` (section 8 added, old 8 -> 9)

1. Claims (AUTHOR-PROOF repair): restates the attained-slope reduction
   (23)-(24): `sigma_c>=beta/(3g)>Delta/(5g-1)`, `theta_c=a/h>=1/g`,
   `M_k<=max(0,k-rho_0-floor(k/g))`.
2. main: section 8 is "Scope and next target"; no attained-slope repair.
3. Scope: primitive 2:3 square core; closed on main.
4. (i) none; (ii) none; (iii) low.
5. Inherits D9.

## 5. Modified checkers

- `check_arbitrary_pq_tail_digit_defect_countercontrol.py`: sympy bracket
  replay replaced by four hand-derived coefficient identities. I re-derived
  the bracket by hand; the identities are the correct coefficient relations,
  so the replay is faithful but no longer computes the bracket (weaker
  oracle).
- `check_nonprimitive_beta5_e2_first_tail.py`: the sympy replay of
  `P'(J)` and the four-order coefficient induction is replaced by
  `derivative={5:6,4:5,2:3,0:"a2"}` and `assert dict(derivative)==derivative`
  in a loop. Vacuous; the claim is no longer tested (D5).
- `check_nonprimitive_first_retained_mode_valuation.py`: the pole/no-pole
  sympy checks became `assert valuation-denominator_exponent+forced==max(0,
  ...)` with `forced` computed from the same quantities (tautology); the
  delayed-vs-compact exponent dictionary comparison is a genuine identity.
- `check_one_step_intermediate_bracket_transport.py`: adds the all-h row
  replay; genuine extension.
- `check_signed_strip_keller_chart_bridge.py`: docstring dropped; adds the
  sufficiency-only endpoint replay (48 cases) beside the 48 exact chain-rule
  cases; comment overclaims necessity.

## 6. Added notes and their checkers

### `attained-infinity-slope-reduction.md` (no checker)

1. Claims (AUTHOR PROOF; review pending): in the 2:3 square core with the
   source character, if the prescribed infinity face is pure monomial, the
   first attained lower slope satisfies (6)-(7); the attained face has zero
   bracket; with the retained relation `B_*^2=A_*^3` it is a nonmonomial
   proper power; deck argument gives `theta_c=a/h`, `1<=h<=g`, `theta_c>=1/g`;
   support bound (11)-(12).
2. main: no equivalent; the monomial branch is parked in main's section 8.
   Superseded as frontier content by the full primitive exclusion.
3. Scope: primitive 2:3 square core, `g=beta*d`, `beta|g`; universal in
   beta,d within that system.
4. (i) low (the "replace prescribed face by first attained slope" mechanism
   might transfer to multimode settings, but nothing here leaves the closed
   primitive system); (ii) none; (iii) low.
5. (6)-(7) and the weight comparison re-derived and correct. D9: (8) is an
   assumption. `sigma_c<alpha` (needed for `theta_c>0`) is justified.

### `balanced-square-congruence-survivor.md` + `check_balanced_square_congruence_survivor.py`

1. Claims (PROVED-HERE scoped exact obstruction): conditional exclusion of the
   next-square row (1) under pairwise coprime squarefree D,T,S, DS nonconstant,
   `deg T>max(deg DS, 2deg A)`; a second exclusion when `deg M<deg D`;
   explicit survivor `D=1,T=w,S=w^2+c^2` (c^3=3/4) with next-square lift and
   vanishing first bracket row on `2delta=3h`, non-tangent (`T^2` does not
   divide `a=T`), outside the recorded `D=T^2SE^2` form.
2. main: `first-order-balanced-deformation-cokernel.md` (ported) records the
   `D=T^2SE^2` survivor; this adds a second survivor and a conditional
   exclusion. Superseded by the primitive full-system exclusion.
3. Scope: primitive saturated first syzygy, 2:3; local square/bracket lift
   only.
4. (i) none; (ii) none; (iii) low.
5. Both exclusion arguments checked by hand (D squarefree gives D|M; T|S^2(DS-
   c^2A^2); nonconstant squarefree DS is not a square) and correct. Checker
   exact (custom Q[c]/(c^3-3/4) arithmetic).

### `second-bracket-resonance-control.md` + `check_second_bracket_resonance_control.py` + `check_balanced_syzygy_bracket_reduction.py`

1. Claims (AUTHOR PROOF; review pending): exact family (1) with
   `N^2-HQ=z^2R` and `B=(gamma^2/3)(3delta-5h)z^2`; general affine-z family
   for `D=T^2SE^2` has `B=z^2K`, `K=(gamma^2/3)S^4E(...)`, with the complete
   classification (5)-(6), all with B=0 (no scalar); the only scalar slice
   (7) is excluded by the scalar-order/endpoint inequality (8); section 3
   next-row obstruction with R fixed; 3A moving remainder keeps the constant
   obstruction; 3B general moving-remainder ideal obstruction (row in
   `E*C[w]`); section 4: resonant solutions are one-variable, zero Jacobian;
   primitive zero-endpoint arithmetic obstruction; section 5 constant-defect
   resonant family (12) with zero bracket.
2. main: `balanced-scalar-invariant-factor-cut.md` read this note on max
   `ad405fc` and restated the needed formulas; main's Theorem A and the full
   primitive exclusion supersede it.
3. Scope: primitive saturated 2:3 system, rho=2h, affine-z fixed-R ansatz and
   its moving-remainder extensions; explicit instances only.
4. (i) low; (ii) none; (iii) low-medium (zero-bracket degenerate families).
5. Checker replays (2), (10)/(10A) on sample corrections, the resonance, one
   strict case and the constant-defect family exactly; the general
   classification (5)-(6) and (10B) are not replayed generally. The endpoint
   inequality in section 2 identifies `deg G=5` from `H(0,w)=w^5` while
   `A(0,w)=w^10+(gamma^2/6)w^4` is not a square of a degree-5 polynomial; the
   note scopes this to "that endpoint hypothesis", so it is conditional rather
   than wrong.

### `higher-band-wronskian-classification.md` + checker

1. Claims (PROVED-HERE scoped classification): at beta=5, s=14 the corrected
   j=2 row is `A h2'+B h2=0` with `A=200U-3L`, `B=A'+30L'`; exact
   logarithmic-derivative solvability criterion; source-character constraints;
   on the actual slice (4,5,4,20,14) the established degree bound
   `deg_t H_z<=22-r_*<=17` versus `h2' t^18` forces `h2=0`, also when all
   fixed columns vanish; the `A=0` stratum leaves `u=L=0` with free h2.
2. main: Wronskian row appears in `primitive-zero-lambda-higher-band-top-two-
   integrals.md`; the primitive zero-lambda band is closed by the full
   primitive exclusion; beta7 casework parked.
3. Scope: fixed tuple beta=5, s=14, d=4, g=20, primitive zero-lambda.
4. (i) none; (ii) none; (iii) low.
5. (1) to (3) re-derived by hand, correct. The checker is near-vacuous
   (`assert 3 != 0`, `assert 3*4 > 0`, congruences); it does not test the
   degree-bound argument, and the cited degree bound is not located.

### `endpoint-normal-original-plane-obstruction.md` + checker

1. Claims (PROVED-HERE scoped exact obstruction): the displayed completion
   `A=K^2+xU, B=K^3+xV` of the discriminator control descends to
   `P=T^2+Y^3, Q=T^3+(3/2)(T-1)Y^3` with `[P,Q]=-9Y^5(XY+2)(2T+Y^3)`; P has a
   critical line, so no Keller mate; the hatted row `[x^2]E=-9(w-1)^8(w+1)`
   is unaffected by x^3 corrections.
2. main: none, but main's polynomial-chart theorem already excludes any
   Keller completion of that endpoint jet.
3. Scope: single example, p:q=2:3, d=2, beta=2.
4. (i) none; (ii) none; (iii) low.
5. Exact bivariate checker; no error.

### `endpoint-transverse-normal-discriminator.md` + checker

1. Claims (PROVED-HERE scoped exact obstruction): normal coordinates (1)-(2);
   the first bracket row sees only `Phi=aV-bG^(b-a)U` and does not force
   `R=0`; carry-active control `G=(w-1)^2(w^2+2w+3), U=(w-1)^3,
   V=(3/2)GU` with `2V-3GU=0`, `J=0`, nonzero normal digits `(w-3,3w-1)`,
   invisible to the fractional top-column derivative, retaining marked
   factors; two-end nonmonomial extension with weighted symbols
   `(t^4+1)^2,(t^4+1)^3`.
2. main: polynomial-chart theorem forces `G^(a-1)|A_1`; here `G` does not
   divide `U`, so no Keller completion exists; the note's "missing producer"
   is main's theorem (pending review).
3. Scope: beta=2, d=2, a=2, b=3 example; (1)-(3) general.
4. (i) low; (ii) none; (iii) low-medium.
5. Exact checker; no algebra error; framing stale.

### `first-transverse-endpoint-tail-control.md` + checker

1. Claims (PROVED HERE / EXACT HOSTILE CONTROL): for every beta>=3 at
   (6,9,1), with `H=w^beta+w`, `G=H^3+w^3`, `U=w^(beta-1)E`,
   `Ahat=G^2+x^(beta+1)U`, the row `[x^(3(beta+1))]R_1=-(1/16)w^(beta-3)` is
   independent of every Magnus constant, so `R_1=0` fails.
2. main: none. Delta=1 is excluded on main.
3. Scope: fixed (6,9), Delta=1, family in beta.
4. (i) low; (ii) none; (iii) low.
5. Laurent-order argument checked by hand (the n=3 term `-w^(-3)/16` maps to
   `-(1/16)w^(beta-3)H^(-1)`; the other three terms start below `w^(-beta)`
   and feed `R_2` or lower). D7 wording issue.

### `first-nonscalar-hatted-row.md` + `check_first_nonscalar_hatted_row.py` + `check_first_nonscalar_hatted_row_controls.py`

1. Claims (PROVED HERE; scoped exact lemma): hatted row formula (2); for an
   even core the first odd row (5) reduces to `f^Delta K_0` constant, hence
   `b=(q/p)K_0^(q-p)a` unless `K_0` is a Delta-th power in C(w) (exceptional
   stratum (9)); the hostile family has a genuine first nonscalar row (10);
   general first-defect operator (11) with kernel `Phi=cH^(e*lambda)`;
   parameter countercontrol (12); Keller controls `P=Y^h+X, Q=P^k+Y` with
   bracket `X^(h(k+1))`.
2. main: no node; main's polynomial-chart theorem is stronger on the
   divisibility side. Newer.
3. Scope: general Delta>=1, p<q; pure even core hypothesis for section 2.
4. (i) low-medium (exact single-row operator with retained strata; fixed-row
   lane); (ii) none; (iii) medium (section 5).
5. (5)-(8) verified symbolically for generic a,K_0 (sympy). Checkers exact
   and extensive. The rank-zero Keller control in the second checker uses
   `(u,v)=(2,8)` with `G=w`, `a=2` (see D3).

### `keller-forces-constant-magnus-tail.md` + checker

1. Claims (AUTHOR PROOF; review pending): the source-chart Keller identity
   `[A,B]_(z,t)=beta z^(Delta-1)` and the chain rule (3) force `b'_j=0` for
   `j>=2-n`, `-n b'_(1-n)=beta z^(Delta-1)`; the character kills the
   integration constant; `rho'=0`; tail boundary (6). Sparse non-Keller
   control with a nonconstant `z^beta` coefficient.
2. main: duplicate of `finite-magnus-transverse-packet.md` section 2
   (independently reviewed). Superseded.
3. Scope: universal.
4. (i) none; (ii) none; (iii) low.
5. (3)-(4) re-derived and correct (sign of `s(z)` is a convention). The
   sparse control's Jacobian was verified with sympy; the checker only checks
   integer exponent identities.

### `nonprimitive-all-c-delayed-jet-cancellation.md` + checker

1. Claims (exact formal hostile control): for p=2d, q=3d, c|d, c<m<3c/2,
   the three-column `Shat=K^(3c)F_theta(z)` has `[z^2]F=[z^3]F=0`,
   `[z^4]F=(8theta-5)(8theta-7)/384`; all negative rows through scalar depth
   vanish; the normal slice saturates marked descent; primitive endpoint
   realizable; recursion cancels any finite number of delayed rows; the
   weighted bracket is identically zero for every F (rank-zero); the same for
   any finite pure-K mode lattice.
2. main: the bracket part is weaker than main's ported chain-rule nullspace
   node (the note says so); the F_theta cancellation family has no main
   equivalent.
3. Scope: nonprimitive 2:3, c>=3, arbitrary Delta with `L=d*Delta/c` integer.
4. (i) low-medium; (ii) none; (iii) medium.
5. Exact checker (270 parameter cases, bracket zero for arbitrary F and
   several modes, monomial K). D4: cites the retracted lattice as ESTABLISHED.

### `nonprimitive-all-c-first-detector-cancellation.md` + checker

1. Claims (exact hostile control): for every c>=2, `Ahat=K^(2c)+x^2K^(2c-2)`
   with the m=1 column and one delayed negative column
   `lambda_c=-1/(2c)-[c odd]binom(3/2,(3c+1)/2)` cancels the `K^(-1)`
   detector at `x^(3c+1)` exactly; earlier negative rows absent; `C_2`
   misses the raw divisibility bound.
2. main: none (c=2 version only in max's 4.1).
3. Scope: nonprimitive 2:3, all c>=2, formal.
4. (i) low; (ii) none; (iii) medium.
5. Parity/exponent claims checked by hand; correct. Checker arithmetic only,
   but the identity is elementary.

### `nonprimitive-original-plane-composition-control.md` + checker

1. Claims (PROVED-HERE-scoped hostile control): for p=d, q=db, `ell=q-k`,
   `g=gcd(d,ell)>1`, `K=w^(g*Delta)(w^(g*alpha)+1)`, `G=K^(d/g)`,
   `Bhat=G^b+c x^(k*Delta)K^(ell/g)` is source-invariant, saturates marked
   descent, descends to `P=R^(d/g)`, `Q=R^(q/g)+cR^(ell/g)` with `[P,Q]=0`;
   the (1,2,2,3,2) instance has zero H-tail.
2. main: none.
3. Scope: p=d (a=1), non-coprime retained column; explicit instance Delta=1
   and nonmonomial endpoint (both outside main's actual branch).
4. (i) low; (ii) none; (iii) low-medium.
5. Exact checker for the instance; composition-degenerate controls are a weak
   hostile class.

### `original-plane-first-coordinate-criticality.md` + checker

1. Claims (PROVED HERE; scoped exact obstruction): `P=T^4+lambda X` with
   `T=X^a(Y^b+Y^(b-2))+Y^delta` has a critical point for every lambda (root
   of the explicit `W(Y)` and the x formula (3)), so no Keller mate.
2. main: none.
3. Scope: aligned p=4 (d=2, c_*=2) first coordinate, 2<=a<b.
4. (i) none; (ii) none; (iii) low.
5. Checker exact (W degree, coprimality with the bad loci, 54 cases); the
   critical point was confirmed numerically (a,b,lambda)=(2,3,1) to 1e-30.

### `original-plane-nonprimitive-scalar-hostile-family.md` + checker

1. Claims (PROVED-HERE scoped exact hostile control): `T=X^alpha(Y^beta+
   Y^(beta-2))+Y^Delta`, `P=T^p+X`, `Q=T^q+Y` (d even, any coprime a<b) has
   hatted forms (3), nonmonomial primitive endpoints at both ends with
   `c_*=d`, coefficientwise descent (7), source invariance, exact scalar
   diagonal `F=w` (9), nonconstant Jacobian (10), P not a global d-th power;
   the first nonscalar row sits at `X^(p*Delta+1)`, before the scalar row.
2. main: none.
3. Scope: 2<=alpha<beta coprime, even d, any coprime a<b; nonmonomial
   endpoints and non-pure opposite edge, both excluded for the actual branch.
4. (i) low-medium; (ii) none; (iii) medium.
5. Checker verifies the scalar diagonal and descent exactly (1728 cases); the
   Jacobian, endpoint and non-power statements are asserted arithmetically.
   The family does not realize main's monomial-endpoint and common-corner
   restrictions, so it constrains only arguments that ignore them.

### `two-ended-endpoint-normal-plane-jet-control.md` + checker

1. Claims (exact hostile control): explicit P,Q with `[P,Q](X,0)=1` but
   `[P,Q](0,Y)` nonconstant; zero endpoint `G=w^(2d)+w^d`, `U=w^ell` with
   `aV-bG^(b-a)U=0` but `G^(a-1)` not dividing U; nonmonomial squarefree
   opposite endpoint; "first unsupported implication is the missing control
   of the Y-linear plane jet by the full global Keller equation".
2. main: `polynomial-chart-keller-endpoint-divisibility.md` applies to this
   family and proves no Keller completion retains the first jet. Superseded
   (pending that theorem's review).
3. Scope: coprime 2<=a<b, even d>=4.
4. (i) none; (ii) none; (iii) low.
5. Exact checker; no algebra error; framing stale.

### `two-ended-first-defect-transform.md` + `check_two_ended_first_defect_transform.py`

1. Claims (PROVED HERE; scoped exact lemma and Keller countercontrol): exact
   chart shear (1)-(2); the infinity filtration is total degree; strata of
   the first-defect operator (4)-(5); the two-ended lattice (6) plus descent
   do not force `Phi=0`; `P=X+Y^2, Q=P^2+Y` has nonzero resonant `Phi=2w`;
   diagonal transition (11)-(12) and the missing separate isolation; rank-zero
   stratum (13)-(14); quadratic row (15) and a zero-bracket two-column
   control; `P=X+Y^2, Q=P^4+Y` "kills the unrestricted claim that bracket
   identities and two-chart polynomiality force common-root tangent
   divisibility".
2. main: polynomial-chart theorem gives exactly the (14)-type divisibility for
   coprime a,b; main's c_* theorem says (6) must not be recovered from
   positive parts.
3. Scope: general; Keller controls are the triangular automorphism family.
4. (i) medium for (1)-(2), (11); (ii) none; (iii) medium.
5. Chart shear exhaustively replayed (19881 monomial cases). D3 for sections
   3 and 8; (6) restates the retracted lattice as a "test".

### `two-ended-nonprimitive-equivariant-saturation.md` + checker

1. Claims (AUTHOR PROOF; review pending): common lattice `r in (d/c_*)Z`
   from UFD polynomiality of endpoint symbols (2)-(3); source action adds no
   condition; marked descent exactly saturated; explicit endpoint family (8)-
   (9); `Ahat=G_0^2+x+x^2G_inf^2` is not a square; the remaining implication
   is global.
2. main: `cstar-kummer-endpoint-theorem.md` is the repaired statement and
   explicitly refuses the positive-part lattice.
3. Scope: p=2d, q=3d, c_*>1.
4. (i) none; (ii) none; (iii) low.
5. D4 (retracted inference restated). Checker is arithmetic only (contains
   `assert gcd(m,1)==1`).

### `signed-strip-mixed-residue-obstruction.md` + checker

1. Claims (AUTHOR PROOF; review pending): for `P=T^p+uX, Q=T^q+vY` with
   alpha>=2, Delta>=3: residues `Res(Q^kP^(s/p))=0` for `0<=k<beta-1`, sharp
   first coupling `Res(Q^(beta-1)P^r)=c u^(alpha-1)v^(beta-1)`,
   `c=binom(alpha-1-1/p,alpha-1)`; scalar diagonal needs `uv=1`; the Keller
   residue certificate needs the mixed residue to vanish; identity (5) makes
   both impossible, so no member (including u=v=1) has a Keller mate.
2. main: none.
3. Scope: this family; general p<q, coprime alpha<beta, Delta>=3.
4. (i) low-medium (determinant-sensitive residue tool); (ii) low; (iii) low.
5. Identity (5) verified algebraically; checker exact and extensive (39744 +
   408 + 30 cases). D8: the certificate premise is unsourced.

### `signed-strip-post-scalar-residue-obstruction.md` + checker

1. Claims (AUTHOR PROOF; review pending): the lambda-family (1) has full
   descent, source symmetry, endpoint powers, chart divisibilities, exact raw
   scalar diagonal `=w` (Delta>=3); `[X^(-1)Y^(-1)]P^(1/p)=lambda/p`;
   `Res_(z=0)(W'dz)=eta*Delta*lambda/p=lambda/p^2` under Keller
   normalization; a rational derivative has zero residue, so every lambda!=0
   member is excluded; lambda=0 silent.
2. main: none; uses main's antiderivation/residue mechanism.
3. Scope: alpha>=2, Delta>=3, p=ad, q=bd, d>=2, coprime 2<=a<b.
4. (i) low-medium; (ii) low; (iii) low-medium.
5. (4) checked by hand (leading term of `(lambda/p)X^(alpha-1)Y^(beta-1)/T`
   is `(lambda/p)X^(-1)Y^(-1)`; the `X/(pT^(p-1))` term cannot reach it).
   Checker verifies the scalar diagonal and descent exactly (400 cases) but
   assigns (4)-(5) instead of computing them.

### `check_quotient_hankel_remainder_control.py`

Exact replay of `quotient-hankel.md` section 6 (division chain, Hankel degree
drop, `rem_D(LJ)=t^2`); passes; no issue.

## 7. main-only files appearing as `D`

`immersed-source-cyclic-keller-reduction.md`,
`nonmonic-immersed-squarefree-keller-reduction.md`,
`check_immersed_source_cyclic_reduction.py`,
`check_nonmonic_immersed_reduction.py`: added on main in `1f414a9`; max has
never contained them. Merging max into main must not drop them; merging main
into max will add them.

## 8. Verification artifacts

- `scratchpad/verify_a7a4d2e.py`: sympy verification of the a7a4d2e control
  (Jacobian, plane Jacobian, branch valuations, irreducibility of
  `xT^3-cT-r`), the strengthened variant, the sparse constant-Magnus control,
  the first-odd-row lemma (5)-(8), and the first-coordinate critical point.
- All 27 max-side checkers were executed from `scratchpad/max-tree`; each
  printed its final pass line (two take about 15 s; the rest under 1 s).
