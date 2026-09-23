# Row-8c admission, mechanism (b): boundary classification at E and M (bn1-adm, first checkpoint)

- CLAIM. Under contract (K), (C) E is admissible (a global coordinate f with v_E(f)=-1) iff in some coordinates (f,u) v_E is the curvette valuation v(f)=-1, v(f^2u-a1 f-a2)=1. (T) For a Keller pair, F_*v_E=ord_E' with E' the SEVENTH free-chain divisor over a point lambda0 in C* of the target (2,3)-cusp divisor. In general k_E=7+v_E(J) (contact number, s.2). The checkpoint ADMITS bb2 and kills its P^3=Q^2 pair only at (T).
- STATUS. (C), (T): AUTHOR-PROOF. The k_E formula is EXACT-COMPUTATION-SCOPED on 4 maps by two routes (Jacobian vs Jacobian-free). Admission itself: OPEN. No review.
- BASE: origin/main 18ce45e3. Only this directory written; no git writes.
- CELL: FA/08 row 8c, admission adapter (FA/19 RED (b1)/(b2) entrance; Theorem A of row8c-admission-max).
- MECHANISM: boundary classification of the M/E pair by log discrepancy a=1+ord(dx^dy), free-chain structure of divisors with ord(m)=1, value-group index, and the Jacobian formula (V) of cr1 at E.
- EXACT IMPLICATION: (K) + J=kappa => o_E=1, a(E')=2, F_*v_E=mono(z:1, lam-lam0-phi(z):7) on C[P,Q], z=P/Q, lam=P^3/Q^2, deg phi<=6. It does NOT yet imply admission.
- REMOVED HYPOTHESIS vs Theorem B: monomiality of E is not assumed. vs cr1 (V): gives (V) at E an explicit target normal form (contact 7), which is a filter checkable on any carrier.
- DEPENDS-ON: cr1-valuative-tree-jacobian s.1 (V), QUOTED-CHECKED Favre-Jonsson; row8c-admission-max contract (K), Theorem A; nonmonomial-poleone-max s.5 control; bb2 s.1-3.
- CONTROLS: see s.4 table (bb2 and stub fail (T) at "w divisorial"; s.5 control fails at k_E=4; fold fails at v_E(J)=0; C*xC passes (T) but fails (C) at "coordinate of A^2"; Danielewski fails the target chart; 3D fails s.2 step 3; Briancon void; RK source not A^2).
- DIMENSION-TWO PROPERTY: step 3 of (T) (divisors over a smooth SURFACE point with ord(m)=1 form one free chain, a_loc=k+1). The 3D analogue has no one-integer normal form.
- CONSUMER: Theorem A (E/M chart) once admission holds; immediately, the chart CAS (bn1-chart-*) as a necessary filter: lam-lam0-phi(z) has exact E-order 7.
- FIRST GAP: (T) is (V) at one node (cr1 NG(a)); passing from the target normal form to a SOURCE coordinate needs the global J=kappa or the A^2 source beyond E, M.
- NO-GO STATUS: not reached. A box search (s.5) found no (P,Q) with v_E(J)=0 on the non-admissible section-5 divisor. So "(V) at E and M => admission" is neither proved nor retired.
- FILES: control5_check.py/.log, control5_w.py/.log, oracle_cusp7.py/.log, nogo_search.py/.log.

## 1. Setup and the admissible class (Lemma C)

Notation: a(B)=1+ord_B(dx^dy). Then a(line at infinity)=-2. A free blowup (on one curve B) gives a_new=a(B)+1. A satellite
blowup (on B1 cap B2) gives a_new=a(B1)+a(B2). M is a (-1) leaf whose only neighbour is E. Contracting M gives a point p of E
on no other boundary curve, so M is the free blowup of p. Hence a(M)=a(E)+1, i.e. ord_M(omega)=2 gives a(E)=2, a(M)=3.
Also P,Q are regular at M iff, with t a local equation of E at p, P=t^-2 g and Q=t^-3 h where ord_p g>=2 and ord_p h>=3.

**Lemma C.** Let E be a divisor at infinity of X=A^2 with a(E)=2. A polynomial coordinate f with v_E(f)=-1 exists iff there are
coordinates (f,u) and a1,a2 in C with v_E=mono(w:1, u-a1 w-a2 w^2:3) at w=1/f=0, u=0.
Equivalently v(f)=-1 and v(f^2 u-a1 f-a2)=1.
Proof. (<=) is clear. (=>) Complete A^2_(f,u) in P1xP1, with fibre F=\{w=0\}, and note ord_F(du^df)=-2, so a(F)=-1.
Since v(w)=1>0, the centre of v_E lies on F. It is not generic on F, because a(F)=-1 differs from 2. So it is a point q, and
v(m_q)=1 there. A divisor with ord(m_q)=1 is the k-th divisor of a chain of free blowups, i.e. mono(l:1, h:k) for a smooth germ
gamma=\{h=0\}. If k>=2, v(w)=1 forces gamma to be transverse to F. If q=(inf,u0): ord(omega)=-2+k, so k=3, which is the stated
form after u -> u-u0. If q=(inf,inf): u'=1/u=psi(w)+... with c=ord psi>=1, and a=k-2c-1=2 gives k=2c+3. The triangular
automorphism u -> u-beta(f), with beta the polar part of 1/psi(1/f), moves the centre to a finite point with k'=k-2c=3.
The cases k=1 give a=0 or a=-2. QED.

bb2 (the retired 12-curve tree): E=E1, f=x', lambda=f^3u is the E1 coordinate, v_E1(f)=-1 and v_E1(u)=3 (bb2 s.2). This is
Lemma C with a1=a2=0: bb2's E IS admissible. The retired route concerns o=1, not admission. On the admission question,
bb2 is a POSITIVE instance, and its P^3=Q^2 pair has to die later. Section 3 locates where.

## 2. Lemma T: the target image of E

**Lemma T.** Let F=(P,Q) be dominant with J=J_xy(P,Q) not 0, and let E carry poles v_E(P,Q)=(-2,-3) and a(E)=2.
Put z=P/Q and lam=P^3/Q^2 (a unimodular monomial chart of the target: P=lam z^-2, Q=lam z^-3, and dP^dQ=lam z^-6 dz^dlam).
Define the contact number
  k_E = sup over phi in zC[z] of v_E(lam - lam0 - phi(z)).
Then lam|E is a constant lam0 in C*, k_E=7+v_E(J) (when this is >=1), and F_*v_E = mono(z:1, s:k_E) with s=lam-lam0-phi(z).
For Keller pairs, k_E=7: F is unramified along E, and E maps onto the 7th free-chain divisor over the point lam0 of the cusp
divisor E0=mono(P:-2,Q:-3).
Proof.
Step 1. F_*v_E = o ord_E' for a divisor E' of the target. The value group contains -2 and -3, so o=1.
Step 2. w=F_*v_E has w(z)=1 and w(lam)=0, so its centre in A^2_(z,lam) lies on \{z=0\}. If the centre were generic,
then w=ord_E0 and a(E0)=1+(-6)=-5. Otherwise the centre is a point lam0. Here lam0 is not 0, since w(lam)=0. So lam|E=lam0.
Step 3 (surface-specific). w(m)=min(w(z),w(lam-lam0))=1. A divisorial valuation over a smooth surface point with w(m)=1 is the
k-th free-chain divisor, mono(l:1, s:k) for a smooth germ, with a_loc=k+1. Since w(z)=1 and k>=2, the germ is transverse to
\{z=0\}, i.e. s=lam-lam0-phi(z) with phi determined mod z^k. Then ord_E'(dP^dQ)=-6+0+k, so a(E')=k-5.
Step 4 ((V), cr1 s.1): a(E)+v_E(J)=o a(E'). Hence 2+v_E(J)=k-5. QED.
Corollary (principal parts). Put sigma=(tQ/P)|E. Then (t^2P)|E=lam0 sigma^2 and (t^3Q)|E=lam0 sigma^3 (from lam|E=lam0).
M-regularity puts p among the zeros of sigma.

Checks (EXACT-COMPUTATION-SCOPED; the Jacobian route and the Jacobian-free route are independent):
* s.5 control of nonmonomial-poleone-max (m=2, c=1): v_E(J)=-3 (control5_check.log, direct substitution; the
  parallel oracle bn1-adm-controls-boundary-oracle gets -3 by a third route). The Jacobian-free greedy route
  (control5_w.log, exact rational series at three s values) gives lam0=1, phi=-2z^2, and k_E=4, with a
  coefficient that varies along E. So 4=7-3.
* Source cusp-E7 divisor (x=L z^-2, y=L z^-3, L=1+z^7 sg), maps (x, y+c x(x^3-y^2)) (oracle_cusp7.log):
  c=0 (Keller) gives v_E(J)=0, k_E=7; c=1 and c=-3/5 give v_E(J)=-5, k_E=2.
Step 1 uses one fact: for dominant generically finite F, the pushforward of a divisorial valuation is divisorial,
because the residue field keeps transcendence degree one over a finite extension.

## 3. First checkpoint: bb2 and where J=kappa kills P^3=Q^2

bb2 satisfies (1), (2) and (4) exactly (bb2 check_tree.log): the tree is unimodular with signature (1,11), a=(3,2,-1,-4,-15)
on the twig, and the poles (2,3) on E1 are regular on M. By s.1 it also satisfies the admission CONCLUSION.
The only failing marking is (3). With P^3=Q^2 we have J=0, F is not dominant, and lam is identically 1 on the source.
- Lemma T fails at Step 1: F_*v_E has kernel (P^3-Q^2), so it is not a divisorial valuation of C[P,Q].
  Equivalently k_E=infinity (the curve valuation of the cusp curve, a=+infinity), whereas a Keller pair needs k_E=7.
- e_M is undefined: F(Y) is the cusp curve, so "e_M=3" cannot hold. The stub-production control (P=G^2, Q=G^3)
  fails at the same line.
Why an actual Keller pair cannot mimic bb2: J=kappa not 0 makes P,Q algebraically independent, so lam is not constant on X.
Lemma T then forces the defect lam-lam0-phi(z) to be switched on at EXACTLY E-order 7, with leading coefficient
non-constant on E. In the Theorem-A chart this is a concrete filter on perturbations P=P0+p1, Q=Q0+q1 of the bb2 leading pair
P0=f^2(f^3u-l0)^2, Q0=f^3(f^3u-l0)^3: 3p1/P0-2q1/Q0 = phi(z) + (order 7 term with non-constant coefficient) + ...
It is NOT an exclusion of bb2-type charts. Those are handled downstream by Theorem A and the chart floors.

## 4. Controls (the line where each fails)

| control | failing line |
|---|---|
| bb2 12-curve tree, P^3=Q^2 | s.2 Step 1 (not dominant; k_E=inf). Passes Lemma C (admissible) |
| stub producer (P=G^2,Q=G^3) | s.2 Step 1, same reason |
| nonmonomial-poleone-max s.5 (J nonconst, no pole-one coordinate) | s.2 Step 4: v_E(J)=-3, k_E=4 not 7 (two routes, s.2 checks) |
| fold cusp W=(z^3+wz,w) | contract (K) void: no M with e_M=3. At infinity v(J)=v(3z^2+w) not 0, so Step 4 fails |
| C*xC pairs (J const) | pass (T) (Steps 1-4 need only an etale map to A^2); fail Lemma C at "coordinate of A^2" (the source is not A^2) |
| Danielewski A^2 -> Y_(l+1) (review-luna) | Step 2: the target has no A^2 chart (z,lam) with dP^dQ=lam z^-6 dz^dlam |
| Briancon | no mate: F is undefined, s.2 void |
| 3D control (docs/control-normalization.md) | (V) holds (cr1). Step 3 fails: divisors with ord(m)=1 over a 3-fold point are not one free chain |
| RK maps | source not A^2; Lemma C fails at the first line |

## 5. The boundary MMP collapses to v_E; status of the classification

(a) Contracting boundary curves other than E, including the valence<=2 (-1) curves the mechanism asks to contract, does not
change v_E, a(E) or v_E(P,Q). Every divisor at infinity appears on some SNC completion, and every such completion is a
Ramanujam/Morrow tree. So input (1) carries NO information about admission beyond (2). The classification is a
classification of the single valuation v_E with a(E)=2 (Lemma C), filtered by (4) and, through (V), by (3) (Lemma T).
(b) There is no finite exceptional list. D0_m=mono(x:-m, y:m+1) has a=1 for every m>=1, so its free-point divisors E_m
(B=x^(m+1)y^m=c) have a=2. m=1 is Lemma C with f=x, a2=c. m=2 carries the full (1),(2),(4)+M-regularity model of s.5, and the
reviewed coordinate-pole lemma (stub-producer s.3) makes it non-admissible. So (1),(2),(4) do not force admission.
Admissibility of E_m for m>=3 was not checked here.
(c) Does "(V) at E and M" (k_E=7, v_M(J)=0) force admission? Since M lies over a free point of E, v_E(J)>=0 already gives
v_M(J)>=0. On the SAME non-admissible E_2 I searched P=S^2-y, Q=S^3+S+c, with c ranging over the span of the monomials
x^i y^j, 0<=3j-2i<=3, i,j<=6 (9 monomials, M-regular), and required ord_t J_ts>=1 (exact, symbolic s; J_xy=-B J_ts/t).
The linear system has NO solution (nogo_search.log). This is a finite box: EVIDENCE ONLY, not an exclusion.
(d) First gap, precisely: find either a non-admissible a=2 divisor E with polynomial (P,Q) satisfying (K)-poles,
M-regularity, v_E(J)=v_M(J)=0 and J non-constant (this would RETIRE "boundary markings at E and M => admission"),
or a proof that k_E=7 together with the A^2 source forces the curvette form of Lemma C. The second must use J=kappa
beyond the two nodes, by cr1 NG(a).

## 6. Non-claims
No exclusion of any row-8c cell. No review. Lemma T is (V) at E (cr1, QUOTED-CHECKED Favre-Jonsson) made explicit.
Its new content is the normal form (o_E=1, contact 7 over the cusp divisor) and its use as a filter. The s.5-control and
cusp-E7 checks are finite exact computations. The box search in s.5(c) is not a proof.
