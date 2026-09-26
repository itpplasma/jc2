# Review: recursive marked-end descent (R6(a'), gcd(m',j)>1), fresh independent Opus reviewer

- VERDICT (1) proof.md Theorem E: INDEPENDENT-PASS-WITH-SCOPE. E1-E4 rebuilt; no bad bridge. It replaces the END clauses of Lemma A' at every depth. It does not replace the companion clause "V has Seifert-fibred exterior", or "isotopy inside int V" for V=tube(K_(g-1)) (s.2.4).
- VERDICT (2) source_lift.md (S): INDEPENDENT-PASS-WITH-SCOPE, CONDITIONAL on SP1+SP3 (the literal w7r3 contract) and on (1). One wording repair: M4 must read k+e*m>j_g (s.3).
- VERDICT (3) descent_scope.md Lemma I: PASS (elementary functoriality). The Danielewski-type example Y={xz=y(y-1)} was rechecked. It excludes nothing.
- W CONSISTENCY: no claim contradicts the w8r3 witness W. W's end (C/280, depth g=1) has a_1=3 and beta_1=15 by my oracle, as Theorem E predicts. Theorem E says nothing about rho or f.
- EVIDENCE: my review is IPWS for the packet's claims at the scope above. Oracle = numerical braid-winding linking numbers (not exact; every value is within 1e-5 of an integer), with no code shared with the author's checker.
- BASE: 140b10f59eea4c4e622c168ad7067f75d9662679 (packet clean at HEAD). sha256 proof.md 595965e92ccd2cd6c8e87a8e87903a5a53e08201fd592dff36f901150015a446, source_lift.md 9b8a9938e144d174bdcd61707d0d6408245819760ca0d3d118badb44d5ef66ae.
- DEPENDS-ON: w7r3 s.0-3 + review-opus (Lemma A', rows M4, M7, M8, M10, IPWS for gcd(m',j)=1); w8r3 s.1 (W); results-registry line 248 (Stein trace / marked cap, COND on cap).
- CHECKS: `timeout 120 python3 check_descent.py --resultants` gives PASS, 8201 families, 237683 assertions, 2.5 s. The JSON equals check.log (whitespace differs only). Oracle oracle_winding.py (log oracle_winding.log, 97 s): ALL-OK. lattice_check.py: 4000/4000.
- CONTROLS (s.5): nine-sheet is a depth-1 end, consistent with E, and fails SP1 at source_lift.md:9. All-r (2,2r-1): d_0=1, g=0, vacuous at proof.md:31-32 and source_lift.md:22. C*xC: fails source_lift.md:9-17 (W_X!=B^4). C3: fails proof.md:124-128 (no S^3 face, no knot theory).
  Danielewski: target not A^2, fails proof.md:17. RK: fails SP1 at source_lift.md:9. Briancon: no mate, no end, fails proof.md:17. Henon: no nonproper curve, vacuous.
- PLANE: the target plane enters at proof.md:124-128 (polydisk face in dB^4=S^3, knot/cable theory). The source plane dW_X=S^3 enters only through the imported contract (source_lift.md:9-17 = w7r3 rows A4/M6). Budget (B): not used (grep: no hit).
- FIRST GAP: the consumers. BB / SI-chain / companion-B0 / nonzero-edge use a torus companion T(r,s) with a Seifert-fibred exterior. At g>=2 the companion K_(g-1) is an iterated cable, so no consumer applies until an all-depth version is proved. SP1/SP3 producers and R6(b),(c) remain open.
- NON-CLAIMS: no exclusion, no R6 closure, no status change. Novelty of the classical cabling content is not assessed.

## 1. Frozen inputs and rerun

The packet directory is clean at 140b10f5. Its hashes match manifest.json for proof.md and source_lift.md.
The checker rerun reproduces check.log semantically. json.load equality holds. The stored log has compact inner lists, so a byte diff shows only whitespace.
The checker is the author's. I used it only as a reproduction, not as evidence.

## 2. Claim (1): Theorem E reconstructed

2.1 E1 (termination). Let d>1 divide M, N and every exponent. Then (P,Q) factor through u^d, and the chart is not injective on
a punctured neighbourhood. So j_i exists while d_(i-1)>1. Below j_i, every exponent is divisible by d_(i-1), and d_i | j_i.
Hence j_(i+1)>j_i, d_i<=d_(i-1)/2, and g<=log_2 d_0. The proof uses primitivity of the actual end, not a jet. Correct.

2.2 E2 (separation, uniform in s). Equal Q means u'=zeta u with zeta in mu_N. Put D_zeta,s = A_s(u) - zeta^(-M) A_s(zeta u).
If zeta^M!=1 then zeta is not in mu_(d_0), and the constant term is a_0(1-zeta^(-M))!=0.
Otherwise zeta is in mu_(d_(i-1)) minus mu_(d_i) for a unique i. Then zeta^(-M)=1, because d_(i-1)|M.
Every exponent of A_s below j_i lies in supp(A) or in {0,j_1..j_(i-1)}, so it is divisible by d_(i-1) and cancels.
The u^(j_i) coefficient of A_s is (1-s)a_(j_i)+s*a_(j_i)=a_(j_i), independent of s. Also zeta^(j_i)!=1, since ord(zeta)
divides d_(i-1) but not gcd(d_(i-1),j_i)=d_i. So |D|>=c*eps^J uniformly (J=j_g, eps<1, finitely many zeta, A convergent).
Disjointness of the moving disks for delta_+<c*eps^J/4 follows. The field dP/ds=chi(|eta|)u^(-M)(A_*-A) is smooth.
It is well defined, because the disks are labelled by the N roots and are pairwise disjoint.
It is tangent to the face (dQ/ds=0) and compactly supported in the interior of the face (|P|~eps^(-M) << eps^(-N)).
Points in the collar annulus may drift out of the support, since |A_*-A| can be >> delta_+. This does not matter for an ambient flow.
For |eta| below the inner radius, s -> u^(-M)(A_s+eta) solves the ODE with chi=1 throughout. Uniqueness then gives
Phi_s(T_0(u,eta))=T_s(u,eta), literally in (u,eta). Correct. The scope is ONE primitive end.
A simultaneous isotopy of several ends with long common Puiseux prefixes is not claimed. It is also not needed for the
irreducible one-place C of w7r3 s.0.

2.3 E3-E4 (framing). The signs were rebuilt independently:
(a) The knot direction is u clockwise (1/u counterclockwise), so Q runs counterclockwise.
(b) xi and eta are holomorphic normal coordinates (P=w^(-M')(A~+xi)), so the counterclockwise xi-circle is the positive meridian.
(c) The orbit of (w,xi) -> (e^(-ip th)w, e^(-it th)xi) is p*h_eta,(i-1) - t*m_(i-1) = p*ell + (p*beta_(i-1) - t)*m.
(d) On the new boundary, eta turns -t_i times per knot turn.
(e) The cable-torus parallel of a (p,a) cable links pa times.
These give a_i=p_i beta_(i-1)-t_i and beta_i=p_i a_i+t_i. So the sign in README item 2 is right.
Independent derivation by braid winding: for i>=1, lk(K_i,K_(i-1)) = [MN/d_(i-1) - sum_(zeta in mu_N/mu_(d_(i-1))) ord_u D_zeta]/d_i.
The class counts (d_(l-1)-d_l)/d_(i-1) give exactly p_i beta_(i-1) - t_i, with beta_i=[MN - sum_(l<=i)(d_(l-1)-d_l) j_l]/d_i^2.
This agrees with the packet's closed form (proof.md s.4). The nested radii at line 147 exist because j_(i-1)<j_i.

2.4 Scope relative to Lemma A' (w7r3 s.3). At g=1, E gives a_1=m'rs-j and h_C=h_eta-j*m: this is exactly Lemma A'. At g>=2:
- Supplied: isotopy; iterated marked cable data; the effective action on tube(K_(g-1)) with core multiplicity
  p_g=d_(g-1) (not m') and K_inf a free orbit; h_g=h_eta-j_g m=ell+p_g a_g m.
- Not supplied (the packet itself says so at proof.md:210-214 and source_lift.md:69-73): Lemma A''s "V has exterior
  Seifert-fibred by the weighted (r,s) action". The exterior of tube(K_(g-1)) is an iterated-cable graph manifold.
- Changed: the clause "whole isotopy inside int V". It holds with V=tube(K_0). It FAILS for V=tube(K_(g-1)) whenever A has a
  non-characteristic term of order < j_g. Example E2 below has A-A_* ~ 3u^4, while tube(K_1) must have radius << eps^6.
  Line 149 (pull the companions back by Phi_1^(-1)) handles this correctly.
  But the literal truncations A_(i) of the actual series are NOT the companions of the actual end. The oracle's info lines
  show lk(K, literal A_1) = 40 != a_2 = 33 in E2, while lk(K, A_(<j_g)) = 33.
  A consumer that reads companions off truncated series must use A_(<j_g) or the pull-back.

2.5 Verdict (1): INDEPENDENT-PASS-WITH-SCOPE.
Scope: one primitive analytic end Q=u^(-N), P=u^(-M)A(u), 0<M<N, at every finite depth g. Theorem E is an END statement: it gives
the Q/eta-preserving isotopy, the marked iterated cabling (a_i, beta_i), and the innermost fibre h_g=h_eta-j_g m. It
discharges w7r3 FIRST GAP (iii) as END RECOGNITION. It does not discharge the torus-companion consumers.

## 3. Claim (2): the source lift

The corner (u,w) with eta=u^k w^e gives pi_*(h_0)=e m and pi_*(d_base)=-h_eta+k m (w7r3 row M7, IPWS).
A lift of L turns of h_C=h_eta-J m needs y=-L and e x=L(k-J). The least such L is e/gcd(e,k-J).
We have k-J=e b+B_g with B_g=M+N-1-J, so gamma=gcd(e,B_g).
With d_base=lambda+b m_M we get x-L_* b=B_g/gamma, and h_*=(B_g/gamma)m_M-(e/gamma)lambda. The class is primitive.
lattice_check.py enumerates integer lifts without the gcd formula: 4000 random (e,b,M,N,J) with B_g of either sign or zero,
0 mismatches. J=j_g is the correct exponent: the thin tube is around K_g, and the fibre there is h_g (E4). The oracle confirms
lk(cable parallel, K_g)=beta_g-j_g on 4 model ends and 2 eps values.
Wording repair (not a bad bridge): w7r3 row M4 chose m with k+e*m>j so that the missing component |eta|<=eps^(k+em) fits
inside delta_+<c*eps^j. At depth g, delta_+ is about c*eps^(j_g), so M4 must read k+e*m>j_g. m is free, so this is always achievable.
source_lift.md does not restate it.
Verdict (2): INDEPENDENT-PASS-WITH-SCOPE, CONDITIONAL on SP1+SP3 and the literal smooth one-prime residue-one contract
(w7r3 s.2, imported at source_lift.md:9-17) and on (1).
(S) is a lattice identity. As source_lift.md:86-89 says, it excludes nothing.

## 4. Claim (3): coordinate invariance

For beta in Aut(A^2_target), C[beta(P,Q)]=C[P,Q]. For alpha in Aut(A^2_source), alpha^* carries R, S, L and the integral
closure A isomorphically. So Y, the open immersion X->Y, the missing primes, their residue/normal degrees, Sing(Y), and the
nonproper set beta(S_F) with its multiplicities are all transported. The Y={xz=y(y-1)} example checks out.
(a,t) -> (a,at,t(at-1)) is an isomorphism onto Y minus {x=0,y=1}, with inverse t=y/x or t=z/(y-1) on overlapping charts.
Pic(Y)=Z by localization, with units C^* on both sides. Section 3 is the standard 1/(1-u) remark.
Verdict (3): PASS. The defects are invariants, so no coordinate-change descent can lower them. That is a guard, not a result.

## 5. Oracle (reviewer-written: oracle_winding.py, log oracle_winding.log)

Method. The face |Q|=R of a large polydisk is an unknotted solid torus whose product framing is the Seifert framing.
For closed braids a, b in it, lk(a,b) = (1/2pi) * Delta arg prod_(k,l)(P_a,k - P_b,l) as Q makes one counterclockwise turn,
divided by the strand multiplicities. The strands come from the N roots u of Q=u^(-N) (model ends), or from Newton-continued
roots of q(t)=Q (actual polynomial parametrizations, no series reversion).
Sign calibration: lk({P^3=Q^2},{P^3=8Q^2}) = 6 = I_0 (passes).
Predictions use the packet recursion only. The oracle never uses orders of vanishing.
Results. Every line below is OK at eps=0.3 and eps=0.2, and matches the packet exactly.
Checked on each end: a_i=lk(K_i,K_(i-1)), beta_i=lk(eta-parallel,K_i), a_g for the full series against A_(<j_g),
beta_g for the full series, cable parallel = p_g a_g = beta_g-j_g, and the closed form.
- E1 packet s.5: M,N=8,12, A=1+u^2+u^3, chain 4,2,1. a=11,43, beta=6,23,89, fibre 86.
- E2 composite m'=4, gcd(m',j)=2: A=1+3u^4+u^6+u^9+u^10 (u^4 and u^10 are noise). a=9,33, beta=6,21,75.
- E3 composite m'=6, gcd(6,3)=3: M,N=12,18, A=1+u^3+2u^6+u^8+u^9/2, chain 6,3,1. a=11,61, beta=6,23,191, fibre 183.
- E4 depth 3, m'=8: M,N=24,40, A=1+2u^4+u^8+u^10-u^13, chain 8,4,2,1. a=29,113,449, beta=15,59,231,911, fibre 898.
- t-form, nonmonomial Q: p=t^8+t^6+t^5, q=t^12+t^7. lk(K,{1+u^2})=43, beta=89.
- t-form C/280 (W's end): p=t^4+t, q=t^6+1.5t^3. The companion is the midpoint of the antipodal strands, i.e. the even part of A,
  obtained without series. lk=3=a_1 and beta_1=15 (eta=1e-9).
  Info lines: against the monomial T(2,3) core the oracle gives 6, because the u^6 term lies below j=9 (s.2.4).
  With eta=1e-5, larger than the sheet separation, it gives 24. Both are expected artefacts, not packet errors.
These are the depth-2 and depth-3 composite-m' comparisons the task asked for. The oracle is numerical: its values are integers
to within 1e-5, so this is evidence, not an exact certificate.

## 6. Controls (lines where each fails or is vacuous)

- Nine-sheet C_20260922_SI_NINE_SHEET_END_ACTION_CONTROL: an end with h'=(23,4), i.e. m'=4, a=23, j=25, (r,s)=(3,4).
  E at g=1 gives 4*12-25=23: consistent. The control has no Keller source, so (2) fails at source_lift.md:9 (SP1). No exclusion is claimed.
- All-r coprime (2,2r-1): d_0=1, so g=0. Vacuous at proof.md:31-32 (E1 with g=0) and source_lift.md:22 (needs g>=1).
- C*xC punctured-plane pairs: the ends are ordinary plane-curve ends, so E applies and excludes nothing. (2) fails at
  source_lift.md:9-17, because the contract needs W_X=B^4, and X=C*xC has dW_X!=S^3 (w7r3 row A4).
- C3 (docs/control-normalization.md): fails at proof.md:124-128. There is no S^3 polydisk face, and curve ends in S^5 carry no cabling data.
- Danielewski etale A^2->Y_(ell+1): the target is not A^2, so there is no end chart (P,Q) at proof.md:17. The contract fails at target row A4.
- RK factory (unconventional/ideas.md s.3): Omega!=C^2, so SP1 fails at source_lift.md:9. E is vacuous as an exclusion.
- Briancon: no mate, no Keller pair, hence no nonproper end at proof.md:17. Henon: invertible, no nonproper curve, vacuous.
- The plane enters (1) only through the target: the S^3 face and knot theory, proof.md:124-128. It enters (2) through dW_X=S^3 (w7r3 A4/M6).
  Budget (B) is not used (grep: no hit in the packet).

## 7. First gap

(i) All-depth consumers: SI_CHART_TRACE / BB (0.2), (1.3) and companion-B0 / nonzero-edge were proved with companion T(r,s)
and a Seifert companion exterior. At g>=2 each must be re-proved with companion K_(g-1), an iterated cable, and its gluing.
(ii) SP1/SP3 producers at special infinity. (iii) R6(b), (c). Theorem E and (S) are therefore entrance data. R6 stays open.
