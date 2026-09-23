# Stafford lessons for the uniform-family blocker

23 September 2026, Fable worker, base jc2 `c20a401c`. STRATEGY, not evidence; JC2 stays OPEN.
Complement to `../unblock-lessons/playbook.md` (pattern table, slack test): this note mines only
episodes whose blocker had the SAME SHAPE as the current one (`../relation-r1-programme/README.md`
section 3; T123 graph section 4): a uniform statement over an infinite family organised by type
and strata; the canonical witness (straight-arm basis) refuted while one-member-per-type transport
(R1-clean-chain Theorem T) works; counting insufficient; a local model (w5r3 N1) passing every local
test. Repos S = `stafford`, S38 = `stafford38`, GS = `global-stafford`, SS = `symplectic-stafford`.
Every hash below was inspected with `git show --stat`; S and S38 share the pre-08-30 history under
different ids (S hashes are used for it). Times are wall-clock between the cited commits.

## 1. Episodes

| # | Repo | Blocker (same shape as JC2) | Move that broke it | Hashes (mm-dd hh:mm) | Time | Ev. |
|---|---|---|---|---|---|---|
| E1 | S | "for each d some exponent s works": existential witness over an infinite source family, strata by a coefficient; N=2 residual passes every Y-adic test | (a) compress "exists s" into one generic membership over a central parameter k(T): a certificate over k(T) forces the bad set finite; (b) close strata by a Lean ladder; (c) PROVE the residual obstruction is Y-adically invisible (`e07428c2`), which relocated it from local to global | `a6c53c08` 08-25 20:50, `3d764c72`, `7888673d`, `6e114f89`, `4c953ed8`, `e07428c2` 08-26 05:28 | 8.6 h; core closed only by E3 (4.4 d) | X (Lean, 0 sorries) |
| E2 | S | (SOURCE-XN) uniform over all monic d in every A_n; closed family by family (P(p)+y, +y^s, +b(y), +V(x)+b(y), operator-valued, transverse-rank free), exactly like the 19 closed types | (a) finite absorption: if ad_x^N(d) is a unit, the uniform membership is EQUIVALENT to N+1 memberships (Lean); (b) shear transport: the identity is preserved by every automorphism exp(ad_G) (Lean), but the transported members have cofactors that are NOT powers of x: the canonical witness is not transport-invariant, the statement is | `a5d85119` 08-28 17:43, `22d5363b`, `cb12547b`, `12b26422`, `eae61166`, `c29244fd`, `56ab23f6` 08-29 11:12 | 17.5 h; universal 45.5 h later (E3) | X (Lean + exact certificates) |
| E3 | S->S38 | universal 3.8 after a dimension-free carrier; the closed class (evolutionary theorem) vs all monic d | (a) write the EXACT obstruction relative to the closed class: [x^N,Sigma] (`48c6409b`), triangular in the induction order (`4526e647`); (b) reduce to ONE membership CIN (`14f7934b`); (c) confine it to one explicit element W, 1+W invertible in the completion, "any proof must supply a finite mechanism" (`9f1391e0`); (d) relocate to quantifier order exists-D-forall-S (`ab40e383`); (e) prove Q=A/(dA+x^N dA)=0 by an INVARIANT of Q (Euler identity => x surjective on Q; monicity => noncharacteristic; Gabber => Char(Q) empty), not by building cofactors. Final theorem: F = l^{deg d} for a generic linear symplectic coordinate l (`stafford38-paper/main.tex` thm:main): canonical witness kept, coordinates freed | `da5584d6` 08-28 16:11, `48c6409b`, `14f7934b`, `9f1391e0` 22:16, `ab40e383` 08-29 06:58, S38 `810c59fc` 08-30 15:10 | 6 h to the residue; 47 h to universal | R (PASS AFTER REPAIR); Lean continued in S38-formal |
| E4 | GS | one global source F for every d on every X; scalar (coefficient-function) F is the natural canonical choice | (a) refute the canonical choice: d=xp+yq-1, every scalar f fails, F=x+p works (`5f09afb`); (b) prove the subclass (monic ordinary) by global jet selection; (c) prove finite coherent detectors give FALSE POSITIVES (`451a6e1`) and that "reconstruction" is an equivalent criterion, not a producer; growth: cofactor order grows with precision (`d8e506d`); (d) source-CHANGING descent: F varies chart by chart, F_N = B + f^{N-l-M} T_N with ord(T_N) <= M independent of N, choose N after M,l; finite induction over one fixed finite cover; every previously solved chart stays solved (`47f4dcb`) | `5f09afb` 09-07 06:35, `96ac024`, `451a6e1` 07:12, `d8e506d` 14:02, `47f4dcb` 14:36, `9a096dc` 15:41 | 8 h + 1 h review | R (two adversarial passes); Lean (playbook #8) |
| E5 | SS | same-divisor S1 in every dimension; surface closed, fourfold closed, then six no-gos in 9 h: normal jets erase the obstruction, Euler/V specialization nonfaithful, marked-annihilator freezing, Ext-rigid transport needs unbounded order, defect regeneration | strengthen the induction statement to carry a FINITE LIST OF LOCAL GENERATION TESTS Omega (cyclic generation in localizations), prove P_h for every d, every affine source space B+Ua and every Omega; P_{h+1} calls P_h twice, on d and on an auxiliary dL0. Decision note: "the missing invariant was not divisor degree or global finite defect length" | `b6f8935` 09-07 15:30; `3dfeaab`, `0d34034`, `75f475b`, `3e63be6`, `d81c707`, `be46ea9`, `b31bba1` 09-08 07:33-16:45; `f4afd62` 18:12; `502b65a` 20:34 | 29 h | A only (self_audit) |

Reading across the five: no universal statement was won by adding members to the family (E2's five
family theorems in 5 h, E5's special cases). Each win kept the invariant STATEMENT, freed the
WITNESS (generic coordinate, chart-dependent F, F in an affine space) and strengthened the
HYPOTHESIS carried through the induction (tests, precision chosen last). E1/E3 add the diagnostic:
an obstruction invisible in every completion is a theorem that only a finiteness/global input works.

## 2. Analogues for the JC2 blocker

Dictionary. Family {d} = irreducible polynomial curves by type (n,s), strata U_{n,s}. Closed class
(evolutionary theorem) = the 19 no-fold types (Theorem T + C/284). Canonical witness x^N = straight-arm
basis; automorphism exp(ad_G) = base-value change / Hurwitz block reversal (R1-straight-arm Theorem C);
identity 1=dR+FdS = CLEAN-CHAIN / Gen_P; Q=A/(dA+x^N dA)=0 = generation of G by tube-whiskered local
groups; Euler identity making x surjective = source Euler (4.2) giving the fixed sheet (C/284 4.1);
W invisible Y-adically = N1 model passing (a)-(h); local generation tests Omega = retained-sheet and
cluster-tree conditions (W1 3.1, C/284 (4.1)-(4.2)).

**A1 (E1/E3): confine NA_rho to one explicit element and prove it is locally invisible.**
Statement: for a curve with k cusps and N nodes, Gen_P fails for a given rho iff one explicit
element (the image of the stable letter l, or of the unique Morse thimble v for N=1) is not
absorbed: rho(l) in <rho(K_w)>-part fixed by the tube frame. Then prove NA_rho-invisibility: for
EVERY finite list of local constraints of the shape (a)-(h) there is an admissible rho (w5r3 does
N=1, mu=4; extend to h>=2, mu=2h+2, the live case). First checkpoint: the reformulation "Gen_P <=>
one membership of l" for N=1 at author level, and a check that the N1 model violates exactly that
membership. Consequence, as in S: the closing input must be the braid-at-infinity word of v (w5r2
Lemma A) or another global finiteness, never more local counts.

**A2 (E2/E3): keep the canonical witness, free the coordinate: CUSP-ARM as the target.**
S38's final theorem names F = l^N only after a generic linear symplectic change. The JC2 twin is
CUSP-ARM (R1-straight-arm 6.2, 200/200 cusp-adjacent chambers clean, no proof): "for every generic
no-fold curve, the straight-arm basis from a base value in a chamber adjacent to a cusp value is
clean." Its S-shaped reason is already written there (near c_k the cusp disk is the standard short
arc = "monicity makes H noncharacteristic"). Exact statement to try: CUSP-ARM(n,s) for all (n,s) with
gcd=1; consumer Theorem T needs one member per type, so CUSP-ARM for one member of each type is
ONE-PER-TYPE. First checkpoint (finite, `chambers.py`): enumerate the cusp-adjacent chambers of
`N411s2` and `N413s8` (r = 15, 18, not enumerated); a dirty one kills the target before any proof.
Second: the E2 finite-absorption analogue: under no-fold, is CLEAN-CHAIN equivalent to a finite
list of memberships (one per cusp arm, the node arms determined by the cluster tree)?

**A3 (E4): source-changing descent across walls.** Roles: fixed finite chart cover = the finite
chamber arrangement (Theorem C); per-chart success = clean chamber; false-positive detectors =
the failed local mechanisms of R1-straight-arm 7.1-7.3; bounded correction T_N = the block-reversal
conjugator at a wall (each farther factor conjugated by the nearer ones; word length bounded by the
block size, independent of x_0). Statement: WALL-DESCENT: if chamber O_1 is clean and O_2 is
adjacent across a node-cusp wall, then H(B_2) contains the conjugate of H(B_1) by the explicit
reversal word, so the UNION of the two chain configurations, transported to one common normal tube
(W1 5.2), generates F_n; and cusp-cusp walls preserve cleanliness (W2 L1/L2 already). The GS
lesson is that the correction must change the witness, not preserve it. First checkpoint: for
`N37` (41/43 clean) list the walls bounding the two dirty chambers and verify they are node-cusp
walls only, and that the union configuration across each such wall has index 1.

**A4 (E5): induction on N carrying generation tests, not counts.** The no-squeeze theorem says
counts cannot decide; E5 says the invariant to carry is a finite list of actual local generation
tests. Statement P_N: for every generic curve with N nodes, every Hurwitz-orbit family of bases
and every finite list Omega of local tests ("retained loops generate rho(K_w) on its orbit", "the
node stable letter is absorbed"), some basis satisfies Gen_P and Omega. P_{N+1} calls P_N on the
curve with one node opened (the auxiliary) and on the original type with the node's test added.
Lower rank because JC2 lacks a lower-index operation (playbook C4): the first checkpoint is to
name it (nodal degeneration inside the closure of U_{n,s}, or the union reduction) and to check
that P_0 = the reviewed E=0 class carries the tests.

**A5 (E1): quantifier compression.** ONE-PER-TYPE is "exists basis" per curve; S compressed
"exists s" into one generic certificate over k(T) whose failure set is finite. Analogue: a
one-parameter family of bases (the direction theta of far arms, 6.1) with a certificate that the
dirty set is finite and computable, giving EXISTS-CHAMBER for free. Checkpoint: the far-basis
family of `N411s2`, whose dirty far chamber is the counterexample to FAR-ARM.

## 3. Ranking and the anti-pattern

1. **A2 (CUSP-ARM, canonical after generic choice).** Exact S38 shape, the target is already
   isolated with 200/200 evidence, the falsifier is a finite computation, and its proof pattern
   (statement invariant, witness chosen near the singular value, closure by a global invariant of
   the residual quotient) is the one that ended S38. Author: Astra Low on the checkpoint.
2. **A3 (wall descent with a witness-changing correction).** Fastest Stafford break (8 h) and
   the JC2 packet already lists the failed local mechanisms 7.1-7.3, which is the specification
   a descent needs; Theorem C(ii) supplies the exact correction word.
3. **A1 (confine and prove invisibility).** Not a proof route by itself, but it is the E1/E3
   gate that decides which global input the other two must consume; cheap at N=1.

Anti-pattern (Stafford history, both S and SS): fixing witness AND coordinates at once. The
named-cofactor lane with fixed x (E2), the scalar-source lane (E4) and the fixed-divisor
finite-jet lanes (E5) each passed every local and finite-order test and each was refuted by one
explicit member; in JC2 this is STRAIGHT-ARM (N37, N49, N411s2, N413s8). Closing more types by
Theorem T repeats E2's ladder: it adds no information about the uniform statement. Also: no
episode was closed at self-audit level and stayed closed without an independent pass (E5 is
still A-only at its HEAD); treat any CUSP-ARM or WALL-DESCENT proof as AUTHOR-PROOF until reviewed.
