# Row 8c (b), valuative lead (O): fresh check, and no twig divisor of the (N) leaf lies over the central (2,3) node (bb7)

- CLAIM. (O-check) cr1 s.3 is correct as stated: if in_N P=alpha u^2, in_N Q=beta u^3 and J(P,Q)=k+(v_N-positive terms), k!=0, then F_* v_N has value group Z (o_N=1), a(N')=-15.
  (Thm OC) In EVERY Keller realisation of the (N) leaf (o,k,c)=(3,7,4) (all z, z', every p_N, AM-stuck or not), no twig divisor E1, E2, E3, N lies over the
  central node v_c of C_1=F(M). (Cor) "Lemma P + AM1 twig + bb2 structure lemma force F_* v_N = o v_c" is, given NQ(ii), EQUIVALENT to "the (N) leaf has no Keller
  realisation". The 3|p_N filter of (O) is therefore subsumed: it can exclude nothing that the forcing would not already exclude in full.
- STATUS: (O-check) AUTHOR-PROOF (fresh reconstruction, not the cr1 author) + EXACT-COMPUTATION-SCOPED (check_o.py/.log, independent route). (Thm OC), (Cor): AUTHOR-PROOF
  on IPWS inputs (NQ (i)-(ii), w9r3 corner chart) and (V) (QUOTED-CHECKED, cr1 s.1). No review. This is a NO-GO for the (O) consumer, not an exclusion.
- BASE: 68f612279c4bf1f2d3d88b394b55695a2fae2da5 (clean tree; only this directory written).
- CELL: FA/08 row 8c, (N)/(1,9) leaf o=3, AM-stuck sub-cell (b) (FA/14 s.3 (b1)-(b2)).
- MECHANISM: thinness (V) a(D)=o_D a(D') at the twig; the central node is the (2,3)-monomial valuation in (P,Q) because deg(P|M, Q|M)=(2,3); graded Jacobian at N.
- DEPENDS-ON: cr1 (V) and (T) a=(3,2,-1,-4,-15); NQ s.2(i) (v_N monomial (4,-19); IPWS) and NQ(ii)/Lemma N(a) (IPWS, re-derived at (6,9) in s.2);
  w9r3 corner chart Q=u^-3, P=u^-2(A0+u^7w^3) (IPWS inputs via NQ); bb4 Lemma P only in (Cor).
- CONTROLS (line where each fails). Graded C x C* pair P0=u^2, Q0=u^3+lam f/u: has every N-datum (check_o.log, 'control'), o_N=1; no M, no C_1, so s.2 line (a) is void;
  it satisfies the conclusion "N not over the (2,3) node of (P0,Q0)", so it refutes any forcing that avoids Lemma P/M (s.3). Punctured-plane C*xC pairs generally: source
  not A^2, the twig of s.2 does not exist (fails s.2 (b)). Danielewski A^2->Y_(l+1): target not A^2, no (P,Q), v_c not defined; fails s.2 (a). Fold W=(z^3+wz,w): JF
  non-constant, (V) carries ord_D JF!=0; fails s.2 (b). Briancon: no mate Q; fails s.2 (a). 3D control: (V) holds, but there is no twig, no a(N)=-15 and no
  (4,-19) weight count; fails s.2 (b)-(c). RK maps: source not A^2, no twig; fails s.2 (b).
- FIRST GAP: where the extensions of v_c to C(f,u) sit in the source tree (they exist, lie at infinity of X, and are off the twig). A proof that one of them is
  the node nearest to Mbar (the JSJ-adjacency reading of w9r3 (S)) would exclude the whole (N) leaf by Thm OC; conversely Thm OC shows that reading is false for
  every Keller realisation. That adjacency statement is the real content of the RED cell here, and it is not provided by Lemma P, the twig or bb2.

## 1. Fresh check of (O) (cr1 s.3)
Setting: v_N(f^i u^j)=4i-19j (NQ s.2(i)), graded ring C[f^+-,u^+-]. Since v(f)+v(u)=-15,
v(J(A,B)) >= v(A)+v(B)+15, with equality iff J(in A, in B) != 0 (the Jacobian of monomials f^a u^b, f^c u^d is (ad-bc) f^(a+c-1) u^(b+d-1)).
Step 1 re-derived. In the v_N-completion, s:=sqrt P = alpha^(1/2) u (1+(P-alpha u^2)/(alpha u^2))^(1/2) converges (the correction has positive value).
J(P, G(s)) = G'(s) J(P,s) = G'(s) J(P,P)/(2s) = 0 for any Laurent series G. Start R=Q. While v(R)<23: J(P,R)=J(P,Q) has value 0,
while -38+v(R)+15<0, so the bound is strict and J(in P, in R)=J(alpha u^2, in R) = -2 alpha u d_f(in R) = 0, i.e. in R = gamma u^j with -19j=v(R)<23, j>=-1;
subtract gamma' s^j. Values strictly increase through the finite set {-57,-38,-19,0,19}, so the loop stops at v(R)>=23;
since 0>=-38+v(R)+15 gives v(R)<=23 always, v(R)=23 and J(alpha u^2, in R)=k gives in R=-(k/(2 alpha)) f/u (weight 4+19=23). This matches cr1. The truncation k in [-1,3] is right.
Step 2 re-derived. Phi(-s)=Phi_ev(s)-Phi_od(s), so Q-Phi(-sqrt P)=R+2 Phi_od(sqrt P), value -57 (gamma_3 = beta alpha^(-3/2) != 0, and v(R)=23 > -57).
Nm=(Q-Phi_ev)^2-Phi_od^2 with Phi_ev=gamma_0+gamma_2 P and Phi_od(sqrt P)^2=(gamma_(-1)+gamma_1 P+gamma_3 P^2)^2/P lies in C[P,P^-1,Q]; v(Nm)=23-57=-34.
Step 3. gcd(38,57,34)=1, so the restriction of v_N to C(P,Q) has value group Z: o_N=1. (V) with ord_N JF=0: a(N')=a(N)=4-19=-15. Correct.
Scope note: (O) uses only in_N P=alpha u^2, in_N Q=beta u^3, v(J-k)>0, so it holds in the completion; z, z', deg_u P never enter. Confirmed.
Independent oracle (check_o.py, check_o.log). Different route: no square root, no norm. (1) P = alpha u^2 + 6 random terms of weight in (-38,30], exponents
f^0..8 u^-2..3, over GF(1000003). (2) Q is constructed level by level (weights -57..23) by integrating J(alpha u^2,Q_b)=k delta-(known part) in f, with random
kernel terms u^j, so J(P,Q)=k+(positive weight) exactly (0 defects printed). (3) Value set of span{P^i Q^j : 2i+3j<=12} by exact echelon with columns ordered
by weight. Five seeds and the graded control: attained values not divisible by 19 are {-148,-129,-110,-91,-72,-68,-34}; gcd of all values 1, so o_N=1
in every case. The value -72 is P*Nm; -34 itself is attained inside C[P,Q]. Oracle limits: GF(p), one weight box, polynomial degree <=12 in (P,Q).

## 2. Theorem OC: no twig divisor lies over the central node
(a) The central node is monomial in (P,Q). By the w9r3 corner chart used in NQ (IPWS), near Mbar n E1 one has Q=u^-3, P=u^-2(A0+u^7 w^3), A0!=0, with u=0 the
curve E1 and w=0 the curve Mbar. So P|M, Q|M are polynomials on M=A^1 of degrees exactly 2 and 3, and M -> C_1:=F(M) is birational (its degree divides
gcd(2,3)). After t -> t+const, P|M=t^2+b and Q|M=t^3+c t^2+d t+e', so C_1 has one place at infinity with Puiseux expansion Q=c3 P^(3/2)+(exponents in (1/2)Z, <3/2),
a single characteristic exponent 3/2. Its unique node at infinity (the central (2,3) node of the leaf, the Seifert piece with fibre h_1) is therefore
v_c(sum a_ij P^i Q^j)=min(-2i-3j): monomial of weights (-2,-3) in (P,Q), with a(v_c)=1+ord(dP^dQ)=-2-3=-5.
Consistency check of (a) with the chart: e:=P/Q and x:=P^3/Q^2 are coordinates at p:=C_1bar n E_c, and F^*e=u*(A0+u^7w^3), F^*(x-A0^3)=u^7 w^3*(unit). (A0 taken constant;
for A0=A0(u) replace x-A0^3 by the local equation h' of C_1 at p.) So F_* ord_Mbar = 3 ord_(C_1) (e_M=3) and F_* ord_E1 is the monomial valuation (1,7)
in (e, h') at p, whose thinness is 1*(-5)+7*1=2=a(E1), with o_E1=1.
This reproduces cr1 (T) at E1 by a second route.
(b) E1, E2, E3 are not over v_c. If F_* ord_D = o v_c with o>=1, (V) and ord_D JF=0 give a(D) = -5o. By (T) a(E1),a(E2),a(E3)=2,-1,-4, none in {-5,-10,...}.
(c) N is not over v_c. If F_* v_N = o v_c, then a(N)=-15=-5o forces o=3 and (p_N,q_N)=(-v_N(P),-v_N(Q))=3(2,3)=(6,9). Then p_N+q_N=15, so the weight-0 part
of J(P,Q) is J(in_N P, in_N Q); J(P,Q)=k!=0 requires this to contain the constant monomial. By the monomial formula of s.1 a constant arises only from the
pair {f, u}, i.e. f or u would occur in in_N P (weight -6) or in_N Q (weight -9); their weights are 4 and -19. Contradiction. (This is NQ(ii) at (6,9).)
Hence, for every Keller realisation of the leaf and every z, z', p_N: F_* v_N is not a multiple of v_c; in the AM-stuck slice (O) adds only the special case o=1.
(d) Where N' sits in the (O) slice (reading, consistent with every computed value). Let Gamma be the curve s -> (s^2, Phi(s)) (s -> infinity branch). It also has
the single exponent 3/2 and meets the node divisor E_c transversally at p'={x=gamma_3^-2}. With h_Gamma ~ Nm/Q^2 a local equation, the monomial valuation (19,80)
in (e, h_Gamma) at p' has values P: -38, Q: -57, Nm: -114+80=-34, thinness -5*19+80=-15 and index gcd(19,80)=1: all data of (O). So N' lies on the segment
from v_c towards Gamma's branch, at 80/19 in the (e,h) normalisation, beyond the node, never on it. The graded control has the same placement with p'={x=1}.

## 3. Corollary and what it retires
(Cor) Let S be the statement "Lemma P, the AM1 twig and the bb2 structure lemma force F_* v_N = o v_c". By Thm OC(c), every Keller realisation violates the
conclusion of S. So S holds iff the (N) leaf has no Keller realisation at all; proving S is exactly as hard as closing the (N) leaf in full.
S cannot come from the source data alone either: Lemma P, the twig and bb2 are properties of Y (all of O(Y)); the map enters only through (P,Q) in O(Y)^2.
Among dominant pairs with this source data, only J=const couples them to the target tree, and J=const is what gives (c). The graded control shows that the
N-data of (O) coexist with N off the node when M and Lemma P are absent; Thm OC shows the same when they are present.
RETIRED (exact implication): "(O) + a node-location lemma from Lemma P / AM1 twig / bb2 gives 3|p_N and excludes p_N=38 or every p_N not divisible by 3".
The node-location lemma is false on every Keller realisation (Thm OC), so no divisibility filter 3|p_N (or 3|q_N) can be produced by this route; the task's
conditional "if forced then 3|p_N" is vacuous. Nothing in bb4 AM1(a)-(c) or NQ is weakened.
NOT RETIRED: the adjacency question in the first gap. w9r3 (S) computes, on the corner torus T_M, the closed lift h~=7m-3nu of the central fibre (the local
map (u,w) -> (u, u^7 w^3) above reproduces it). If one proves that the source JSJ piece carrying h~ as regular fibre has its node on the twig, then by (b)-(c)
that node is N with o=3, and Thm OC excludes the (N) leaf entirely (all z, z', p_N). Conversely, for any Keller realisation that piece's node lies off the twig
(it is one of the extensions of v_c to C(f,u), which exist and have a=-5o). Note the local reason this can happen: F maps a whole neighbourhood of the corner,
E1-side included, into the thin tube |h'| <= |u|^7 around C_1 (from F^*(x-A0^3)=u^7 w^3), so T_M lands inside N(K_1), not on the central piece.
Relation to closed cells: C_20260923_ROW8C_E1_POLE_DEGREE_TRANSFER (IPWS) already closes the p_N=38 AM-stuck family inside the exact chart; the (O) route was
meant for chart universality (b1). Thm OC shows it cannot supply that.

## 4. Non-claims
No exclusion, no JC2 statement. (d) is a consistency reading, not used by Thm OC or (Cor). The oracle checks (O) on finite boxes over GF(p) only; it is not
a proof. Thm OC relies on the IPWS corner chart (degrees (2,3) of P|M, Q|M) and on NQ s.2(i); a change there reopens (a). Not reviewed.
