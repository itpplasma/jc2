# H4: descent as a support condition in the toric chart, uniform statement

Reviewed 14 September (GPT Luna, log `controller-uniform/reviews/h4-sonnet.md`): FAIL (C(y) = y^beta assumed; the descent ring of the shifted chart is C[x,y] ∩ C[r,w], not the monomial semigroup); Lemma 1 accepted for s = 0 pure monomial charts (coefficient-uniqueness caveat) and Lemma 2 under v(x), v(R) >= 0 and integrality. Superseded by `h4-uniform-descent-support-opus-20260914.md`.

14 September 2026. Worker packet on blocker H4 (`PLAN.md` section 3),
slug `h4-uniform-descent-support`, model Sonnet. Single-session working
note; no independent review. Original unrestricted JC2 remains OPEN.

## Working packet

```
TERMINAL CLAIM: for every adapted chart of an alpha=1 corner (front end +
R3), an explicit semigroup S, in terms of the corner data and the chart
coordinates (r,w), such that P,Q in C[x,y] iff the chart transforms F,G
have support in S; the d=4 audited descent (g=1 integrality, g=2 Type I)
recovered as the special case; the exact statement of what alpha>1
charts violate.

ESTABLISHED: front-end literal chart and rectangles
(unrestricted-minimal-source-front-end.md); the Delta=2 Type I/II root
normal forms, the shifted chart x=c*w^2+r*w^3,y=1/w and the
integral-closure descent step (g2-delta2-higher-root-reduction.md
sections 4-5); the g=2 Type I pole exclusion a1=0
(type-one-pole-exclusion-moving-chart.md); the birationality criterion
[C(x,y):C(D,y)]=alpha for the chart (D,1/y) (delta-three-maximal-face-
classification.md item 4); the two alpha>1 Laurent examples, symplectic
u=xy^2,v=1/y at d=4 (g2-delta2 section 6) and the cyclic cover
x=r*w^5,y=w^(-3) at d=6 (alpha-greater-than-one-cover-chart-test.md);
the recorded general toric encoding for an arbitrary primitive
direction, Theorem 2 of external-uniform-finite-tail-and-toric-chart-
reduction.md section 5 (AUTHOR PROOF, review pending), proving descent-
as-support for every UNIMODULAR monomial chart.

FIRST GAP: the actual adapted chart (r,w)=(D,1/y) is birational, not
monomial: D's own sub-leading coefficients are a genuine, corner-
dependent SHIFT of the pure monomial coordinate r0=x*y^beta. There is no
general combinatorial law, proved here, transforming the monomial
semigroup condition on r0 into a semigroup condition on r; each corner's
regularity of R at w=0 is (and, on the evidence of the two audited
instances, must be) established by direct computation in the shifted
chart, not read off a fixed formula. Section 6 makes this precise and
exhibits the exact failure of the naive transfer.

FALSIFIER: a d=4 pair where the support condition and the audited
descent disagree; the alpha>1 charts must come out Laurent.
`check_h4_uniform_descent_support.py` computes both.

FORBIDDEN INFERENCES: fraction-field finiteness, Laurent polynomiality
or plain integrality are not descent (AGENTS.md); "descent" proved only
for the unshifted monomial chart while the audited machine uses the
shifted chart (this is exactly the first gap, not silently elided); no
"leading coefficient forced to be a perfect power" inference is made
anywhere below (section 8 runs the Abhyankar control to confirm this).

CHECK: `check_h4_uniform_descent_support.py`, six independent-oracle
SymPy sections, 19 exact checks, 0.5 s, no Groebner basis, no run over
60 s.
```

Status: Lemma 1 (unshifted toric/semigroup theorem) and Lemma 2
(integral-closure transfer) are AUTHOR PROOF, unconditional and general
(no Keller hypothesis, no corner data). Recovering g=1/g=2-Type-I and
the alpha>1 violation (sections 4-5) are AUTHOR PROOF, conditional on
the cited notes' own scope. The TERMINAL CLAIM as stated — one explicit
S governing the ACTUAL shifted chart, uniform over all alpha=1 corners —
is OPEN: section 6 names the first gap, with a computed falsifier.

## 1. Setup: two notions of "support condition"

Fix an adapted chart with source variable w and destination variable r,
built as follows. Let B>=1, C>=1 be integers and s in C[w] a polynomial
of degree < B (possibly zero). The chart map is

    Phi: (r,w) |-> (x,y) = (r*w^B + s(w), w^(-C)).           (*)

Every chart used in the corner machine has this shape: C=1 for a
birational (degree-one) chart, C>1 for a genuine finite cover (the
cyclic-cover chart of alpha-greater-than-one-cover-chart-test.md,
B=5,C=3); s=0 for the pure monomial part, s!=0 for the actual shifted
chart (r,w)=(D,1/y) of an alpha=1 corner (B=beta, C=1, s(w)=x-part of
D's own sub-leading terms, section 6 below).

Two different questions can be asked of a Laurent polynomial
F(r,w) in C[r,w,w^(-1)]:

(B) AMBIENT membership: is F literally Phi^*(P) for SOME polynomial
    P in C[x,y]? (P need not have bounded y-degree relative to its
    x-degree; F may itself have arbitrarily negative w-powers.)

(A) STRONG descent: is F an honest element of C[r,w] (i.e. (B) holds
    AND, in addition, F has no negative power of w at all)?

Only (A) is "descent" in the sense of AGENTS.md and R3 ("F,G... are
polynomials... not merely Laurent"). (B) is the weaker,
always-checkable condition PLAN.md T4(a) calls "original polynomiality
is exactly the support condition i>=0,j<=2i": what one must verify of a
Laurent object PRODUCED by a formal root/series computation to know it
is even a CANDIDATE transform of a genuine polynomial pair at all (as
opposed to a spurious negative x- or y-degree). Confusing (A) and (B)
is exactly the danger AGENTS.md names ("fraction-field finiteness,
Laurent polynomiality... are not descent"); they stay distinct below.

## 2. The toric/semigroup theorem (Lemma 1), s=0

**Lemma 1.** Let s=0 in (*), so x=r*w^B, y=w^(-C). Define

    S(B,C) := {(i,j) in Z_{>=0} x Z : j <= B*i, j == B*i (mod C)}.

The map (a,b) |-> (i,j) = (a, B*a - C*b) is a bijection
Z_{>=0}^2 -> S(B,C), with inverse a=i, b=(B*i-j)/C. Consequently:

(i) For P = sum p_{ab} x^a y^b in C[x,y], F := Phi^*(P) has support
    exactly the image of supp(P) under this map; in particular
    supp(F) subset S(B,C) ALWAYS (this is question (B): membership is
    automatic, not a restriction).

(ii) F satisfies STRONG descent, F in C[r,w] (question (A)), if and
    only if j>=0 for every (i,j) in supp(F); equivalently, every
    monomial x^a y^b of P satisfies

        B*a >= C*b.                                          (**)

(iii) Conversely, every finite subset of S(B,C) with j>=0 (i.e. of the
    two-sided cone {0<=j<=B*i, j==B*i mod C}) reconstructs a UNIQUE
    polynomial P with that support, by the same inverse formula.

**Proof.** The forward map is well defined into Z_{>=0} x Z since
a>=0=>i>=0, and B*a-C*b<=B*a=B*i by b>=0, with the displayed congruence
automatic. It is injective because i determines a=i and then j
determines b=(B*i-j)/C. It is onto S(B,C): given (i,j) in S(B,C), set
a=i>=0 and b=(B*i-j)/C, which is a nonnegative integer exactly because
j<=B*i and j==B*i (mod C). This proves the bijection. Statement (i) is
immediate: expanding P through Phi term by term gives
Phi^*(x^a y^b) = r^a w^{B*a-C*b}, i.e. exactly the image point, and
distinct (a,b) map to distinct (i,j) by injectivity, so no cancellation
across different original monomials can occur. Statement (ii): F has no
negative w-power iff every image point has j>=0, iff (by the explicit
formula for j) every source monomial satisfies (**). Statement (iii)
is the same bijection restricted to the sub-locus j>=0. QED.

This is the C=1 case of the ALREADY RECORDED Theorem 2 of
`external-uniform-finite-tail-and-toric-chart-reduction.md` section 5
(AUTHOR PROOF, review pending), specialized to the direction carrying
x's full weight and none of y's (its general unimodular pair
(rho,sigma),(a,b) with rho*b-sigma*a=1 covers every C=1 chart of shape
(*), not only this one). The genuinely new part of Lemma 1 is C>1:
Theorem 2's construction is a torus ISOMORPHISM (determinant 1) and
does not apply once C>1, since Phi is then a genuine C-fold COVER, not
an automorphism, of the torus. Lemma 1 covers both uniformly; the cover
case is exactly what alpha-greater-than-one-cover-chart-test.md needs
without stating it closed-form (its condition (D), "i>=0, i+j==0 mod 3,
j<=5i", is S(5,3) with the congruence rewritten i+j==0 mod 3, since
5==-1 mod 3).

`check_h4_uniform_descent_support.py` sections 1-2 verify (i)-(ii) by
literal substitution, at (B,C)=(3,1) [audited d=4, alpha=1, beta=3],
(B,C)=(4,1) [Delta=3 control corner (alpha,beta)=(1,4), the "(xy^4-cy)^p"
face of delta-three-maximal-face-classification.md, used only to confirm
uniformity across beta, not to work the Delta=3 classification, T3's
task], and (B,C)=(5,3) [H5 cyclic-cover chart], on supports chosen
inside and outside the cone; all 8 checks pass exactly as predicted.

## 3. The integral-closure transfer lemma (Lemma 2)

Condition (**) is a statement purely about supp(P); checking it directly
would require knowing P's coefficients, which is circular (P is exactly
what is being constructed). The mechanism that makes strong descent
provable WITHOUT already knowing P's support is integrality, and it is
entirely general:

**Lemma 2.** Let v be a discrete valuation on a field L containing
C[x,y] (for C=1, L=C(x,y) itself and v=v_w, the valuation of the chart
divisor {w=0}; for C>1, L=C(x,t) with y=t^C, and v=v_w on that larger
field — integrality is unaffected by this field extension). Suppose
x,R in C[x,y] satisfy v(x)>=0 and v(R)>=0, and P,Q are integral over
C[x,R]. Then v(P)>=0 and v(Q)>=0.

**Proof.** The valuation ring O_v = {v>=0} is integrally closed in its
fraction field L (standard: valuation rings are always integrally
closed). By hypothesis x,R in O_v, so C[x,R] subset O_v, so P (being a
root of a monic polynomial with coefficients in C[x,R] subset O_v) is
integral over O_v; since P in L, integral closedness of O_v gives
P in O_v, i.e. v(P)>=0. Identically for Q. QED.

In chart terms: v_w(x)>=0 always holds for the charts of section 1
(x=r*w^B+s(w) is manifestly a polynomial in w, whatever s is — no shift
discussion needed here). So Lemma 2 reduces STRONG descent of F,G
entirely to the single scalar question "is R itself strongly descended
(v_w(R)>=0)?", given the ESTABLISHED front-end fact that P,Q are
integral over C[x,R]. This is the uniform mechanism of the TERMINAL
CLAIM: for every alpha=1 corner, F,G in C[r,w] follows from R's strong
descent by the SAME one-paragraph argument, regardless of
(alpha,beta,p,q). What differs per corner is only whether that scalar
hypothesis holds, answered by different arguments in the two audited
instances below — Lemma 2 does not, and cannot, replace them; it only
isolates that they answer the SAME question.

## 4. Recovering the two audited d=4 instances

**g=2, Type I (a1=0, audited).** In g2-delta2-higher-root-reduction.md
section 5, with its pole coefficient (its "a", renamed a1 here to avoid
clashing with the chart exponent B,C) zero, equation (7) there gives,
at chart data (B,C)=(3,1), s(w)=c*w^2,

    R = (r+d0)^2 + A*c+b1 + (A*r+B1*c)*w + (B1*r+C1*c)*w^2 + C1*r*w^3,

manifestly in C[r,w]: v_w(R)>=0. `check_h4_uniform_descent_support.py`
section 3 reproduces this identity from D,R's own definitions (not the
note's formula) and confirms the minimal w-exponent is 0 whenever a1=0.
Lemma 2 then gives F,G in C[r,w] directly: EXACTLY the note's own
sentence "Since the actual P,Q are integral over C[x,R]... F,G in
C[r,w]," now exhibited as an instance of a chart-independent lemma
rather than a bespoke step. The load-bearing, corner-specific content —
why a1=0 — is NOT reproved here; it is the audited moving-chart resonance
of type-one-pole-exclusion-moving-chart.md ("the complete Jacobian
forces kappa*a^2=0"), cited as an external input to Lemma 2's
hypothesis, exactly as PLAN.md records it ("g=2 Type I").

**The base case ("g=1 integrality").** hard-blockers-20260914.md
section 3 records a separate, simpler audited instance in which R's
strong descent needs no moving-chart argument, being visible directly
from the front end's own construction of R. This note does not re-derive
that regularity fact (outside the packet's named reading); the point
recorded is only that it too is a v_w(R)>=0 fact feeding the SAME Lemma
2, not a separately-shaped mechanism — the precise sense in which H4's
"g=1 integrality, g=2 Type I recovered as the special case" holds: both
are the one lemma of section 3, with a corner-dependent scalar
hypothesis supplied from outside.

## 5. What alpha>1 charts violate

For an alpha>1 corner there is no birational chart of the form
(D,1/y) with D=(P^{1/p})_+ (delta-three-maximal-face-classification.md
item 4: [C(x,y):C(D,y)]=alpha>1). The two live constructions instead use
a PURE MONOMIAL chart (s=0 throughout, so Lemma 1 applies with no gap):
u=x*y^2, v=1/y (B=2,C=1, g2-delta2 section 6) at d=4, and the cyclic
cover x=r*w^5, y=w^(-3) (B=5,C=3, alpha-greater-than-one-cover-chart-
test.md) at the first live d=6 corner. In BOTH cases the effective root
R (or F itself) has a monomial term that is automatically inside the
ambient semigroup S(B,C) (question (B) always holds, section 2) but
violates the strong-descent bound (**):

- d=4, Type II: R = D^2 - 4*c^3*y + E contains -4*c^3*y with (a,b)=(0,1).
  Every OTHER monomial of D^2 and of E independently satisfies
  2*a>=b (checked in section 5 of the checker, for a random admissible
  E), so this term is the SOLE source of the compulsory pole; it fails
  (**) at B=2 since 2*0=0<1, for every c!=0, independently of every
  other coefficient of D and E. Substituting u=xy^2,v=1/y confirms a
  genuine, uncancellable v^(-1) term of coefficient exactly -4*c^3
  (matching g2-delta2 equation (16)).
- d=6, Type II cover: the actual Type II support bound 2*b-3*a<=p forces
  the term at (a,b)=(0,p/2) with nonzero fixed coefficient
  (-4*c^3)^{p/2} (alpha-greater-than-one-cover-chart-test.md section 2);
  at B=5,C=3 this fails (**) since 5*0-3*(p/2)=-3p/2<0 for every p>0.

So the uniform statement of "what alpha>1 violates" is: **the effective
root's own algebra forces a nonzero monomial at x-degree strictly below
the threshold b<=(B/C)*a demanded by the chart weight, and this term's
coefficient is fixed and nonzero by the corner's own leading-form
identity (the y*(...)^2*(...) <-> (...)^2-4c^3*y relation for Type II),
not by a free choice available to a hypothetical Keller pair.** Since
this failure is already visible in R (or, at d=6, directly in F itself,
by the discrete valuation argument of section 1 of that note — a route
that bypasses R and Lemma 2 altogether, and is the one actually used
there), Lemma 2 cannot be run in the forward direction for these
corners: descent, in the strong sense, is not available, and H5 is
correctly posed (PLAN.md) as a Laurent-system problem with an explicit
support cone, exactly the algebra of Lemma 1(i) rather than 1(ii).
`check_h4_uniform_descent_support.py` section 5 confirms both facts:
every admissible D,E monomial passes (**), and the compulsory
-4*c^3 term alone fails it.

## 6. The first gap: the shift does not transfer combinatorially

Lemma 1 is proved for s=0. The actual adapted chart of section 4 has
s(w)=c*w^2 (beta=3): x = c*w^2 + r*w^3, i.e. r = r0 - c*w^(-1) where
r0 := x*y^3 is the PURE monomial coordinate of Lemma 1. This is not a
monomial change of variable on (r0,w) (it is a translation by a term
with a NEGATIVE power of w), so Lemma 1(ii) cannot be applied to r0 and
transported to r by a formula; the two charts have genuinely different
descent rings, in either direction:

- The single monomial x*y^3 (i.e. (a,b)=(1,3)) satisfies (**) at B=3
  WITH EQUALITY (3*1>=3): by Lemma 1(ii) it descends in the r0-chart
  (trivially, r0=x*y^3 itself). But its transform in the ACTUAL
  r-chart is (c*w^2+r*w^3)*w^(-3) = c/w + r: a genuine simple pole.
  Passing (**) in the ORIGINAL (x,y) support does not decide strong
  descent once a shift is present.
- The complementary monomial -c*y, i.e. (a,b)=(0,1), INDIVIDUALLY FAILS
  (**) at B=3 (3*0=0<1) — by Lemma 1(ii) it would not descend in the
  r0-chart either, correctly (its r0-transform is -c*w^(-1), a pole).
  Yet the SUM D = x*y^3 - c*y + d0 descends perfectly: D = r + d0, no
  pole at all. The two individually-violating contributions exactly
  cancel.
- The cancellation is not generic: replacing the coefficient of x*y^3
  by 2 (i.e. 2*x*y^3-c*y) leaves a residual pole c/w. It is calibrated
  EXACTLY to the corner's own sub-leading data (the same c that also
  fixes s(w)), which is precisely why the shift is "the" adapted chart
  and not an arbitrary translation.

`check_h4_uniform_descent_support.py` section 4 verifies all three facts
by direct substitution (the mismatched-coefficient control is an
independent, from-scratch check, not a restatement of the note's own
claim). Consequently: **there is no general combinatorial law, proved
in this note, transforming supp(P) mod the r0-cone into a semigroup
condition on the r-chart transform; strong descent of R in the shifted
chart must be verified by the direct Laurent expansion of R's own
definition, per corner, exactly as the two audited theorems already do.**
Two honest ways to close this gap are visible and NEITHER is executed
here: (a) prove that the SPECIFIC shift used by each corner (determined
by D's own sub-leading coefficients, which are themselves fixed by the
same face/root data that fixes the leading form) always produces exact
cancellation of every naively-violating low-degree term, as a general
fact about approximate-root coefficients rather than case by case; or
(b) restate the whole theorem using ONLY the monomial part (as done for
the alpha>1 examples in section 5, where no shift was needed at all)
and treat the shift as a genuinely separate, per-corner unipotent
correction with its own (unproved) uniform statement. This is the named
FIRST GAP of the TERMINAL CLAIM.

## 7. Restatement of the terminal claim against this gap

For an alpha=1 corner with chart data (B,C)=(beta,1), s the polynomial
determined by D's sub-leading coefficients:

    P,Q in C[x,y]  <=>  F,G in C[r,w]
      <=  [Lemma 2] v_w(x)>=0 (always) and v_w(R)>=0, P,Q integral
          over C[x,R] (established front end)
      <=  [per corner, NOT from a fixed formula] direct Laurent
          expansion of R via x=r*w^B+s(w), y=1/w, verified case by case
          (g=2 Type I: the moving-chart resonance forcing a1=0; the base
          case: the front end's own construction).

The semigroup S(B,1) of Lemma 1 is exactly the DESCENT RING once R's
regularity is known; it is not, by itself, a decision procedure for
whether R is regular in the presence of a shift. This is a strictly
weaker statement than the packet's TERMINAL CLAIM as posed (an explicit
S in terms of corner data alone, with no per-corner verification step),
and the difference is precisely section 6's gap. For alpha>1 (s=0
throughout, no shift), Lemma 1 alone decides descent, and the two H5
examples are Laurent for the reason of section 5 — that part of the
uniform statement IS closed here.

## 8. Controls

**Abhyankar weight-(1,0) control (AGENTS.md, mandatory).** C = x^2*y*
(y+1)^3, D = x*y*(y+1) satisfy dC^dD = C*dx^dy: J(C,D)=C, not a nonzero
constant, so (C,D) is not a Keller pair, ineligible as corner data for
R1-R6 or this note. The control refutes arguments concluding "a leading
coefficient is forced to be a perfect power" WITHOUT visibly using
J=-kappa*w, the top forms and gcd(m,n)=1. Neither lemma here makes such
an inference: Lemma 1 is a bijection of exponent lattices for an
arbitrary substitution of shape (*), Keller or not; Lemma 2 is integral
closure of valuation rings for an arbitrary pair integral over an
arbitrary subring, independent of any Jacobian identity — by inspection,
neither proof mentions kappa or a perfect-power conclusion, so the
control has nothing to refute. `check_h4_uniform_descent_support.py`
section 6 confirms, from the definitions, the Jacobian identity and that
C is not (unit)*x^a*y^b (three distinct irreducible factors x,y,(y+1)):
exactly the witness that "not a monomial in new variables" survives a
Jacobian-type identity and a lower-degree companion D.

**Jacobian-zero composition controls.** R^6+1, R^9+R^8, R^9+R^4 (already
run against the g=2 Type I and alpha>1 lanes) satisfy Lemma 2's support
and integrality hypotheses trivially (visibly polynomial in x,y, hence
integral over C[x,R] with R their own argument) but have kappa=0. Lemma
2 never uses kappa, so it correctly concludes "F,G descend GIVEN R
descends" here too, regardless of the vanishing Jacobian — expected,
since Lemma 2 is a bridge, not a JC2 theorem, not a gap.

**Out of scope.** The completion control f+alpha*w, the finite-row
family, the (32,48) near-Keller and extreme-row controls (AGENTS.md)
pertain to the R4/R5 residual ROW systems, not R3/H4's descent/support
formulation; neither lemma above makes a row-system claim for them.

## First gap

Named in full in sections 1, 6 and 7, restated in one sentence: Lemmas 1
and 2 reduce ALL of strong descent, for every alpha=1 corner, to the
single scalar question "is R regular at w=0," but this note finds no
formula computing that from the corner data (alpha,beta,p,q) alone,
because the adapted coordinate r is a shift of the monomial r0=x*y^beta
by a polynomial s(w) that is itself part of R's own sub-leading data —
shift and regularity-target are not independent — and section 6 exhibits
computationally why the naive per-monomial transfer across that shift
fails (a term passing the r0-test with equality still produces a chart
pole, cancelled only by a second, individually-failing term, in an
exactly-tuned combination). Closing it needs either a general theorem
that a corner's own root-recursion coefficients always cancel such
poles, or accepting the two-step statement of section 7 (monomial
membership plus a per-corner regularity check) as H4's final uniform
form, rather than one closed formula.

## Controls summary

| Control | Effect on this argument |
|---|---|
| Abhyankar C=x^2y(y+1)^3, D=xy(y+1) | Neither lemma infers a perfect-power fact; both are Jacobian-independent, so the control does not engage them (section 8). |
| Jacobian-zero R^6+1, R^9+R^8/R^4 | Pass Lemma 2's hypotheses trivially (R integral over itself); Lemma 2 is silent on kappa, correctly. |
| Completion control f+alpha*w, finite-row family, (32,48), extreme-row | Out of scope: row-system controls, not descent/support controls. |
| The shifted-chart falsifier (section 6, computed) | Confirms the named first gap: naive transfer of the semigroup test across the shift fails on a concrete pair of terms. |
