# R6(a) CAP-SI: the marked-cap contract at special infinity (coprime-frame scope audit)

- CLAIM: under SP1, SP3, C/201-202, C/126 and C complete irreducible with birational normalization A1->C of degrees n1=m'r<n2=m's, m'>=2, gcd(r,s)=1 (no SP2), every clause of the literal marked-cap contract consumed by C_20260922_SI_CHART_TRACE_IDENTITY and C_20260922_SI_BRIDGE_B_PERIPHERAL_REDUCTION holds (s.2). Only 03 Lemma A and SP4' use gcd(r,s)=1; the SI chain consumes neither. Lemma A' (s.3) replaces Lemma A for two-pair ends. That discharges the "supplied two-Puiseux-pair cable end" input whenever gcd(m',j)=1, for example every m' prime, including (4,6).
- STATUS: AUTHOR-PROOF (scope-extension audit of reviewed arguments plus Lemma A'); fresh review required. Corner/cable identities EXACT-COMPUTATION-SCOPED (check_corner_cable.py, receipt.txt).
- BASE: 827092b8 (main, dirty tree; no tracked file read as modified input). Writes only this directory.
- DEPENDS-ON: R1_CAP_CONTRACT_ADAPTER (slack-one/review-cap-contract-second-20260921-db811329/review.md s.1-6, "R2"); R1_SMOOTH_PRIME_CAP (slack-one/03-marked-collar-repair.md, "03"); rank-one-normalizer proof.md s.1 (SP4'); C/201-202; C/126; SI-stein-trace/bridge-b-astra/proof.md s.1-3 ("BB", IPWS).
- CONSUMER: SI_CHART_TRACE_IDENTITY, SI_BRIDGE_B_PERIPHERAL_REDUCTION, SI_B0_COMPANION_EXCLUSION, SI_NONZERO_B_ZERO_EDGE_EXCLUSION (FA/06 s.9 R6(a), leaf I.MB1.np and the smooth one-prime part of I.MB2.np).
- PLANE INPUT: X=A2 gives the source S3 (R2 s.4, 03 lines 199-208), the rational tree/one end (R2 s.2), W_X=B^4 (SI 02-result line 71: chi(A2)=1 enters here), Pic(Y)=Z, O(Y)*=C* (w7r2 s.1). Keller input: div omega=(e-1)M (R2 s.5), used again as c1.Sigma=-(e-1) (SI 02-result line 170). Budget (B)/(1.2) enters only SP4', which the SI chain does not consume: grep of the SI chain for mu-1, Delta_y, budget, SP4 and rho(h finds no hit.
- CONTROLS: SI nine-sheet (C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL) is a target end/action/cap package without a Keller source. It fails row 0 (SP1). CAP-SI is consistent with it, so CAP-SI is an entrance, not an exclusion; R6(b) is still needed.
  C*xC: X!=A2, fails row A4 (boundary not S3), row A2 (tree/one end) and W_X=B^4 (H1=Z, SI 02-result line 251). C3 (docs/control-normalization.md): a 3-fold, fails at A2 (Hodge-index connectivity) and A4 (surface plumbing).
  Briancon: no mate, no Y, fails row 0. Henon: mu=1, M empty, e>=2 fails (SP3), rows vacuous. RK (unconventional/ideas.md s.3): Omega!=C2, fails SP1 (Y minus M=A2) and row A4.
- FIRST GAP: (i) a fresh review of rows M2, M4, M7-M10 and Lemma A'; (ii) for the I=1 (4,6) member class, confirmation that the producer of SP1 and SP3 (01-source-extension.md s.2-3) is coprime-free as its line 26 asserts; (iii) ends with gcd(m',j)>1 (deeper iterated cables; composite m') are not covered by Lemma A'.
- NON-CLAIMS: no R6(b) (the B!=0 edge relation is still required after (a)), no R6(c)/Lemma L, no SP1 or SP3 for I>=2, no singular Y, no several primes, no exclusion, no JC2.

## 0. Setting

(n1,n2)=(m'r,m's), r<s coprime, m'>=2; (4,6) is m'=2, (r,s)=(2,3). At the corner, A0(u):=u^n1 P|Mbar with Q=u^-n2.
Let j be the least exponent with a_j!=0 and m' not dividing j. It exists because the end is birational: if A0=F(u^m'),
then (P,Q)|Mbar would factor through u^m'. All exponents below j are divisible by m'. Also j=n2-beta, where beta is the
second characteristic exponent of 02-result s.1 (checked exactly on 4 curves by an independent Puiseux route, s.4).
There are exactly two pairs iff gcd(m',j)=gcd(m',beta)=1, which is automatic for m' prime.

## 1. Step table: where the coprime frame enters, and its special-infinity replacement

| row | step (file:line) | coprime use | special-infinity replacement |
|---|---|---|---|
| 0 | SP1, SP3 hypotheses; R2:75 lists "coprime ... normalization" | a label of the input only | hypothesis: degrees (n1,n2), n1<n2 |
| A1 | R2 s.1 (84-119): projective S, pi_bar^-1(A2)=Y | none (Y smooth) | unchanged |
| A2 | R2 s.2 (121-155): Hodge-index connectivity, tree, one edge; line 149 "pole orders exactly r,s" | no: uses degree one + one end | pole orders exactly (n1,n2); M=A1 => C^nu=A1 |
| A3 | R2 s.3 (157-178): boundary-only separation | none | unchanged |
| A4 | R2 s.4 (180-205): B u Mbar has S3 plumbing | none (PLANE) | unchanged |
| A5 | R2 s.5 (207-269): Q=u^-s (211), integrate dP^dQ, P/Q regular "because s>r" (260) | only s>r, not gcd | Q=u^-n2, P=u^-n1(A0+u^k w^e), k+n2-n1>=0, f=|Q|^2 on full corner |
| A6 | adjunction on Mbar (w7r2 row 6) | none | k=eb+n1+n2-1 (also BB (1.1)) |
| A7 | R2 s.6 (274): u is "the target tube parameter because Q=u^-s" | embedding of T_0(u,eta) came from Lemma A's D>0 | T_0 is a local biholomorphism (Jacobian n2 u^(-n1-n2-1)) injective on the end circle; embedded for eta-radius below the actual separation, about c eps^j (BB s.1 lines 86-95, IPWS) |
| M1 | 03:16 contract "coprime ... 2<=r<s" | hypothesis | as row 0 |
| M2 | 03 Lemma A, line 55 "Because gcd(r,s)=1, D>0" | YES | FAILS as written: for zeta in mu_m', 1-zeta^(-n1)=0, so at t=1 T_1(zeta u,eta)=T_1(u,eta) and the monomial tube is m'-to-1. Replacement: Lemma A' (s.3), for gcd(m',j)=1 |
| M3 | 03 Lemma B (4)-(5), log collar fixing (u,w) on the M corner | none (uses A5) | unchanged, with -2 n2 log|u| |
| M4 | 03:160-163 "choose m so k+em>0 ... Lemma A's root-separation" | uses Lemma A's eps-independent D | choose m with k+em>j; then delta=eps^(k+em) < c eps^j for small eps |
| M5 | 03 (6): missing component |u|=eps, |w|<=rho, eta=u^k w^e, degree e | none (residue one) | unchanged; "retained degree-one" is descriptive, since separating components needs no degree |
| M6 | 03 disk cap Delta, N_Delta, source S3 (182-208) | none (PLANE, one end) | unchanged: W_X=B^4, W_Y=W_X u 2-handle |
| M7 | 03 s.3 (7) h=(k/e)h0-d0 | uses Lemma A (target Seifert fibre) | pi_*(d0)=-h_eta+k m_1 is literal (BB (1.2)); cable fibre h_C=h_eta-j m_1 (Lemma A'); its one-turn lift runs ((k-j)/e)h0-d0 |
| M8 | 03:217 "one-turn lift is closed because ... monodromy trivial", so e divides k | YES (SP4') | FAILS; replaced by N_*=e/gcd(e,k-j)=e/gcd(e,B), since k-j=eb+B exactly (s.4) |
| M9 | 03 (8) lambda=d0-b h0 | none | unchanged |
| M10 | 03 (9) lambda=((r+s-1)/e)m_M-h, a integral | uses M7, M8 | h_*=N_*(((k-j)/e)h0-d0)=A_* m_M-N_* lambda, i.e. BB (0.3), derived independently |
| D1 | rank-one proof.md:85 "The regular fibre is central in pi1(E)" | YES (E(T(r,s)) Seifert) | FAILS: E(K_inf) has a JSJ torus and no central fibre (02-result 62-64). Replacement: centrality in pi1(cable space) only, orbit-wise (BB s.3 line 194, IPWS). Not consumed by the SI chain |
| D2 | (1.2) mu-1=e+sum Delta_y | none | true but unused (it only killed o in D1) |

## 2. CAP-SI as far as the table allows

Under the CLAIM hypotheses the actual source supplies, on one compactification:
(i) smooth projective V with pi_bar^-1(A2)=Y; B=V\Y SNC; Mbar=P1 meets B once, transversally; the pole orders are exactly (n1,n2);
(ii) retained ends separated from Mbar and from the crossings by boundary-only blowups; D=B u Mbar is the full reduced SNC boundary of X, and ∂N(D)=S3 (source);
(iii) the corner Q=u^-n2, P=u^-n1(A0(u)+u^k w^e), A0(0)!=0, k=eb+n1+n2-1, k+n2-n1>=0, with f=|Q|^2 on the whole corner;
(iv) an embedded target tube (u,eta) of radius delta<c eps^j; W=pi^-1(Sigma) is identified with ∂N(B) by a level flow that is the identity on the M corner; the missing component is exactly (6), of degree e, with torus T_M;
(v) the normal disk bundle N_Delta agrees with (6); lambda=d0-b h0, m_M=h0; W_X=V\int N(D)=B^4 with ∂W_X=S3; W_Y=W_X u (2-handle along K_cap);
Z=∂W_Y -> Sigma is finite and branched over J=K_inf.
These are exactly the objects listed in framed-pair-adapter-astra/proof.md s.0 and BB s.0 (0.1) and (1.1).
Neither consumer uses Lemma A, (9) or SP4' (grep: no hit for SP4, "(9)", r+s-1, rho(h or Lemma A in the SI chain).
So the literal smooth one-prime residue-one marked-cap contract holds at special infinity, and the SI chain applies to every source with SP1 and SP3.
Not supplied: SP4' (D1 fails) and the integrality e|k (M8). The SI chain uses N_* instead.

## 3. Lemma A' (two-pair ends): the cable end in the marked frame

Assume gcd(m',j)=1. Set A_t=(1-t)A0(u)+t(A0(0)+a_j u^j), T_t(u,eta)=(u^-n1(A_t(u)+eta),u^-n2), and run 03's vector field (2)
with dP/dt=beta(|eta|) u^-n1 (A0(0)+a_j u^j-A0(u)).
Separation, uniform in t. Take roots u'=zeta u with zeta^n2=1.
(a) If zeta is not in mu_m', then zeta^n1!=1, and the centres differ by |A0(0)(1-zeta^-n1)|-O(eps^min(m',j)), which is bounded below.
(b) If zeta is in mu_m'\{1}, the exponents below j cancel (they are divisible by m'), so
A_t(zeta u)-A_t(u)=a_j(zeta^j-1)u^j+(1-t)O(u^(j+1)), and zeta^j!=1 because gcd(m',j)=1.
So with eps small and the outer radius delta_+<|a_j| min|zeta^j-1| eps^j/8, all moving disks stay disjoint. 03's ODE uniqueness then gives the exact
Phi_t(T_0(u,eta))=T_t(u,eta), which fixes Q and the labelled eta. The flow is supported in the thin tube.
Model at t=1. Put v=u^m', xi=a_j u^j+eta. Then P=v^-r(A0(0)+xi), Q=v^-s. This is Lemma A's coprime (r,s) tube V={|xi|<=delta_V} of the
torus knot {xi=0}=T(r,s), whose exterior is Seifert fibred by the weighted (r,s) action.
For small eps the whole isotopy stays inside int V, because |A_t-A0(0)|=O(eps^min(m',j)). On V, phi_theta: u->e^{-i theta}u,
eta->e^{-ij theta}eta, that is, (v,xi)->(e^{-im' theta}v, e^{-ij theta}xi), is an effective circle action.
It preserves Sigma and the thin tube. Its core is exceptional of multiplicity m', and K_inf={eta=0} is a regular orbit.
On ∂V the fibre is m' h_0-j m_0=m' ell_0+(m'rs-j)m_0. Hence K_inf=C_{m',a}(T(r,s)) with a=m'rs-j=m's(r-1)+beta,
as in BB (0.2). On the literal tube torus T1 the cable fibre is h_C=h_eta-j m_1, which agrees with BB (2.2) and (1.3):
m a-w_Q-n1=beta-n2=-j (exact symbolic identity).
Lifting to T_M through eta=u^k w^e gives rows M7, M8 and M10.
For gcd(m',j)>1 the endpoint is non-birational: step (b) fails for the zeta of order dividing gcd(m',j). This is the deeper-cable case, and it stays open.

## 4. Exact checks (check_corner_cable.py, receipt.txt; <5 s, exact rationals)

Oracle 1: j from the corner series A0(u), found by series reversion of u=q^(-1/n2).
Oracle 2: beta from the independent Puiseux series of q in z=p^(1/n1).
- C/280 p=t^4+t, q=t^6+(3/2)t^3: j=9, beta=-3, cable C_{2,3}(T(2,3)). Both match 02-result s.1.
- generic p=t^4+t, q=t^6+t^5: j=1, beta=5, cable C_{2,11}(T(2,3)). Both match 02-result s.1.
- two more (4,6) and (4,10) curves: j=n2-beta holds, and every exponent below j is divisible by m'.
- symbolic: m a-w_Q-n1=beta-n2; a=m rs-j; k-j=eb+B, where B=ma-c_inf is BB's (0.2).
The checks cover formulas only. The isotopy and the cap surgery are topological steps that no checker certifies.

## 5. Consequence and next step

If reviewed, R6(a) holds at SP1+SP3 scope for every m'>=2, with no two-pair hypothesis needed for the contract itself.
The Bridge-B cable-recognition input also holds whenever gcd(m',j)=1, so it holds for the (4,6) I=1 member class
once item (ii) of FIRST GAP is confirmed. What stays open in R6: (b) the B!=0 relation n=e*S_edge/(B*S_edge-me);
the nine-sheet control shows that end data alone cannot settle it. Also open: the deeper cables in (iii), and (c).
Next decisive step: a fresh reviewer freezes R2 s.1-6, 03, BB s.1-3 and this file, and reconstructs rows M2, M4, M7-M10 and Lemma A'.
