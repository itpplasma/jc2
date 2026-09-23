# R5(ii) at hM=1: the Seifert case t=2 is excluded by an Euler-number sign lemma plus Lemma C; t<=1 reduces to D>=2

- CLAIM (Theorem T2). Take the coprime irreducible, residue-one, hM=1 cell with Y singular on M (so k=1, P_M a solid torus, K_cap the (g,x)-cable of K'=core(P_M): w8r3 s.1-3). Suppose V_0 is Seifert with two cone orders A,B (t=2). Then no Keller pair exists. Three facts give this: the sign lemma s=c' (s.2, fixes gap (b) without S1's g=1 orientation argument), cone orders dividing r or s_t (s.3, gap (c)), and tau(positive cable)=genus (s.1, gap (a) bypass of Hom). Case t<=1 (s.4, gap (d)) is excluded when D:=|beta.h|=1. It stays OPEN for D>=2 (672 small survivors, none with D=1).
- STATUS: T2 is AUTHOR-PROOF, CONDITIONAL on three inputs. (i) tau(K)=g(K) for positive-braid closures is QUOTED-UNCHECKED (Rudolph/Livingston/Plamenevskaya type; Hom 2014 not seen). (ii) The Seifert pull-back rule e(cover)=(base deg/fibre deg)e(target) and e=-1/lk(h,h') on S^3 are classical but not QC'd. (iii) Lemma C (w8r1 4.2) is CONDITIONAL on its MPV reading. The oracle is EXACT-COMPUTATION-SCOPED (s.5). The t<=1, D>=2 case is OPEN.
- BASE: 140b10f5. Author Claude Opus, w9r1. No reviewer.
- DEPENDS ON: w8r3 s.1-3 (k=1 IPWS import; P_M solid torus, (3.1) AP). w8r2 (E1) with fibre degree delta=1 (paper 03 (7), IPWS scope), (E2) (IPWS), Prop. D (AP, BdO QC). w8r1 Lemma C (COND) and the RH/Euler relation, re-derived here in s.3. S1 s.2-4 (IPWS scope) for the trace, n = torus framing and c1.Sigma=-(e-1).
- PLANE INPUT: dW_X=S^3 (chi(A^2)=1, S1 Lemma 1.1) at s.2 step 1, where V_0 is a torus-knot exterior in S^3 and e(S^3)=-1/lk. The target plane enters through S^3_R with the positive T(r,s_t) fibration, e_t=-1/(rs_t), at s.2 step 2. Budget (B) is NOT used. Only the IPWS surplus E>=B>=k=1 fixes the cell. No budget value is excluded or needed.
- CONTROL local quotient C^2 -> C^2/Z_g: there is no global V_0 and no T(r,s) end, so e_t and (E2) do not exist. It fails at s.2 step 2.
- CONTROL Danielewski A^2 -> Y_(ell+1) (review-luna): the source ball holds. The target end is not a T(r,s) exterior in S^3, so the pull-back of e_t and (E2) are unavailable. It fails at s.2 step 2 and at the Euler relation (s.3).
- CONTROL punctured plane C*xC: dW_X=S^1xS^2, so V_0 is not a knot exterior in S^3. It fails at s.2 step 1.
- CONTROL C3 (docs/control-normalization.md): dW_X=S^5 has no Seifert or torus-knot structure. It fails at s.2 step 1.
- CONTROL RK factory (unconventional/ideas.md s.3): the source is not A^2 and there is no source ball. It fails at s.2 step 1.
- CONTROL Briancon: no mate, no Y. It fails at setup. Henon: mu=1, M is empty, so the claim is vacuous.
- FIRST GAP: t<=1 with D>=2 (s.4). The next constraint to try is matching L_1=P_M(m_M) with the B2 quotient type (1,-e) mod g. Then QC (i) and (ii).

## 1. Gap (a): tau of the cable, Hom bypassed by positive braids

Set q=ABg+s (s=+-1) and P=T(A,B)_{g,q}, the (g,q)-cable of the positive torus knot. Write T(A,B) as the positive braid
(sigma_1..sigma_{A-1})^B on A strands, with writhe w=(A-1)B. Replace each strand by g blackboard-parallel strands (g^2 positive
crossings per crossing). This gives the (g,gw)-cable. Append (sigma_1..sigma_{g-1})^k on one bundle, with k=q-gw=gB+s>=1.
The result is a POSITIVE braid on gA strands with g^2(A-1)B+(g-1)(gB+s) crossings. Its closure is P (a knot, since gcd(g,q)=1).
For a positive braid closure, the Bennequin surface is minimal and the knot is fibred: 2g(P)=#crossings-#strands+1, i.e.
    2 g(P) = g(A-1)(B-1) + (g-1)(q-1).                                                    (1.1)
Input (i), QUOTED-UNCHECKED: for positive braid closures (strongly quasipositive knots), tau = g_4 = g. Hence tau(P)=g(P).
Mirror negates tau (OS 2003, as QC'd in S1), and mirror(K_{p,q}) = (mirror K)_{p,-q}. So for c'=-1 (K'=T(A,-B)),
tau(K_cap) = -g(P). For c'=+1 (K'=T(A,B)), K_cap = P itself (s.2) and tau(K_cap) = +g(P). Equation (1.1) agrees with
Hom's eps=1 cabling formula as quoted in w8r3 s.4. We use it only through the positive-braid route.
ORACLE (s.5 part 1) runs 8 cable cases plus 2 torus controls. It computes the Alexander polynomial from the reduced Burau matrix of the
positive braid, which is independent of any cabling formula. It checks that polynomial for equality with Delta_K(t^g)Delta_{T(g,q)}(t),
built separately from the torus-knot formula. It checks the degree span against 2g from (1.1) and against the braid Bennequin
count. All agree (ALL OK). Because the knots are fibred, span = 2g, so the genus value is certified exactly.

## 2. Gap (b): the sign lemma s = c' (no appeal to S1's g=1 orientation)

Notation of w8r3 s.3. beta and lambda' are the meridian and longitude of K', m_M = x beta + y lambda', h = c beta + d lambda'. E1 gives
|det(m_M,h)| = |xd-yc| = 1 (fibre degree delta=1), and E2 gives rs_t x = mu c. Orient K' so that y=g>0.
Step 1 (source plane). V_0 u_T P_M = dW_X = S^3. The Seifert fibration of V_0 extends over P_M, with core order D=|d| (d=1 when t=2,
because K' is then a regular fibre and V_0 is a torus-knot exterior). The regular fibre is a torus knot, with lk(h,h') = cd.
Write c'=sign(c) for its chirality. For a Seifert fibration of S^3 (a homology sphere), e(S^3) = -1/lk(h,h') = -1/(cd).
Step 2 (target plane). S^3_R carries the C*-orbit fibration with positive regular fibre T(r,s_t), lk=rs_t, and e_t = -1/(rs_t).
dW_Y -> S^3_R is an orientation-preserving, fibre-preserving branched cover of base degree mu and fibre degree delta=1. So, by (ii),
e(dW_Y) = -mu/(rs_t) = -x/c by (E2). Both e's use the same convention on both sides, so the sign convention cancels.
Step 3. dW_Y = V_0(m_M) and S^3 = V_0(beta) are two fillings of the same fibred V_0. For slopes alpha_i with alpha_i.h != 0,
    |e(V_0(alpha_2)) - e(V_0(alpha_1))| = |alpha_1.alpha_2| / (|alpha_1.h| |alpha_2.h|) = g/D.     (2.1)
The left side is |-x/c + 1/(cd)| = |1-xd|/(|c|D). Since |c|g = |yc| = |xd -+ 1|, (2.1) reads |1-xd| = |xd - det|. As xd != 0,
this forces det(m_M,h) = xd - yc = +1.                                                        (2.2)
For t=2 (d=1, c=c'AB): x = 1 + gc'AB = c'(ABg + c'), so s = c', and (3.1) of w8r3 holds with x = c'(ABg+s), n = gx.
The two sign pairs (c',s) = (+1,-1) and (-1,+1) that w8r3 left open are impossible. At g=1 this reproduces S1's s=-1 with c'=-1.
Oracle part 2 enumerates every (E1,E2) solution with A<B<=8, g<=5, rs<400 and both chiralities. The (2.1) test keeps only det=+1.

## 3. Gap (c): cone orders divide r or s_t; Euler relation

V_0 = E_cover u (retained tubes). E_cover -> E_t is an unbranched Seifert covering with fibre degree 1. Take a fibred solid-torus neighbourhood of the
order-r exceptional fibre (core c_r, h_t = c_r^r). A connected lift has degree k and core c' -> c_r^k. Fibre degree 1 forces k | r,
and the lifted fibre is c'^(r/k), so the lifted core has order r/k, which divides r. The same holds for s_t. A retained torus T_j -> T_t
has image lattice containing m (meridian degree 1, pi etale) and h_t (degree 1), so it has degree 1. Then m_j.h = m.h_t = +-1,
so the retained fillings add only regular fibres. Hence each cone order A_i of V_0 divides r or s_t. For t=2 with gcd(A,B)=1:
if both divide r then r >= AB > A+B, and otherwise A <= one of r,s_t and B <= the other. In all cases
    r + s_t >= A + B, with equality iff {r,s_t} = {A,B}.                                  (3.1)
Euler relation, re-derived by Riemann-Hurwitz on the base orbifolds. dW_Y has base S^2 (the core of m_M is regular by E1). The base map
has degree mu, the preimages over the r-point number mu/r + Sum(1-1/A_i), and over the branch point there are 1+(mu-e) preimages. So
    mu(1/r + 1/s_t) = e + 1 - t + Sum 1/A_i.                                               (3.2)
This matches w8r1 4.1(b).

## 4. Theorem T2 (t=2) and the case t<=1

T2. Lemma C (Prop. D gives the Stein W'; c1.Sigma = -(e-1); n = gx != 0 so the QHS premise holds): n + (e-1) <= 2 tau(K_cap).
- c' = s = +1: K_cap = P, n = g(ABg+1), 2tau = g(A-1)(B-1) + (g-1)ABg. Lemma C reduces to e-1 <= -g(A+B), which is impossible.
- c' = s = -1: n = -g(ABg-1), 2tau = -g(A-1)(B-1) - (g-1)(ABg-2). Lemma C reduces to e <= g(A+B) - 1. By (3.2), with mu = rs_t(ABg-1)/AB,
  AB(e-1) + A + B = (r+s_t)(ABg-1) >= (A+B)(ABg-1) by (3.1). Combining gives 2AB <= 2(A+B), i.e. (A-1)(B-1) <= 1. That is false
  for coprime A,B >= 2. QED (modulo (i)-(iii)).
Oracle part 3 runs all four (c',s), A<=7, B<=9, g<=6, r<s_t<70, with (3.1)-(3.2) and integrality. Lemma C survivors occur only at
(c',s) = (-1,+1), all with {r,s_t} = {A,B} (145 tuples; this is w8r3's forecast residual). The sign lemma (2.2) removes exactly this case.
Case t<=1 (gap (d)). V_0 is a solid torus with at most one cone order A (A=1 if t=0), and K' is the unknot, so K_cap = T(g,x) with n = gx.
- If x > 0, Lemma C reads e <= 2 - g - x < 1, which is impossible.
- If x < 0, then c = -A by (E2), and (2.2) gives |x| D = gA - 1. Lemma C gives e <= g + |x|, and (3.2) gives |x|(r+s_t) = eA + 1
  (t=1; for t=0, |x|(r+s_t) = e + 1), where A | r or A | s_t.
  - D = 1: |x| = gA - 1, and r + s_t - A >= 2 gives 2(gA-1) <= gA+1, i.e. gA <= 3. That contradicts g >= 2, A >= 2 when t=1. For t=0,
    4(g-1) <= g+1 forces g = 1. EXCLUDED.
  - D >= 2 (K' an exceptional fibre of order D in S^3): OPEN. Oracle part 4 finds 672 small survivors, for example
    (A,g,D,|x|,r,s_t,e,mu) = (1,3,2,1,2,3,4,6), where dW_Y = S^3.

## 5. Oracle

check_cable_tau.py (sha256 prefix ae2d2a96f98e45f5), log check_cable_tau.log, exit 0, under 2 minutes. Part 1: the Burau Alexander polynomial
against the cabling formula and against the Bennequin genus. Part 2: sign lemma enumeration. Part 3: t=2 brute force for all signs. Part 4: t<=1 scan.
Part 1 is an independent behavioral oracle for (1.1): Burau is not a cabling formula. Parts 2-4 check the algebra of s.2-4 numerically.
They do not test the Seifert inputs (ii) themselves.

## 6. Novelty, non-claims, next step

The repo atlas and grep show no prior Euler-number sign lemma or positive-braid tau bypass in the w8 series. The t=2 exclusion is new
relative to w8r3 s.4, which was a forecast. Non-claims: hM >= 2 is untouched. t<=1 with D>=2 is open. Nothing is promoted without a fresh review.
Next: (1) QC (i) (Livingston G&T 8 (2004) or Hedden, "tau of SQP knots = g") and (ii) (Jankins-Neumann, Lectures on Seifert manifolds,
Euler number under fibre-preserving maps). (2) For D>=2, compare the lens space L_1 = P_M(m_M) = L(g, x mod g) with the B2 cyclic quotient
type (1,-e) mod g. Also compare with Lemma R costs (E>=2, mu>=5 per w8r1 s.2). The survivor (mu,e) = (6,4) sits at the w8r1 mu<=6 edge.
