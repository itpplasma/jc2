# R5 at hM=1: one cyclic quotient point at most; the lens-filled cap is a (g,x)-cable

- CLAIM. Coprime irreducible, residue one, hM=1, k=#Sing(Y)>=1. (0) k=1 exactly: by ADM B2 (IPWS), the single missing prime M has at most one singular point of Y. So (b)-(d) of the task are VACUOUS at hM=1. (a) P_M is a solid torus with meridian beta, Delta(beta,m_M)=g. (e) If V_0 is Seifert with regular fibre h and two cone orders A,B (S1's case), then V_0 is the T(A,-B) exterior, K_cap is the (g,x)-cable of K'=core(P_M) with y=g and x=-(ABg+s), s=+-1, the handle framing is n=gx, AB | rs, and mu=rs(ABg+s)/AB. (b)-(c) are recorded for hM>=2 as AP Seifert facts.
- STATUS: (0) IPWS-scope import (no new claim). (a), (b), and the E1/E2 solve in (e): AUTHOR-PROOF. The Seifert classification of S^3 used in (b)-(d) is classical and was NOT QC'd this round. The Lemma C test in s.4 is CONDITIONAL (Hom's cabling formula not QC'd; S1 sign conventions carried over to g>=2). OPEN overall.
- BASE: bb12a918f4ed9d42160ce456efbe814567e0234a. Author Claude Opus, w8r3. No reviewer.
- DEPENDS ON: ADM-singular-residue B1-B2 (IPWS, review-luna-20260922, conditional on the BGV Thm 11.2 adapter); singular chart 01 (IPWS); w8r2 (E1),(E2),(3.1) and G1 (AP); S1 Lemma 1.1 and s.2 (IPWS scope); rank-one Seifert structure of V_0 (IPWS, as used in S1 s.2); Lemma C (w8r1 4.2, CONDITIONAL); Prop. D of w8r2 (AP, BdO QC).
- PLANE INPUT: dW_X=S^3 (source ball, chi(A^2)=1). This is used at (a) (S^3=V_0 u P_M), at the Alexander step, and in identifying V_0 as a knot exterior.
- BUDGET: (B) enters only via the IPWS surplus b_z=(mu_0(H)+g-1)/g>=1. So E>=B>=k=1, and every E>=1 survives (a) and (e). No budget value is excluded at this checkpoint.
- CONTROL Danielewski A^2->Y_(ell+1): s.3 holds (source ball), but (E2) [h_t]=rs[m] is unavailable, so it fails at s.3 step E2 (no x, rs relation).
- CONTROL punctured plane C*xC: dW_X=S^1xS^2, so it fails at s.2 (the Heegaard/Alexander step needs S^3).
- CONTROL C3 (docs/control-normalization.md): dW_X=S^5, and the missing piece is not a 3-dimensional solid torus. It fails at s.2 (no genus-one splitting or torus theorem in S^5).
- CONTROL Briancon: no mate, so no Y. It fails at setup. Henon: mu=1, M is empty, so the claim is vacuous.
- CONTROL RK factory (unconventional/ideas.md s.3): the source is not A^2. It fails at s.2 (no source ball).
- CONTROL local quotient C^2->C^2/Z_g: s.1-s.2 hold locally, but there is no global V_0 and no T(r,s) end. It fails at s.3 (E1)/(E2).
- FIRST GAP: s.4. Hom's cabling formula for tau (QC), and a check of the S1 orientation conventions at g>=2 for the E1 sign. With these, Lemma C plus the rank-one Euler relation look close to excluding the t=2 case (s.4). The t<=1 case (V_0 a solid torus, K' unknotted) is not treated.

## 1. k<=1 at hM=1 (import, no new claim)

At hM=1, Y = X u M, which is the partial normalizer V = Y_j of the singular chart. ADM B2
(02-result.md l.172-190, review-luna PASS WITH SCOPE) proves the following. If g>=2, Sing(Y_j) is the
single point z_s, the image of (c,u)=(0,0). The deck stabilizer G_0 acts faithfully
on L_0=A^1_c by c->eta^{n i'}c, with the single fixed point c=0. So k=#Sing(Y)=1 whenever Y is singular. In particular
the round-2 surgery form (3.2)(b) with two or more singular summands, and the task's items
(b)-(d), cannot occur for hM=1. (Chart-tail-dictionary l.22 already says "unique possible
singular point".) What survives is item (a) and its end computation (e).

## 2. (a) k=1: P_M is a solid torus, Delta(beta,m_M)=g -- AUTHOR-PROOF

By BGV Cor 11.4(1), M is a smooth A^1, so K_# = K_1 and L_# = L_1. B2 gives (Y,M,z)=(C^2,{u=0})/Z_g
with generator (u,c)->(eps u, eps^-e c). Since gcd(g,e)=1, the action is free on S^3={|u|^2+|c|^2=1}.
L_1=S^3/Z_g is a lens space, and |H_1(L_1)|=g. The Z_g-invariant splitting S^3=V_u u V_c,
V_u={|u|<=|c|}, V_c={|u|>=|c|}, descends to a genus-one splitting of L_1. A free cyclic action
on a solid torus that preserves its core-circle fibration has solid-torus quotient. K_1=({u=0} n S^3)/Z_g is the
core of V_u/Z_g. So P_M = L_1 \ int N(K_1) = V_c/Z_g is a solid torus. Let beta be its meridian. The meridian of
N(K_1) is the normal circle m_M (w8r2 G2). Then L_1 = P_M(m_M), and |H_1(L_1)|=Delta(beta,m_M)
gives Delta(beta,m_M)=g>=2. With w8r2 G1, S^3 = dW_X = V_0 u_T P_M. So V_0 = S^3 \ int N(K'),
where K' is the core of P_M, H_1(V_0)=Z<beta>, and the Seifert longitude lambda' of K' generates the kernel.
(No torus theorem is needed. The g=1 reading is S1's smooth cap, where Delta=1.)

## 3. (e) E1/E2 in K' coordinates -- AUTHOR-PROOF (algebra); ECS sanity check

Use the basis (beta,lambda') of H_1(T), beta.lambda'=1. Write m_M = x beta + y lambda', with |y|=g by s.2,
and h = c beta + d lambda'. Here [gamma] in H_1(V_0)=Z is the beta-coefficient.
(E2) rs x = mu c. (E1) c y - d x = +-1.
Then gcd(c,x)=1, so x = +-mu/D and c = +-rs/D with D=gcd(rs,mu). E1 then says
(rs/D) y = +-1 (mod mu/D), so gcd(g, mu/D)=1.
t=2 (V_0 Seifert over the disk with cone orders A,B>=2, fibre h; the S1 setting). A Seifert
knot exterior in S^3 with two exceptional fibres is a torus-knot exterior, and h is its cabling
slope, d=1 (classical, Moser; not QC'd here). S1 s.2 fixes K'=T(A,-B) and c=-AB (at g=1, K'=K_cap).
Solving: x = -AB y - s. Since mu>0 forces x<0 and y>0, y=g,
    x = -(ABg+s),  AB | rs,  mu = rs(ABg+s)/AB,  s=+-1.                     (3.1)
At g=1 and s=-1 this is S1's (2.1): mu/rs = 1-1/AB and n=1-AB. Oracle 2 of check_h1_bookkeeping.py
enumerates every integer solution of E1, E2 with A,B<=5, g<=4, |x|<=200, rs<400 (2928 solutions)
and matches (3.1) with no exception. Log: check_h1_bookkeeping.log (sha256 of script b38936c545360c61).
The lens-filled cap. The 2-handle of Prop. D is D'_t x D_z at a smooth point t_0 of Delta. Its
attaching circle {t_0} x S^1_z is a fibre of P_M, isotopic in P_M to m_M on T. So K_cap is the torus
curve m_M on dN(K'): the (g,x)-cable of K' (winding number g). The framing is the product framing
from nearby fibres, i.e. the torus framing, n = g x = -g(ABg+s) != 0. Hence
S^3_n(K_cap) = L_1 # V_0(m_M) = L(g, .) # S^3_{x/g}(K') is a QHS, which is the Lemma C premise.
<c1,Sigma> = -(e-1) (w8r2 D4). The cap filling slope for W_Y is m_M.
t<=1 (V_0 a solid torus): K' is the unknot, h = +-A beta + d lambda', and (E1) reads
+-A y - d x = +-1 with x = +-mu A/rs. This case is not treated here.

## 4. Lemma C test (t=2) -- CONDITIONAL, not claimed

Assume Hom's formula for eps(K)=1, tau(K_{p,q}) = p tau(K) + (p-1)(q-1)/2 (not QC'd). Apply it to the mirror
(g, ABg+s)-cable of T(A,B). This gives 2tau(K_cap) = -g(A-1)(B-1) - (g-1)(ABg+s-1). Lemma C,
n+(e-1) <= 2tau, then reduces to
    e <= g(A+B) + s.                                                        (4.1)
At g=1, s=-1 this is S1's e <= A+B-1. The rank-one Euler relation (w8r1 4.1(b)) is
mu(1/r+1/s_) = e-1+1/A+1/B, where s_ is the second infinity degree. With (3.1) it gives AB(e-1) = (r+s_)(ABg+s) - A - B.
If A<=r and B<=s_ (cone orders of the cover divide those of the target end; NOT checked here),
(4.1) forces s=+1 with r=A, s_=B, or A=B=2. (A=B=2 is excluded by gcd(A,B)=1.) This is only a forecast of the next
checkpoint. Neither the divisibility, nor the sign of E1 at g>=2, nor Hom is verified.

## 5. (b)-(c) Seifert facts (relevant only for hM>=2) -- AUTHOR-PROOF modulo classical input

For k>=2 lens-core summands (L_i,K_i) with g_i>=2, E(K_#) = union of the solid tori E(K_i) glued
along meridional annuli whose cores wind g_i times. This is Seifert over the disk with exceptional
orders g_i and regular fibre m_M. Its boundary is incompressible, since the base orbifold has at least two cone points.
So V_0 is a solid torus (Alexander) and S^3 = P_M(alpha). If Delta(alpha,m_M)>=2 the filling is Seifert
over S^2 with k+1>=3 exceptional fibres; if Delta=1 the fibration extends with k exceptional fibres.
A Seifert fibration of S^3 has at most two exceptional fibres (Seifert / Moser 1971; receipt NOT obtained).
So k<=2, and at k=2, Delta(alpha,m_M)=1, gcd(g_1,g_2)=1, and P_M is the T(g_1,g_2)
exterior. Oracle 1 (Smith normal form of the Seifert presentation) confirms: the fibre filling has
|H_1|=g_1 g_2 in 121 cases, and no Delta=1 filling with gcd(g_1,g_2)>1 has H_1=0. With (3.1) of w8r2, mu | rs.
For hM>=2 this sits inside CAP_hM (several caps), not in this decomposition. Not pursued.

## 6. Novelty and checkpoint

The k<=1 fact is ADM B2 (known). Round 2 s.3.2 already noted "K_cap is a cable of K'". New here:
(i) the observation that (b)-(d) are vacuous at hM=1, (ii) the identification Delta(beta,m_M)=g for P_M,
(iii) the closed form (3.1) and the framing n=-g(ABg+s), and (iv) the conditional inequality (4.1). The grep for Seifert and lens
in research/coord-20260922 and a1-20260923 found no prior (3.1). Next: QC Hom's cabling formula for tau (primary source not fetched this round), fix the
E1 sign at g>=2 from paper-03's corner, and check that the cover cone orders divide (r,s_). Then (4.1) plus Euler
decides t=2. Separately, treat t<=1.
