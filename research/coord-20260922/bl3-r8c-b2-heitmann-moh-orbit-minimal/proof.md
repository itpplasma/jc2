# bl3: which counterexamples do HEIT90-C2.26 and MOH83-DEG100 quantify over? Per-pair Moh transfer

| Card | |
|---|---|
| MECHANISM | Monotone reduction (Lemma R): Aut x Aut degree-lowering moves never raise max(deg P, deg Q) and end at a pair meeting Moh's per-pair search hypothesis (3). An upward-closed bound (max>100) transfers to every pair; an exceptional-cell list does not (the shear). |
| CLAIM | (i) Neither source quantifies over GLOBALLY minimal counterexamples. Heitmann never defines "minimal" (H1); he uses it only through two explicit moves (H3 source triangular, H5 target g-beta f^n). Moh's search quantifies per pair: "J=1 and the degrees of f and g can not be reduced simultaneously" (M4(3)). Reading (a), in fact a weaker local one. (ii) Lemma R (AUTHOR-PROOF): every Keller counterexample (P,Q) on A^2 is Aut(A^2)xAut(A^2)-equivalent to a pair satisfying Moh's (1),(3) and non-divisibility, with max degree <= max(deg P, deg Q). (iii) Corollary (CONDITIONAL on MOH83-DEG100): every counterexample has max(deg P,deg Q) > 100. In the bb2 chart cell (2G,3G) this excludes G<=33, i.e. every reviewed in-chart cell with G in {16,...,33}, (32,48) included. First chart survivors: d=18, G in {34,35,36}: (68,102), (70,105), (72,108). |
| STATUS | Lemma R: AUTHOR-PROOF (unreviewed). Quantifier reading: QUOTED-CHECKED (quotes.md, primary text, OCR for Moh). Cell exclusion: CONDITIONAL on Moh's search + App II being correct (not reproducible from the paper; App II details one of the subcases, M7). HEIT90-C2.26 stays UNPROVED-IN-SOURCE (H9 "submit without proof") and is not used. |
| BASE | origin/main 6f745727; no worktree edits outside this directory |
| CELL | FA/08 row 8c (b2), exact bb2 chart, TD(iv): (deg P,deg Q)=(2G,3G), G in [16,2d+1], G composite, G!=4 |
| DEPENDS-ON | MOH83-DEG100 (quotes M4-M7); bl2 review s.2 (exact equality (2G,3G)); Theorem T (G<=2d+1); ABH94-T36; cells.py/cells.log (own survivor oracle) |
| CONTROLS | shear (P0+Q0,Q0): consistent, s.4 line C1. 3D control (control-normalization Thm C, degree 7, three preimages): Lemma R holds verbatim, the bound fails only at Moh's 2D input, line C2. Graded C x C^* pair: fails hypothesis L0 (polynomials on A^2), line C3. Danielewski A^2->Y_(l+1): target not A^2, move (T) undefined, line C3. Fold cusp W=(z^3+wz,w): J=3z^2+w not constant, L0. Briancon: no Keller mate, L0. RK maps (rational on Omega, not polynomial on A^2): L0. |
| FIRST GAP | Moh's own quantifier is only readable through OCR: condition (2) of M4 is illegible, and "f = T_f" is called "nonrestrictive" by Moh without proof in the passage read. The corollary also inherits Moh's unreproduced computer search and App II computations ("All other cases can be computed directly as above"). |
| NON-CLAIMS | No claim about GGHV22 or the unread [5]=arXiv:1708.07936; no use of HEIT90-T225/C2.26 as a theorem; the G=16 GGV minimality task is not duplicated (Moh covers it at the same condition); no claim that Moh's result is correct, only that it transfers to every pair. |

## 1. Checkpoint: the definition of "minimal counterexample" and every use

Heitmann. There is no definition. The introduction (H1) names "the minimal counterexample approach"
only informally. Minimality of the pair is invoked exactly twice, and both times it is contradicted by
an explicit move that lowers degrees:
* p.46 (H3): the degree leading form F of f is c*l^n for one linear form l. Theorem 1.12 (needs only
  J=1) makes the next edge form x^i(y+zeta x^a)^j with integral a. Source triangular change
  y -> y+zeta x^a lowers deg f "and likewise g". Conclusion used later: F = a x^D y^E has two distinct
  factors.
* p.48 (H5, Prop 1.14): if N(g) were an integral multiple of N(f), then (f, g-beta f^n) has lower degree.
  When neither degree divides the other, deg g = k deg f is impossible, so this case never arises.
* Prop 1.13 (H4) uses only the output of H3 plus a degree-preserving translation. p.49 (H6) and p.65
  (H7) fix "our minimal counterexample" as given by 1.13/1.14. No later step compares (f,g) with another
  counterexample (grep of all pages: the other hits of "minimal" are index choices inside proofs).
* T2.23 (H8) is proved under this standing notation. T2.25 is stated "without proof" (H9); C2.26 rests
  on it and on a computer search. So C2.26 is not a usable theorem in either reading.
Reading: Heitmann's hypothesis is "H-reduced": the degree leading forms are not powers of one linear form
and neither degree divides the other. Every proof step is valid for any pair with these two properties.
It is not the global reading (b): no step uses that another orbit or another counterexample is smaller.

Moh. The search (M4) runs over pairs with (1) m = deg f < deg g = n <= 100, (2) [illegible], (3) J=1 and
"the degrees of f(x,y) and g(x,y) can not be reduced simultaneously", with f normalized as T_f. The
reducing automorphisms are "automorphism[s] of k[x,y]" (M3), i.e. source automorphisms. This is a
per-pair, orbit-local condition (reading (a) or weaker). App II (M6) applies Prop 6.3/6.4 to the first
three pairs, trading degree for Jacobian ((64,48)->(16,12), (84,56)->(21,14), (75,50)->(15,10)). It
works through the same search hypotheses, so it adds no global minimality.

## 2. Lemma R (monotone reduction), AUTHOR-PROOF

L0 (hypotheses). P,Q in C[x,y], J(P,Q) in C^*, C[P,Q] != C[x,y]. Source X = A^2, target A^2.
Moves. (S) replace (P,Q) by (P o s, Q o s), s in Aut C[x,y], when deg(P o s) <= deg P and
deg(Q o s) <= deg Q, not both equalities. (T) when deg P <= deg Q and deg P | deg Q, replace Q by
Q - cP^k with deg lowered (and symmetrically). (N) scale P so J=1; swap so deg P <= deg Q.
R0 (moves keep L0). J(P o s, Q o s) = (J(P,Q) o s) J(s) in C^*; C[P o s,Q o s] = s^*(C[P,Q]) != C[x,y],
since s^* is an automorphism of C[x,y]. (T) keeps J and C[P,Q].
R1 ((T) exists whenever one degree divides the other). deg P + deg Q >= 3, since a pair of degree
(1,1) with J != 0 is affine invertible. The degree-(deg P + deg Q - 2) part of J(P,Q) is
J(P_top,Q_top), so it vanishes. Hence P_top, Q_top are algebraically dependent homogeneous forms
(HEIT90-L12: F^{deg G} = a G^{deg F}). Unique factorization gives P_top = a h^r and Q_top = b h^s.
If deg P | deg Q then r | s, so Q_top = (b a^{-s/r}) P_top^{s/r}. The top form cancels and deg drops.
R2 (termination). Every (S) or (T) move lowers deg P + deg Q >= 2 strictly.
R3 (monotonicity). (S) lowers or keeps each degree. (T) lowers one degree and keeps the other.
So max(deg P, deg Q) never increases.
R4 (terminal pair). The final (P*,Q*) satisfies L0 and J=1. Neither degree divides the other, so
2 <= m = deg P* < deg Q* = n. No source automorphism reduces the degrees simultaneously, under either
reading of Moh's phrase (both strict, or one strict), because (S) covers both readings. A linear source
change makes both monic in y (M2) without changing any degree. It also keeps (S)-terminality, since a
reducing s' for the new pair composes with the linear map into a reducing s for the old one. Hence
(P*,Q*) satisfies M4 (1) whenever n <= 100, and M4 (3). Its max degree is <= max(deg P, deg Q).  QED
Corollary R (CONDITIONAL on MOH83-DEG100 = M4-M7, including Moh's "nonrestrictive" f=T_f and the
illegible (2)). Every Keller counterexample on A^2 has max(deg P, deg Q) > 100. Proof: if the max were
<= 100, the terminal pair of Lemma R lies in Moh's search space and Moh finds none (M7).
Why this is not the bl2 defect. GGV17's B (and GGHV's use of it) is a global minimum of the gcd over
all counterexamples, reading (b). Moh's (3) is a property of the single pair, reading (a). The move set
of Lemma R lives inside the orbit, and the statement transferred is upward closed in max degree.

## 3. Row 8c (b2) consequence

The in-chart pair has exact degrees (2G,3G) (bl2 review s.2, PASS). If G <= 33 then
max = 3G <= 99 <= 100, contradicting Corollary R. So G >= 34. With G in [16,2d+1], G composite, G != 4
and d even (TD(iv)), the own oracle cells.py (exit 0, cells.log) gives the following. The pre-filter
lists equal bl2 survivors.log "NO-GGHV" on all 12 common d. Moh removes G in
{16,18,20,21,22,24,25,26,27,28,30,32,33}. Every d <= 16 is empty. The first survivors are
**d=18, G in {34,35,36}: (68,102), (70,105), (72,108)**, then d=20 adds G in {38,39,40}.
The cells at d=10 (G=18,20,21) and every G<=33 fall per pair, conditional only on Moh. The Heitmann
route is NOT needed and is not usable: C2.26 is unproved in source (H9). The ratio-preserving
Heitmann reduction (s.5) is recorded only because the task asked for it.

## 4. Controls (where each fails)

C1 shear. From a hypothetical (2G,3G) counterexample (P0,Q0), (P0+Q0,Q0) has degrees (3G,3G). It is not
a (2G,3G) pair, and its max 3G is unchanged, so it cannot violate "max > 100". Lemma R maps it back by
(T) to (P0,Q0). It refutes only per-pair readings of exceptional-cell LISTS (GGHV's (72,108), Heitmann's
C2.26 read literally: shearing a hypothetical (50,75) gives (75,75) < 100, outside the list). Those
statements are not upward closed. Corollary R is.
C2 3D control (docs/control-normalization.md, Thm C). A Keller map of A^3, degree <= 7, noninvertible.
Lemma R's argument is dimension-free (R0-R4 have 3D analogues), so a degree bound can come only from
Moh's input. The 2D-specific line is M2: (f,g) as a parametrization over k(x) of a plane curve with one
place at y=infinity (Moh p.150), i.e. the Newton polygon and approximate-root data of two plane
polynomials. Nothing in Lemma R claims invertibility, so the control does not refute it.
C3 graded C x C^* pair P0=u^2, Q0=u^3+lam f/u. Q0 is not in C[f,u], so L0 fails. The (S) move needs
Aut(A^2) and total degree, which do not exist on C x C^*. Danielewski etale A^2 -> Y_(l+1): the target
is not A^2, so (T) and J in C^* are undefined. Fold cusp: J = 3z^2+w, not constant, so L0 fails. Briancon:
no Keller mate, so L0 fails. RK maps: rational on Omega, not polynomial on A^2, so L0 fails.

## 5. Heitmann side: ratio-preserving reduction (AUTHOR sketch, not needed for s.3)

Claim H. Let (f,g) satisfy L0 with degrees (2G,3G). Then a finite chain of source triangular moves
(H3) leads to an H-reduced pair of degrees (2G',3G'), G' <= G. Sketch: say f_top = a l^{2G},
g_top = b l^{3G}, l = x. Weighted degrees (1,t) with t in [1,a] keep the vertices x^{2G}, x^{3G}. At the
first edge t=a, Theorem 1.12 gives F1 = beta x^i (y+zeta x^a)^j. u(f)+u(g) < u(xy), so J(F1,G1)=0, and
HEIT90-L12 with u(f):u(g) = 2:3 (vertex x^{2G} in F1) gives G1 = gamma x^{3i/2}(y+zeta x^a)^{3j/2}.
y' = y+zeta x^a keeps (1,a)-weights. Decreasing t in new coordinates, the next edge is again
Thm-1.12 type x^M(y'+zeta' x^{s0})^n with s0 < a integral, and it is shared with g at ratio 3/2 by the
same argument. So deg f' = i + s0 j < 2G and deg g' = (3/2) deg f'. Iterate. The process stops at a
two-factor top form (H-reduced; H5 never fires since 2 does not divide 3). Heitmann's own text says
"reduce the degree of f from n to i+j" (H3). That skips the possible second edge. The iteration
above repairs it. Status: sketch, unreviewed. It would transfer T2.23 per pair (already per pair in the
yaml) and C2.26 per pair *if* C2.26 were proved, which it is not (H9).

## 6. Next steps (owner: coordinator)

1. Fresh review of Lemma R (R1 dependency, R4 reading of Moh (3)) and of the M4 transcription. Obtain a
   clean scan of Moh p.200 to read condition (2) and the T_f normalization (M3/M4). This is the first gap.
2. If it passes, then (i) the reviewed chart floor moves from d=8 (32,48) to d=18 {(68,102),(70,105),(72,108)}.
   (ii) MOH83-DEG100 is the per-pair bound, and the yaml note "superseded by GGHV22-125" should be reversed
   for per-pair use. (iii) The d=8/G=16 GGV minimality task becomes redundant at this condition.
3. The same upward-closure argument gives GGHV22's "max >= 108" per pair, but only if [5]'s search
   hypothesis is also a per-pair reducedness condition. Unread; not claimed.
