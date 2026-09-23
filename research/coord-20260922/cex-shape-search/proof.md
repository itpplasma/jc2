# cex-shape-search: Laurent S-cascade at the first open chart cell (88,132)

CARD
- CLAIM (Lemma S, AUTHOR-PROOF). If deg P=rg with top form M^r, M=x^al y^be (gcd(al,be)=1), then P has
  a Keller mate Q (deg Q=sg, s not in rZ_{>=0}) iff there are c_t with c_s=1 such that
  T=sum_t c_t S^t, S=M(1+W)^(1/r), has zero coefficient on every monomial x^i y^j with min(i,j)<0 and
  i+j>2-deg P; then Q=nonneg part of T and [P,Q]=-r(al-be)[x^(1-r al)y^(1-r be)]T. Q is eliminated.
- TARGET (retargeted by coordinator): exact common TD/T chart d=22, G=44, (88,132), corner (11,33);
  x=u, y=f; M=xy^3, r=22, s=33; chart envelope supp P in {a<=22, b<=44+a}; GGV16 Cor 1.6 kills the
  slope-one face; y->y+lam kills x^22y^65. 1264 unknowns + 52 c_t; 219 layers (lines b-a=44-L).
- RESULT (EXACT-COMPUTATION-SCOPED, GF(1000003), partial): layers 0..6 solved exhaustively (table s.4).
  No obstruction; no residual (non-eliminable) equation yet; the variety at layer L is a disjoint
  union of open subsets of affine spaces. Layer 6: 11 components, dims 107..112 of 140.
  J lives at layer 110 of 218; a consistent truncation is NOT a counterexample.
- CONTROLS: automorphism shapes (4,2),(6,3),(8,4),(3,1) consistent with J!=0 and engine J = sympy
  Jacobian on explicit pairs (4/4 PASS); (5,2),(6,4),(6,9)x2 J-empty; P=F^2 at cell88 passes layers
  0..12 with J=0; a perturbed P fails at layer 2. (8,12),(10,15) mixed controls STALL (residual GB).
- NON-CLAIMS: no exclusion of (88,132); no counterexample; (36,54) not run (retargeted; D10 excludes it).
- BASE 9a1d5c93 (HEAD at start); files: lcascade.py solver.py solver2.py tree.py chunk.py target.py
  controls.py oracle.py singular_io.py run_bg.sh; logs/ ck/ (branch recipes, replayable).

## 1. Lemma S (the leading-form cascade without Q)
Setting: P in K[x,y], char 0 (computations mod p only as a hint), deg P=rg, P_top=M^r, M=x^al y^be,
gcd(al,be)=1, al!=be. Let W=(P-M^r)/M^r. Its support lies in a strictly convex cone on which the
(1,1)-degree is negative, so (1+W)^(t/r)=sum_n binom(t/r,n)W^n is a well-defined formal series in the
ring R of (1,1)-graded sums of Laurent polynomials (components of degree D finite, D bounded above).
S:=M(1+W)^(1/r), S^r=P.
(i) Centralizer. For a Laurent monomial m, [M^r,m]=0 iff m=M^t, t in Z (the bracket of x^a y^b with
x^c y^d is (ad-bc)x^(a+c-1)y^(b+d-1), distinct monomials do not collide, gcd(al,be)=1).
(ii) Let [P,Q]=kappa in K. Descending induction on the top degree D of R_k:=Q-sum_{t>t_k} c_t S^t:
if D>2-rg the top component of [P,R_k] has degree rg+D-2>0, so [M^r,(R_k)_D]=0, so (R_k)_D=c M^t with
tg=D. Hence Q=sum_{t: tg>2-rg} c_t S^t + E, deg E<=2-rg; normalise c_s=1, drop c_t S^t=c_t P^(t/r) for
t in rZ_{>=0} (they are in K[P]).
(iii) So T:=sum c_t S^t has, in degrees > 2-rg, exactly Q's components: nonnegative exponents in
degree >=0 and zero in degrees 2-rg<D<0. Conversely, if T has no negative-exponent monomial of
degree >2-rg, put Q:=T_{>=0} (a polynomial); then [P,Q]=-[P,T_{<=2-rg}] has degree <=0 and is a
polynomial, hence a constant, equal to -[M^r,T_{2-rg}] at x^0y^0, i.e. -r(al-be)[x^(1-r al)y^(1-r be)]T.
(iv) The constraints are statements about single monomial coefficients of T, so any grading whose
negative cone contains supp W may be used to ORDER the computation (the series agree coefficientwise).
Remark: for M=x^k y^k (al=be) the constant vanishes identically; for mixed M (al,be>0) any Keller
pair is a counterexample, since a coordinate's top form is a power of a linear form.
Dimension-two content: (i) and the Jacobian-degree count in (ii) are plane statements; the 3D control
of docs/control-normalization.md has no two-variable bracket, fails at (i).

## 2. Normal form of the cell (88,132)
From C_20260923_ROW8C_D22_STANDARD_CORNER_FILTER / ..._COMMON_CHART_D22_FIRST_CELL (IPWS): in x=u,
y=f, P_top=x^22y^66, Q_top=x^33y^99 (square/cube lemma), deg_x P=22, deg_x Q=33, and the E1 transfer
P=sum b_j(f)L^j, L=f^3u+f^-2 beta, deg beta<=4, t_22<=0, t_j<=2 gives f-exponent <= t_j+2j+k<=44+k on
u^k: supp P in the envelope {0<=a<=22, 0<=b<=44+a} (a=u-, b=f-exponent). GGV16 Cor 1.6 (no Newton edge
of slope 1 for any Keller pair; quoted in research/r21-ggv-lowerside/00-restrictions.md R1) makes the
supporting line b-a=44 meet N(P) only in (22,66). y->y+lambda preserves the envelope and the top, and
kills x^22y^65. Search space (superset of the chart cell): 1264 coefficients p_(a,b) and c_t,
t in [-21,32]\{0,22}. Ordering grading rho=(-1,1): line L of P is b-a=44-L, L=1..66; T line 66-L.
Constraint monomials of T reach line -152, so layers L=0..218; the J monomial x^-21y^-65 is at L=110.
A variable of line j enters T first at layer j, linearly, on a monomial with nonnegative exponents
(x^(11+a)y^(33+b)); c_t enters at layer 2(33-t). So layer L constrains only lines <L (triangular).

## 3. Engine and controls
lcascade.py: components of (1+W)^alpha by rho-deficiency via k G_k=sum_j (alpha j-(k-j)) W_j G_(k-j)
(Euler operator), truncated at (1,1)-degree >= 2-deg P (monotone, exact). solver2.py: exact rules
(c v^k=0 -> v=0; c v+R -> v=-R/c; square-free part; drop factors known nonzero); a product of >=2
factors splits the branch DISJOINTLY (child i: g_i=0, g_1..g_(i-1)!=0). A branch with no residual
equation is a nonempty open subset of affine space (product of nonzero inequations), dim = #free
variables. chunk.py replays a branch from its recipe (equations + inequations), one branch per
<120 s job; ck/cell88_L*.jsonl are the checkpoints.
Controls (tree.py, logs/tree_*.jsonl; oracle.py):
| shape (deg P,deg Q), M | expected | engine verdict |
| (3,1) x, P=y+x^3 | Keller exists | J!=0 locus nonempty, dim 3 |
| (4,2) x, P=x+(y+x^2)^2 | Keller exists | nonempty (1 of 2 branches), dim 5 |
| (6,3) x | Keller exists | nonempty (1 of 6) |
| (8,4) x | Keller exists | nonempty (2 of 13) |
| (5,2) x ; (6,4) x | none (JvdK: no divisibility) | J-empty (all branches) |
| (6,9) xy^2 ; (6,9) x^2y | none (Moh <=100) | J-empty, 13 layers, 0.1 s |
| (8,12) xy^3 ; (10,15) x^2y^3 | none | STALL at layers 19 / 15 (nonlinear residual; Singular std/facstd time out) |
Behavioural oracle (oracle.py, independent of the constraint code): for explicit automorphisms
(x+(y+x^2)^2, y+x^2), (x+(y+x^3)^2, y+x^3), (3x+2+(y+x^4+5x)^2, y+x^4+5x), (y+x^3+4x^2, x) the engine
solves c_t and returns J equal to the sympy Jacobian (1,1,3,-1): 4/4 PASS. At cell88, a random square
P=F^2 (F top x^11y^33 in its envelope, translated) satisfies all constraints of layers 0..12 with c_t=0
(J=0 family, PASS); P+7x^3y^46 violates a constraint at layer 2 (PASS).

## 4. Layer table, cell (88,132) (GF(1000003); N_L = unknowns of lines <=L and c_t entered)
| L | N_L | components | dims (min..max) | residual eqs | note |
| 0 | 0 | 1 | 0 | 0 | face monomial (Cor 1.6) |
| 1 | 22 | 1 | 22 | 0 | no constraint yet |
| 2 | 46 | 1 | 40 | 0 | 6 low-a coefficients of line 1 vanish |
| 3 | 69 | 1 | 58 | 0 | |
| 4 | 93 | 1 | 76 | 0 | square-completion relations (p_(0,42)=-(3/4)... etc.) |
| 5 | 116 | 21 | 89..93 | 0 | split = first nonzero coefficient on line 1 (first edge at vertex) |
| 6 | 140 | 11 | 107..112 | 0 | 10 of 21 layer-5 components die |
LAYER_TABLE_TAIL
Reading: components at L>=5 are indexed by the first nonzero line-1 coefficient p_(a,43+a),
a=11..16 (the direction of the first Newton edge at (22,66)) and the square-completion pattern
p_(a,42+a)=-(1/2)sum p p ... (P locally = F^2 to this order), i.e. exactly the Newton-polygon
enumeration GGV do combinatorially. Every component contains the J=0 squares' strata or others;
none is yet excluded by the J condition (J is 104 layers deeper).

## 5. Verdict and first gap
VERDICT: honest partial. The cascade at (88,132) is consistent through layer LREACHED of 218 (J at
110); no inconsistency found; a consistent truncation is not a counterexample and not evidence.
FIRST GAP: branch growth plus nonlinear residuals. The mixed controls (8,12),(10,15) already stall
where non-eliminable residual systems appear (std in ~16 variables times out under load), so the
engine as built cannot certify J-emptiness beyond (6,9). Decisive next step: replace the blind
line-by-line branching by the GGV chain (11,33)->(19/4,8): A0-A1 has direction (1,4), so the
listed chain suggests a slope-4 first edge (points (22-k,66-4k) sit on lines 3k, so lines 1,2 of P
would be empty) -- READER INFERENCE: A1 is fractional and lives in GGV's L^(l) frame after their
transformations, so the translation to a support ansatz in K[x,y] must be derived, not assumed.
With that ansatz fixed, the same Lemma-S constraints on one polygon are the analogue of GGHV22 s.5's
system; a mod-p inconsistency there would be the no-go to replay over Q.
