# Audit: does closing the RED set prove unrestricted JC2? (fresh auditor, 23 Sep 2026)

| Card | |
|---|---|
| Verdict | **HOLES.** Closing every cell of the RED set as written in FA/10 s.3 (and FA/11 s.3) does not yet give JC2 |
| First hole | Tree walk order, irreducible branch: nonprimitive **generic-infinity** I=1 members (for example birational (4,6) with a (2,2e-1) cusp, 5<=e<=9) sit in no RED cell and have no closure (H1) |
| Other holes | H2 R6(c) listed only as instance families, so the class "protected-rigid I>=2" is missing; H3 sole-active R7 is missing (row 8c is necessary, not sufficient); H4 the r=1 wall is missing (the fix is elementary); H5 COND closures carry non-RED inputs |
| Sound parts | Root G0; the irreducible coprime branch (I.U, I.MB0, I.MB1.cop, the nonrigid and closed families, R1-R4, R5(i), R5(ii) t<=1); II.1; II.2.a; the endpoint; no circularity found |
| Endpoint | mu=1 gives the four identities: BCW82 Thm 2.1 (QC) plus an independent elementary reconstruction (no ZMT needed); graph COND only on degree one |
| Circularity | None: no closure takes JC2, the covering formulation (note 19), or another JC2-equivalent statement as input |
| Scope samples | 12 closures checked; every scope covers its leaf, except FA/10-11 "(4,6) I=1 CLOSED" (special infinity only) and Theorem K (Y smooth, f=1, sole-active, nodal) |
| Repairs | all bookkeeping or explicit new RED rows (s.5); no step asks for a new theorem beyond the RED cells, except that H1, H2 and H3 enlarge them |
| Base | HEAD `1e5f3526` (FA/11 added during the audit); FA/10 sha256 `55577b0598b27e4b` |
| Auditor | fresh; author of none of the audited files; no graph or PLAN edits |
| Oracle | walked by hand from the text of each review's scope; no computation was needed |
| Status | review evidence only; JC2 stays OPEN |

## 1. Exhaustiveness walk (FA/01 -> FA/06 s.2-6 -> FA/08-11)

Root. G0 (`C_20260923_G0_COMPLETE_DIVISOR_A1_NORMALIZED`, IPWS): mu>1 => A_F=pi(Z), a complete
reduced divisor, nonempty (else pi is finite etale over simply connected A2, so mu=1), and every
component has normalization A1. This gives birational polynomial parametrizations (m r, m s).
Sound. The common coprime type package (used in R7) rests on QC `CHAU04-T1`.

Irreducible D (true dichotomies, all intrinsic to D or to the source):
- MB no -> I.U: NODE_FREE (IPWS), no m', r or infinity restriction. Closed.
- MB, I=0 -> I.MB0: HB gate (IPWS). Luna K1 PASS at arbitrary infinity. Closed.
- MB, I=1, coprime -> I<=1 composition (IPWS, K2 PASS WITH SCOPE). Closed.
- MB, I=1, m'>=2: the SP composition (IPWS, any infinity type) gives SP1/SP3/SP4, mu=2e, one
  (2,2e-1) cusp, and e<=9 at (4,6). The consumer is the SI chain plus the bounded end-cover
  exclusion (mu<=8). **Hole H1** is here (s.5).
- MB, I>=2, coprime: the nonrigid part and the exact families are closed (C/290 + abelian
  consumer; G1 PASS by Luna K4). Rigid rows use the Luna priority partition (3p, f2, sg, 1p, 2p):
  * smooth Y, M_j=A1, f=1, any hM: R1-R3 (review-08-composition-opus, IPWS). Closed.
  * some f_j>=2: Theorem R (IPWS, any Y, hM, I). Closed.
  * M_j not A1: impossible by BGV Cor 11.4(1). QC, but only in the unmerged proposal
    `research/literature/bgv-2026-literature-statements-proposal.yaml` (H5).
  * Y singular: zero loss forces smooth Y (IPWS surplus). Positive loss, hM=1: one quotient
    point (ADM B2, BGV adapter), V_0 Seifert, t<=2; t<=1 closed (IPWS), t=2 COND (H5).
    Positive loss, hM>=2: RED. This row is exhaustive.
- MB, I>=2, m'>=2: generic ordinary birational (C/146, 2<=r<s only), protected nonshear
  (C/301), protected-rigid = R6(c) as a class in FA/06 and FA/09, but not in FA/10 or FA/11
  (**H2**).
- r=1, m>=2 (either I): C/146 excludes r=1 (Luna FA/06 review, repair 1). The wall has been in
  no RED list since FA/08 (**H4**).

Reducible D: II.1 (C/275-276) and II.2.a (C/181-185) are closed. II.2.b is R7. FA/06 carried R7
as one class. FA/10 and FA/11 replace it by mechanism residuals (i)-(iv) plus the row 8c
"gate". These are not a partition (**H3**). Inside R6 and R7 the RED line "R4 f=2: e=3" is only
the reviewed index-three sub-case. For e>=4, f>=2 is not excluded (ADM: index 4 and 5 are only
computational evidence), so it must stay inside the R6(c) and R7 classes.

## 2. Scope hygiene: 12 closures checked against their leaves

| closure (status) | reviewed scope | leaf hypotheses | covered? |
|---|---|---|---|
| G0 (IPWS, g0-closure-review) | Keller, mu>1; X=C^2 open in normal Y | root | yes |
| R1-R3 (review-08-composition-opus, IPWS) | coprime 2<=r<s, irreducible complete C, Y smooth, M_j=A1, f_j=1, any hM, any I; o=1 from P2 s.1 (count-free), S3 Seifert QC (Geiges-Lange) | rigid coprime, smooth residue-one | yes |
| R4 Theorem R (y-normalizer review-opus, IPWS) | coprime irreducible; no Y, M_j, hM or I restriction | f_j>=2 there | yes |
| NODE_FREE (IPWS) | complete irreducible, A1-normalized, all points unibranch | I.U (any m', r) | yes |
| HB gate (IPWS; Luna K1) | complete irreducible, arbitrary infinity | I.MB0 | yes |
| SP composition (bb2 review, IPWS) | irreducible, A1 normalization, I=1, any (n1,n2) | SP input for I=1, all m' | yes (it produces SP data; it is not an exclusion) |
| (4,6) I=1 (Luna, `C_20260923_R6_SPECIAL_46_I1_EXCLUSION`) | degree frame (4,6), **special infinity 2p4q5=3p3q6**, I=1 | FA/10-11 "R6(b) (4,6) I=1 CLOSED" | **no**: generic infinity is outside the scope (H1) |
| R5 t<=1 (Luna, solid-torus node) | non-special coprime, hM=1, unique quotient point, V_0 solid torus | R5(ii) hM=1 t<=1 | yes |
| T* and (D) (bb2 review-opus, IPWS) | E=1 structure; S1/S3, (B1) are AP inputs; one coordinate system | R7 E=1 sector (D) | yes, COND on S1/S3 (bb3 review IPWS on disk, not recorded) |
| Theorem K (w9r3 review-opus, IPWS) | Y smooth, one coprime type, distinct kappa, **B the only ramified component**, B-primes A1 with f=1 | "R_k sector CLOSED" | only that sub-sector; singular Y or f>=2 in R_k is open and not listed |
| Attached corridor (Luna, IPWS) | exactly two active components, corridor hypotheses, any inactive decoration | R7 corridor | yes |
| Theorem G + BGV (R5 cuspidal M) | premise empty by BGV Cor 11.4(1) | R5(i) | yes, subject to merging the QC entry (H5) |

## 3. Endpoint: mu=1 => the four identities

`DEGREE_ONE_FOUR_IDENTITIES` is CONDITIONAL-REVIEWED-CANDIDATE, depending only on
`ORIGINAL_DEGREE_ONE` (the tree's output). Review file
`research/general-pq-carry-20260911/r15/c0-terminal-duel/06-original-degree-one-four-inverses.md`.
I re-derived it: F contracts no curve (dF invertible); with x=A0(P,Q)/A1(P,Q), gcd(A0,A1)=1,
a nonconstant A1 sends a component of {A1(P,Q)=0} into the finite V(A0,A1), so x, y lie in
C[P,Q]; (I3), (I4) follow from algebraic independence of P, Q by injective substitution.

This is the classical theorem of Keller (1939) as stated in BCW 1982, Theorem 2.1
(`BCW82-T21`, QUOTED-CHECKED): for a map with invertible Jacobian, birational is equivalent to
invertible. No Zariski Main Theorem is needed. The step is sound. The implication "no Keller map
with mu>1" => mu=1 is trivial (mu>=1 is finite since J!=0).

## 4. Circularity

- No reviewed closure lists JC2, `ORIGINAL_DEGREE_ONE` or R19 as an input. G0's review checks a
  15-node closure with no R19/G0/interface node.
- The terminal equivalence (torsion/19 T1-T3; pi1-covering s.0 T1, AP) is used by no closure;
  all of them use X=A2 only in the forward direction (chi=1, S3=dW_X, Theorem A).
- The external inputs do not assert JC2: Jelonek, Chau, BGV (the authors claim no JC2 over C),
  Domrina, Oka-Sakamoto, Forstneric, Geiges-Lange, Lin-Zaidenberg.
- The r=1 descent and the R6 depth descent are well-founded reductions (strictly decreasing
  degree sum, resp. depth), not circles.
- Caution, not circularity: assessment s.3 lists five JC2-hard uniform reformulations, so some
  RED cells may be as hard as JC2; that does not affect the implication audited here.

## 5. Holes, in tree-walk order, each with a repair

**H1 (first hole). Nonprimitive I=1 at generic infinity.** The SP composition sends every
nonprimitive I=1 multibranch source to the SI chain with mu=2e and one (2,2e-1) cusp. The
bounded end-cover exclusion (`C_20260922_SI_MPRIME2_BOUNDED_END_COVER_EXCLUSION`) reaches only
mu<=8. The Luna (4,6) closure is scoped to special infinity, eq. (1). Its own appendix exhibits a
birational generic-infinity (4,6) curve with a (2,9) cusp. So generic-infinity (4,6), I=1, e in
{5,...,9} (the SP bound) is not closed. FA/10-11 R6(b) says "other I=1 special-infinity types";
that excludes both (4,6) and generic infinity. C/146 needs ordinary singularities. C/301 needs
W not contained in C[p], and nobody has checked that for this class. Location: FA/10 s.2-3 R6(b),
and FA/11 l.49 and l.73-75. Repair: redefine R6(b) as "I=1, m'>=2, every infinity type, except
the special (4,6) cell", with the smallest instance generic (4,6), e=5, mu=10. Alternatively cite
a reviewed nonshear or edge-relation closure for generic infinity.

**H2. R6(c) truncated.** FA/09 s.3 has "R6(c). Protected-rigid nonprimitive I>=2" as a class.
FA/10 s.3 and FA/11 l.76 list only the (4,14) s=7 family and p=t^4+at^2+bt. R6(a') produces
only SP1/SP3, and R6(b) at I>=2 names only I=2 (4,6). So a protected-rigid I>=3 member, or an
I=2 member of another type, is in no listed cell. Repair: restore the class sentence. It also
absorbs R4 with e>=4 and singular Y at I>=2.

**H3. R7 is no longer a partition; sole-active supports are missing.** Items (i)-(iv) cover
multi-active supports, the E=1 structures after T*, and the E=0 chains of the mu=6 profile.
A support with one active component B and arbitrary inactive components is closed only for a
collapsed fibre (`C_20260923_ONE_FIBRE_ACTIVE_CORE`), generating common-tube factors
(`C_20260923_SOURCE_PRESERVING_ACTIVE_CORE`), or Theorem K (Y smooth, f=1, one coprime type,
distinct kappa, nodal contacts).

FA/10 and FA/11 call row 8c "the gate" for sole-active R7. But w9r2 (AP) shows that o=1 is not
enough: its Step 3 fails as stated, and its first gap is tau(X)=X. Likewise w9r1 needs a
reducible replacement of row 8c plus the linking datum lk(dM1,dM2). Location: FA/10 s.3 R7,
FA/11 l.77-83. Repair: add "R7(v) sole-active supports outside Theorem K, one-fibre and
generating cores (any Y, any f, any type)", or restore R7 as the whole II.2.b class minus the
reviewed sectors.

**H4. r=1 wall.** Luna's FA/06 review demands "I.MB2.np.r1 ... RED = R6 unless the separate
r1-wall descent receives independent review". Neither has happened, and FA/08-11 drop the wall.
I checked the descent (Astra `r1-wall-closure.md`) and it is valid. The shear
Theta(U,V)=(U,V-cU^k) keeps Keller and mu, and A_(Theta o F)=Theta(A_F). Complete, irreducible
and birational all survive. The degree sum strictly drops, and the process ends at a line (the
reviewed coordinate exclusion; birationality forces deg p=1) or at r'>=2. Repair: a fresh review
plus a node, then state in FA/12 that r=1 reduces to the other leaves.

**H5. Non-RED inputs of COND closures.** Closing the RED cells does not discharge the following:
- R5(ii) hM=1 t=2 (w9r1 T2 review: "IPWS for the conditional implication") also needs
  (i) tau=g for positive-braid closures (QUOTED-UNCHECKED), (ii) the Seifert Euler pull-back
  rule (not QC), (iii) Lemma C (COND on the MPV reading), and the AP w8r3 s.2-3 and w8r2
  Prop. D;
- T* and Theorem P need S1/S3 (bb3 review IPWS, on disk but untracked and unrecorded);
- the BGV Cor 11.4(1),(2) QC entries (R5(i); ADM B2's unique quotient point) are not merged
  into `docs/literature-statements.yaml`. Repair: list these as RED record/QC items.

## 6. Non-claims
No status is changed; H1-H3 are coverage gaps, not counterexamples (H1's class may prove nonshear
or excludable, but no record says so). JC2 remains OPEN.
