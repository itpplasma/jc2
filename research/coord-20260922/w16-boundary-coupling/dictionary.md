# Same-source dictionary: W16 chart data, missing curves, drop sites

22 September 2026. Base revision `aeebf746` (task base); `origin/main` advanced
to `4f3e39b7` during the work (PLAN row "Same-source dictionary"); no
dependency used here changed. Author: Opus frontier worker (round 7). No
independent review. Oracle: `check_dictionary.sage` (this directory), last
line `ALL OK`; log in `run.log`.

Evidence status by item:

- Theorem DT (place dictionary): AUTHOR-PROOF. Part (b) is the discrepancy
  identity already in `docs/plane-boundary-and-fibers.md` (F3), restated on
  the generic fibre; it is not new.
- Theorem DW (W16 chart to normalizer data): AUTHOR-PROOF, using the reviewed
  W16 admission and degree-coverage results and the reviewed Theorems A-B.
- Corollary LOC and Theorem MU: AUTHOR-PROOF. The only analytic input is the
  per-place inequality (10) of the reviewed source time-form theorem ST
  (`research/route-A-20260922/A1-face-time-source-dd6f65e5/proof-1.md`).
  NOVELTY-UNRESOLVED; they look classical in spirit (Newton-polygon work of
  Abhyankar, Moh, GGV), and no priority check was made.
- Proposition CAL (a coupled exclusion in one top-form shape): AUTHOR-PROOF,
  CONDITIONAL on Lin-Zaidenberg (statement-level in `docs/literature.md`,
  not quote-checked). The shape has gcd 4, and gcd >= 16 is classical
  (`docs/literature-statements.yaml` l.318), so CAL is a CALIBRATION. It
  proves nothing new about JC2.
- Controls: EXACT-COMPUTATION-SCOPED (Section 6).
- JC2: OPEN. No forbidden combination for an infinite class not already
  excluded was found (Section 7).

## Slack test T1-T5 (recorded before investment)

- **T1 Equivalence.** The dictionary translates between data sets; it is not
  a producer. One producer it suggests is JC2 itself: "no generic-fibre
  place with A_D>0". That set is empty iff S_F is empty (every Gamma_j meets
  every line P=T by `CHAU07-LINECOMP`), and S_F is empty iff JC2
  (`CHAU07-EQ`). It is therefore not funded. MU and LOC are inequalities and
  are not equivalent to JC2.
- **T2 Hypothesis audit.** The inputs are the Keller identity dQ=-kappa*omega
  on the generic P-fibre; the original plane with P,Q monic in generic linear
  coordinates (LOC/MU only); and for DW, the reviewed W16 chart. The line
  where each control fails is given in Section 6. On the (8,12) control the
  Jacobian is nonconstant, and MU fails there (mu=9>4). Briancon has no
  place with A_D<0, so it fails at "mu>=1 needs a polar place". The
  punctured-plane controls have no monic polynomial coordinates, so
  LOC/MU are not defined there. C3 has surface fibres and DT does not
  apply.
- **T3 Failure object.** The object in question is a generic-fibre place with
  A_D>0 (a missing-curve place). It occurs with an exact rational mate in
  control C2 (k=1+s^2t), with every local datum. It also occurs in the
  punctured-plane controls. So local data cannot exclude it.
- **T4 Growth.** No certificate family is involved.
- **T5 Exactness.** Parts (a)-(b) of DT and the W16 bound (11) are exact
  identities: (11) is re-derived below from sum_k ord z_k = 0, which is
  a count. LOC and MU are strict inequalities. C2 attains MU with equality.

## 0. Summary

1. **Dictionary (DT, DW).** Places at infinity of the generic P-fibre are the
   pairs (dicritical divisor D of the pencil P, point of P|_D = T). Each
   has an integer A_D = 1 + v_D(dx^dy). For a Keller pair, A_D is nonzero.
   A_D<0 means a pole of Q of order -A_D. A_D>0 means a point of a missing
   curve Z_i with A_D=m_i. The W16 quantities are, in this language: M=Z_{i0},
   e=m_{i0}, f=deg h_{i0}, q=-v_M(x), n=q+e (this is A_M=e), and
   deg_c A(c,0)=N_M=f*deg(P o nu_{j0}), the number of generic-fibre places
   on M. The zero root of the first face contains all N_M M-branches. The
   W16 boundary bound (11) is the identity sum_k ord_u z_k = 0. The retained
   line x=0 is the branch line of the cyclic cover and becomes the missing
   curve of the chart map Pi with ramification q. Genus-drop sites on M are
   the critical values of the boundary polynomial A(c,0) (Sigma_0 aside);
   in Puiseux terms, two curvette parameters c_k(T) collide there.
2. **LOC.** In generic linear coordinates the top forms are P_d=H^a and
   Q_N=H^b. H has a unique linear factor l of multiplicity rho_0>g/2. Every
   polar place of either output lies over l. Every generic-fibre place in
   another direction is a missing-curve place, with m_i>=q_i(g/rho_t-2).
3. **MU.** mu <= min(a,b)*(2 rho_0-g)*(1-X/rho_0), with X>=0 the missing-curve
   weight over l. In particular mu <= min(deg P, deg Q). C2 attains the
   P-side bound.
4. **Constraints neither side derives alone** (the PLAN row's list): LOC and
   MU need the polynomial monic source (the W16/ST side). The excess terms
   of (B), Theorem A, CHAU04-T1 and the drop-site formulas need the finite
   normalizer (the boundary side). Their combination has real force. In the
   calibration shape H=l^3 l', with a=2 or b=2, MU and (B) force a single
   missing curve with N_1=2, and Lemmas S1/CUSP (pi_1 plus (B)) then give a
   contradiction. At gcd>=16 the same system leaves a wide feasible window (Section 7).

## 1. Setting and a naming table

(P,Q) is Keller on C^2=Spec C[x,y], with Jac(P,Q)=kappa in C^*. pi: X->A^2 is
the finite normalizer, and Z=X\C^2 is the disjoint union of the Z_i ~ A1,
with ramification m_i and local degrees d_x (reviewed Theorem A). The
factorization is Z_i -h_i-> Gtilde_j ~ A1 -nu_j-> Gamma_j in S_F, with
f_i=deg h_i and delta^P_j=deg(P o nu_j), delta^Q_j=deg(Q o nu_j). For T
transcendental, C_T={P=T} is smooth, with smooth completion Cbar_T. On it,
omega=dx/P_y=-dy/P_x is a regular, nowhere-zero form on the affine part, and
dQ=-kappa*omega (ST, eq. (3)).

Three meanings of "m" collide across the packets. Here **m_i** is only the
missing-curve ramification. W16's zero-root multiplicity is written
**rho_0^W**, the root multiplicities of the face polynomial h are **rho**,
and the multiplicities of f=h^a are **s=a*rho**. W16's "e" equals m_{i0}.

## 2. Theorem DT: places of the generic fibre

Let x be any polynomial source coordinate for which P is monic in the
complementary coordinate y. For a place gamma of Cbar_T at infinity put
r_gamma=-ord_gamma(x) and A_gamma=ord_gamma(omega)+1.

**Theorem DT.**
(a) r_gamma>=1 for every place at infinity, and sum_gamma r_gamma = deg_y P.
(b) A_gamma is never 0. If A_gamma<0, Q has a pole of order j_gamma=-A_gamma
    at gamma. If A_gamma>0, Q is finite at gamma, and A_gamma is the local
    degree of Q|Cbar_T there. Hence mu = sum_{A<0} j_gamma and
    2g(Cbar_T)-2 = sum_gamma (A_gamma-1).
(c) Missing-curve places. The places with A_gamma>0 are exactly the points of
    Cbar_T (closure in X) lying on Z. At them, A_gamma=m_i and
    r_gamma=q_i:=-v_{Z_i}(x)>=1. Z_i carries N_i=f_i*delta^P_j of them, so
    sum_i N_i q_i + sum_{A<0} r_gamma = deg_y P.
(d) Onset form. Let theta_gamma be the order (in units of 1/x) at which the
    Puiseux expansion y(x;T) of the branch first depends on T. Then
    A_gamma = r_gamma*(theta_gamma-1). If P is monic in y, the branch's
    Puiseux roots y_k satisfy theta_k = -sum_{l!=k} ord_{1/x}(y_k-y_l).

*Proof.* (a) At a finite x the monic equation keeps y finite, so every place
at infinity has x infinite. The degree of x on Cbar_T is deg_y P. (b) By
dQ=-kappa*omega, ord dQ = A_gamma-1. A pole of order j gives ord dQ=-j-1.
A finite value with local degree m gives ord dQ=m-1>=0. ord dQ=-1 is
impossible for the differential of a function, so A_gamma != 0. The two
sums are the degree of Q on Cbar_T and the degree of the canonical divisor.
(c) Let gamma have A>0. Q is finite there, and so is P=T. Then gamma is centred
on a point of X, since X=Spec of the integral closure of C[P,Q] and every
element of that ring is integral over C[P,Q], hence bounded at gamma. That
point is not in C^2, because x is infinite. So it lies on some Z_i.
Conversely, for generic T the line L_T meets each Gamma_j (no line
components, `CHAU07-LINECOMP`) transversally at smooth points. Above such a
point, at a general point of Z_i, X is smooth and pi is locally
(s,w)->(s,w^{m_i}) with Z_i={w=0}, and P is a function of s alone to first
order. So Cbar_T meets Z_i transversally, and Q-Q(p) has order m_i on the
branch: A=m_i by (b). Transversality gives r_gamma=q_i. Each of the delta^P_j
points of L_T on Gamma_j has f_i preimages on Z_i. (d) With x fixed,
d y/dT = 1/P_y, so ord_gamma(1/P_y)=r_gamma*theta_gamma. Moreover
ord_gamma(dx)=-r_gamma-1; this gives the first formula. For monic P,
P_y(x,y_k)=prod_{l!=k}(y_k-y_l). QED.

Part (b) in divisor form is (F3) of `docs/plane-boundary-and-fibers.md`. The
value of (d) is that A is read off the chart: a missing place is a curvette
of v_{Z_i}, y = phi_i(x) + c*x^{-theta_i}+..., with theta_i = 1 + m_i/q_i,
whose free coefficient c is the point of Z_i. A polar place has theta<1.

## 3. Theorem DW: W16 chart quantities

Take the W16 chart of the reviewed admission and degree-coverage packets. In
it M is a selected missing prime with V=C^2 u M smooth, x is the BGV
fibration coordinate, which is generic linear by W16 Theorem 1, and
y=u^n c-T(u), x=u^{-q}, z=u^n c.

**Theorem DW.** In the notation of Section 1:

| W16 quantity | normalizer / boundary quantity |
|---|---|
| M | one missing curve Z_{i0}; D=pi(M)=Gamma_{j0} |
| e (ramification of the DVR) | m_{i0} |
| f (residue degree) | f_{i0}=deg h_{i0} |
| q | q_{i0}=-v_M(x) = r_gamma at every M-place |
| n=q+e | A_M=n-q, the Keller discrepancy identity; theta_M=n/q |
| A(c,0), B(c,0) | P o nu_{j0} o h_{i0}, Q o nu_{j0} o h_{i0} in the coordinate c of M |
| deg_c A(c,0) | N_M = f*delta^P_{j0}, the number of generic P-fibre places on M |
| deg_c A : deg_c B | a:b = d:N (CHAU04-T1 for the normalization degrees) |
| roots of h at level eta, multiplicity rho | first split of the Puiseux tree at infinity; a*rho P-roots and b*rho Q-roots per cluster |
| zero root, multiplicity rho_0^W | the cluster containing all N_M M-branches (ord_u z = n) |
| (11): N_M(n+eta) <= eta*d | sum over all Puiseux roots of ord_u z_k = 0 |
| equality in (10)/(11) | the zero cluster consists of the M-branches only |
| CF/ST oversized root | the cluster that must contain every polar place (LOC) |
| retained line x=0 | branch line of the cyclic cover rho (w^q=x): not in Z, but a missing curve of Pi=F o rho with ramification q, where u=infinity. This is the W16/RL contradiction if u were integral |
| J(A_+,B_+) == q kappa u^{-q-1} mod H^{min(a,b)-1} | the P- and Q-trees keep the proportion a:b per cluster up to weight Delta; the Jacobian first enters where a polar divisor of one output separates |

*Proof of the nontrivial rows.* The chart restricted to u=0 is an
isomorphism onto M (admission (10)), so A(c,0), B(c,0) are pi|M in the
coordinate c. Its degree in c counts the generic-fibre places on M by DT(c).
Each such place is transversal to M, with u a uniformizer, and the chart is
a local isomorphism near M_0. So the M_0-determination of its Puiseux root
is z=c_k(T)u^n+O(u^{n+1}) with c_k(T) a root of A(c,0)=T. Thus ord z=n>-eta,
which puts it in the zero root. By W16 (5), alpha_0=Abar(0,u)=A(0,u) is in C[u]
and A(0,0)-T !=0, so prod_k z_k = +-(alpha_0-T) has u-order 0. The
d-s_0 face roots have order -eta, the N_M M-roots have order n, and the
other s_0-N_M roots have order > -eta. So (d-s_0)eta = N_M n + (sum of the
rest) > N_M n - (s_0-N_M)eta unless the rest is empty. This is
N_M(n+eta)<=eta*d, with equality iff s_0=N_M: W16 (11) and its equality
statement. The ratio row: deg_c A(c,0)=f*delta^P, deg_c B(c,0)=f*delta^Q,
and CHAU04-T1 with gcd(a,b)=1 forces the normalization degrees
(delta^P,delta^Q) = m''(a,b). Retained line: rho^{-1}(X)=Spec C[w,y] is
branched along w=0 (admission (7)-(8)). The chart (c,u) with u=1/w omits
exactly that line, which maps finitely onto F({x=0}). The last row is an
interpretation of W16 (15), not a further theorem. QED.

The (8,12) control realizes the table: q=1, e=2, n=3, f=1, N_M=2=a*rho_0^W,
the equality case, with h=z(z-1)^3 (Section 6).

## 4. Corollary LOC and Theorem MU

Choose generic linear coordinates. Then P and Q are monic in y of their
total degrees d and N, and P_d=H^a, Q_N=H^b with deg H=g=gcd(d,N) (W16 (9);
classical for Jacobian pairs). Write H=prod_t l_t^{rho_t} over distinct
directions, and let s_t=a*rho_t be the multiplicity of l_t in P_d. Every
Puiseux root at infinity has y/x tending to a root of P_d(1,Z), and all r_gamma
roots of one place share that limit. So each place has a direction, and the
places in direction t satisfy sum r_gamma = s_t.

**Per-place bound (from ST).** Apply ST Section 2.3 with q=1, L=0, eta=1
(weight bound: deg P=d). At a place in direction t, inequality (10) of ST
gives ord omega >= r_gamma(d/s_t-2)-1, that is

    A_gamma >= r_gamma*(d/s_t - 2) = r_gamma*(g/rho_t - 2).           (PP)

**Corollary LOC.** (i) A polar place (A<0) needs 2 s_t>d, so all polar places
of the P-fibre lie in the unique direction l_0 with rho_0>g/2. A mate needs
at least one polar place, so l_0 exists. The same holds for the Q-fibres
with the same H, so the P-polar places of Q-fibres lie over the same l_0.
(ii) Every place in a direction t!=0 has A>0. It is a missing-curve place,
and m_i >= ceil(q_i(g/rho_t-2)) for the curve Z_i through it. Each Z_i has
a single direction, namely the centre of v_{Z_i} on the line at infinity.
(iii) For t!=0, sum_{i in dir t} f_i m''_i q_i = rho_t, where
delta^P_i = m''_i a (CHAU04-T1). For t=0, put
X=sum_{i in dir 0} f_i m''_i q_i <= rho_0-1.

*Proof.* (i) By (PP) and DT(b), A_gamma<0 forces d/s_t<2, and at most one
root of H has rho>g/2. (ii) By (PP), A>=0 when 2 s_t<=d. Since A!=0, A>0,
and DT(c) applies. (iii) Combine DT(c) with sum r_gamma = s_t, N_i=f_i delta^P_i
and CHAU04-T1. With gcd(a,b)=1 and ratio a:b, the normalization degrees are
m''(a,b). The polar remainder a(rho_0-X) is at least 1. QED.

**Theorem MU.** mu <= min(a,b)*(2 rho_0-g)*(rho_0-X)/rho_0. In particular
mu <= min(a,b)(2 rho_0-g) <= min(d,N), with the last inequality strict when
H has two directions.

*Proof.* At a polar place, -j_gamma = A_gamma >= r_gamma(d/s_0-2), so
j_gamma <= r_gamma(2-d/s_0). Summing over the polar places, whose r_gamma
total s_0-sum_{i in dir 0} N_i q_i = a(rho_0-X), gives
mu <= a(2-g/rho_0)(rho_0-X). The Q-fibres give the same bound with b. QED.

The bound uses polynomial realizability: the total degree gives the weight
bound, and monicity controls every finite place. The Keller constant makes
A=-j exact. The punctured-plane controls have no analogue: there is no line
at infinity and no top form. The genus-drop budget, (B) and the no-squeeze
theorem cannot produce an upper bound on mu from degrees. MU is the kind of
"inequality from polynomial realizability" that the round asked for. It is
an upper bound that complements the Degree-realizability row's lower bounds.
The per-place and total bounds are checked on C1, C1swap and C2, where C2
attains equality (mu=3=2*5-7). They fail on the non-Keller (8,12) control
(Section 6).

## 5. Genus-drop sites in the chart

In the W16 chart, take c* with d_c A(c*,0)=0 and d_c B(c*,0)!=0, where
(c*,0) is not in Sigma_0. Near (c*,0) the chart is a local isomorphism onto
a neighbourhood in V, and A=psi(B)+u^e*unit with psi'(B(c*,0))=0. The fibre
P=A(c*,0) has the A_{e-1} germ alpha*b^2+u^e=0, with
delta=floor(e/2). This is Theorem 2 of `../drop-sites-target/proof.md` read
in chart coordinates. In the Puiseux dictionary, two M_0-curvette parameters
c_k(T), c_l(T) (roots of A(c,0)=T) collide at T*=A(c*,0). The contact
ord(y_k-y_l) then jumps from n/q, and the generic-fibre onset data are
unchanged. Points c* where A_c and B_c vanish together (K_M in
drop-sites Theorem 3) are cusp or Sigma_0 sites. In (8,12),
A(c,0)=c^2, B(c,0)=-c^3: the only site is the cusp c=0, and the fibre P=0
has genus 1 against generic genus 2 (Singular, irreducible). Drop sites are
therefore special-fibre data. DT, DW, LOC and MU are all generic-fibre data
and do not see them (Section 7).

## 6. Controls (check_dictionary.sage, EXACT-COMPUTATION-SCOPED)

Oracle: the places at infinity of the generic fibre are computed over
F=Q(T) with T transcendental, as Sage MacLane extensions of the valuation
1/x, with ramification e=r_gamma and residue degree f. This does not use the
contact formula of DT(d). The genus is checked two ways: RH on omega
against Singular genus() at T=7/5 and T=-11/3. mu is checked two ways: the
sum of Q-poles against Singular vdim at a random target point. Coordinates
x=s+t, y=t in every case.

| control | P_d(1,Z) | places (e,f,A; Q-order) | checks |
|---|---|---|---|
| C1 Keller automorphism s+(t+s^2)^2, t+s^2 | (Z-1)^4 | (4,1,-1; pole 1) | DT(b), LOC, MU: 1<=4 |
| C1swap (Q-fibres) | (Z-1)^2 | (2,1,-1; pole 1) | LOC, MU: 1<=2 |
| C2 rational exact mate, k=1+s^2t | Z^2(Z-1)^5 | 2x(1,1,2; finite m=2) in Z; (5,1,-3; pole 3) in Z-1 | DT(b), LOC; MU equality 3=2*5-7; mu=3=vdim |
| C3 (8,12), NOT Keller | Z^2(Z-1)^6 | (1,2,2; finite m=2) in Z = the W16 M; (6,1,1; pole 9, ord J=-10) | DW: N_M=2=deg_c A(c,0), q=1, m=e=2, zero root; sum ord_u z=0; MU VIOLATED (9>4) as required |
| C4 Briancon (no mate) | Z^4(Z-1)^6 | (2,2,1), (6,1,1) | (PP) holds; no place with A<0, so no mate is possible |
| C5 P_a, a=2 (ST equality) | Z^2(Z-1)^2 | (1,2,0), (2,1,1) | A=0 place: residue obstruction, no mate |

Where each hypothesis fails:

- (8,12): DT(b)'s "A=-j" needs a constant Jacobian. Its polar place has A=+1
  and a pole of order 9, since ord J=-10. So LOC/MU (and S1 below) fail there,
  at the line dQ=-kappa*omega.
- Briancon: every place has A=1, so omega is a nonzero holomorphic form on a
  genus-1 curve, and the first mate-necessary condition fails (a place with
  A<0). Briancon is therefore not a hostile control for arguments that use
  polar places. It stays hostile for arguments built on drop counts only.
- C2: every generic-fibre datum of a polynomial Keller pair holds, including
  MU with equality. Its mate's polar curve {3k=2} lies in the reducible fibre
  P=0. C2 fails only at polynomiality of Q, and so at the finite normalizer
  and (B). It is outside every Kaliman direction (Section 7.1).
- Punctured-plane controls (C^* x C, u=z^m+w^2+w^3, v=w; not computed here,
  see `../genus-drop-attack/check_genus_drop_budget.sage`): DT(a)-(c) hold
  with the form z^{m-1}dz^dw. LOC/MU are undefined because there are no
  polynomial monic coordinates. Lemmas S1/CUSP fail there exactly at (B)'s
  constant chi(C^2)=1: the control has mu=m=m_1, where the plane forces
  mu-1>=m_1.
- C3 (dimension three): the level sets are surfaces, so DT does not apply.

## 7. Coupling: what neither side derives, and one forbidden combination

**7.1 The generic fibre cannot see polynomiality, except in a Kaliman
direction.** DT, DW's face rows, LOC, MU and ST use only dQ=-kappa*omega
and the regularity of Q on the generic affine fibre. C2 satisfies all of
them with a non-polynomial Q. *Lemma KR.* Suppose every fibre of P is
irreducible and reduced, and Q' in C(x,y) with Jac(P,Q')=kappa is regular
on generic fibres. Then Q'=R+phi(P) with R in C[x,y], Jac(P,R)=kappa and
phi in C(P). *Proof.* Poles on generic fibres are excluded, and the fibres
are irreducible, so Q'=R_0/prod(P-c_i)^{k_i}. Then
Jac(P,R_0)=kappa*prod(P-c_i)^{k_i}. If some k_i>0, Jac(P,R_0) vanishes on the
reduced irreducible fibre P=c_i, so dR_0 restricts to zero there, R_0 equals
a constant r on that fibre, and R_0 = r+(P-c_i)R_1 with
Jac(P,R_1)=kappa*(P-c_i)^{k_i-1}prod_{j!=i}(P-c_j)^{k_j}. Induct on sum k_i.
QED. Hence C2 is hostile only outside Kaliman directions: its reducible
fibre P=0 carries the pole. Any C2-type hostile control in a Kaliman
direction would be a polynomial Keller pair.

**7.2 Lemma CUSP (boundary side; CONDITIONAL on Lin-Zaidenberg).** S_F is
never an irreducible curve homeomorphic to C. *Proof.* Suppose it is.
Lin-Zaidenberg puts S_F={x^a=y^b}, gcd(a,b)=1, in target coordinates. The
weighted C^* action shows that a small ball around the origin, minus S_F,
includes into C^2\S_F as a homotopy equivalence. The cover
X\pi^{-1}(S_F) = C^2\F^{-1}(S_F) -> C^2\S_F is finite etale and connected.
So its monodromy is transitive, and the local monodromy at the origin y_0 is
the same group. X is normal, so pi^{-1}(y_0) is one point x_0 with
d_{x_0}=mu. Here x_0 is not in C^2, where d=1, so x_0 lies on some Z_i.
The Z_i are disjoint (Theorem A) and each maps onto S_F, so s=1. Then (B)
gives mu-1 = m_1 + sum_x(d_x-m_1) >= m_1 + (mu-m_1) = mu. Contradiction.
QED. The smooth case a=1 is Orevkov's cyclic-cover step; it needs neither
Chau nor Abhyankar-Moh. The punctured-plane control escapes exactly at the
-1 of (B). This overlaps the running pi_1 row, and the coordinator should
route it there.

**7.3 Lemma S1 (coupled).** Suppose s=1 and, for some target linear
coordinate P, N_1=f_1*deg(P o nu_1)<=2. Then there is no Keller pair.
*Proof.* DT(b),(c) give RH on the generic P-fibre:
2g_C-2 = N_1(m_1-1) - mu - n with n>=1, so mu <= N_1(m_1-1)+1. (B) gives
mu >= 1+m_1. N_1=1 is impossible outright. If N_1=2, then mu<=2m_1-1, so no
point of S_F has two Z_1-preimages (each has d>=m_1). Hence pi|Z_1 is
injective, S_F is homeomorphic to C, and CUSP applies. QED.

**7.4 Proposition CAL (a forbidden combination; calibration).** Suppose
that in generic linear coordinates H=l_0^3 l_1 (g=4), with a=2 or b=2 (by
symmetry, say a=2). Then there is no noninvertible Keller pair. *Proof.*
LOC(iii) at l_1 gives exactly one missing curve Z_1 there, with
f=m''=q=1, so N_1=2. (PP) gives m_1>=2, and (B) then gives mu>=3. MU gives
mu <= 4(1-X/3), so X>=1 would force mu<=2. Hence X=0: no missing curve
lies over l_0, so s=1 with N_1=2, and S1 applies. Orevkov's mu!=2,3 is not
needed.
Contradiction. QED. This needs the chart side (LOC, MU, (PP)) and the
boundary side ((B), Theorem A, CHAU04-T1, CUSP) together. Neither side
excludes the shape alone: the boundary side sees neither directions nor
top forms, and the chart side sees neither excess nor pi_1. gcd 4 is
already classically excluded, so CAL is only a calibration of force.

**Infinite-class version (CONDITIONAL on LZ; NOVELTY-UNRESOLVED).** The
proof of CAL without MU gives the following. If a=2 (or b=2), H
has a simple root l_1, and every missing curve is centred over l_1, then
there is no noninvertible Keller pair (LOC(iii) with rho_1=1 gives s=1 and
N_1=2; then S1). The last hypothesis is boundary data that no degree
condition supplies.

**7.5 Where the combination stops.** Take the same shape at gcd>=16 with
X>=1 (some missing curve over l_0), for example g=16, a=2, rho=(15,1). Then
m_1>=14, one l_0-curve with N=2 and m_2>=1, and 16<=mu<=26 all satisfy
(PP), MU, (B), RH on both fibres, and CHAU04-T1. With s>=2, CUSP and S1 no
longer apply, because S_F is reducible and the local and global monodromy
differ. So the first gap is precise: a restriction on
pi_1(C^2\S_F) -> S_mu for reducible S_F, which is the pi_1 row, or a
bound on the l_0-curves (X) from the chart side. Every input used here has
been counted except pi_1 and the W16 congruence (15) at the second face.

## 8. Non-claims and next checkpoint

- No universal A1 integrality, no Kaliman-direction genus-drop exclusion,
  and no new infinite class beyond the conditional 7.4 statement. That
  statement needs an independent review and an LZ quote-check before any
  use.
- LOC/MU/S1/CUSP may be classical. A literature check (Sonnet) should
  search Abhyankar-Moh, Orevkov, Chau and GGV for "polar places in one
  direction", "mu<=min(deg)" and "irreducible contractible A_f".
- Next checkpoint (Opus, if funded): the X>=1 branch of 7.5. Either derive a
  chart-side bound on the missing curves over l_0 from the second W16 face
  and (15), or hand the reducible-S_F monodromy problem to the pi_1 row with
  the exact data (N_i, q_i, m_i, directions) that this dictionary supplies.
- Review targets, in order: Lemma CUSP and S1, which are the shortest and
  most decisive; then LOC/MU (per-place use of ST (10)); then DW's rows.
