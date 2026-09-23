# Row-8c admission, Step E, Lemma Z: the c7 shape (xU^2,yU^3) never passes S2+S3

| Card | |
|---|---|
| Claim | Theorem NG: for P=xU^2, Q=yU^3 with U ANY polynomial (not just U=1+ch) with v_E7(U)=0 (required by (K)), the exact identity J = U^4*(U+DU) holds, D=2x d/dx+3y d/dy. Hence at any free point p of E7 where S2 holds (sigma=U\|E=0 at p), v_M(J) = 4*v_M(U) + v_M(U+DU) >= 4, since U,DU are both regular at E7 (no pole) so v_M(U+DU)>=0. So S3 (v_M(J)=0) is IMPOSSIBLE whenever S2 holds, for EVERY U in this shape, at EVERY degree. |
| Status | Theorem NG: AUTHOR-PROOF (the identity is verified symbolically for an arbitrary sympy Function U(x,y); the regularity of DU follows from D acting diagonally on the weighted grading, checked exactly). c7's own v_M(J)=4 and the layer-1/box instances: EXACT-COMPUTATION-SCOPED (jet_search*.py, two independent oracles). |
| Base commit | origin/main 21e466b8 (task base = checkout HEAD, no other commits in this session). Scripts: identity_check.py, jet_search.py, jet_search3.py, jet_search4.py. |
| Cell | FA row 8c, admission adapter, mechanism (a) Step E, Lemma Z (bn2-adm-a-step-e-global-etale/proof.md s.4) |
| Mechanism | Algebraic factorization of the Jacobian of any (xU^2,yU^3) pair, plus the fact that the Euler-type operator D=2x d/dx+3y d/dy preserves the (2,3)-weighted grading termwise, so it cannot turn a pole-free function into one with a pole. |
| Depends on | bn2-adm-a-step-e-global-etale/proof.md (c7's construction, S1-S5 skeleton, Lemma N); check_e7.py's vA/chart machinery (reused, not modified) |
| Controls | c0=(x,y): S1,S5 pass, S2 fails (sigma=z*y/x=1, no zero on E7). c3 (bn1, B=x^3y^2): S1 fails (quoted v_E(J)=-3, k_E=4; not recomputed here). c7 (U=1-4h): S3 fails at line "v_M(J)=4" (this file, both routes agree); S4 fails (F(M) cuspidal). Every OTHER U of the SAME shape also fails S3, by Theorem NG -- this generalizes c7's individual failure to the whole shape. |
| Consumer | Lemma Z's first decisive test (bn2 s.4): NOT closed. Theorem NG shows the natural place to look (perturbing c7's own U) is empty; a genuine S1-S3 witness, if one exists, must use (P,Q) NOT of the form (xU^2,yU^3). |
| First gap | Does ANY polynomial Keller pair (P,Q) satisfying (K) -- of ANY shape, not just xU^2,yU^3 -- pass S1,S2,S3 simultaneously? Theorem NG rules out the entire square/cube-power shape; the next natural family is P,Q with independent weighted-leading terms not tied by a common factor U (e.g. two different local factorizations at M), which needs a fresh ansatz and is not attempted here. |

## 1. Why the c7 shape was the natural place to search

bn2 s.4 names the first decisive test as: starting from c7 = (xU^2,yU^3), U=1-4h,
h=x(y^2-x^3)^2, add terms of E7-value >=1 to U (i.e. terms that vanish generically
on E7, so they cannot break v_E(P)=-2, v_E(Q)=-3, hence cannot break S1's leading
data) that "kill the U^4 factor of J at M". The U^4 factor is visible directly in
c7's own Jacobian, `J = U^4(1+15ch)` (bn2 s.3). The obvious question is whether a
richer U removes that factor's contribution to v_M(J) once S2's zero is imposed.

## 2. The exact identity (Theorem NG)

For P=xU^2, Q=yU^3 with U an arbitrary (smooth, in particular polynomial)
function of x,y:
```
dP/dx = U^2+2xU U_x,   dP/dy = 2xU U_y
dQ/dx = 3yU^2 U_x,     dQ/dy = U^3+3yU^2 U_y
J = dP/dx dQ/dy - dP/dy dQ/dx
  = U^5 + 2xU^4 U_x + 3yU^4 U_y   (the mixed 6xyU^3 U_x U_y terms cancel)
  = U^4 (U + 2xU_x + 3yU_y) = U^4 (U + DU),  D := 2x d/dx + 3y d/dy.
```
`identity_check.py` verifies `J - U^4*(U+DU) == 0` symbolically for `U =
sp.Function('U')(x,y)` (no assumption on U's form at all): confirmed `True`,
residual `0`.

This is NOT special to U=1+ch; it holds for the shape (xU^2,yU^3) alone.

## 3. U and DU are both regular at E7 whenever U is (regularity lemma)

Write U = sum_d f_d, f_d weighted-homogeneous of (2,3)-degree d (f_0 = the
constant term). Route A's valuation is `v_E(f) = min_d (-d + 7 r_d)`, r_d =
Taylor order of f_d(L) at L=1. D acts diagonally on this decomposition:
`D f_d = d * f_d` (Euler identity for weighted-homogeneous forms), so `DU =
sum_{d>0} d*f_d`, i.e. DU has exactly the SAME graded pieces as U (each merely
rescaled by the nonzero constant d), only the d=0 (constant) piece is dropped.
Hence every graded piece of DU has the identical r_d as the corresponding piece
of U, so `v_E(DU) = min_{d>0}(-d+7r_d) >= v_E(U)` (dropping only the d=0 term,
which already contributes r_0>=0, i.e. value >=0, to the min for U). If
v_E(U)=0 (required by (K): v_E(P)=v_E(x)+2v_E(U)=-2+2v_E(U)=-2), then every
graded piece already has -d+7r_d>=0, so v_E(DU)>=0 too, and v_E(U+DU)>=0.
Consequently v_M(U+DU) >= 0 AT EVERY point M over E7, including any free point
p (a valuation that is >=0 along the whole divisor cannot be negative at a
single point of it).

## 4. The no-go

Combining ss.2-3: if S2 holds at p (sigma(p)=U(p)=0, i.e. v_M(U)>=1, for ANY
order of vanishing, not just simple), then
```
v_M(J) = v_M(U^4) + v_M(U+DU) = 4*v_M(U) + v_M(U+DU) >= 4*1 + 0 = 4 > 0.
```
So S3 (v_M(J)=0) is IMPOSSIBLE. This holds for every polynomial U with
v_E(U)=0, at every weighted degree -- there is no bounded box to exhaust; the
whole unbounded family is excluded by one algebraic argument.

## 5. Numerical cross-checks (two independent oracles, jet_search*.py)

- `jet_search.py` reproduces c0 (S2 fails, sigma=1 identically nonzero on E7)
  and quotes c3's S1 failure from bn1; recomputes c7's v_M(J) by (route 1)
  direct substitution s=1/2+z*mu and z-order, and (route 2) the algebraic
  formula 4*v_M(U)+v_M(U+DU): both give 4, matching the file's stated value.
- Search for a valid "E-value>=1" correction: scanning g=x^b*(y^2-x^3)^a for
  a<=5,b<=9 (`find_g.py`) shows the FIRST monomial with v_E(g)>=1 is g1=
  y^2-x^3 itself (weighted degree 6, v_E=1); naive monomials x^b(y^2-x^3)^a of
  intermediate weighted degree (e.g. d=16 with a=2,b=2) instead have a POLE
  (v_E=-2), so are not admissible corrections at all -- this is itself part of
  the "first E-value layer" jet data (unknown/equation count below).
- `jet_search3.py`: U = 1 + c*h + t*g1 (2 unknowns c,t). S2 is 1 equation
  U\|E(s0)=0 in 3 unknowns (c,t,s0); its solution set is 2-dimensional. Crucially
  U\|E = c*s^2+1 has NO t-dependence (g1 vanishes identically on E7, as its
  v_E=1 forces), so t is unconstrained by S1/S2 and free to vary at fixed
  (c,s0). `jet_search4.py` computes, at (c,s0)=(-4,1/2) (the c7 point), the
  z^1-coefficient of U near p as a function of (t,mu): `-4*mu - t/2`. This is
  linear and non-vanishing in mu for every t (no t kills the mu-slope), so
  v_M(U)=1 for every t: t cannot even raise the order of U's zero at p, let
  alone help S3. Direct evaluation at t in {0, 1/7, -3/2} gives v_M(U)=1,
  v_M(U+DU)=0, v_M(J)=4 on both routes every time, confirming Theorem NG
  numerically at the first live box layer.

## 6. What this retires and the first gap

Retired: "(K) + S1 + S2, with (P,Q) of the shape (xU^2,yU^3) => S3 can hold
for a suitable choice of U". This is FALSE for every such U, at every degree
(Theorem NG). It sharpens c7's individual S3 failure (bn2 s.3) to the whole
family c7 was drawn from, so no bounded (or unbounded) perturbation of c7's
own U-ansatz can ever supply Lemma Z's S1-S3 witness or its refutation.

First gap (unchanged in substance, sharpened in scope): Lemma Z's decisive
test needs a Keller pair NOT of the square/cube shape (xU^2,yU^3) to test
whether S1+S2+S3 can co-occur; only such a witness could either refute Lemma
Z (if its E fails Lemma C) or start to confirm it. This file supplies no such
pair; it only proves that the most natural, structurally motivated family
(the one bn2 itself proposed) is empty by an exact algebraic identity, not a
finite search limit.

## 7. Reproduction

`cd research/coord-20260922/bn3-adm-e7-lemma-z-jet-search && timeout 120
python3 identity_check.py && timeout 120 python3 jet_search.py && timeout 120
python3 find_g.py && timeout 120 python3 jet_search3.py && timeout 120 python3
jet_search4.py`. Each run is well under the 120s budget (a few seconds each).
