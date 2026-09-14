# T3: descent per chart for the thirteen Delta=3 alpha=1 types

14 September 2026. Worker packet T3 (`PLAN.md` section 4, feeds H4), slug
`t3-delta3-descent`, model Sonnet. OPEN/CONDITIONAL throughout: this note
proves no new blocker-level mathematics and settles no emptiness question;
it is the mechanical package instructing which of the thirteen Delta=3,
alpha=1 charts of `delta-three-maximal-face-classification.md` are forced
into H4's polynomial-descent machinery and which are open or Laurent.
Original unrestricted JC2 remains OPEN. Checker:
`check_t3_delta3_descent.py` (predictions P1-P6, all PASS, under 30 s).

```
TERMINAL CLAIM: for each of the thirteen Delta=3 types with alpha=1: the
chart (D,1/y) (C, B, mu, beta=4 from the face data), the descent ring A
of the H4 theorem, and the descent decision -- C(y)=y^4 forced (name the
face datum) with the literal transforms in A conditional on the H4
pole/Taylor test, or C(y)!=y^4 possible and the chart is at best Laurent.
For alpha>1: Laurent, with the support cone. Nothing about emptiness.

ESTABLISHED: delta-three-maximal-face-classification.md (audited,
CONDITIONAL-PASS at face scope): the ten K=1 and three K=2 types, their
l,r,S_i multiplicity-table formulas (8)-(14), the corner arithmetic (7)
alpha*delta=3h-K, beta*delta=3e-K, the full-window fact nu|g, and
D=x*C(y)+B(y) with C monic of degree beta for every alpha=1 corner.
h4-uniform-descent-support-opus-20260914.md (PROVED HERE at scope):
Theorem 1 (Laurent/valuative description of C[x,y] cap C[r,w,w^-1] and
cap C[r,w]), Theorem 2 (descent of a Keller pair forces C(y)=y^beta),
Theorem 3 (descent ring A=C[g_0..g_mu], g_k=r*w^k-[w^k*B(1/w)]_{>=0}),
Proposition 4 (Taylor criterion), Corollary 5 (F,G in A once C=y^beta and
v_0(R)>=0), Lemma 6 (Kummer degree h_K=1 forces C=y^beta), section 7
(alpha>1 is a cover chart, ambient semigroup, Laurent). g2-delta2-
higher-root-reduction.md section 5 (the model: Type I a=0 gives a genuine
descended chart, Type II gives a compulsory simple pole -- both audited,
Delta=2, beta=3). alpha-greater-than-one-cover-chart-test.md (alpha>1 is
a Laurent cover chart with compulsory negative rows).

FIRST GAP: named per type below (section "First gap"). No note in the
reading list computes the pole order of R=(P^{g/p})_+ at w=0 for any
Delta=3, beta=4, g>=2 corner (the only audited pole computation of this
kind is g2-delta2's own Delta=2, beta=3, g=2 Type I, via a dedicated
note with no Delta=3 analogue), and no note determines the Kummer degree
h_K for a Delta=3, beta=4, g=1 corner beyond d=4 (H4's own stated first
gap). Both gaps are used here, not closed.

FALSIFIER: a type whose alpha=1 witness admits g=1 that is not {1,II,
2,A}; a computed nu that does not divide the classification's own g in
its witness row; a face F, built by direct substitution from (l,r,S_i),
whose top x-degree coefficient is not y^{4p}; a synthetic P with a
genuine w=0 pole that the checker fails to reject from C[r,w]; a
C_0 != 1 synthetic chart in which x is (wrongly) found Laurent-regular.

FORBIDDEN INFERENCES: g>=2 does not by itself give F,G in A (Corollary 5
also needs v_0(R)>=0, unresolved here); the maximal face's own pure top
x-row ([x^p] of the FACE, always y^{beta p} by construction) is not the
same fact as [x^p] of the full P being pure (that is the g>=2 fact or
Lemma 6, a separate input); fraction-field finiteness or Laurent
polynomiality is not descent (AGENTS.md, Theorem 1); a finite scan up to
g<=6 is not a proof that g=1 is impossible for a type -- the g-forcing
lemma below is proved from nu|g and the multiplicity-table nu-formulas,
not read off the classification's g<=6 table.

CHECK: check_t3_delta3_descent.py. Independent oracle throughout: F is
built from (l,r,S_i) by direct expansion, not by copying a formula; nu
is recomputed from its definition (8) nu=p/gcd(p,r,S_1,...,S_s), not
from the multiplicity-table shortcut; descent is decided by literal
substitution x=(r*w^4-Bt(w))/Ct(w), y=1/w and asking SymPy whether the
result is a polynomial (the h4-opus checker's own oracle convention).
No Groebner basis, no run over 60 s.
```

## 1. Common chart setup (beta=4 fixed)

Delta=3, alpha=1 forces beta=4 for every one of the thirteen types
("Exactly when the chart (D,1/y) is birational", delta-three note). Fix
the alpha=1 witness `(h,delta,g)` given by the classification's own
table ("No one of the thirteen resonance types intrinsically forces
alpha>1...") for each type; `e=h+delta`. D=x*C(y)+B(y), C monic of
degree exactly 4 (leading y-term x*y^4, general fact, not type-specific).
Write mu=ord_{y=0}C, C=y^mu*C_0(y), C_0(0)!=0. The chart is (1) of the H4
note:

    r=D-b_0, w=1/y, Ct(w)=w^4*C(1/w), Bt(w)=w^4*(B(1/w)-b_0),
    x=(r*w^4-Bt(w))/Ct(w), y=1/w.

By Theorem 2, a Keller pair descends only if C_0=1 (mu=4, C=y^4); by
Corollary 5, given C=y^4 descent further needs v_0(R)>=0 for
R=(P^{g/p})_+ (automatic, R=r+b_0, when g=1; a genuine per-corner
question when g>=2, since R is then a higher, non-trivial root -- the
only audited instance is g2-delta2's own Delta=2 example, not
transferable here). Given C=y^4, the descent ring is Theorem 3 with
mu=4:

    A = C[g_0,g_1,g_2,g_3,g_4],
    g_k = r*w^k - [w^k*B(1/w)]_{>=0}   (k=0,...,4),

for WHATEVER B(y) (deg<=4) the corner turns out to have; determining B
itself requires the full root D beyond the face and is not attempted
here (a residual computation, explicitly out of packet scope).

## 2. The g-forcing lemma

**Lemma (g-forcing).** At its alpha=1 witness, a Delta=3 type admits an
actual pair with g=1 only if it is Type 1,II or Type 2,A; every other
type forces g>=2 (in fact g>=4, or g>=10, per type below).

**Proof.** The full-window theorem gives nu|g (delta-three note,
established, eq. (8) and surrounding text); it therefore suffices to
show nu=1 exactly at the II and A witnesses and nu>=2 at every other
witness, since g is then a positive multiple of nu. Every free
multiplicity parameter of the classification's tables (k in IV/V, j in
VI/IX/C, t in VII, (k,t-k) in VIII/X) is constrained to lie strictly
between 0 and the corner's own scale (v or V), so it never divides that
scale: for integers 0<k<v, gcd(v,k) is a PROPER divisor of v (v|k is
impossible for 0<k<v), so v/gcd(v,k)>=2. This elementary fact, and the
multiplicity-table nu-formulas of the classification (nu=delta or
delta0 for the parameter-free types I,III,A,B; nu=delta*(v/gcd(...))
or delta0*(V/gcd(...))>=2*delta(or delta0) for the others), give:

| Type | delta or delta0 at witness h | free-parameter ratio >=2? | nu (minimal) | g forced |
|---|---|---|---|---|
| 1,I | delta=2 | no free parameter | 2 | >=2 |
| 1,II | delta0=delta/gcd(delta,2)=1 | no free parameter | 1 | g=1 possible |
| 1,III | delta=2 | no free parameter | 2 | >=2 |
| 1,IV | delta=2 | yes | 4 | >=4 |
| 1,V | delta=2 | yes | 4 | >=4 |
| 1,VI | delta=2 | yes | 4 | >=4 |
| 1,VII | delta0=5 | yes | 10 | >=10 |
| 1,VIII | delta0=5 | yes (two params) | 20 | >=20 |
| 1,IX | delta=5 | yes | 10 | >=10 |
| 1,X | delta=5 | yes (two params) | 20 | >=20 |
| 2,A | delta=1 | no free parameter | 1 | g=1 possible |
| 2,B | delta=7 | no free parameter | 7 | >=7 |
| 2,C | delta=7 | yes | 21 | >=21 |

Every nu>1 forces g>=2 since g is a positive multiple of nu. QED.

Checker independent recomputation: nu is NOT taken from this table; it
is recomputed from definition (8), nu=p/gcd(p,r,S_1,...,S_s), applied to
the explicit (l,r,S_i,p) constructed in section 3 below by direct
substitution into F=x^l*y^r*prod(u-c_i)^{S_i} and matched against this
table (checker P2).

Consequence (Theorem 2 + the g>=2 fact "[x^p]P=y^{beta*p} whenever
alpha>1 or g>1", horizontal-corner-comparison.md (10), audited, cited
via the H4 note): **for the eleven types other than 1,II and 2,A, C(y)
= y^4 is forced whenever alpha=1, unconditionally in g** (no actual
Keller pair of these eleven types at alpha=1 can have g=1, so the g>=2
pure-edge fact always applies). For 1,II and 2,A, C(y)=y^4 is forced
only when the actual pair happens to have g>=2; at g=1 the question is
open (Kummer degree h_K, H4's own first gap, Lemma 6 needs h_K=1 and no
note computes h_K here).

## 3. Explicit face data and descent decision, per type

For each type an explicit minimal-scale instance of (l,r,S_i) is
constructed from the classification's own multiplicity-table formulas
(u=x^h*y^e in every row); p=deg_x(the face)=l+h*sum(S_i) by (7).

| Type | (h,e,delta,K) | (v or V, extra param) | (l,r,S_i) | u | p | nu | C(y) |
|---|---|---|---|---|---|---|---|
| 1,I | (1,3,2,1) | v=1 | (1,5,(1)) | x*y^3 | 2 | 2 | y^4 forced |
| 1,II | (1,3,2,1) | v=1 | (0,2,(2)) | x*y^3 | 2 | 1 | open (g=1) |
| 1,III | (1,3,2,1) | v=1 | (0,2,(1,1)) | x*y^3 | 2 | 2 | y^4 forced |
| 1,IV | (1,3,2,1) | v=2,k=1 | (2,10,(1,1)) | x*y^3 | 4 | 4 | y^4 forced |
| 1,V | (1,3,2,1) | v=2,k=1 | (0,4,(2,1,1)) | x*y^3 | 4 | 4 | y^4 forced |
| 1,VI | (1,3,2,1) | v=2,j=3 | (1,7,(2,1)) | x*y^3 | 4 | 4 | y^4 forced |
| 1,VII | (2,7,5,1) | V=2,t=1 | (0,5,(4,1)) | x^2*y^7 | 10 | 10 | y^4 forced |
| 1,VIII | (2,7,5,1) | V=4,k=1,t-k=1 | (0,10,(8,1,1)) | x^2*y^7 | 20 | 20 | y^4 forced |
| 1,IX | (2,7,5,1) | v=2,j=1 | (0,5,(2,2,1)) | x^2*y^7 | 10 | 10 | y^4 forced |
| 1,X | (2,7,5,1) | v=4,j=2,k=1 | (0,10,(4,4,1,1)) | x^2*y^7 | 20 | 20 | y^4 forced |
| 2,A | (1,2,1,2) | v=1 | (0,2,(1)) | x*y^2 | 1 | 1 | open (g=1) |
| 2,B | (3,10,7,2) | v=1 | (1,8,(2)) | x^3*y^10 | 7 | 7 | y^4 forced |
| 2,C | (3,10,7,2) | v=3,j=2 | (0,14,(6,1)) | x^3*y^10 | 21 | 21 | y^4 forced |

Every row is checked directly (checker P1, P2): F is built by expansion
of x^l*y^r*prod(u-c_i)^{S_i} at generic nonzero distinct c_i, its
x-degree equals p, and [x^p]F=y^{4p} exactly (the face's OWN top row is
automatically pure -- this is a fact about the face, not about the full
polynomial P, and is not by itself the g>=2 pure-edge input used above).

**Decision, eleven forced types (I, III, IV, V, VI, VII, VIII, IX, X,
2,B, 2,C).** C(y)=y^4 unconditionally (section 2). The descent ring is
A=C[g_0,...,g_4] of section 1 for whatever B(y) (deg<=4) the actual
corner has. By Corollary 5, F,G in A **conditional on v_0(R)>=0** for
R=(P^{g/p})_+; this pole condition is not established by any audited
note for a Delta=3, beta=4, g>=2 corner (the g2-delta2 model computes it
only for its own Delta=2, beta=3, g=2 Type I corner, via a dedicated
pole-exclusion note with no analogue here). Checker P4 exhibits, for a
generic symbolic B of degree <=4, both a synthetic P with v_0>=0 (which
the oracle accepts into A) and one with v_0<0 (a genuine w=0 pole, which
the oracle correctly rejects), showing the gap is real: C=y^4 alone does
not decide membership in A.

**Decision, Types 1,II and 2,A.** Since nu=1 for both, g is unconstrained
by the g-forcing lemma; the classification's own g<=6 table already
records both types at g=1,2,3,4,5,6, so g>=2 instances genuinely occur.
At such a g>=2 instance, the same forced-C(y)=y^4 conclusion and the
same v_0(R)>=0 gap as the eleven types above apply. At g=1 (the minimal
instance tabulated, p=2 resp. p=1): R=D=r+b_0 automatically (v_0(R)=0,
no pole ever, Corollary 5's pole hypothesis is vacuous at g=1), so
descent reduces PURELY to C(y)=y^4, i.e. to Kummer degree h_K=1 (Lemma
6). No audited note computes h_K for either corner beyond d=4 (H4's own
first gap, section 3 there); Type 2,A's own g=1 instance is exactly the
"K=e=2" equality stratum of the delta-three note's "Polynomial primitive
root" section, which proves D has no negative x-power (D in C[x,y]) but
does not compute C(y) itself. **Both types are therefore OPEN at g=1:
C(y)=y^4 is neither proved nor refuted; C(y)!=y^4 remains possible, in
which case Theorem 1(i) makes the chart at best Laurent** (checker P5:
a synthetic C_0=y-1 (mu=3) instance of these two types' chart shows x
itself acquires a genuine simple pole at the root w_0=1 of Ct, so no
Keller pair descends there by Theorem 2, matching the "C!=y^beta =>
Laurent, no descent" branch of the TERMINAL CLAIM).

## 4. alpha>1: Laurent, with the support cone

For alpha>1, beta=alpha+3 (Delta=3 fixed) and none of the thirteen
charts is birational ([C(x,y):C(D,y)]=alpha, delta-three note, "Exactly
when..."), so (D,1/y) gives only a degree-alpha subfield and descent
must be stated on an alpha-fold cover, exactly as H4 section 7 and
alpha-greater-than-one-cover-chart-test.md do for their own (non-Delta=3)
example. On the primitive cover y=w^{-alpha} (t=w^{-1} there), if the
leading root has no B(t)-term (the generic, depression-forced case), the
cover chart is

    x = r*w^beta, y = w^{-alpha},

with ambient semigroup image of C[x,y] (a monomial x^a*y^b maps to
r^a*w^{beta*a-alpha*b}) equal to

    C[S], S = {(i,j) : i>=0, j<=beta*i, beta*i-j = 0 mod alpha},

unbounded below in j (checker P6, alpha=2, beta=5 instance: x maps to
r*w^5, a positive power, while a compulsory pure-y face term at the
corner's own leading level maps to a strictly negative w-power exactly
as in the audited alpha>1 example, so F,G are Laurent, never polynomial,
with pole order fixed by the corner's own left face). This is the
general shape only; no specific Delta=3, alpha>1 corner's pole order is
computed here (that is a per-corner H5/H6-style computation, out of this
packet's scope, exactly as for the audited (3,5) example).

## 5. First gap

Two distinct, honestly separate gaps, neither closed by this note:

1. For the eleven forced types (all except 1,II, 2,A): C(y)=y^4 is
   proved unconditionally, but v_0(R)>=0 for the higher root
   R=(P^{g/p})_+ is not established for any Delta=3, beta=4, g>=2
   corner; F,G in A is therefore CONDITIONAL on this unproved pole
   regularity, not proved.
2. For 1,II and 2,A at g=1: whether C(y)=y^4 holds at all is open (this
   is H4's own first gap -- Kummer degree h_K=1 vs 1<h_K<p -- inherited
   here, not resolved); if C(y)!=y^4, the chart is Laurent and no Keller
   pair descends there (Theorem 2), but non-existence of such a Keller
   pair is not asserted.

Nothing about emptiness, existence, or non-existence of an actual Keller
pair of any of the thirteen types is claimed anywhere in this note.

## 6. Controls

| Control | Effect on this note |
|---|---|
| Abhyankar C=x^2*y*(y+1)^3, D=x*y*(y+1), dC^dD=C dx^dy | The g-forcing lemma uses only nu\|g and elementary gcd arithmetic, no Jacobian; Theorem 2 (cited, not reproved) uses only that kappa is a nonzero constant, never a perfect-power inference on a leading coefficient. The control's own top row (p=2,beta=2) is not a square and has Kummer degree 2, so Lemma 6 (cited) is silent on it, exactly as recorded in the H4 note's own control table. |
| g2-delta2 Type II symplectic model (Delta=2, beta=3, g=2) | Confirms the section 3 gap is genuine: even in an AUDITED, worked g>=2 example, the higher root R acquires a compulsory simple pole (v_0(R)=-1) and descent fails outright; nothing here claims the Delta=3 analogue is regular. |
| alpha-greater-than-one-cover-chart-test.md compulsory pole | Directly supports section 4: a pure leading root on a cover chart does not imply polynomial descent; the compulsory negative-row mechanism recorded there is the same one invoked generically in section 4. |
| Finite-row family, completion f+alpha*w, (32,48), extreme-row | Row-system controls of R4/R5; not engaged by a statement about which chart is polynomial versus Laurent. |
| Synthetic C_0=y-1 (checker P5) | Shows a genuine, checkable instance of "C!=y^beta -> pole in x itself", used only to illustrate the open branch of section 3, not to assert it occurs for an actual Keller pair. |
