# Row 8c linking positivity: (P) holds only in summed form; nonnegative linking cannot close o>1 leaves (w11r1, checkpoint 1)

- CLAIM: (P-weak) every retained core, every cap core and every lifted regular fibre h~ is ONE component of the complex-oriented transverse boundary of a
  properly embedded complex curve in W_X, so lk(dGamma_a,dGamma_b)=Gamma_a.Gamma_b>=0 for the WHOLE boundaries. (P-comp) "hence every lk(K~_a,K~_b)>=0"
  is FALSE: branches at infinity of source curves {y=0},{xy=1} in A2 have lk=-1 (s.2, two paths). (U) REFUTED as a sign statement: for the (N) leaf
  and every framing q, F(lambda_S)=+-((1,3)+q(2,-3)) has nonnegative winding solutions (first: J links one K_1-lift once, K_2-lifts 3 times, no caps);
  for EVERY tuple the core images positively span Z^2 once caps over both K_i are present (or lk(K_1,K_2)>0), so no congruence o_j=1 follows from signs.
- STATUS: AUTHOR-PROOF (s.1-4) + EXACT-COMPUTATION-SCOPED (check_positivity.py/.log, two paths each). Row 8c OPEN; no exclusion; w10r3 results unchanged.
- BASE: c2cfecf2 (clean tree at start; only this directory written).
- DEPENDS-ON: w10r3 (T) and (C) with review-opus repair (IPWS); 03-marked-collar eqs (6)-(8) (IPWS); w9r3 (S) (AP+ECS); standard: lk(dS_1,dS_2)=S_1.S_2
  for surfaces in B4 with disjoint boundaries in S3, positivity of local intersections of complex curves; Y affine (finite over A2).
- CONTROLS (failing line, details s.5): C*xC and RK: dW_X!=S3, s.1 line 1. C3: no 3-manifold, s.1 void. Briancon: no mate. Henon: no cap, s.1(b) void.
  Danielewski: no (lk K_1,lk K_2), s.3 line 1. l=+h: s.1(b) orientation flips; nothing excluded here either way. DO98: s.5 last paragraph.
- FIRST GAP: an a priori UPPER bound (size, not sign) on the windings lk(J,K~) of the leaf core J with the cores in X~ = S3\V~_1, e.g. from an exact
  intersection count Gamma'.Gamma_2 in W_X for a Y-side transverse curve Gamma' through M_j, with the extra boundary components of dGamma' controlled.

## 1. Proof of (P-weak)
PLANE: W_X is the source ball, dW_X=S3 (chi(A2)=1, plumbing boundary of B u Mbar, 03 s.2), so for complex curves Gamma_a,Gamma_b properly embedded in W_X,
transverse to S3 with disjoint boundaries, lk(dGamma_a,dGamma_b)=Gamma_a.Gamma_b = sum of local intersection multiplicities >= 0 (complex orientations).
(a) Retained core. The retained fills are the degree-one components of the preimage of N(K_1); F is etale on C^2, so such a fill is a tubular neighbourhood
  of the link of one branch at infinity of Gamma_1:=closure of F^-1(C_1) cut by W_X, and its core is that branch link with orientation lifted from +K_1
  (complex; F holomorphic). Gamma_1 is a properly embedded complex curve (possibly singular at finite points; the class still exists). Its OTHER boundary
  components are the other branch links over K_1 and, where the closure of F^-1(C_1) in Y meets M_j at finite points of Delta_j, normal circles lying
  inside cap solid tori (03 s.2: "finite E intersect M points are inside Delta's bundle"). So the retained core is a component, never the whole boundary
  unless F^-1(C_1) has one place at infinity and misses every M_j.
(b) Cap core. The cap is Delta_j x D2 attached along lambda=d0-b h0 (03 (8)); its core is {p} x (normal circle) = +h0 (positive w-circle), the complex
  boundary of a transverse disk to M_j at p. Y is affine (finite over the target A2), smooth at p in cell 8c (R7, smooth Y), so some f in O(Y) with
  f(p)=0, df(p) nonzero on N_p M_j exists; Gamma'={f=0} cut by W_X has the cap core as the component at p. In the cap, lambda bounds, nu ~ b m, so
  h~=(k/g)m-o nu ~ (k/g-bo)m = c m with c=(r+s-1)/g>0: the complex cap core is co-oriented with h~. With l=+h the fibre becomes -h~ and c m has the
  opposite sign: the retained cores (+h) and the cap core (+m) are then anti-oriented inside V~_1. This is where l=-h enters.
  No complex curve has the cap core as its ENTIRE boundary through M_j: that would need a closed curve in affine Y meeting Z once; every Gamma' has
  further components (other points of Gamma' cap Z, branches at infinity). Whether a non-algebraic holomorphic curve in W_X does (quasipositivity of
  the cap core in S3) is not decided here.
(c) Lifted fibre. The target weighted C*-action t.(P,Q)=(t^r P,t^s Q) (translated off D) has orbit closures O_c={P^s=cQ^r}; O_c cap B_R has boundary
  the regular fibre h (positive t-loop, complex). Gamma_h:=F^-1(O_c) cut by W_X is complex; its boundary is the lifts h~ in E~ plus normal-circle cables
  in caps (points of O_c cap C_1 over M_j). Gamma_h.Gamma_h' = rs.#F^-1(centre) = mu rs (O_c cap O_c' = centre, multiplicity rs, F etale): an exact
  SUMMED identity (candidate size input for s.4).

## 2. (P-comp) fails: component linking can be negative (exact)
In source A2 with W_X a round ball: Gamma_1={y=0}, Gamma_2={xy=eps}. dGamma_2 = J_a (|x|~1, the x-branch at infinity) u J_b (the y-branch).
lk(J_a,dGamma_1)=-1, lk(J_b,dGamma_1)=+1, total 0=Gamma_1.Gamma_2 (disjoint). check_positivity.py: path A Gauss linking integral after an
orientation-preserving stereographic chart, calibrated on lk(d{x=0},d{y=0})=+1; path B degree of arg(y) along J (H_1(S3\{y=0}) = Z by the y-meridian).
Both give -1/+1 (log). In projective terms: branches through the same point at infinity have lk = (share of d_1 d_2) - (local multiplicity at infinity),
which can be negative. Retained cores over K_1 that are asymptotic to one point of the boundary divisor are exactly this situation, so the step
"consequently every lk(K~_a,K~_b)>=0" is invalid for components. Only (P-weak) sums survive.

## 3. Application to the w9r3 (N) leaf, partner option (1,9), mu>=27
Data (w10r3 + review, IPWS): (r,s)=(2,3) both sides, e=3, o=3, c=4, lk(K_1,K_2)=9; images: retained (1,0),(0,1); caps -h_i+(r+s-1)mu_i: (-2,-9),(-9,-2).
F(mu~_V)=+-(2,-3), F(lambda~)=(1,3), Lambda={y=3x mod 9}. The core J of the Seifert solid torus V~_1 is its exceptional fibre, i.e. the cap core C~
(cone 4; the retained cores in V~_1 are (4,.)-cables of it). Let lambda_S=lambda~+q mu~_V be the Seifert longitude of J (q unknown: it is the global
framing, fixed only by the whole embedding). (T) applied to lambda_S, which bounds a Seifert surface meeting only cores in X~=S3\V~_1:
   +-((1,3)+q(2,-3)) = a_R1(1,0)+a_R2(0,1)+a_C1(-2,-9)+a_C2(-9,-2),   a_* = sums of lk(J,K~) over the cores in X~ of each type.
Even granting componentwise positivity (which s.2 shows is not available), every q and both signs have solutions with all a_*>=0 (log (2): q in [-6,6],
two independent paths, 0 failures). First pattern: q=0, sign +, (a_R1,a_R2,a_C1,a_C2)=(1,3,0,0): J links the X~-lifts of K_1 once in total and those of
K_2 three times, and links no other cap core. Sign -: (1,6,1,0). So nonnegative linking does NOT exclude the (N) leaf with partner (1,9).
Reason: the four images positively span Z^2, since a cap image has both coordinates negative ((r-1)(s-1)=2>0, lk(K_1,K_2)=9>0).
The review's degree constraint (partner piece degree divisible by 27) is not touched by (T); realisability of the pattern (1,3,0,0) is NOT claimed.

## 4. The uniform statement (iii) and its exact remaining hypothesis
Lemma (positive spanning, AP; log (3) checks 100 cases both ways). For any coprime (r_1,s_1),(r_2,s_2) and any e, the images of the cores are
(1,0),(0,1),(-(r_1-1)(s_1-1),-L),(-L,-(r_2-1)(s_2-1)), L=lk(K_1,K_2)>=0. Their nonnegative integer span is Z^2 iff caps over both K_i occur among
the cores in X~ or L>0 (proof: (r-1)(s-1)>=2 gives -e_1 resp. -e_2 after adding retained images). In the single-component case H_1(E)=Z and
{1,-(r-1)(s-1)} spans Z. Consequently: (T)+signs alone forces NOTHING about o_j, for every (e,r,s,partner), whenever that condition holds; the
first pattern with o>1 consistent with positivity is the (N) leaf above, (e,r,s,partner)=(3,2,3,(2,3)), windings (1,3,0,0).
The only sign-effective sub-case: L=0 and no cap over K_2 in X~; then F(lambda_S)_2>=0, which restricts the framing q, not o.
What a uniform lemma needs (exact remaining hypothesis (H-size)): for each lift T~ with leaf side V~ of o>1 and core J (a cap core), an UPPER bound
  sum_{K~ in X~} lk(J,K~) w(K~) <= U(e,r,s,partner)   (w = coordinate weights)
that is smaller than every nonnegative solution of the (T) equation in the framing class of Lambda; plus componentwise positivity lk(J,K~)>=0.
Candidate producers: (i) the exact summed identities Gamma'.Gamma_i and Gamma_h.Gamma_h'=mu rs of s.1, IF the extra boundary components of Gamma'
(other points of Gamma' cap Z, branches at infinity) can be bounded; (ii) the 4-dimensional per-side Euler identity (w9r3 FIRST GAP). Neither is
supplied. grep of docs/repo-atlas.md and docs/results-registry.md for quasipositivity/linking positivity: no hits (novelty only to that extent).

## 5. Controls and where the plane enters
PLANE lines: dW_X=S3 (s.1 line 1, chi(A2)=1: Alexander duality for (T) and lk=intersection in B4); complex orientation l=-h (s.1(b)); budget (B) only
through the chart k=eb+r+s-1 giving c=(r+s-1)/g>0 (s.1(b)); algebraicity: Gamma', Gamma_1, Gamma_h are algebraic, which is what makes them properly
embedded with transverse boundary, and also what forces extra boundary components (affine Y has no closed curves).
C*xC: dW=S1xS2, curves need not have null-homologous boundaries and lk is undefined: s.1 line 1 fails. RK factory (G=tau_2 S tau_2): the source is not
A2, dW_X!=S3: s.1 line 1. C3: no 3-manifold at infinity, no linking: s.1 void. Briancon: no mate. Henon: mu=1, no cap: s.1(b) void.
Danielewski etale A2->Y_(l+1): target not A2, no (lk K_1,lk K_2) coordinates: s.3 line 1. l=+h: s.1(b) orientation flips; this checkpoint claims no
exclusion, so it passes trivially; the only exclusion in the chain (w10r3, (3,3)) is the one that uses l=-h.
DO98 degree-9 splice datum: target-side splice positivity (all target lk>=0, unimodular splice diagrams) admits degree-9 local solutions that are not
Keller. Source-ball positivity enters as lk(dGamma_a,dGamma_b)=Gamma_a.Gamma_b in W_X=B4 (s.1). s.3-4 show that at the leaf level it is a sign
condition on a positively spanning set, so it is no stronger than splice positivity there; a size identity (H-size) is what could separate the two.

## 6. Verdict
Proved: (P-weak) for retained cores, cap cores and lifted fibres (components of complex boundaries; summed positivity). Refuted: the componentwise
consequence (explicit lk=-1 between branches at infinity of source curves) and (U) as a sign statement (positive spanning; the (N) leaf with (1,9)
survives with windings (1,3,0,0)). Row 8c, R6 depth>=2 and R7 multi-active stay OPEN. No review, no graph change; JC2 remains OPEN.
