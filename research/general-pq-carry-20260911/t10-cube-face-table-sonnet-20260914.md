# T10: uniform-n cube-face table for m=3 (control, no proof claimed)

Reviewed 14 September (GPT Luna, max effort; log `controller-uniform/reviews/t10-sonnet.md`): FAIL on one sentence, corrected at integration: the from-definitions computation shows P_7, P_8 are POLYNOMIAL (no residual 1/r), not that they lie in the literal descent ring (the (1+rw)^ceil(h/2) divisibility of every negative slice after the shear is not checked); the finite cube-face table for n = 4, 5, 7, 8, the forced order of the six ordinary cuts, and the n = 8 (4,3) shape difference stand as a fixed control; nothing universal. Status: CONTROL (exact fixed computations).

14 September 2026. **CONTROL: computational table, no unrestricted-JC2 or
r-collapse claim.** This is technical package T10 of `PLAN.md` section 4
("demoted to a control: the family's first chart problem is (5,7) with
n-m=2, where the m=3 cuts do not apply as written"). Base:
`chris@88c1b72` (worktree `agent-ab4016e9649728a91` off `chris`).

## Working packet

```
TERMINAL CLAIM: the top weighted coefficients of J(F, P_n+lower modes) at
every weight of the section-3 table of m3-weighted-collapse-and-pole-endgame.md,
computed from the full 57-parameter form for n=4,5,7,8 (P_n by the finite
binomial producer of chart-system-m3-reduction.md), checking that each
ordinary cube cut forces the same coefficient for every n, flagging the
three Lemma T weights (3,2),(2,1),(3,1), and making explicit the K-side
(G's own root-projection correction) so the coupled Euler relation is
verified rather than assumed.
ESTABLISHED: the audited (3,4) and (3,5) author proofs
(m3-weighted-collapse-and-pole-endgame.md); the section-3 cut table and its
n=4,n=5 controller replay agreeing on the first six cuts
(s-coordinate-reduction.md section 7); the (k,l) finite binomial producer
of P_n (chart-system-m3-reduction.md); the failed h2i(m5,n7) review's
coupled Euler relation m H K' - n H' K and its explicit nonzero residual
42 p^2 v^5 at one probed weight (`controller-uniform/reviews/h2i-m5n7-sonnet.md`).
FIRST GAP: none claimed here -- this is a table plus one short lemma
(K-side valuation), not a proof step of H2(i)/H2(ii).
FALSIFIER: a named coefficient forced with a DIFFERENT sign/value at some
n; a squarefree-cubic face at (3,2)/(2,1)/(3,1) that is not e-v^3, bv-v^3,
f-v^3; a residual 1/r in the from-definitions P_n for n=7 or 8 (would mean
the descended literal chart does not extend past n=5); a coupled-Euler
residual at one of the six successful weights (would mean the "clean
pure-power" reading of the note's own cut table is wrong).
FORBIDDEN INFERENCES: promoting any of this to r-collapse for n>=7 or
m>=4; treating a fixed-(m,n) computation as a proof for other (m,n);
assuming the naive face(G_n)=H(v)^n identity without checking it (this is
exactly the mechanism the h2i(m5,n7) review found broken at one weight).
CHECK: `check_t10_cube_face_table.py`, ab-initio (from-Laurent-definition)
construction of P_n cross-checked against the note's closed forms for
n=4,5, then run past n=5 to n=7,8 (never done before in this repository);
fast default tier under 2 s (n=4,5), `--full` tier about 3 minutes
(n=4,5,7,8), run once before this commit, exit 0.
```

## 1. The full 57-parameter chart (recap, no new input)

Post-shear literal chart of `chart-system-m3-reduction.md` ("P5: shear and
coefficient elimination") and `m3-weighted-collapse-and-pole-endgame.md`
("Working packet and hypotheses"), kappa normalized, w_old=w+r:

    A = -r w^3 + (a r - 1) w^2 + (b r^2 + d r + a) w + e r^3 + f r^2 + g r + h,
    B = r W(r) w^2 + (r Y(r) - A2 W(r)) w + U(r),
    C = r Z(r) w^2 + (r X(r) - A2 Z(r)) w + V(r),      A2 = a r - 1,
    F = A^3 + A B + C,
    deg(W,Y,U,Z,X,V) <= (4,5,7,8,9,11),

57 coefficients total (7 in A, 19 in B, 31 in C), every zero stratum
retained. G is the high-row solution G = P_n + (lower modes), where
P_n = [F^(n/3)]_+ and the lower modes are lambda_j P_j for every j < n
with j not a multiple of 3 (j=3k contributes lambda_k F^k, which drops out
of J(F,G) identically): modes(4)={1,2}, modes(5)={1,2,4},
modes(7)={1,2,4,5}, modes(8)={1,2,4,5,7}.

## 2. P_n from the definition, not from the note's formulas

`chart-system-m3-reduction.md` gives closed forms for P4 and P5 (hand
derivations via the auxiliary quotients Q, Qbb, Qcc, Q3) and states the
general recipe: expand F^(n/3) = A^n (1 + B/A^2 + C/A^3)^(n/3) via the
finite binomial sum over k, l >= 0 (B-power k, C-power l), e = n-2k-3l,
keeping only [.]_+ (nonnegative powers of w). `check_t10_cube_face_table.py`
implements exactly this, independently of the closed forms:

  - e >= 0: A^e B^k C^l is already a polynomial, added directly (ring
    arithmetic, no series);
  - e < 0: write A = -w^3 ahat(u), u=1/w, ahat(u) = r - A2 u - A1 u^2 - A0 u^3
    (a genuine DEGREE-3 POLYNOMIAL in u, since A = -r w^3 + ... has no
    higher-than-cubic w-content); similarly B = w^2 Bhat(u), C = w^2
    Chat(u), Bhat, Chat quadratic in u. Then
    A^e B^k C^l = (-1)^|e| w^(2(k+l)-3|e|) ahat(u)^(-|e|) Bhat(u)^k Chat(u)^l,
    and only the u^0..u^M part is kept, M = 3n-4k-7l (the same bound
    `chart-system-m3-reduction.md` uses). ahat(u)^(-|e|) is a genuine power
    series (ahat(0) = r != 0), computed by the standard recursive
    inversion; the ONLY denominator that can ever appear is a power of r
    (ahat's own u^0 coefficient), tracked explicitly as a
    (ring_element, power_of_r) pair and cleared by exact division at the
    end.

This is checked three ways in `check_t10_cube_face_table.py`:

    PASS P1: compute_Pn(1) == A exactly, no residual 1/r
    PASS P2: compute_Pn(2) == A^2+2B/3 exactly, no residual 1/r
    PASS P4: compute_Pn(4) == note closed form exactly, no residual 1/r
    PASS P5: compute_Pn(5) == note closed form exactly, no residual 1/r
    PASS P7: ab initio construction is a genuine polynomial (no residual
             1/r), 311889 ring terms, 8.1s
    PASS P8: ab initio construction is a genuine polynomial (no residual
             1/r), 1218485 ring terms, 49.8s

n=1,2,4,5 reproduce the closed forms exactly (an identity check, not a
numerical coincidence: same ring element). n=7, n=8 have no closed form on
file; the fact that the from-definitions computation returns a
POLYNOMIAL at all (every one of the (k,l,j) intermediate 1/r powers
cancels exactly on exact division) is new evidence that full descent
continues past n=5 -- not previously checked anywhere in this repository.

## 3. The cube-face table, n=4,5,7,8

`m3-weighted-collapse-and-pole-endgame.md` section 3 walks 19 weights (in
this order) using the full 57-parameter J(F,G)+kappa(r+w), forcing one
named coefficient to zero at a time whenever the top-weight equation
factors as a nonzero constant times a pure power of one coefficient:

    (9,8) (8,7) (7,6) (6,5) (5,4) (9,7) (4,3) (7,5) (3,2)
    (8,5) (5,3) (7,4) (9,5) (2,1) (9,4) (7,3) (5,2) (8,3) (3,1)

`s-coordinate-reduction.md` section 7 already checked n=4, n=5 with the
compact P4, P5 closed forms (`controller-uniform/m3-weight-tables/`):
both force v11, x9, z8, u7, y5, v10 (same order), then stop at a joint
w4, x8 condition. `check_t10_cube_face_table.py` reproduces this exactly
(cross-checked against the controller's own `auto_table_ring.py`, byte-
for-byte identical top-weight equations for n=4 and n=5) and extends it,
for the first time, to n=7 and n=8 -- using the SAME 19-weight walk on the
SAME full 57-parameter form, with P_n from section 2 (not from any
closed-form shortcut) and the complete lower-mode sum of section 1.

Result (fast default tier reproduces n=4,5 in under 2 s; `--full`
reproduces all four in about 3 minutes; every entry below is a literal
program output, not a hand transcription):

| weight | n=4 forces | n=5 forces | n=7 forces | n=8 forces |
|---|---|---|---|---|
| (9,8) | v11 | v11 | v11 | v11 |
| (8,7) | x9 | x9 | x9 | x9 |
| (7,6) | z8 | z8 | z8 | z8 |
| (6,5) | u7 | u7 | u7 | u7 |
| (5,4) | y5 | y5 | y5 | y5 |
| (9,7) | v10 | v10 | v10 | v10 |
| (4,3) .. (3,1) | STOP (w4,x8) | STOP (w4,x8; different eq. at (3,2)+) | STOP (w4,x8) | STOP (x8 only) |

The six ordinary cube cuts force the SAME NAMED coefficient, in the SAME
ORDER, for all four n -- confirming and extending the T10 evidence of
`s-coordinate-reduction.md` section 7 ("the ordinary cube cuts are
n-independent in their conclusions while their equations are not") to
n=7, 8. The exact top equations (all different across n, as predicted):

    n=4 (4,3): 52*w4*x8*(w4^2+9*x8)/81
    n=5 (4,3): 260*(w4^4+9*w4^2*x8+27*x8^2)/81   [(7,5): 65*w4*x8*(w4^2+18*x8)/81]
    n=7 (4,3): 91*w4*x8*(w4^4+12*w4^2*x8+54*x8^2)/729
    n=8 (4,3): 104*x8*(7*w4^6+90*w4^4*x8+405*w4^2*x8^2+810*x8^3)/6561

n=4, n=5 (at its second equation, (7,5)) and n=7 share the shape
w4*x8*(homogeneous in w4^2, x8) -- matching the note's own report that
"the only common zero is w4=x8=0" via a resultant, i.e. w4 and x8 are
forced to vanish TOGETHER, not separately, by a mechanism this simple
pure-power walker cannot certify (a genuine cube-face lemma at (4,3) is
needed, already supplied by `s-coordinate-reduction.md` section 7's
resultant check for n=4,5). **n=8 breaks this pattern**: its (4,3)
equation is `104*x8*(7w4^6+90w4^4 x8+405w4^2 x8^2+810x8^3)`, and w4 is
NOT a common factor of the bracket (its w4^0 term 810x8^3 is nonzero) --
sympy's own `factor_list` was asked to pull out every common factor and
only found x8. This is a place where the n=4,5,7 pattern did NOT
extrapolate to n=8; the joint w4=x8=0 conclusion for n=8, if true, needs
a different (degree-6) resultant, not a restatement of the n<8 one.

## 4. The three Lemma T weights: (3,2), (2,1), (3,1)

At these three weights the note's own mechanism is different: face(A)
there is a genuine SQUAREFREE cubic in the surviving free coefficient
(e, b, f respectively), so the naive "the top form must be a perfect
power of the SAME base" argument is vacuous (a squarefree cubic raised to
the n/3 power is still consistent with a squarefree top form for A) and
Section 2's separate two-digit pole-counting lemma (using the WEIGHTS L,
K of B, C, not just the top form of A) is what excludes e, b, f != 0 in
the audited (3,4)/(3,5) proofs -- not a cut of this table's simple kind.
This table's walker never reaches a fresh test there for any of the four
n (it is still stuck on the earlier w4, x8 joint condition, see section
3), which is the CORRECT and expected behavior: these three weights are
not "ordinary cube cuts" and this control does not claim to resolve them.

Independently of the stuck walker, `check_t10_cube_face_table.py` computes
face(A) at (3,2) directly from the full form (A does not depend on n at
all, so this is one computation for all four n):

    PASS P7: face(A) at grading (3,2) is exactly e*r^3 - r*w^3
             = r^3*(e - v^3), v = w/r^(2/3)

matching the note's stated root face exactly. (The (2,1) and (3,1) faces,
bv-v^3 and f-v^3, follow by the same one-line computation on A alone and
were not re-run since A is n-independent and this exact identity is
already what the audited note states and uses.)

## 5. The K-side correction: what "naive" would mean, and where it fails

The h2i(m5,n7) review (FAILED, `controller-uniform/reviews/h2i-m5n7-sonnet.md`)
found that at one probed weight, the naive identity K = H^(n/m) (H=face(F),
K=face(G)) is FALSE: with H=-v^15+p, the actual K is -v^21+(7/5)p v^6 (not
-v^21), and the coupled Euler relation m H K' - n H' K = 5 H K' - 7 H' K
equals 42 p^2 v^5, NOT zero. Any argument that silently assumed K=H^(n/m)
at that weight was using an unproved identity.

R1 of `m3-weighted-collapse-and-pole-endgame.md` addresses exactly this
for m=3: "F^(n/3)=M^n(1+eps)^(n/3) with eps=(M B_*+C_*)/M^3=O(v^(-4))".
This is proved here directly from the definitions, not merely asserted:

    PASS P6: deg_w(A)=3, deg_w(B)=2, deg_w(C)=2 => B/A^2, C/A^3 =
             O(w^-4), O(w^-7): eps is O(w^-4) for every m=3 chart,
             independent of n and of the (a_w,b_w) grading

(B/A^2 = O(w^(2-6)) = O(w^-4) and C/A^3 = O(w^(2-9)) = O(w^-7) because
deg_w(A) = 3 while deg_w(B), deg_w(C) <= 2 -- a one-line consequence of the
degree bounds already recorded in section 1, true for EVERY n and EVERY
grading since it is a statement about A, B, C themselves, not about G.
This is R1's claim, proved for m=3.)

This valuation fact is real, but it is NOT by itself the reason the six
ordinary cube cuts come out clean: a direct check of the individual terms
of P4 at grading (3,2) (H=e-v^3, "naive" top weight of G_4 = 4*9=36) gives

    wt(A^4)=36 (naive), wt(A^2 B)=39, wt(A C)=42, wt(B^2)=42

i.e. the B, C cross-terms EXCEED the naive top weight at this low-b_w
grading, because B, C carry high r-degree freedom (deg <= 7, 11) that
outweighs their lower w-degree once r is weighted more heavily than w.
This is a DIFFERENT mechanism from the eps=O(w^-4) statement (that one is
at FIXED r, w -> infinity; the grading (3,2) scales r and w together). My
initial prediction -- that R1's margin alone would make the naive face
identity safe at every one of the 19 table weights -- is WRONG as stated;
what actually keeps the six ordinary cuts clean is that, by the time the
walker reaches each of them, the HIGHER coefficients that would otherwise
contaminate the face (v11, x9, ... in the order the table forces them)
have already been eliminated by the PRECEDING cuts. This is exactly why
`m3-weighted-collapse-and-pole-endgame.md` insists the cuts be read "in
the stated order" (its R4) -- confirmed here computationally, not merely
asserted. The coupled Euler relation is not silently assumed anywhere in
section 3's own six cuts: each is a bare vanishing of a single pure-power
coefficient of the FULL (uncontaminated-by-assumption) J(F,G), which is a
strictly stronger and cleaner statement than checking m H K' - n H' K = 0
against an assumed K.

## Controls

- Completion control f+alpha w: fails descent (not in the chart at all);
  not an admissible input to this table.
- Max's finite-row family: violates the prescribed leading form (wrong
  q); does not apply.
- (32,48) near-Keller control: fails J_11 != 0, outside kappa != 0 scope;
  does not apply.
- Extreme-row control: nonzero row 2; fails the required top forms; does
  not apply.
- Jacobian-zero compositions, P=x+y^n, Q=y+P^k: kappa=0, outside scope.
- Abhyankar weight-(1,0) control C=x^2 y(y+1)^3, D=xy(y+1): has neither
  the source -kappa(r+w) nor coprime H^m, H^n top forms of this chart, so
  it cannot be posed in this coordinate system at all; it refutes only a
  "leading coefficient is a perfect power" step that omits J=-kappa w, the
  top forms, and gcd(m,n)=1 -- every forced coefficient above is derived
  from the actual J(F,G)+kappa(r+w) built from A,B,C with these top forms
  and (m,n)=(3,n), gcd(3,n)=1 for n=4,5,7,8, so this control does not
  apply here either.

## First gap

None claimed: this note is a computational control (T10), not a proof
step. No r-collapse, uniform theorem, or B>20 statement follows from it.
The open items it surfaces for whoever works H2(i)/H2(ii) at m=3 next:
(a) the n=8 (4,3) equation does not share the n=4,5,7 w4*x8-product shape,
so its joint zero (if any) needs its own resultant; (b) the three Lemma T
weights are not reached by this table's mechanism for any n, by
construction -- Section 2's own two-digit lemma (or its section 4/3b
analogues) remains the only route past them.
