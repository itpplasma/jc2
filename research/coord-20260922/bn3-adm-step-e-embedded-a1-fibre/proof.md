# Row-8c admission (a), S4: an embedded A1 in F^-1(F(M)) is a proper sheet; the cusp case is a no-go

| Card | |
|---|---|
| Claim | Under (K)+Keller (S5) and Theorem A, with T=F(M): (G) a component Gamma of F^-1(T) is an embedded A1 iff F\|Gamma is proper and Gamma is smooth, iff its closure in X misses Z and Gamma is smooth; then deg(Gamma/T)=1 and F\|Gamma is the normalization of T. (D) T is smooth, a cuspidal cubic or a nodal cubic. S4 FAILS if T is smooth (Gwozdziewicz) or cuspidal (L1). (N) If T is nodal, X is smooth at the two node lifts q1,q2 on Z_M, d_q=3, and the second branch lifts to a sheet ramified of index 3 at q_i, so it is never Gamma. (L) The end of Gamma never lies on M minus E. |
| Status | AUTHOR-PROOF (G, D, N, L); no computation. S4 itself: OPEN in the nodal case, REFUTED-AS-PRODUCER in the cusp and smooth cases. Step E (v_E(f)=-1 from Gamma): OPEN. No review. |
| Base commit | 21e466b8 (HEAD = origin/main at start). Only this directory written. |
| Cell | FA/08 row 8c ADMISSION, FA/23 RED (b1)/(b2) entrance, mechanism (a) S4 (bn2 s.4 skeleton) |
| Mechanism | Etale sheets of pi: X -> A2 over T; A1 simply connected (finite etale covers of T~ trivial); Theorem A unibranch Z_M; local cyclic cover at node lifts. |
| Retires | "(K)+Keller(+Theorem A) => S4" on the cuspidal-T subclass: there S4 is impossible, so route (a) cannot admit those sources; any use of (a) for all sources must first exclude cuspidal F(M) by a separate theorem. |
| Depends on | Theorem A (R/genus-drop-attack, IPWS); L1 and Cor. 2(iii) (bn1-adm-a1-fibre-coordinate, AP, quoting AMS and Gwozdziewicz alg-geom/9305008); (K) contract (row8c-admission-max); Lemma T corollary (bn1-adm-boundary-mmp, AP). |
| Controls | c7 fails S5 (J=0 on U=0), S3, and S4 at line D2 (cuspidal T). c3 fails S1/S5, passes G and D3 (nodal T, Gamma={y=0}), fails Step E. c0 fails S2: T undefined (line D0). Fold: G3. C*xC: Theorem A (A3) and AM at G5. Danielewski: D1 (target not A2). RK: G1/G5 (source Omega). Briancon: S5 void. 3D: D1 and G5 (s.5). |
| Dimension two | AM epimorphism (G5), Gwozdziewicz (D1), Theorem A (A3) unibranch curves in a surface (G3, N). Simple connectivity of A1 is not dimension-specific. |
| Consumer | Step E / Lemma Z (bn2 s.4), then C_20260923_ROW8C_ADJACENT_COORDINATE_ENTRANCE (registry l.393). NOT reached. |
| First gap | Nodal T: (P) some non-Z component of pi^-1(T) is disjoint from Z (a proper degree-one sheet) and smooth. Then Step E: v_E(f_Gamma)=-1, which c3 shows needs J=kappa off Gamma. |
| Next | Decide (P) on the nodal subclass via the sheet monodromy of pi over T~ minus the collision set; separately, try to exclude cuspidal F(M) (local model is D4, s.4). |

## 1. Setting

(K): S an SNC completion of the original X0=A2; M a (-1) leaf whose only neighbour is E; ord_M(dx^dy)=2,
a(E)=2; v_M(P),v_M(Q)>=0; v_E(P,Q)=(-2,-3). S5: J(P,Q)=kappa in C*. pi: X -> A2 is the finite
normalization of C[P,Q] in C(x,y); X0 is open in X and Z=X minus X0 (genus-drop-attack s.1).
Points of M°=M minus E lie on no other boundary curve, so P,Q are regular on M° (their polar divisors are
supported on boundary curves with negative value). Since v_M is nonnegative on C[P,Q], hence on its
integral closure, v_M has a centre on X. It is not in X0, and v_M restricted to C(P,Q) is e_M ord_T with
T the closure of F(M°) (if F were constant on M, v_M|C(P,Q) would have centre a point). Hence the centre is
a component Z_M of Z, v_M=ord_{Z_M}, and m_{Z_M}=e_M=3 (ord_M F^*(dP^dQ)=e_M-1=2).
(D0) Without M (control c0) T is undefined and nothing below applies.

## 2. Lemma G (the S4 criterion)

Let Gamma be an irreducible component of F^-1(T) in X0, Gammabar its closure in X, and Gamma~ its
normalization.
(G0) T~ is A1. By Theorem A (A3), the normalization of Z_M is A1, and it maps onto T~. So T~ is rational,
  and if T~ omitted two or more points of P1, a nonconstant unit would pull back to a nonconstant unit of
  C[t]. Hence T~=A1.
(G1) If Gamma is A1 then F\|Gamma is a nonconstant polynomial map A1 -> A2, hence finite onto T, hence proper.
(G2) If F\|Gamma is proper then Gamma -> X is proper (X -> A2 is separated), so Gamma is closed in X:
  Gammabar=Gamma and Gammabar meets Z nowhere.
(G3) If Gammabar misses Z, then Gamma -> T is finite (X is finite over A2). At x in Gamma, F is a local
  analytic isomorphism (S5), carrying the branches of Gamma at x to branches of T at F(x). Normalized
  branches correspond isomorphically, so Gamma~ -> T~ is finite and etale. A1 is simply connected in
  characteristic zero, so the degree is one and Gamma~=A1. Hence F\|Gamma is the normalization of T.
(G4) Conversely, Gamma is A1 iff in addition Gamma is smooth (Gamma~ -> Gamma is then an isomorphism).
(G5) Then AMS makes Gamma={f=0} for a coordinate f, unique up to a scalar (ideal (f)).
Conclusion. S4 <=> (P): some non-Z component of pi^-1(T) is disjoint from Z and smooth. The "etale along
Gamma" part of S4 is automatic under S5. The content is properness, i.e. a proper birational sheet over T.
(L) Where the end of Gamma lies. F -> infinity along the end of Gamma (G1). Since F is regular at every
point of M°, the closure of Gamma in S never meets M°. So "unramified at infinity in the M direction" can
hold only at the corner M cap E or on the polar part of the boundary, never at a point of M°. In X, Gamma
and Z_M are disjoint closed curves over the same T.

## 3. Proposition D (what T can be)

Let p be the point of E that M contracts to, t a local equation of E at p, s a coordinate on E, p={s=0}. M is the blowup
of p, chart s=tw, with w an affine coordinate on M°. Write P=t^-2 g, Q=t^-3 h with ord_p g>=2 and
ord_p h>=3 (M-regularity). Then P\|M=g_2(1,w) and Q\|M=h_3(1,w), where g_2, h_3 are the quadratic and cubic
parts at p. So F\|M° is w -> (a(w),b(w)) with deg a<=2 and deg b<=3. Up to affine maps of source and target,
a nonconstant such map has image a line or a graph (smooth), a parabola (smooth), or (w^2, w^3+cw). The last
is a cuspidal cubic for c=0 and a nodal cubic for c!=0 (odd/even parts), birational onto its image.
(D1) T smooth: then T is an embedded A1 (G0). If Gamma is an A1 component, F\|Gamma is injective by G3, and
  Cor. 2(iii) of bn1 (AMS + Gwozdziewicz) makes F an automorphism. Then x,y lie in C[P,Q], so they are
  M-regular and M has a centre on X0, a contradiction. S4 fails.
(D2) T cuspidal: by L1 of bn1 every branch of T met by an etale A1 component is smooth. The cusp branch is
  singular and every lift of T~ passes over it. S4 fails.
(D3) T nodal: node t0 with smooth branches B1,B2. Z_M is unibranch (A3) and Z_M -> T is birational, so
  Z_M has two distinct points q1,q2 over t0, with the germ of Z_M at q_j mapping onto B_j.
Consequence (the retirement). On the cuspidal and smooth subclasses of (K)+Keller, S4 is false whenever
the subclass is nonempty, so route (a) cannot admit those sources. Admission there needs another producer,
or an exclusion theorem for these subclasses, which is itself new work. Under JC2 all subclasses are empty,
so this retires only the implication "(K)+Keller(+Theorem A) => S4", not any cell.

## 4. Proposition N (local structure at the node lifts) and the cusp germ

(N) Nodal T, q=q1 (q2 is symmetric). Take a small ball U(q) over a bidisc V at t0 with coordinates (s1,s2),
B_j={s_j=0}. Z meets U(q) only in the germ of Z_M (components of Z are disjoint, A3), and that germ maps into
B1. So the points of U(q) over B2 minus t0 lie in X0, where pi is etale. The cover U(q) minus pi^-1(B1 u B2)
-> V minus (B1 u B2) is connected (X is normal, so locally irreducible) of degree d_q, and it extends etale
over B2 minus t0. It is therefore a connected cover of V minus B1, with pi_1=Z, i.e. the cyclic cover
u^(d_q)=s1. Its only curve over B1 is {u=0}, which is the Z_M germ, so d_q=m_{Z_M}=3, X is SMOOTH at q with
coordinates (u,s2), and pi=(u^3,s2). The preimage of B2 in U(q) is the smooth germ {s2=0}, mapped by u->u^3.
Consequences. (N1) The component R_j of pi^-1(T) through q_j is not in Z, is not proper over T, and has
  deg(R_j/T)>=3; it is never Gamma. The normalized sheet cover W~ -> T~=A1 of pi^-1(T) minus Z therefore has
  two index-3 ramification points (over the two parameters of t0), both on non-proper sheets.
(N2) Degree count: n_T := mu - sum_{Z_j over T} m_j deg(Z_j/T) >= 3, and >= 4 under S4 (Gamma adds one
  proper sheet). With Z_M alone this gives mu>=6, resp. mu>=7. These are weak and are recorded only as a
  consistency filter.
(N3) Budget (B) does not see q1,q2: d_q - m_{Z_M}=0 there. So (B) cannot force or forbid a proper sheet.
Cusp germ. At the cusp t0 of a cuspidal T (v^2=s^3 locally), the cyclic triple cover u^3=v^2-s^3 is a
normal germ of type D4 (x^2+y^3+z^3), a rational singularity with rational-homology-sphere link. Its
ramification curve {u=0} is unibranch (the cusp), m=3, and the cover is etale off it. So the LOCAL content
of Theorem A (A1, A3) and of S5 does not exclude a cuspidal F(M): an exclusion of the cusp subclass needs
global input. This is a local model only, not a global counter-model.

## 5. Controls (control | line where it fails)

| Control | Failing line |
|---|---|
| c7 (bn2; (xU^2,yU^3), U=1-4x(y^2-x^3)^2) | S5 (J=0 on U=0; F is not even quasi-finite: U=0 goes to the origin), S3 (v_M(J)=4), and S4 at D2: T is the cusp Q^2=P^3. Consistent with D2: no A1 component |
| c3 (bn1; B=x^3y^2, P=S^2-y) | S1 (v_E(J)=-3) and S5 (J(0,2/3)=0). Passes D3 (T: v^2=u(u+1)^2 nodal) and G (Gamma={y=0}, J=1 on it). Fails Step E: v_E(y)=+3. So S4 alone does not give pole one |
| c0 automorphism at E7 | S2: no M, T undefined (D0) |
| fold W=(z^3+wz,w) | G3: J=3z^2+w vanishes on the fold; branches are not mapped isomorphically, so Gamma~ -> T~ ramifies and degree one fails |
| C*xC pair (u^2,u^3+lam f/u) | source not A2: Theorem A fails (A3, the Z components meet: genus-drop control), so G0 is unavailable, and G5 (AMS) does not apply |
| Danielewski etale A2 -> Y_(l+1) | D1: target is not A2 (Gwozdziewicz and the (2,3) target classification of D need A2); G0 needs X finite over A2 |
| Briancon | S5 void: no Keller mate |
| RK maps (source Omega != C2) | G1/G5: closed A1 in Omega is not a coordinate line; Theorem A needs H_c of C2 |
| 3D control (docs/control-normalization.md) | D1: it is injective on x=y=0 and noninvertible (bn1 Cor. 2(iii)); G5 has no 3D analogue (embedded A2 in A3 is Abhyankar-Sathaye, open); A3 is a curve statement |

## 6. What this settles and the first gap

Settled (AP). S4 is equivalent to (P) (Lemma G). S4 is impossible unless T=F(M) is a nodal (2,3) cubic
(Prop. D). In the nodal case the sheets through the node lifts are never Gamma (N1). The end of Gamma is
never on M° (L). Retired: "(K)+Keller(+Theorem A) => S4" as a producer on the cuspidal and smooth subclasses.
Not settled. (P) in the nodal case. It is a statement about the connected components of the finite sheet
cover W~bar -> A1 and their collisions with Z. Theorem A constrains Z only, S5 only makes the sheets etale,
and (B) is blind at the node lifts (N3). None of them decides whether some component avoids Z. Even under
(P), Step E (v_E(f)=-1 for Gamma={f=0}) is open: c3 realizes (P) and all local data with v_E(f)=+3.
Remark for the producer. In the consumer (short-stub) geometry, the pole-one coordinate f has M+E in its
fibre at infinity (v_M(f)=v_E(f)=-1). Its level lines {f=c} degenerate to M+E as c -> infinity, and they are
components of F^-1(F(M)) only if T_c=F({f=c}) equals T for some c. So the natural embedded lines near M are
level lines of f, not components of F^-1(T). A producer aiming at the consumer should look for a FAMILY of
embedded lines degenerating to M+E. This is a heuristic, not a claim.
Non-claims. No cell is excluded. No computation was run. No review. Under JC2 (K)+Keller is empty, so the
retirement concerns only the producer implication.
