# Row-8c admission, mechanism (b): Keller data on every chain divisor L_inf..E (bn2, first checkpoint)

- CLAIM. (1) Exact chain tables on the first-free carrier (m=2,c=1) and on the bb2 source (s.1). (2) Lemma K0: on any chain
  L_inf=D_0, Pi=D_1, ..., D_n=E of a completion of A^2, "J=kappa at L_inf" is EQUIVALENT to J constant, and "J=kappa at D_1..D_n"
  is equivalent to J=j(l) for one linear form l, with j nonzero at the centre values of l. (3) Lemma A (no-go): the whole
  numerical (V) chain data (a(D), v_D(J)=0, o_D a(D')=a(D)) is IDENTICAL for the admissible E_1 and the non-admissible E_m, m>=2.
  So the chain relation alone cannot force the Lemma C shape; the implication is neither proved nor refuted.
- STATUS. s.1 tables EXACT-COMPUTATION-SCOPED (two routes each). K0, A, F: AUTHOR-PROOF (elementary). Admission: OPEN. No review.
- BASE: origin/main 94a2552d (7a64bc9b is a rule-only commit). Written only here (harness-assigned bn2-...; the task text's
  "bo1-..." path was not used). No git writes.
- CELL: FA/08 row 8c ADMISSION (FA/19 RED (b1)/(b2) entrance; short-stub theorem consumer).
- MECHANISM: (V) a(D)+v_D(J)=o_D a(D') on every divisor of the geodesic chain, plus the toric/free chain structure of E.
- REMOVED HYPOTHESIS vs bn1: Keller used at every chain divisor, not only at E and M.
- DEPENDS-ON: bn1-adm-boundary-mmp-classification (Lemma C, Lemma T), cr1 (V) (QUOTED-CHECKED Favre-Jonsson), nonmonomial-
  poleone-max s.5 (carrier), bb2-r8c-A-morrow-ramanujam (bb2 model), stub-producer s.3 (coordinate-pole lemma).
- CONTROLS: s.5 table. c3/s.5 control fails at L_inf (v(J)=-56) and first interior node D10 (J not in C[y]); C*xC fails at
  "chain from L_inf of a P^2 completion exists"; stub/Morrow/bb2 J=0 fail Lemma F (F_*v_D not a valuation); fold fails K0 at L_inf;
  Danielewski passes K0/A/F (source side) and fails only Lemma T Step 2; 3D passes K0, has no chain for Lemma A.
- FIRST GAP: the Keller input that sees m (D11^2=-(m+1), v_D0(x)=-m) is NOT the chain (V) data. It must be the target side
  (Lemma T chart; D' self-intersections under F_*) or deg J=0 at L_inf used globally. Next: a model with J=j(y) nonconstant on E_2.

## 1. Chain tables (checkpoint)

First-free carrier (control 1): B=x^3y^2, W=x^2y, S=x(1-B)+W^3(B-1)^2, P=S^2-y, Q=S^3+S-(3/2)xy. Toric chain (v(x),v(y)):
L_inf(-1,-1) - D10(-1,0) - D11(-1,1) - D0(-2,3) [side leaf D12(-1,2)], E = free point B=1 of D0, M = free point of E.
Self-intersections before E: D10 -2, D11 -3, D0 -1 (chain_shapes.log). ord_D(J dx^dy)=a(D)-1+v_D(J); A(F_*v_D)=a(D)+v_D(J) by (V).

| D | a(D) | v_D(P) | v_D(Q) | v_D(J) | ord_D(J dx^dy) | v_D(P^3-Q^2) | F_*v_D |
|---|---|---|---|---|---|---|---|
| L_inf | -2 | -38 | -57 | -56 | -59 | -77 | A=-58, at infinity |
| D10 | -1 | -24 | -36 | -35 | -37 | -48 | A=-36 |
| D11 | 0 | -10 | -15 | -14 | -15 | -20 | A=-14 |
| D0 | 1 | -6 | -9 | -7 | -7 | -12 | 3*mono(z:1, lam-1+2z^2:3) = 3E'_3, A=-6 |
| D12 (side) | 1 | -2 | -3 | -1 | -1 | -4 | A=0 |
| E | 2 | -2 | -3 | -3 | -2 | -4 | E'_4 over lam0=1 (bn1: phi=-2z^2, k_E=4), A=-1 |
| M | 3 | 0 | 0 | -2 | 0 | 0 | onto nodal cubic Q^2=P(P+1)^2, A=1 |

Routes (chain_table.log): toric rows by support minimum AND by generic monomial arc x=c1T^p, y=c2T^q (agree on all entries);
E, M by the chart x=B/t^2, y=t^3/B, B=1+ts, s=tw (matches bn1-adm-controls-boundary-oracle: (-2,-3,-3), (0,0,-2)).
D0 row, independent Jacobian-free route (d0_pushforward.log): at three values b of B along D0, z=P/Q has order 3, lam=P^3/Q^2
has lam0=1, the greedy constant phi is -2z^2 (same at all b), and the next coefficient (t^9, i.e. contact 3) varies with b.
So F_*v_D0=3 mono(z:1, lam-1+2z^2:3), A=3(3-5)=-6 = a(D0)+v_D0(J)=1-7. The two routes agree.

bb2 source (f,u), P=f^2(f^3u-l0)^2, Q=f^3(f^3u-l0)^3, J=0 (bb2_chain.log, two routes). Toric chain (v(u),v(f)):
L_inf(-1,-1): a=-2, (P,Q)=(-10,-15); F(0,-1): -1, (-8,-12); (1,-1): 0, (-6,-9); (2,-1): 1, (-4,-6); E1(3,-1): 2, (-2,-3);
M: 3, (0,0), (P,Q)|M=(w^2,w^3). ord_D(J dx^dy)=+inf everywhere; F_*v_D = v_D(G) times the cusp curve semivaluation
(G=f(f^3u-l0), kernel P^3-Q^2), not divisorial. bb2's own 12-curve tree (L contracted) quoted from its check_tree.log:
a = kappa+1 = Mbar 3, E1 2, E2 -1, Gamma' -4, N -15, poles (0,0),(-2,-3),(-2,-3),(-2,-3),(-6,-9).

## 2. Lemma K0 (what "J=kappa on the chain" means)

Let D_0=L_inf of P^2_(x,y) and D_1=Pi the blowup of a point of L_inf. After a linear change of coordinates (l,l'), with the
point the direction of the l-axis, v_Pi=mono(l:-1, l':0), i.e. v_Pi(g)=-deg_l g.
(i) v_{L_inf}(J)=-deg J, so J=kappa at L_inf iff J is constant. The chain condition that includes L_inf IS the Keller hypothesis.
(ii) v_Pi(J)=-deg_l J, so J=kappa at Pi iff J in C[l'].
(iii) For D_k, k>=2, v_Dk(j(l'))=0 iff v_Dk(l')>=0 and j(c)!=0 at the centre value c when v_Dk(l'-c)>0 (if v_Dk(l')<0, j constant).
Proof: monomial valuations are the support minimum; for (iii) expand j at c. QED.
On both carriers of s.1 the interior condition is exactly J in C[y] with J(0)!=0 (control 1: v(y)>0 on D11..M; bb2 with y=u).
Consequence. Mechanism (b) restricted to the chain splits into the full Keller hypothesis at L_inf and the weak one-variable
condition J=j(l') inside. It is not a reduction of Keller. It is dimension-free (the 3D control passes (i)).

## 3. Lemma A (no-go for the numerical chain data)

For m>=1 let E_m be the free-point divisor on D0_m=mono(x:-m, y:m+1). Its minimal toric chain is
L_inf(-1,-1) - (-1,0) - (-1,1) - D0_m - E_m, with a = -2,-1,0,1,2, and self-intersections -2, -(m+1), -1 before E (chain_shapes.log).
The Lemma C chain with a1=a2=0 (in (u,f)) is (-1,-1)-(0,-1)-(1,-1)-(2,-1)-(3,-1), a = -2,-1,0,1,2, self-intersections -2,-2,-2,-1.
E_1 is admissible (f=x, a2=c: bn1 s.5(b)); E_m, m>=2, is not (stub-producer s.3: v(x)=-m, poles of coordinates are 0 or in mZ).
Claim: for J=kappa the (V) chain data coincide for all m: o_D a(D') = a(D) for the same a-sequence (-2,-1,0,1,2,3 at M).
Hence o_D and A(D') satisfy the same constraints (o=1,a'=-1 at D10; a'=0 at D11; o=1,a'=1 at D0; o=1,a'=2 at E; a(M)=3=o_M).
Proof: a is additive under free blowups and a(p,q)=p+q on toric rays; the table is computed. QED.
Retires: "J=kappa at every divisor between L_inf and E, used through (a(D), o_D, a(D')) only => Lemma C". This extends the
node-wise retirement (cr1 NG) to the whole chain. The only chain invariant separating E_1 from E_m is the multiplicity m
(D11^2=-(m+1), v_D0(x)=-m), which (V) never sees.

Lemma F (free predecessor, Keller). If E is a free blowup of D (true for E_m and for Lemma C, D=(2,-1)), then o_D=1, a(D')=1,
and F_*v_D <= F_*v_E=E'_7 pointwise on C[P,Q] (v_E(g)>=v_D(g) for g=t^-k h, h regular at the centre). Control 1 fails it:
F_*v_D0=3E'_3 (o=3, A=-6). Lemma F holds equally in both shapes, so it does not discriminate either.

## 4. Where the route stands; exact first line

(a) With L_inf included, the question "chain Keller => Lemma C" is literally "(K)+Keller => Lemma C": no counter-model can be
polynomial without being a row-8c Keller counterexample. A no-go needs a non-polynomial or non-A^2 model; Danielewski
(s.5) is the natural one and it fails only on the target side.
(b) Interior chain Keller (J=j(y)) is weak. Models F=H o (x,g(y)) with H an automorphism realise it, but cannot realise (K):
w=(x,g(y))_*v_E has w(X)=-m, so H's components have w-poles in mZ or are >=0 (stub-producer s.3); poles 2 and 3 both need m=1.
Whether a non-factoring (P,Q) with J=j(y) nonconstant realises (K) on E_2 is OPEN; bn1's box search (J_ts order>=1) found none.
(c) First gap (exact line): s.3 Lemma A, "o_D a(D')=a(D) with the same a-sequence for all m". To see m, a proof must track
v_D(P), v_D(Q) along the chain and the target self-intersections of the D' (the F_*-image of the chain inside the target tree
ending at E'_7), or use J constant globally (not only at L_inf's valuation) via the target A^2 (Lemma T chart).
Control 1 is the working template: D0 -> 3E'_3, E -> E'_4; a Keller pair on E_m would need D0 -> A=1, o=1 below E'_7.

## 5. Controls (line where each fails)

| control | line |
|---|---|
| c3 / s.5 first-free control (J nonconstant) | K0(i) at L_inf (v(J)=-56) and K0(ii) at D10 (v(J)=-35, J not in C[y]); Lemma F at D0 (o=3) |
| C*xC pairs (J const) | no P^2 completion with the chain L_inf..E (boundary form det 0, bb2 card); K0 is void, Lemma C fails at "source A^2" |
| stub-production control (P=G^2,Q=G^3, J=0) | Lemma F: F_*v_D has kernel, (V) void at every node |
| Morrow/bb2 J=0 (12-curve tree) | same as stub: s.1 bb2 rows, ord(J dx^dy)=+inf; passes Lemma C (admissible) |
| fold W=(z^3+wz,w) | K0(i): v_L(J)=v_L(3z^2+w)=-2; (K) void (no e_M=3 leaf) |
| Danielewski A^2->Y_(l+1) (review-luna) | passes K0, A, F (all source side, J const); fails Lemma T Step 2 (target not A^2) |
| Briancon | no mate; void |
| 3D control (docs/control-normalization.md) | passes K0(i) (dimension-free); Lemma A has no analogue (no divisor chain over a 3-fold) |
| RK maps | source not A^2; no L_inf chain |

## 6. Files and non-claims
chain_table.py/.log (s.1 control 1, two routes), d0_pushforward.py/.log (Jacobian-free D0 route), bb2_chain.py/.log,
chain_shapes.py/.log (Lemma A table, m=1..6). No exclusion of any row-8c cell. No review. The Danielewski line is by
reading its review (the map is etale from A^2 to a non-A^2 target); whether it realises a non-admissible E was not computed.
