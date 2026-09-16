# R11-12: consolidated constraint sheet

2026-09-16. Claude Fable 5.1, lane `worker/r11-gordian-knot-universal-20260916-fable`.
Every line is proved in the cited file of this lane at AUTHOR PROOF scope, with
an exact checker. **No line below proves H9, H10, B16 or JC2.** This sheet
exists so that a successor never re-derives any of it.

## Standing normalisation

`P,Q in C[x,y]`, `J(P,Q)=kappa in C^*`; `m,n>=1` coprime (any such pair; the
H6/GGV weights are one choice); target translated by a generic `(a,b)` so that
`Z=Phi^{-1}(a,b)` has `mu=[C(x,y):C(P,Q)]` points, `(a,b) notin S_Phi`, `(a,b)`
off `Phi({y=0})` and `Phi({x=0})`. `R=(Q-b)^m/(P-a)^n`; `Y -> P^2` resolves both
`R` and `Phi`; `d_E=deg(Rt|_E)` for a dicritical `E`; `kap(E)=ord_E(dx ^ dy)`.

## A. Global frame and rigidity  (`01`, `02`)

```
partial_P=-J(Q,-)/kappa, partial_Q=J(P,-)/kappa: free commuting frame, dual to (dP,dQ)
V = mP partial_P + nQ partial_Q = B partial_x - A partial_y
V(P)=mP, V(Q)=nQ, [V,partial_P]=-m partial_P, [V,partial_Q]=-n partial_Q, div V=m+n
Zero(V)=Phi^{-1}(0,0), finite; each zero nondegenerate, V EXACTLY linear there,
   spectrum (m,n); so V is semisimple with weights in S(m,n) subset Z_{>=0}
V(f)=lambda f, f!=0  =>  lambda in S(m,n) and f in C[P,Q]        (Darboux rigidity)
C[x,y]^{V-lf} = C[P,Q];  V locally finite <=> C^* action <=> the four identities
f = sum_lambda f_lambda with f_lambda in C[P,Q] honest polynomials, deg f_lambda <= w lambda
```

## B. Boundary identities  (`03`, `04`, `05`, `07`, `08`)

```
for a dicritical E: ord_E(P)=-m D_E, ord_E(Q)=-n D_E, D_E in Z, and D_E>=0
for zeta in Z: ord(P)=m, ord(Q)=n, d=1, kap=m+n-1
mu = sum_{E at infinity dicritical} D_E d_E
d_f + sum_{zeta} ord_{E_zeta}(f) + sum_{E at infinity} ord_E(f) d_E = 0   (any f)
d_y + sum_E ord_E(y) d_E = 0,  d_y = max(m deg_x Q(x,0), n deg_x P(x,0)) >= m
automorphism <=> min(ord_E P, ord_E Q) < 0 for every boundary E <=> kap(E)<0 for every E
Phi not proper => some boundary divisor maps ONTO a curve (purity, no Jelonek citation)
Phi injective on each basin B_zeta; C^2 \ G is Lebesgue-null; G=C^2 <=> mu=1
```

## C. The unified source row  (`07`)

In the radial chart `x=A(t)+z t^R`, `y=t^{-H}`, `u=1/t`, with
`P=sum p_i(z)u^i`, `Q=sum q_j(z)u^j` and
`W_nu := sum_{i+j=nu} ( j p_i' q_j - i p_i q_j' )`:
```
x_z y_u - x_u y_z = H u^{H-R-1},   kap(E)=H-R-1
J(P,Q)=kappa   <=>   W_nu = kappa H delta_{nu, kap(E)+1}   for all nu
  one sourced row, all others homogeneous; its position is kap(E)+1
contact: kap(E)=-((m+n)D+1), sourced row = LEADING row, reproduces D(n h'k-m h k')=-H kappa
escape : kap(E)>=0,          sourced row sits kap(E) rows ABOVE the leading row
the escape row system alone is LOCALLY SOLVABLE at every order (hostile control)
```

## D. Contact side  (`03`, `04`, `05`, `11`)

```
h,k coprime and both SQUAREFREE; deg h=mE, deg k=nE
phi=k^m/h^n Belyi of degree mnE, passport (m^{nE}; n^{mE}; ((m+n)E-1),1^{EK+1}), K=mn-m-n
contact condition  <=>  deg(k^m - c_infty h^n)=EK+1  <=>  Mason-Stothers EQUALITY
   i.e. the angular pair is a Davenport-Zannier extremal pair
this is EXACTLY the d=0 (ell=m-1) stratum of R9-05 note 22: the H9 and H10
   equality-order obstructions are the same object
such pairs EXIST: witnesses at (m,n,E) = (2,3,1),(2,5,1),(3,4,1),(2,7,1),(2,3,2)
   and (3,5,1) with coefficients in Q(3^{1/3})
kap(E) = -((m+n)D_E+1), the most negative possible
BOX (GGV standardisation, T=(U,V)):
   1 <= H <= mnU - max(m deg_x Q(x,0), n deg_x P(x,0)) <= mnU - m
   R <= R* = deg A <= mnV,      1 <= D = (R-H)/(m+n) <= (mnV-1)/(m+n)
   sum_{ord_E(y)>0} ord_E(y) d_E = mnU - max(m deg_x Q(x,0), n deg_x P(x,0))
   if that difference is 0 there is NO contact in the coordinate y
   a contact forces the leading x-coefficient of P or Q to vanish at y=0
```

## E. Escape side  (`05`, `08`, `09`)

```
escape divisor := ord_E(P)>=0 and ord_E(Q)>=0; carries Diff(P,Q) and S_Phi
kap(E) = ord_E(F_Gamma(P,Q)) - 1 = H-R-1 >= 0
sum_{E -> Gamma} ord_E(F_Gamma(P,Q)) deg(Phi|_E) = lambda_Gamma  (sheets lost over Gamma)
1 <= H-R <= mu-1,   0 <= kap(E) <= mu-2,   deg(Phi|_E) <= mu-1
deg(pi|_Gamma) = w_max(F_Gamma) for the weight (m,n)   (weighted-degree lemma)
NO monomial escape valuation exists (in any translated coordinates)
first Newton step: r'|j, d_{r'k}=d_0+h'k, sum_k c_k (a_*^{h'})^k = 0
the monomial exclusion does NOT propagate up the key-polynomial tower
SOME escape divisor is DEEP: e_E = kap(E)+1 = H-R >= 2 and W_1 == 0 there,
   because B_fin>0 on the generic P-fibre and an e_E=1 divisor contributes NO
   ramification (W_1 = kappa H is a nonzero constant)            (`15` Thm 3.1)
mu >= 2 always; mu >= 3 whenever a sheet survives over the corresponding
   component of S_Phi                                            (`15` Cor 3.2)
```

## F. B16, `m0=0` sector  (`10`)

```
ell and v are DEFINED from u and cpoly; only u (=A) and cpoly (=q) are unknowns
P2 and P3 of the cover system are IDENTITIES; the cover adds nothing
the sector is the single plane equation
   3(ell^2-1-4y) = 8 u (u-1+y u_y),  ell = y^3 cpoly^2/2 - 2u + 1
its top coefficient is exactly theta^2 = d/3 (automatic); lc(ell) is forced
effective count: 4d-2 equations vs 3d-5 free coefficients, overdetermined by d+3
triangular elimination: pivots pi_k = -(1/b)[6+lambda(32d-8k-24)], nonzero for
   every d>=2, both branches, every admissible k (they vanish only at
   k=4d+-2 sqrt(3d) > 2d-1); so u is eliminated entirely and the sector becomes
   2d+1 explicit equations in the d-2 free coefficients of q ALONE
leading marks satisfy 2 lc(U) = -lc(N) + lc(Cbar)^2/128 identically in d, both branches
kappa form: kappa=(z^2-1)Cbar/8, Q=kappa^2, Psi=(z^2-1)Q^2+4Q-4,
   (z^2-1)Psi = [(z^2-1)Q+2]^2-(2z)^2,  W(A,B)=2[zG'-(1+G)], deg 4d-2, never zero
```

## E2. The escape normal form and the Euler criterion  (`17`, `18`)

```
straightening: a chart change z -> w + sum_{i>=1} u^i nu_i(w), fixing u and E,
   kills p_i = q_i = 0 for 1 <= i <= e-1, using W_i = 0 there   (`17` Lem 1.1)
normal form:  P = p_0 + u^e p_e + O(u^{e+1}),  Q = q_0 + u^e q_e + O(u^{e+1}),
   and the WHOLE Keller condition is   p_0' q_e - p_e q_0' = kappa H / e in C^*
   equivalently  q_e d p_0 - p_e d q_0 = (kappa H/e) dz  on E     (`17` Thm 2.1)
=> BOTH boundary regimes are constant-Wronskian conditions:
   contact: bracket of the two leading ANGULAR forms of P and Q;
   escape : bracket of the TANGENT to Gamma and the first normal JET
escape weight  Sigma := sum_{escape E} e_E d_E
chi(generic leaf of Q^m/P^n) = -Sigma <= 0, zero iff automorphism   (`18` Thm 1.1)
=> JC2 <=> the generic fibre of Q^m/P^n has Euler characteristic ZERO
mu = 1 + 2 Sigma - C,   C := sum_{atypical c} (chi(X_c) - chi_gen)  (`18` (4))
   the SIGN of C is not determined in this lane; it is the open handle
Sigma = sum_Gamma w_Gamma lambda_Gamma (degree-weighted sheet loss)  (`18` 2c.1)
=> with m=n=1:  chi(generic level set of Q/P) = - sum_Gamma (deg Gamma) lambda_Gamma
=> JC2 <=> the generic level set of Q/P has Euler characteristic ZERO  (`18` 2c.2)
mu = 1 + sum_Gamma [ lambda_Gamma chi(Gamma) + D_Gamma ],  D_Gamma >= 0 (`18` 2b.1)
   chi(Gamma) <= 1, equality iff Gamma is the injective image of A^1
EVERY member of the pencil {Q-cP=0} is SMOOTH (a singular point kills J) (`18` 2d.1)
for EVERY c, f_c = Q - cP is a polynomial SUBMERSION C^2 -> C: grad f_c never
   vanishes, and EVERY fibre {f_c=t} is smooth                      (`18` 2e.1)
chi(C_c) = mu - Sigma, and for irreducible C_c:  Sigma = mu + 2g + r - 2
=> JC2 <=> mu + 2g + r = 2 <=> C_c is isomorphic to A^1 and mu=1   (`18` 2d.2)
   (by Abhyankar-Moh-Suzuki this says Q-cP is a VARIABLE for generic c)
```

## H2. The pencil form  (`19`)

```
Keller  <=>  every nonzero alpha P + beta Q is a polynomial SUBMERSION C^2 -> C
        <=>  the Jacobian matrix is invertible at every point        (`19` Thm 1.1)
if ANY member of the pencil (P, or Q - cP for some c) is a VARIABLE of C[x,y],
   then (P,Q) is an automorphism                                      (`19` Thm 2.1)
   proof: in coordinates (u,v) with u = Q - c_1 P a variable, J_{u,v}(P,Q) = -P_v,
   so P_v is a nonzero constant, P = a v + phi(u), and (u,P) is triangular
quoting Abhyankar-Moh-Suzuki:
   JC2 (for a pair)  <=>  some member C_c = {Q - cP = 0} is isomorphic to A^1
                                                                      (`19` Cor 2.3)
so a counterexample has 2g + r >= 2 for EVERY member, and Sigma >= mu (`19` Cor 2.4)
```

## H3. The missing-line criterion  (`21`)

```
if ONE affine line L through a point a of W satisfies L cap S_Phi = empty,
   then mu = 1 and the pair is an automorphism                    (`21` Thm 1.1)
   proof: Phi is proper over L and etale, so Phi^{-1}(L) -> L ~= C is a trivial
   covering; each sheet is a smooth A^1, hence by AMS a coordinate line; the
   others are parallel lines; so Q - cP = gamma prod (X - a_i), whose gradient
   vanishes wherever the derivative of that one-variable product does, unless
   mu = 1. The submersion property of `18` Thm 2e.1 is used twice.
JC2 (for a pair)  <=>  psi_a(S_Phi) != P^1 for some a in W       (`21` Cor 2.1)
counterexample => from EVERY a in W, EVERY direction meets S_Phi inside C^2
CONTROL: the parabola {q=p^2+1} is met by every affine line, so the hypothesis
   is not automatic for an arbitrary curve; it must use that S_Phi comes from a
   KELLER map. A line misses Gammabar off L_infinity iff Gammabar has ONE place
   at infinity whose tangent there is an AFFINE line.
```

## G. Refuted, with the reason  (`02`, `04`, `07`, `08`, `09`, `10`)

```
R-2 derived objects are not unknowns (this lane's own error, twice; `10` sec 6)
R-1 the three LEADING marks are not implied by degree/parity/endpoints (`10` sec 6)
R0  peeling the polynomial centre is NOT a descent (`09` Cor 2.3 corrected)
R1  the R10-07 `015` formal-correction TERMINATION route is dead (`02` Thm 5.1)
R2  angular/passport exclusion is dead: explicit DZ witnesses exist (`04` sec 3)
R3  a purely local exclusion on the escape side is dead (`07` Prop 4.1)
R3a the escape-side divisorial budget is CONSISTENT (`08` sec 4)
R4  existence of a positive contact is not by itself contradictory (`03` Rmk 2.3)
R5  the contact CONDITION is automatic at every D>=1 dicritical, so it selects
    nothing; the whole content of the H9 terminal state is the mark H>=1 (`13`)
R6  Delta_y = 0 is FALSE: the GGV starting-weight mark makes the y-free row
    short (deg_x P(x,0) <= W/rho << mU), so H cannot be excluded that way (`14`)
```

## H. What is still open

Unrestricted JC2; H9; H10; B16 and every one of its strata; whether the `m0=0`
source fibre is empty or nonempty. The named executable continuations are
(ROUTE G, primary), (ESC), (ESC-DESC), (MU<=2), (H-WINDOW), (BUDGET),
(WEIGHT-EXPANSION), (H10) and (B16 `m0=0`), in
`06-terminal-status-and-handoff.md` section 5 and `14` section 7.
