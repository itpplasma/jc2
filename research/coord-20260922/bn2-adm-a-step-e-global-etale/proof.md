# Row-8c admission (a), Step E: the parity route cannot give pole one, and a sharper no-go control

| Card | |
|---|---|
| Claim | (N) Lemma N: at the source cusp divisor E7, every nonconstant polynomial coordinate f has v_E(f) in {-2k,-3k}, so E7 is NOT admissible. (R1) The implication "J=kappa on all of A2 + a(E)=2 + v_E(P,Q)=(-2,-3) (+ lam\|E constant, k_E=7) => coordinate with v_E=-1" is FALSE. The automorphism (x,y) at E7 refutes it, and it has an ODD polar coordinate y (pole 3), so the suggested parity mechanism cannot produce pole one. (R2) Control c7=(xU^2,yU^3), U=1-4x(y^2-x^3)^2, satisfies ALL of (K) exactly, v_E(J)=0 (k_E=7) and lam\|E=1, yet E=E7 is not admissible. So "(K) + the E-valuative Keller data (v_E(J)=0, k_E=7) => pole one" is FALSE. |
| Status | Lemma N: AUTHOR-PROOF (quotes Abhyankar-Moh). R1, R2: EXACT-COMPUTATION-SCOPED (check_e7.py; two routes, grading vs exact z-slope). Step E itself: OPEN, reduced to Lemma Z (s.4). No review. |
| Base commit | task base 94a2552d; checkout HEAD 7a64bc9b (a rule commit only). check_e7.py sha256 f01f79b080a28ae7... |
| Cell | FA/08 row 8c, admission adapter, mechanism (a) Step E (producer for C_20260923_ROW8C_ADJACENT_COORDINATE_ENTRANCE) |
| Mechanism | Aut-orbit of v_E: polar coordinate values are (phi_* v_E)(x), phi in Aut(A2). Lemma N (one place at infinity + AM epimorphism) classifies them at E7. |
| Removed hypothesis | R1 removes M (the zero p of sigma=(tQ/P)\|E). R2 removes J=kappa at M (it has v_M(J)=4) and off E, and removes Gamma. |
| Depends on | AM epimorphism theorem (QUOTED); Lemma T and k_E=7+v_E(J) (bn1-adm-boundary-mmp s.2, AUTHOR-PROOF, unreviewed); Lemma C (same file s.1); bn1-adm-a1 L1 and c3 data |
| Controls | c3 fails at S1 (v_E(J)=-3, k_E=4). The automorphism c0 fails ONLY at S2. c7 fails at S3 (v_M(J)=4) and S4. Fold, C*xC, Danielewski, Briancon, RK, 3D: see s.5 |
| Consumer | Theorem A (EM)/(DT) of row8c-admission-max. NOT reached. |
| First gap | Lemma Z (s.4): does (K)+S1+S3 (v_E(J)=v_M(J)=0) already force admissibility, or is global J=kappa off E and M needed? This is decided by a finite jet search at E7 for pairs passing S1-S3 (none tried here). |
| Dimension two | Lemma N uses AM (plane only); Lemma T step 3 uses a surface. R1/R2 are 2D counter-models, so the 3D control is not needed to retire them. |

## 1. Setting

The setting is (K) of row8c-admission-max: an SNC completion of the original A2, M a (-1) leaf with unique neighbour E,
ord_M(dx^dy)=2, so a(E)=2 and a(M)=3. P,Q are polynomials with v_M(P),v_M(Q)>=0 and v_E(P,Q)=(-2,-3).
Call E admissible if some polynomial coordinate f has v_E(f)=-1 (Lemma C of bn1-adm-boundary-mmp).
The polar coordinate values of v_E are {v_E(phi^*x) : phi in Aut A2} = {(phi_*v_E)(x)}. They depend only on the
Aut-orbit of v_E.
E7 is the 7th free divisor over the (2,3) cusp divisor at infinity: x=L z^-2, y=L z^-3, L=1+z^7 s.
Here E7={z=0}, s is the affine coordinate on E7, and E7 meets the rest of the boundary only at s=infinity.

## 2. Lemma N (E7 is not admissible)

Lemma N. Let f in C[x,y] be a nonconstant coordinate, and let f0 be its (2,3)-weighted leading form. Then f0=c x^k or
c y^k, and v_E7(f)=-2k or -3k respectively. In particular no coordinate has v_E7 in {-1, 0, 1, ...}.
Proof.
(N1) Chart: x^i y^j = L^(i+j) z^-(2i+3j). Hence f = z^-d f0(1,1) + (higher z-order), d=deg_w f0. So
     v_E7(f)=-d iff f0(1,1)!=0, iff (y^2-x^3) does not divide f0.
(N2) The closure of {f=0} in P(1,2,3) meets the line at infinity in the zeros of f0. Distinct irreducible
     quasi-homogeneous factors (x, y, y^2-mu x^3 with mu!=0) give distinct points. A coordinate has one place at
     infinity, so f0=c h^k with h one of these factors.
(N3) Suppose h=y^2-mu x^3. At the unique place, x and y both tend to infinity with y^2/x^3 -> mu. Since {f=0} is
     isomorphic to A1, C[x,y] -> C[x,y]/(f) = C[t] is an epimorphism, x->p(t), y->q(t). The limit gives
     2 deg q = 3 deg p, so (deg p, deg q) = (2m, 3m) with m>=1. Neither divides the other. This contradicts the
     Abhyankar-Moh epimorphism theorem.
(N4) Hence h is x or y, f0(1,1)=c!=0, and N1 gives the stated values. QED.
Remarks. Polynomiality alone does not suffice: v_E7(x(y^2-x^3))=-1 (check_e7.log). The coordinate property enters
only at N2-N3. In a sample of 72 components of random tame automorphisms, the two routes agree on every v_E7 value.
The values lie in {-2,-3,-4,-6,-8,-12}, and none is -1.

## 3. The two no-go models (EXACT, check_e7.py)

c0, the automorphism (P,Q)=(x,y) at E7. dx^dy = z(1+sz^7) dz^ds, so a(E7)=2, and v_E7(x,y)=(-2,-3) on both routes.
lam=y^2/x^3=1/L, so lam|E=1 and v(lam-1)=7=k_E. J=1 on all of A2. Every E-local AND every global Jacobian condition holds.
The only failing (K)-item is M. sigma=zy/x=1 has no zero on E7, so no free point p of E has ord_p(z^2P)>=2.
By Lemma N, E7 is not admissible. Consequences:
- Retired (R1): (global J=kappa) + a(E)=2 + v_E(P,Q)=(-2,-3) + lam|E const + k_E=7 => pole-one coordinate.
  The same holds for every automorphism F and E=F^-1_*(E7), so no argument that avoids M can produce pole one.
- The parity mechanism is retired as a producer. c0 has the odd polar coordinate y (pole 3), so "Keller => some
  coordinate with odd pole" is consistent with a non-admissible E. Odd pole does not reach the consumer, which
  needs pole ONE. c3's even-only E fails earlier, at S1 below. Parity separates c3 from c0, but neither is admissible.

c7, (P,Q)=(xU^2, yU^3) with U=1+c h, h=x(y^2-x^3)^2, c=-4. Exact identities:
J = U^4(1+15ch) (D=2x d/dx+3y d/dy gives Dh=14h), with v_E7(h)=0 and U|E7=1-4s^2.
v_E7(P,Q,J)=(-2,-3,0) on both routes. lam=Q^2/P^3=y^2/x^3=1/L, so lam|E=1 and k_E=7+v_E(J)=7.
sigma=U|E has a simple zero at p: s=1/2, a free point of E7. Let M be the free blowup at p (s=1/2+z mu).
Then v_M(P)=v_M(Q)=0, with (P,Q)|M=(16mu^2, -64mu^3), and a(M)=3. So c7 satisfies (K) EXACTLY, with the unique
neighbour E=E7 non-admissible by Lemma N, and it passes the E-valuative Keller data (v_E(J)=0, k_E=7,
lam|E constant, bn1 s.0).
It fails at: v_M(J)=4 (J=kappa at M forces v_M(J)=0, i.e. e_M=3); J=0 on the affine curves U=0 (through p) and
1+15ch=0; and route (ii) Gamma. F(M) is the cusp Q^2=P^3, F^-1(F(M))={U^6(y^2-x^3)=0}, and by L1 no A1 component
along which F is etale lies over a cuspidal curve.
- Retired (R2): (K) + v_E(J)=0 (+ lam|E const, k_E=7) => pole-one coordinate. This sharpens bn1 item 73 and FA/22
  item 74: J=kappa must be used at M or beyond E. Constancy at E alone is not enough.

## 4. Step E skeleton, where each hypothesis is used, and the named lemma

Numbered lines of any Step-E proof (K) + J=kappa + Gamma => pole one, with the first control that fails at each:
- S1. v_E(J)=0 (global constancy restricted to E), which gives k_E=7 by Lemma T. c3 FAILS here: v_E(J)=-3, k_E=4
  (bn1 check_c3, boundary-mmp control5 logs). c0 and c7 pass.
- S2. M-regularity: sigma(p)=0 at a free point p of E (the (-1) leaf). c0 FAILS here, and so does every
  automorphism (Theorem B). c3 and c7 pass.
- S3. v_M(J)=0 (constancy at M, e_M=3). c7 FAILS here (v_M(J)=4). c3 unrecorded; c0 vacuous.
- S4. Gamma: an A1 component of F^-1(F(M)) with F etale along Gamma. c7 fails (cuspidal F(M)); c3 passes.
- S5. J=kappa on the rest of A2 (global etaleness off Gamma, E, M).
Lemma Z (OPEN, named gap): (K) + S1 + S3 [+ S4, S5] => E admissible. R1 shows that S2 is indispensable, R2 that S3
or S5 is indispensable. The parity route uses only S1 + S5 and is retired by R1. No control known here passes
S1-S4 simultaneously with a non-admissible E. If a polynomial pair at E7 passes S1-S3, Step E genuinely needs S5
(global constancy off E and M). That is the first decisive test: a jet search at E7 for v_E(J)=v_M(J)=0 with
sigma(p)=0, starting from c7 by adding terms of E-value >=1 that kill the U^4 factor of J at M.
Under JC2 the hypotheses (K)+Keller are empty (Theorem B). So no Keller counter-model to Lemma Z can exist unless
JC2 fails. Every retirement above is by non-Keller or non-(K) models, and it retires only the stated implication.

## 5. Controls (control | failing line)

| Control | Failing line |
|---|---|
| c3 (bn1; B=x^3y^2) | S1: v_E(J)=-3, k_E=4; E even-only (coordinate-pole lemma) |
| c0 automorphism at E7 | S2 only (sigma=1 has no zero); passes S1, S5 and global J=1 |
| c7 (this file) | S3 (v_M(J)=4), S4 (cuspidal F(M)), S5 (J=0 on U=0) |
| fold cusp W=(z^3+wz,w) | S1/S5: J=3z^2+w vanishes on the fold, so not etale; Lemma T needs J!=0 |
| C* x C pair (u^2,u^3+lam f/u) | Lemma N/Lemma C: the source is not A2, so the AM epimorphism step N3 is unavailable |
| Danielewski etale A2->Y_(l+1) | Lemma T step 3: the target is not A2, so no target cusp chart and no k_E |
| Briancon | no Keller mate: S1 is not meaningful |
| RK maps | source Omega != C2: N2-N3 (one place, AM) do not apply |
| 3D control-normalization | global J=-2 and noninvertible; there is no AM or one-integer free chain in dim 3 (Lemma N, Lemma T step 3) |

## 6. Reproduction

`timeout 120 python3 check_e7.py` (about 4 s), log in check_e7.log. Route A: weighted grading plus Taylor order of
f_d(L) at L=1. Route B: exact rational evaluation on the E7 chart at z=1e-6 and 1e-7 (s=3/7), with v read off the
slope. Both routes agree on every printed value: the E7 data, c7's poles and v_E(J), v_E(h), v_E(x(y^2-x^3))=-1,
and the 72 tame coordinates. v_M uses a direct chart substitution (s=1/2+z mu) and exact z-order. c3's v_E(J)=-3 is
quoted from bn1 (check_c3.py, two oracles) and was not recomputed here.
