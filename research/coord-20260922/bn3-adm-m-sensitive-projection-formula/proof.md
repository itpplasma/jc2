# Row-8c admission, mechanism (b): the m-sensitive projection formula on the E'_6/E'_7 block (bn3, first checkpoint)

- CLAIM. (1) Exact tables (s.1): on SNC completions the only chain invariants that depend on m are the skewness pairings
  alpha(D)=<Z_D,Z_D> (alpha(D0_m)=-m(m+1), alpha(E_m)=-(m^2+m+1)), the multiplicity b=m and D11^2=-(m+1); every Keller-required
  datum (a, o, A(D'), log ramification R) is m-free. Control: d=(Fbar^*H)^2=36, E->E'_4 with (o,f)=(1,2), D0->E'_3 with (o,f)=(3,4).
  (2) Lemma S (projection identity): d*alpha(E')=sum c_i c_j <Z_i,Z_j> over the source boundary, where c_i=f_i for sheets over E'
  and c_i=-f_i ord_E'(g_C) for dicritical D_i onto C={g_C=0}. (3) Cor S1: for a Keller NON-automorphism under (K), with E=E_m
  (any m>=1) mapping onto E'_7, some source boundary divisor other than E and M has c!=0. (4) No-go N: Lemma S together with the
  E'_6 and cross identities is solved by ONE extra sheet pair at b=2 for m=1 AND m=2 (fails m=3); numerics alone cannot force m=1.
- STATUS. Tables EXACT-COMPUTATION-SCOPED (two routes each). Lemma S, Cor S1, No-go N: AUTHOR-PROOF (Cor S1 uses the classical
  "birational Keller map => automorphism", QUOTED, not rechecked here). Admission of E_m, m>=2: OPEN. No review.
- BASE: assigned 21e466b8 (checkout HEAD 079ed549; the dependency packets are unchanged between them). No git writes.
- CELL: FA/08 row 8c ADMISSION (FA/23 RED "chain data blind to m").
- MECHANISM: intersection theory on resolved Fbar: Xbar->Ybar: dual boundary classes Z_D (unimodular boundary lattice,
  Ramanujam/Morrow), projection formula Fbar^*a.Fbar^*b=d a.b, log ramification R=sum_dicrit D - sum (o_D-1)D.
- DEPENDS-ON: bn1 Lemma T (E->E'_7, o=1), bn2 Lemma A/F (chain data), (V) (cr1, QUOTED-CHECKED Favre-Jonsson).
- CONTROLS (s.5): corrected h fails at "a pair (P,Q) exists" (Lemma S void); first-free control fails Cor S1 at k_E=4 (alpha(E')=+2);
  C*xC at "boundary is a Z-basis of Pic" (det 0); Danielewski at the same line on the target; fold and bb2 at "F generically
  finite etale"; Briancon void; 3D at "alpha=(M^-1)_DD" (no bilinear form on 3-fold divisors); RK source not A^2.
- FIRST GAP: the c-support S(E') (other sheets over E'_7 and dicritical curves of nonzero E'-order). m enters Lemma S only through
  the E-row b_E b_j alpha(E^ ^ v_j); forcing m=1 needs a classification of S(E'), not more chain numerics.

## 1. Tables (checkpoint)

Source family (lattice.py/.log; route 1 exact inverse of toric+free-blowup lattice, route 2 tree formula; they agree). Minimal
model: rays (-1,-1)=L, (-1,0)=D10, (-1,1)=D11, (-j,j+1) j<=m, E free on D0_m, M free on E; det +-1, one positive eigenvalue.

| divisor | a | b | self-int (m=1,2,3) | alpha=(M^-1)_DD (m=1,2,3) | Keller-required o, A(D'), R_D |
|---|---|---|---|---|---|
| L | -2 | 1 | 0,0,0 | 1,1,1 | o A(D')=-2; R=1-o |
| D10 | -1 | 1 | -2,-2,-2 | 0,0,0 | o A=-1 |
| D11 | 0 | 1 | -2,-3,-4 | -1,-1,-1 | A(D')=0 |
| D0_m | 1 | m | -2,-2,-2 | -2,-6,-12 = -m(m+1) | o=1, A=1 (Lemma F), R=0 |
| E_m | 2 | m | -2,-2,-2 | -3,-7,-13 = -(m^2+m+1) | o=1, D'=E'_7, A=2, R=0 (Lemma T) |
| M | 3 | m | -1,-1,-1 | -4,-8,-14; <Z_E,Z_M>=alpha(E) | dicritical, R=1 |

Target (lattice.log): rays (-1,-1),(-2,-3)=E0,(-1,-2),(0,-1) in (v(P),v(Q)), E'_k the k-th free-chain divisor over lam0 in E0:
alpha(E0)=6, alpha(E'_k)=6-k (so alpha(E'_6)=0, alpha(E'_7)=-1), <Z_E'6,Z_E'7>=0, A(E'_k)=k-5, b'=3, self-int -2,...,-2,-1.
Only alpha and b see m; a, o, A, R are identical (Lemma A extended to the log-ramification divisor, which for etale F is
R=sum_dicrit D-sum(o_D-1)D and hence a function of o alone).

First-free control m=2 (P=S^2-y, Q=S^3+S-(3/2)xy): d=36 by two routes (degree_route1.sing: vdim of GB and of its radical over
GF(32003) at two target points; degree_route2.sage: Res_y over QQ has degree 504 = 468 spurious + one irreducible factor of degree
36 with a common y-root; degree.log). Hence (Fbar^*H)^2=36. residue_degree.sage/.log (symbolic in the divisor coordinate):
E-> E'_4 coordinate 3s^2-3s-1, f_E=2; D0 -> E'_3 coordinate -3b^2(b-1)^2, o=3, f_D0=4. Cross-check: the fixed-s Fraction
series of bn1 control5_w.log (-85/49 at s=3/7) and bn2 d0_pushforward.log (-12 at b=2, -108 at b=3) are these values.
Chain (bn2 s.1 values; o divides v(P),v(Q) and a+v(J)): L o=1, R=56; D10 o|12, R=36-o; D11 o=1, R=14; D12 o=1, R=1;
D0 o=3, R=5; E o=1, R=3; M R=3 (R_D=1-v_D(J)-o_D if D maps into the boundary, R_D=1-v_D(J) if D is dicritical).
Sheet count: E and D0 supply o f = 2 of the 36 sheets over E'_4 and 12 of the 36 over E'_3; the rest sit on other divisors.

## 2. Lemma S (projection identity over a target divisor)

Setting. F: A^2 -> A^2 dominant, Xbar, Ybar smooth SNC completions with Fbar a morphism (resolve the source). Since Pic(A^2)=0
and O(A^2)^*=C^*, the boundary components form a Z-basis of Pic and the intersection matrix is unimodular (Ramanujam/Morrow);
let Z_D be the dual basis (Z_D.D_j=delta) and alpha(D)=Z_D^2=(M^-1)_DD. Z_D pulls back to the dual class under point blowups
(pi^*Z.Exc=0, pi^*Z.(pi^*D-cExc)=1), so alpha and <Z_D,Z_D'> are valuation invariants (checked: route 1 = route 2 in s.1).
Lemma S. For a boundary component E' of Ybar: Fbar^*Z_E' = sum_i c_i Z_{D_i}, with c_i = f_i if D_i dominates E' (f_i its degree),
c_i = -f_i ord_E'(g_C) if D_i dominates a curve C={g_C=0} of the target A^2, c_i=0 otherwise; and
   d alpha(E') = sum_{i,j} c_i c_j <Z_i,Z_j>,   sum_{D_i over E'} o_i f_i = d.
Proof. Fbar^{-1}(boundary) lies in the boundary since F(A^2) is in A^2, so Fbar^*Z_E' is a boundary class with coefficients
Fbar^*Z_E'.D_i = Z_E'.Fbar_*D_i (projection formula). Fbar_*D_i is f_i E', f_i C-bar, another boundary component, or 0. For C:
div(g_C) = C-bar + sum_j ord_{D'_j}(g_C) D'_j ~ 0 gives Z_E'.C-bar = -ord_E'(g_C). Then (Fbar^*Z)^2 = d Z^2. The count is
Fbar_*Fbar^*E' = dE'; points over a general point of E' lie on divisors dominating E'. QED. (No Keller input; any dominant F.)

## 3. Corollary S1 (the E'_7 row cannot close on {E,M})

Let (P,Q) be a Keller pair, not an automorphism, under (K): E=E_m (any m>=1; more generally any E with alpha(E)=-N, N>=3,
and M a free blowup of E), F_*ord_E = ord_E'7 (Lemma T). Then S(E'_7) := {D_i : c_i != 0} is not contained in {E, M}.
Proof. Suppose it is. Then E is the only sheet, o_E=1, so d=f_E=c_E. Put k=c_M. alpha(E)=<Z_E,Z_M>=-N, alpha(M)=-N-1 (M is
a free blowup of E; s.1 table). Lemma S with alpha(E'_7)=-1: -d = -N d^2 - 2Ndk - (N+1)k^2, i.e. d = N(d+k)^2 + k^2.
With l=d+k: d^2-(2l+1)d+(N+1)l^2=0. If l!=0 the discriminant (2l+1)^2-4(N+1)l^2 <= 9l^2-16l^2 < 0. So l=0, d^2=d, d=1:
F is birational and etale, hence an automorphism (classical; QUOTED). Contradiction. QED.
Dimension-two content: alpha is the inverse of the surface intersection form. For m=1 (N=3) the corollary also holds, so it is a
necessary condition for every row-8c survivor, not an m-filter; it says E'_7 has a second sheet or an E'-relevant dicritical.

## 4. No-go N: projection numerics balance m=2 exactly as m=1

Model (toy_balance.py/.log, route 1 exact joint lattice inverse, route 2 tree formula, agree). Add to the E_m completion the rays
(-1,-2),(0,-1) and a free chain F1..F5 over a free point of D_(-1,-2) (the other root direction: its meet with E_m is L, alpha=1).
Then a(F4)=1, a(F5)=2, b=2, alpha(F4)=-2, alpha(F5)=-3, <Z_E,Z_F5>=<Z_D0,Z_F5>=<Z_F4,Z_E>=2m. Assign d=2, sheets
D0,F4 over E'_6 and E,F5 over E'_7 (o=f=1, a=o A(D') as (V) requires), c_M=0. The three identities of Lemma S (E'_6, E'_6xE'_7,
E'_7) need 0, 0, -2 and give -(m-1)(m-2), -(m-1)(m-2), -m^2+3m-4: satisfied for m=1 AND m=2, violated for m=3.
Conclusion (retires an implication, not a cell): "(V)+log ramification+projection formula+unimodularity on the chain and the
E'_6/E'_7 block force m=1" is FALSE at the numerical level; the same one-sheet completion balances the non-admissible E_2.
It is a lattice counter-model, not a polynomial map (a realising pair would be a JC2 counterexample). What would see m: a bound
on the positions b_j, alpha(E^ ^ v_j) of the other c-divisors, e.g. that every sheet over E'_7 lies in the E-direction at L.
m=3 is excluded only for this particular toy; other supports were not searched.

## 5. Controls (line where each fails)

| control | line |
|---|---|
| corrected h=-(B+3)/2, j=1 (hostile; passes GI1-GI7) | Lemma S setting: only P-jets exist, no Fbar; No-go N shows its m=2 E-row is numerically balanceable anyway |
| first-free control / c3 (J nonconst) | Lemma S holds (d=36); Cor S1 fails at "F_*E=E'_7": k_E=4, alpha(E'_4)=+2, and R_E=3 != 0 |
| C*xC pairs (u^2,u^3+lam f/u) | setting: units nonconstant, boundary classes dependent (det 0), Z_D undefined |
| fold W=(z^3+wz,w) | Cor S1: not etale (v_L(J)=-2); no E'_7 row, (K) void |
| bb2 Morrow model (P^3=Q^2) | Lemma S line 1: F not dominant, d undefined |
| Danielewski A^2->Y_(l+1) (review-luna) | setting on the target: Pic(Y) not generated by the boundary, no unimodular dual basis; no E'_7 |
| Briancon | no mate; void |
| 3D control (docs/control-normalization.md) | alpha=(M^-1)_DD: divisors on a 3-fold carry no symmetric bilinear form; Lemma S has no analogue |
| RK maps | source not A^2; the boundary lattice is not a unimodular basis |

## 6. Files and non-claims
lattice.py/.log, degree_route1.sing, degree_route2.sage, degree.log, residue_degree.sage/.log, toy_balance.py/.log.
No row-8c cell excluded; admission of E_m (m>=2) stays OPEN. deg(F|D) and o for L, D10, D11 were not computed (o=1 for L, D11,
D12 by divisibility; o|12 for D10). Cor S1 relies on (K) and Lemma T exactly as reviewed/stated in bn1; no review of this packet.
