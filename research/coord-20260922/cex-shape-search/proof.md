# cex-shape-search: Laurent S-cascade at the first open chart cell (88,132)

CARD
- CLAIM (Lemma S, AUTHOR-PROOF): P with top M^r (M=x^al y^be primitive, al!=be) has a Keller mate of
  top M^s (s not in rZ>=0) iff some T=sum_t c_t S^t (c_s=1, S=P^(1/r)=M(1+W)^(1/r)) has zero coefficient
  on every monomial with a negative exponent and degree >2-deg P; then Q=T_(>=0), [P,Q]=-r(al-be)[x^(1-r al)y^(1-r be)]T.
- TARGET (retargeted): TD/T chart d=22, G=44, (88,132); x=u,y=f; M=xy^3, r=22, s=33; envelope b<=44+a,
  a<=22; GGV16 Cor 1.6 removes the slope-one face; y-shift kills x^22y^65: 1264 p's + 52 c_t, 219 layers.
- RESULT (EXACT-COMPUTATION-SCOPED mod 1000003, PARTIAL): layers 0..7 exhaustive (L=7: 19 components,
  <=125..133 free of 163); L=8 partial (3/19 jobs capped). Exact dims through L=5; residual quadrics
  from L=6. GGV-suggested sub-family E2 (lines 1,2 empty) reaches L=14 (35 components). No obstruction;
  J enters at L=110. A consistent truncation is not a counterexample.
- CONTROLS: automorphism shapes (3,1),(4,2),(6,3),(8,4) consistent, engine J = sympy Jacobian (4/4);
  (5,2),(6,4),(6,9)x2 J-empty; P=F^2 passes cell88 layers 0..12, a perturbation fails at L=2.
  Mixed (8,12),(10,15) STALL at residual systems: the engine cannot yet certify emptiness past (6,9).
- NON-CLAIMS: no exclusion of (88,132); no counterexample; (36,54) not run (retargeted; D10 excludes it).
- BASE 9a1d5c93. Engine lcascade.py solver.py solver2.py singular_io.py; target: chunk2.py run_bg2.sh
  ck2/*.jsonl.gz (resumable states); controls: tree.py controls.py oracle.py; logs/; ck/ = older replay run.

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
variables. chunk2.py stores each branch state (closed substitution map, residuals, inequations,
recipe) in ck2/FAMILY_L*.jsonl.gz and solves one parent per <=118 s job (run_bg2.sh); the replay-based
chunk.py gave the same counts at L=5 (21) and L=6 (11), an internal cross-check.
Controls (tree.py, logs/tree_*.jsonl; oracle.py):
| shape (deg P,deg Q), M | expected | engine verdict |
| (3,1) x, P=y+x^3 | Keller exists | J!=0 locus nonempty, dim 3 |
| (4,2) x, P=x+(y+x^2)^2 | Keller exists | nonempty (1 of 2 branches), dim 5 |
| (6,3) x | Keller exists | nonempty (1 of 5) |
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
| 2 | 46 | 1 | 40 | 0 | p_(a,43+a)=0 for a<=5 |
| 3 | 69 | 1 | 58 | 0 | p_(a,43+a)=0 for a<=10: line 1 lives on a>=11 (= 2*x^11y^33*F_1) |
| 4 | 93 | 1 | 76 | 0 | p_(a,42+a), a<=5, solved by square-completion (P=F^2 to this order) |
| 5 | 116 | 21 | 89..93 | 0 | split = first nonzero coefficient on line 1 (first edge at vertex) |
| 6 | 140 | 11 | <=107..112 | <=5 (5 comps) | 10 of 21 layer-5 components die |
| 7 | 163 | 19 | <=125..133 | <=12 (4 comps) | |
| 8 | 187 | >=14 | <=139..157 | <=27 (12 comps) | PARTIAL: 3 of 19 parent jobs hit the 118 s cap |
Sub-family E2 (lines 1,2 of P empty; the slope>=4 first edge suggested by the GGV chain), same engine,
N_L-45 unknowns: L<=6 one component, dims 0,0,1,24,48,71,89; L=7: 6 comps dim 107; L=8: 6, <=125..130;
L=9: 8, <=143..147; L=10: 7, <=161..171; L=11: 14, <=178..194; L=12: 14, <=198..218; L=13: 28,
<=214..241; L=14: 35 comps, <=231..265, residual systems up to 78 equations; all 28 L=14 jobs < 118 s.
With residual equations present, "dim" counts free variables (an upper bound); no rule killed those
branches, but emptiness/dimension of the residual systems was NOT certified (Singular std/facstd under
machine load timed out at 20-80 s even for ~6 equations in ~16 variables).
Reading: at L>=5 the components are indexed by the first nonzero line-1 coefficient p_(a,43+a),
a in 11..16 (direction of the first Newton edge at (22,66)), with the lower coefficients of line 2
fixed by square completion (P = F^2 to that order): this is the Newton-polygon enumeration that
GGV do combinatorially. Whether a component contains a J!=0 point is decided only at L=110.

## 5. Verdict and first gap
VERDICT: honest partial. The full cell is solved exhaustively through layer 7 of 218 (layer 8 partial;
J at 110), the E2 sub-family through layer 14; no layer is inconsistent (the variety never becomes
empty; it cannot, since the J=0 squares P=F^2 lie in every truncation). A consistent truncation is
not a counterexample and not evidence for one; J!=0 enters only at layer 110.
FIRST GAP: branch growth plus nonlinear residuals. The mixed controls (8,12),(10,15) already stall
where non-eliminable residual systems appear (std in ~16 variables times out under load), so the
engine as built cannot certify J-emptiness beyond (6,9). Decisive next step: replace the blind
line-by-line branching by the GGV chain (11,33)->(19/4,8): A0-A1 has direction (1,4), so the
listed chain suggests a slope-4 first edge (points (22-k,66-4k) sit on lines 3k, so lines 1,2 of P
would be empty) -- READER INFERENCE: A1 is fractional and lives in GGV's L^(l) frame after their
transformations, so the translation to a support ansatz in K[x,y] must be derived, not assumed.
The E2 run above is that sub-family without the derivation; it branches at the same rate (35
components at L=14). With a derived ansatz for the whole polygon, the Lemma-S constraints on one
polygon are the analogue of GGHV22 s.5's system; a mod-p inconsistency (Rabinowitsch with J at L=110)
would be the no-go to replay over Q. Residual systems need a faster GB (msolve) or a triangular
(line-by-line lex) elimination; the J=0 locus P=F^2 must be split off explicitly, since it
survives every layer and only J separates it.
