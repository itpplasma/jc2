# Fresh review (bl2): FA/16 s.1 "Coordinator combination" for row 8c (b2), in-chart first cell (72,108)

- VERDICT: FAIL (as stated). The parts upstream of GGHV pass: (a) and (b) PASS, (d) PASS, and the arithmetic (e) is correct *given* a per-pair GGHV.
- SCOPE THAT HOLDS: in the exact bb2 chart under TD(iv)'s leaf contract: d even, n=3d/2, g=d/2, (r,s)=(2,3), (deg P,deg Q)=(2G,3G),
  G in [16,2d+1], G composite and !=4. The first surviving cell is d=8, G=16, (deg P,deg Q)=(32,48), not d=18.
- FIRST BAD BRIDGE: (c). GGHV22 Thm 2.1 cannot be used per pair as literally printed. The literal reading contradicts the paper's own
  open case (s.3.1). The proven route to its degree table goes through GGV17 Prop 4.7, whose degree preservation uses minimality (gcd=B).
  The in-chart pair is not known to be minimal. The same defect hits the s=3,5,7 step of C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR, so (f) fails too.
- CONDITIONAL REPAIR: if the [5]=arXiv:1708.07936 table covers every (m,n)-pair (not verified; [5] is not in the repo), then G=16..35 fall.
  The survivors become G in {36,38,39,40} or composite G>=42, and the first cell is still d=18, G=36, (72,108). At d=20, G=38,39,40 are new relative to FA/16.
- BASE: 0e45682c7cd22def94ad3639b283b066cdb3e710. FA/16 sha256 19442ad3..., TD proof 6eacc80d..., bb7 proof 4c860ea1..., GGHV pdf ac18e80c...
- ORACLE: survivors.py/.log is my own brute force from the raw predicates (it searches n and deg P; it does not use the closed forms). Exit 0. It runs
  three variants: no GGHV, the literal GGHV, and the conditional salvage.
- STATUS CHANGES: none. The reviewer did not author any item under review.

## 1. (a) Chart contracts: PASS. TD(iv)'s contract implies T's.
Both use the same original plane X=A^2_(f,u) with pi|X=(f, c f^5 u+beta(f)) (NQ s.1 / bb2 s.3). They also share the w9r3 poles p1=2, q1=3.
- TD(iv) uses -v_E2=deg_u. row8c-e1-face-low s.2 proves this for arbitrary beta: f=1/v, and the top u-degree term cannot cancel.
- T uses the E1 chart (1) of row8c-pole-degree-transfer s.1 after the lawful normalization u->a u+gamma(f), with deg beta<=4. That
  normalization preserves deg_u and the identity -v_E2=deg_u. T's degrees are measured in the same normalized (f,u) coordinates as d.
- Therefore TD(iv)'s leaf-realisation-in-chart contract implies T's hypotheses (chart, p1=2, noninvertible pair). The converse fails,
  because TD needs the NQ twig. The combination therefore lives exactly on TD(iv)'s contract.
- The two-output box (H108) is needed only for TD's h_N>=59. It is not needed for (r,s)=(2,3). Note that H108 itself imports from the
  same GGHV paper; see s.3.3.

## 2. (b) Converting u-degrees to total degrees: PASS (equality, not only an inequality)
- TD(iv) gives (deg_u P,deg_u Q)=h_2(2,3). If d=2h is not a divisor of n=3h, then deg_u(Q-E(P))=max(3h,2h deg E)>=3h for every E with deg E>=1.
  Hence Q is u-minimal and Q~=Q-c. So deg Q~=deg Q.
- Lemma S (bb7 s.4(i), LANG91-SIM, Opus and Luna IPWS) gives the exact ratio deg P/deg Q~ = d/n = deg_f P/deg_f Q~. The proof is constant
  rho on the weight quadrant. Its only noninvertibility input is deg_f Q~>=1.
- Hence deg P=2G and deg Q=3G, with G=gcd, as exact equalities. The upper bound G<=2d+1 is the separate inequality from the transfer,
  2G=deg P<=2+4d.

## 3. (c) GGHV22 per pair: FAIL
### 3.1 Exact statement (primary arXiv:2204.14178v1, printed p.2, read by me)
"Theorem 2.1. If (P,Q) is a counterexample to the Jacobian Conjecture, then we have either max{deg(P),deg(Q)} >= 125, or
(deg(P),deg(Q)) in {(72,108),(108,72)}." Printed p.2 continues: "Based on the tables obtained in sections 5 and 6 of [5] ...",
where [5] is GGHV, *Some algorithms related to the Jacobian Conjecture*, arXiv:1708.07936. The same page (and the abstract) says the
(72,108) case "couldn't [be] solve[d] ... thus it is left open", and the paper raises Moh's bound only to 108.

### 3.2 Why the literal per-pair reading cannot be the proven content
Suppose (P0,Q0) is a counterexample of degree type (72,108). Then (P1,Q1)=(P0+Q0,Q0) has J(P1,Q1)=J(P0,Q0) in C^* and C[P1,Q1]=C[P0,Q0],
so it is again a counterexample. Its degrees are (108,108): max 108<125, and the pair is not in the exceptional list. The literal Theorem
2.1 would therefore exclude (72,108) and give max>=125 for every counterexample. The authors state that this remains open. So the printed
quantifier over *all* counterexamples overstates what the paper proves. Pairs whose degrees divide are implicitly reduced, not excluded.
This is a counter-model to the literal reading. It needs no knowledge of [5].

### 3.3 Where the normalization comes from
The paper's machinery is GGV17 ([1]; local literature/ggv-2017-shape.pdf). GGV17 s.4, p.14 defines B as the minimum of gcd(v11(P),v11(Q))
over all counterexamples, and calls a pair minimal when gcd=B. Prop 4.7 (p.16): "Let (P,Q) be a minimal pair. Then there exist ...
phi in Aut(L) such that (phi(P),phi(Q)) is an (m,n)-pair satisfying v11(phi(P))=v11(P) and v11(phi(Q))=v11(Q)." Its proof (p.18) gets the
degree equality (4.10) only via "Since (psi(Pbar),psi(Qbar))=(P,Q) is a minimal pair, equality must hold". Without minimality,
(4.11) gives only deg P = m v11(R)(abar+k bbar) >= m(abar+bbar) = deg Pbar, with the same ratio m:n. The in-chart pair is an arbitrary
hypothetical counterexample with no minimality, and it is not known to be an (m,n)-pair as it stands: Definition 4.3 also requires
v_{1,-1}(en_{1,0}(P))<0. Therefore "3G<125 impossible unless (72,108)" is not established for it. The registry already records the
matching slip for GGV17-B16/C79 (bounds on B are bounds on the minimum). GGHV22-125 in docs/literature-statements.yaml and the Luna review of
d8-g16 ("universal over counterexamples, with no minimal-counterexample restriction") repeat the literal reading. That is the concrete
defect here.
The abstract of [5] (fetched from arxiv.org/abs/1708.07936) says "all the pairs (deg(P),deg(Q)) with max <= 150 for any hypothetical
counterexample". It does not state whether the tables need minimality or hold for every (m,n)-pair. That is the one open literature fact.
It was not resolved here, and it was not guessed.
H108 (two-output box, TD's h_N>=59): the reduction in 3.3 never raises degrees, so max>=108 per pair would follow once [5]'s table
holds for every (m,n)-pair. It has the same open condition. This is not decided here and not used by the combination.

### 3.4 Conditional salvage (reviewer reading; not a theorem)
Assume (H5): Theorem 2.1 holds for every (m,n)-pair (arbitrary gcd). Take an in-chart pair (2G,3G). Elementary target shears are not
needed, since neither degree divides the other. The Prop 4.7 construction without minimality gives an (m,n)-pair of the same ratio 2:3
with G'<=G, and Heitmann gives G'>=16. If 3G<125, then 3G'<125, so G'=36 by (H5), hence G>=36. For G in 37..41, 37 and 41 are prime
(ABH), and 38, 39, 40 are NOT excluded without corner-specific data from [5]. The salvage survivors are G in {36,38,39,40} or composite G>=42.
At G=16 the reduction cannot lower G, so (32,48) falls under (H5). Two points are unchecked: the Prop 4.7 steps (4.6)-(4.11) without
minimality, which I read as not using it, and (H5) itself.

## 4. (d) HEIT90 and ABH94: PASS per pair
- HEIT90-T223 (yaml, QUOTED-CHECKED): hypotheses f,g in C[x,y], unit Jacobian, C[f,g]!=C[x,y]. No minimality, so it applies per pair.
  Scale J to 1. GGV17-DEFB confirms that B>=16 bounds every pair.
- ABH94-T36 (yaml, and a second reading in bb8 quotes.md Q1): any f,g with the Jacobi condition, n not dividing m and m not dividing n,
  gives a gcd that is not 1, a prime or 4. (2G,3G) satisfies neither-divides. It applies per pair.
  I did not re-read the ABH scan myself. I rely on the two recorded primary readings.

## 5. (e) Survivor table (survivors.log, own brute force, d<=40)
- No-GGHV (the scope that holds): d=8 gives G in {16}; d=10 gives {16,18,20,21}; d=12 gives {16,18,20,21,22,24,25}; and so on. Every odd d and every d<8 is empty (asserted).
- Literal GGHV (claim as written): d=8..16 are empty, d=18 and d=20 give G=36 only, and d=22 gives {36,42,44,45}. This reproduces FA/16's arithmetic exactly, including
  "G=36 or composite G>=42, d>=18", the d=18 cell (deg_u)=(18,27), (deg)=(72,108), and "next G>=42 at d>=22".
- Salvage (H5): the first cell is d=18 with G=36 only. d=20 gives {36,38,39,40}.

## 6. (f) The d=8 clash: FAILS with (c)
TD(iv) at d=8 gives n=12, g=4, s=3, and T gives G in {16,17}. G=17 is prime, so it is excluded by ABH (per pair; PASS). G=16 gives (32,48). The
refined floor C_20260923_ROW8C_D8_REFINED_DEGREE_FLOOR removes s=3,5,7 only through the same per-pair GGHV reading as in s.3, so it inherits the
defect. The s=1 cell uses the H16 fixed-output bound instead and is unaffected. Hence "d=8 empty" is not established. (32,48) with G=16
is the honest first in-chart record. It would fall under (H5), because at G=16 the reduction cannot lower G.

## 7. Controls (line where each fails)
- The (P0+Q0,Q0) shear is the counter-model to the literal quantifier (s.3.2). It satisfies every hypothesis of the literal Theorem 2.1 and
  shows that the literal statement is stronger than the proven one.
- C* x C pairs: not in C[f,u]. Lemma S and HEIT, ABH and GGHV need polynomial support. They fail at s.2 (Laurent support).
- Danielewski A^2->Y_(l+1) (review-luna): J not constant. No Keller pair, so no s.2 and no literature import.
- Fold W=(z^3+wz,w): JF not constant, so s.2 is void. Briancon: no mate, so no pair. 3D control (docs/control-normalization.md): no
  plane degree theorems (HEIT, ABH and GGHV are plane-only). RK maps: the source is not A^2.
None of these realises every hypothesis of the combination. The decisive defect is literature scope, not a missing geometric hypothesis.

## 8. Retired / not retired
Retired implication: "TD(iv) + T + HEIT + GGHV22 Thm 2.1 (literal) + ABH => in-chart survivors G=36 or composite G>=42, first cell d=18, d=8 empty."
It is not valid without a minimality or all-(m,n)-pair scope for GGHV. Not retired: the conditional d=18 first cell under (H5). Next
decisive step: read [5] (arXiv:1708.07936) s.5-6 and check whether its corner tables assume gcd=B. If they do not, verify the non-minimal
Prop 4.7 reduction and settle G=38,39,40 at ratio 2:3.
