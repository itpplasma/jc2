# The one problem: self-tail equals forced tail, at every weight

14 September 2026 (controller, blocker H1/H3 in one statement). **PROVED
HERE (elementary): the reformulation (Theorem 1), the forced tail at m=2
including the row-0 value, and Lemma S (faces are m-th powers). CONJECTURE:
the uniform mechanism (section 5). No emptiness is claimed beyond the
audited cases. Checker: `check_one_problem_statement.py` (18 exact checks).**

## 1. Setting

The d=4 chart: F, G in C[r,w] (later Laurent in w), s=deg_w F=3m,
deg_w G=3n, gcd(m,n)=1, leading forms H^m, H^n with H=r(r-lambda w)^3,
F in the descent ring A, J_(r,w)(F,G)=-kappa w, kappa!=0. Write
S=F^(1/m) in C(r)((w^(-1))) (Laurent series at w=infinity, coefficients
in C[r,1/r]; for m=2, S=A+S_- with A the polynomial part). For constants
c_k put G_full=sum_(k<=n) c_k S^k, G=[G_full]_+ (nonnegative w-powers) and
the SELF-TAIL T={G_full}_- = sum_(h>=1) tau_h(r) w^(-h). Since
J(F,S^k)=0, J(F,G)=-J(F,T) identically.

## 2. Theorem 1 (rows are the tail): PROVED HERE

For every j, [w^j]J(F,T) = -sum_(i=j+2)^(s) ((i-j-1) F_i' tau_(i-j-1) + i F_i tau_(i-j-1)')
(checker Part 1), so the polynomial J(F,G) has w-degree at most s-2 and
its rows 0..s-2 involve only tau_1..tau_(s-1). With the leading row
F_s=(-lambda)^(3m) r^m the row j=s-1-h equation reads
m(-lambda)^(3m) r^(m-1)(3r d/dr+h) tau_h + (terms in tau_1..tau_(h-1)) = -kappa [j=1].
The operator 3r d/dr+h is injective on Laurent polynomials unless 3|h,
where its kernel is C r^(-h/3). Hence: **J(F,G)=-kappa w if and only if
tau_h = tau_h^forced for h=1..s-1**, where the FORCED TAIL is the unique
solution of the triangular system with one free constant at each
resonant h in {3,6,..,3m-3}. The forced tail depends only on the rows
F_s..F_2, the resonance constants and kappa, and NOT on n. At m=2, with
the normalized shifted rows of the certificates (F_6=r^2,
F_5=-6r^3-2ar^2+2r, F_4=(ar-1)^2-2r(br^2+dr+a)):

    tau_1=tau_2=0,  tau_3=ell/r,
    tau_4=3ell+(a ell-kappa/2)/r-ell/r^2,
    tau_5=[20a^2 ell r^2+180a ell r^3-20a ell r-15a kappa r^2+20b ell r^3
           +20d ell r^2+270 ell r^4-180 ell r^2+20 ell-42 kappa r^3+10 kappa r]/(20 r^3)

(checker Part 3; tau_1..tau_4 agree with the external finite-tail note,
tau_5 is new). The whole d=4 problem at m=2 is therefore:

> **(P_2)** No F=A^2+B of the descent shape and no constants c_k, ell,
> kappa!=0 have self-tail (tau_1,..,tau_5)(F,c) equal to the forced tail.

The three certificates are (P_2) at n=3,5,7. The n=5 witness of
`uniform-chart-reduction-and-n5-witness.md` is an F with tau_1!=0 whose
positive rows vanish; it shows that "row 4" is the equation tau_1(F,c)=0,
a different polynomial equation for each n, not R2=0.

## 3. Lemma S (every face is an m-th power): PROVED HERE

For weights (a_w,b_w) with a_w>0 and the top weighted parts
F_top=s^(mD)H(v), G_top=s^(nD)K(v) (D the weight of the leading form), the
top weighted part of J(F,G) is J(F_top,G_top) (checker Part 2), of weight
(m+n)D-a_w-b_w. Whenever that exceeds the weight of kappa w, it must
vanish, so K^m=cH^n with gcd(m,n)=1, and H is an m-th power of a
polynomial up to a constant. On the audited (2,3) endgame every face at
the weights (1,0),(1,1),(2,1),(1,2),(3,1),(0,1) is a square (checker).
Lemma S is n-independent.

## 4. The Laurent version (blocker H5)

For alpha>1 the chart pair is Laurent: ord_w F=-q_F<0, ord_w G=-q_G, with
prescribed leading forms at BOTH ends (the GGV corner at the top, the
polar effective root at the bottom, `alpha-greater-than-one-cover-chart-test.md`),
a finite symmetry, and the descent replaced by the exact two-end pole and
support conditions. Everything above transfers with one change: the tail
is the part of G_full below the pole order -q_G, and the rows are the
finitely many w-powers from -(q_F+q_G) to s-2. Theorem 1 holds verbatim
(the operator argument only uses the top row). Lemma S holds at every
weight whose top-weight Jacobian exceeds the Jacobian monomial, including
weights with b_w<0 that see the polar faces. So the one problem is:

> **(P)** F a Laurent polynomial in w over C[r] with all its faces m-th
> powers of forms with the prescribed root patterns at the two ends,
> satisfying the descent/pole conditions of its chart; show that the
> self-tail of sum c_k F^(k/m) never equals the forced tail with kappa!=0.

## 5. What was learned, and the conjectured uniform mechanism

(i) The n-dependence sits entirely in the self-tail map (F,c) -> tau; the
forced tail is universal. (ii) Every weighted face of F is an m-th power,
independently of n. (iii) The proof of the uniform (2,n) theorem under
review (`uniform-two-n-emptiness-author-proof.md`, Lemma T) is a WEIGHT
argument: at a weight where the leading cubic M(v) of the root A is
squarefree, the highest fractional mode of the self-tail has a leading
weighted term (D M R'-kL M'R) s^(D+kL-a_w-b_w) with R=rem_M(V^k), which is
nonzero (gcd(M,M')=1) and whose weight grows with n, while the forced tail
has weight bounded independently of n; so the remainder digit V must vanish
at that weight. Conjecture (the invariant):

> **The remainder F-A^m is supported only on the weights of the faces of
> the root whose polynomial M has a repeated factor.** At d=4 the repeated
> factor is the GGV corner factor (r-lambda w)^3 (gamma=3) and the
> E-end factor r; at every other weight the digit vanishes, which leaves a
> finite explicit family of F, and the forced-tail equations at the two
> remaining weights are then ODE-type constraints on coefficient
> functions with no polynomial solution (the endgames W constant, E_1=0,
> 3TT'=z of the certificates).

For general m the same weight comparison gives, at a squarefree-face
weight, only M | V (the digit V may have degree above 3), so the m-th root
version needs the iterated statement V ≡ 0 modulo the face at every such
weight. For the Laurent case the polar faces contribute their own
repeated factors (the effective root's pole term -4c^3 w^(-3)). This is
the statement to prove; the next two steps test it on the saved (3,4)
system and on the Type II (2,3) Laurent system.

## 6. Step 2 (14 September, 00:50): the mechanism on the reduced (3,4) system

Scripts in `controller-uniform/` (exploratory, not certificates). Findings:

1. In the lanes' shifted coordinates (w_old=w+r) the root's weighted faces
   at m=2 are the corner cube -v^3 or a constant at every weight tested
   except mixed weights such as (3,2), where M=e-v^3 is squarefree; the
   m=3 tail mechanism behaves as predicted (the tail's leading remainder
   R=rem(V^k, M^(3k-n)) vanishes exactly when M divides the digit V).
2. On the generic stratum of the reduced (3,4) parametrization
   (`formal/m3/final_reduced_m3n4.json`, 32 variables) the Newton polygon
   of F has vertices (0,0),(9,0),(3,9),(0,6); the two genuine edges have
   faces -(v^3-e)^3 (normal (3,2)) and -v^6(v+1)^3 (normal (-1,1)), both
   cubes already, and the horizontal and vertical edges carry no Lemma S
   condition (their face Jacobian vanishes identically; that is where the
   row equations live). So Lemma S adds nothing on the generic stratum.
3. Lemma T at the squarefree edge (3,2): the remainder E=AB+C has face
   V=y_2 v (v^3-e) = y_2 v M, already divisible by M, so the top tail term
   vanishes identically and Lemma T adds nothing at first order either.
   The obstruction sits in the NEXT weighted orders of the remainder and
   of the binomial tail: an iterated face analysis (the automated form of
   the lanes' manual top-block eliminations P5..P12). Wall for a quick
   test; the iterated procedure is the correct next tool for H2.

Consequence for the conjecture of section 5: it is consistent with (2)
and (3) (the remainder at the squarefree face is a multiple of the face)
but it is not yet a proof mechanism at m=3: one must show that the
second-order faces of the remainder are forced too. Step 3 (Laurent
Type II) is next.

## 6b. Step 2 continued (14 September, 01:05): branch-and-reduce on the reduced (3,4) system

A factor-based branch-and-reduce (`controller-uniform/branch_reduce_m34.py`:
substitute linear single factors first, then split products, Groebner
with a timeout on residual systems of at most ten generators) over the
84-equation system ran for 1500 s: 28 nodes, 15 open leaves, no leaf
closed. The deepest open branch is the stratum
y2=e=v5=z3=x3=u3=w1=y1=v4=z2=x2=b=0 followed by u2 or v3, i.e. the
equations split off vanishing low coefficients one by one ("absorption")
and never reach a contradiction by factoring. Conclusion: the mechanism
is not reached by Groebner or factor splitting in SymPy; the same
system is now run in Singular, Macaulay2 and Maple (results recorded when
available), and the general-m route is the pole-order bookkeeping of the
self-tail at r=0 (the face-absorption induction), not further raw
elimination.

## 7. Step 3 (14 September, 01:00): the Laurent form of the one problem (Type II on the cover)

*Scope correction (14 September, 01:10, after the Opus review of the wall
test): the (3,5) corner at d=4 used below is excluded (GGV's map
(x,y)=(X^2 Y, X^(-1)) of the proof of Proposition 6.9 forces the image's
(1,0)-face to be a monomial corner, impossible), so the (2,3) systems of
this section describe an empty case. The structure derived here, the
absorbing block G_- and the polar face as the rigid input, is
d-independent and is to be rebuilt at the first surviving corner d=6,
A_0=(18,30), R=x^3(xy^2-lambda)^15, where F has rows -9m..15m and the
smallest case (2,3) has original degrees (96,144). A modular-rank probe
of the d=4 system for one random F (750 equations, 271 unknowns, rank
269, augmented rank 270) was run before the correction and carries no
information.*


From `alpha-greater-than-one-cover-chart-test.md` sections 5-6, at
(m,n)=(2,3), p=8: F has rows -12..20 with the top face H^2
(H=r^2(r-lambda w)^10 or r^2(r-lambda w)^8(r-2lambda w)^2) and the exactly
prescribed polar face F_-=w^(-12)(r^2 w-c)^8(r^2 w-4c)^4; the root is
F^(1/4) with polynomial projections P_j=[F^(j/4)]_+ (proved there), the
high rows force G_+=P_6+sum_(j<=5) lambda_j P_j, and G has its own
negative rows -18..-1 with prescribed face coefficients and support.

What changes in Theorem 1: the tail is t_l=[w^(-l)](S-G) with
S=F^(3/2)+sum lambda_j F^(j/4), so for l<=18 it is t_l=tau_l(F,c)-g_(-l)
where g_(-l) is a FREE row of G subject only to its support, congruence and
face conditions; for l>=19 it is the self-tail alone. The rows s>=0 are
again Euler equations on t_l (resonances at l=5,10,15 absorbed by the
commuting corrections nu_i F^(-i/4)), forcing t_1..t_17=0 and the two
kappa-carrying values t_18=-kappa/(4 a_20 r^3), t_19=11 b_19 kappa/(48 a_20^2 r^2).
Therefore, in the Laurent problem, the positive rows do NOT constrain F
directly: they determine G_- row by row as g_(-l)=tau_l(F,c)-t_l^forced,
l<=18, and the constraints on F are (i) that these g_(-l) satisfy G's
prescribed support, congruence and polar face, (ii) the exact tail
conditions tau_l(F,c)=t_l^forced for l>=19, and (iii) the negative rows
s=-31..-1 of the determinant, which involve F_-, G_- and the tails.
Since J(F,G) is linear in G, for fixed F the conditions (i)-(iii) are a
LINEAR system in the roughly one hundred free coefficients of G_- and the
constants; its consistency conditions are polynomial in the free
coefficients of F_- (about fifty, the polar face being fixed) and the four
root parameters a,b,e,h. That linear elimination, followed by the face
and tail mechanism on F_-, is the concrete form of blocker H5. It is a
computation of a few hundred linear equations per F, not new theory, but
it has not been done; this is the wall of step 3 for a hand session.

What was learned: the Laurent case is the polynomial case plus one
absorbing block (G_-) that turns the first 18 tail conditions into
definitions, and the polar face of F, which is completely prescribed by
GGV's corner data on the cover, is the new rigid input that replaces the
E-end rows of the polynomial case.

