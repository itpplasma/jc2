# Fractional BMY with retained sheets — working result

Read base: 3d36234b3e951ed398cc4c7fac2bf6577b51497f.
Worker reconstruction, no independent review or promotion.

**VERIFIED — BEFORE/AFTER: unchanged.** No class of hypothetical noninvertible
Keller sources surviving PLAN section 2 is excluded. Throughout the hypothetical
source is the literal S=C[x,y], with BOTH polynomial outputs P,Q and the SAME
J(P,Q)=kappa in C*, and A is the full normalization of C[P,Q] in C(x,y).
Missing indices e_E=1 are allowed. All formulas below concern surfaces only.

**HYPOTHESIS — frontier.** Does nonproportional fractional BMY force a new
restriction from the full Keller source, rather than from an arbitrary finite
normal surface cover? The first issue is which source boundary is used.
The cheapest falsifier is the exact ramification formula. The nearest failures
are the archived w4r1/w4r2 packets cited below, not only the target-side oracle.
No representation forgets the marking of retained versus missing primes.

## 1. The primary inequality and its actual hypotheses

**VERIFIED — primary theorem statement read; proof not independently reproved.**
Langer, *Logarithmic orbifold Euler numbers of surfaces with applications*,
arXiv math/0012180v1 (19 Dec 2000), printed p.2 Theorem 0.1:
for a normal projective surface W, rational boundary B with coefficients in
[0,1], an lc pair (W,B), and an effective multiple of T=K_W+B,

    T^2 <= 3 e_orb(W,B).                                      (1)

Corollary 5.2, printed p.16, permits the weaker hypothesis that T is
pseudoeffective, with Zariski decomposition T=P+N, and gives precisely

    T^2 <= 3 e_orb(W,B) + N^2/4 <= 3 e_orb(W,B).              (2)

Here P is nef, N effective with negative definite intersection matrix, P.N=0.
This is NOT a justification for substituting P^2 or volume for T^2 in (1).
On P2, T=tH is pseudoeffective iff t>=0, N=0. No kappa=2 assumption is needed
for (1); effectivity/pseudoeffectivity is needed. Negative kappa and a positive
raw square do not supply it. The stronger positive-part Miyaoka/Sakai/KNS
versions remain **HYPOTHESIS — RECALLED**, unused here: their primary papers
were not read. The exact Langer version suffices for every calculation below.

**VERIFIED — target P2 statement.** Write C_i=closure(S_i), d_i=deg C_i,
a_i=1-1/m_i, q_i=1/m_i, and B=L_inf+sum a_i C_i. On P2,

    T=(sum a_i d_i-2) H.

If THIS pair is lc and sum a_i d_i>=2, (1) or (2) applies to THIS raw square.
Rationality does not imply lc. In particular contact order h between a smooth
C_i and L_inf requires a_i h<=1 for lc: the successive blowups have final log
discrepancy 1-h a_i. One cannot apply (1) on P2 to the quartic (3,4) curve at
any standard nonzero weight a>=1/2: h=4 already violates lc.

**VERIFIED — infinity resolution changes the problem explicitly.** Instead take
sigma:W->P2 resolving C union L_inf over infinity only; D_inf is the reduced
inverse image of L_inf, C_i' strict transforms, and T_a=K_W+D_inf+sum a_i C_i'.
At a blowup center lying on k reduced infinity components, with strict C_i'
multiplicities b_i, the change is

    T_new = beta^* T_old + (2-k-sum a_i b_i) E.               (3)

Thus T_a^2=(sum a_i d_i-2)^2-sum_centers(2-k-sum a_i b_i)^2.
This is not a crepant substitution into the P2 inequality. Check lc at every
remaining affine singularity and pseudoeffectivity on W separately. On this
model the boundary at infinity is SNC, so it is lc there and its strata have
zero orbifold Euler contribution (Langer Theorem 7.6, printed p.20).
For a crepant resolution of an lc P2 pair, instead use the actual discrepancy
coefficients, not coefficient one on every exceptional divisor.

## 2. Pullback: crepant weights versus a changed source boundary

**VERIFIED — exact divisor identities.** Let f:Y->W be the normalization of W
in the SAME C(x,y); it is finite of degree mu. Its affine part is the full
normalization A. The original X=A2 is its open subset by Zariski's main theorem.
Over C_i', write

    f^*C_i' = R_i + Z_i,    Z_i=sum_(E missing over i) e_E E,
    h_i=deg(R_i->C_i'),    N_i=sum e_E f_E=mu-h_i.

R_i is the reduced sum of retained divisors; each has ramification index one
because the SAME global Jacobian is a nonzero constant. f_E is residue degree,
not ramification index. The monodromy has h_i fixed retained sheets and f_E
cycles of length e_E for E. A missing e_E=1 contributes additional fixed cycles.
Let m_i=lcm{e_E over i}; m_i=1 is permitted, a_i=0 then.
Riemann-Hurwitz in characteristic zero gives the CREPANT boundary

    B_cr=D_inf^Y+sum_i a_i R_i+sum_(E over i)(1-e_E/m_i)E,
    K_Y+B_cr=f^*T_a.                                        (4)

All coefficients are in [0,1], since e_E divides m_i. In particular an
index-one retained divisor has coefficient a_i, not zero. With these weights
Corollary 3.7 gives e_orb(Y,B_cr)=mu e_orb(W,B_a), and the square scales by mu.
Finite crepant discrepancy multiplication preserves lc; on a dominating
valuation its log discrepancy is the ramification index times the downstairs
one. Thus the fact that retained sheets are fixed DOES NOT by itself break
orbifold Chern proportionality. If instead one equips the source with zero
retained coefficient, it is not an orbifold-etale cover of this target pair.
For the ordinary completion of A2 its log canonical divisor has kappa=-infinity;
that source pair cannot be inserted in an effective-log-canonical BMY argument.

**VERIFIED — the nonproportional boundary and retained-sheet correction.**
The useful alternative actually considered in the archived packets is

    B_+=D_inf^Y+sum_(missing E) E+sum_i a_i R_i,
    D=sum_i q_i Z_i,
    K_Y+B_+=f^*T_a+D.                                       (5)

This is a DIFFERENT pair. Its complement of coefficient-one boundary is the
orbifold (A2,sum a_i F^-1(S_i)). The complement Y_aff\X has no isolated
irreducible component: otherwise choose a principal affine neighbourhood
avoiding its divisorial components; its intersection with affine X is affine,
while normal Hartogs extension identifies their coordinate rings, a
contradiction. Thus the missing divisor really accounts for the omitted set.
Log canonicity of B_+ is not supplied by (4): coefficients have been raised.
If T_a is Q-effective then (5) is Q-effective. If only pseudoeffective, its
pullback plus effective D remains pseudoeffective and (2) applies IF lc.

**VERIFIED — fully marked multi-component inequality, conditional on lc.**
Choose a finite affine set T containing the singularities/intersections of
S_F and all exceptional values of its marked residue covers. On S_i^o=S_i\T
there are exactly h_i retained sheets. Put c_i=chi(S_i^o), chi_0=chi(A2\S_F),
epsilon_p=e_orb(p;A2,sum a_i S_i), n_p=#F^-1(p). At retained points the germ
is analytically the target germ; at missing points B_+ has coefficient one,
so Theorem 7.6 gives zero local orbifold contribution IF that pair is lc.
Euler stratification, with the finite etale cover off S_F, gives

    E_t=chi_0+sum_i q_i c_i+sum_(p in T) epsilon_p,
    E_+=mu chi_0+sum_i q_i h_i c_i+sum_p n_p epsilon_p.       (6)

For each rational component with nu_i infinity points on its normalization,
c_i=2-nu_i-sum_(p in T) r_(p,i). In general
chi_0=1-sum_i c_i-#T, taking T inside S_F. This uses rationality (JEL93-T15)
but does not silently infer nu_i=1 from rationality. Extra smooth marked points
leave these formulas unchanged. The inequality actually obtained is

    mu T_a^2 + 2 sum_i q_i N_i (T_a.C_i') + D^2
       <= 3[mu chi_0+sum_i q_i h_i c_i+sum_p n_p epsilon_p]. (7)

Equivalently its left-minus-right is

    mu(T_a^2-3E_t)+2 sum_i q_i N_i T_a.C_i'+D^2
       +3 sum_i q_i N_i c_i+3 sum_p(mu-n_p)epsilon_p <=0.

On the original P2, T_a.C_i=t d_i and T_a^2=t^2, t=sum a_i d_i-2.
On W, (3) supplies the degree/resolution corrections. D^2 contains all
missing-divisor self and cross intersections on the actual normalization;
it cannot be dropped or inferred from only mu, e_E and h_i. If using (2),
replace the raw slack S=3E_+-(K+B_+)^2 by S+N_+^2/4, with N_+ the actual
Zariski negative part on Y; that requires its own certified decomposition.

**VERIFIED — single-component reduction without assuming missing primes
are disjoint.** Write C=C', h=h_1, N=mu-h, q=1-a, Z=f^*C-R,
J=Z.R>=0 (Mumford intersection). Projection gives Z^2=N C^2-J; hence

    (K_Y+B_+)^2=h T_a^2+(mu-h)T_1^2-q^2 J,
    (mu-h)[T_1^2-3chi_0]
       <= h[3E_t-T_a^2]+3 sum_p(n_p-h)epsilon_p+q^2J.       (8)

Here T_1=T_a+qC. Equation (8) is the archived w4r1 inequality (**), with
its retained-sheet symbol d renamed h to avoid confusion with plane degree.
No disjointness or smoothness of missing primes was used in the square
identity. The uncontrolled J has a favorable sign for satisfying BMY, not
for deriving an upper bound on mu. Merely reducing the number h does not
eliminate the singular point terms or J.

## 3. Exact infinity resolutions and Zariski certificates for the old curves

**VERIFIED — conditional curve inputs, not source witnesses.** Reuse the
named target packet's B4: degree 4, normalization A1, affine A1+2A2; and L5:
degree 5, normalization A1, affine A1+A2+A4. Their parametrization degrees
are (3,4) and (3,5). This run does not reconstruct their global equations or
assert either is S_F of an actual Keller pair. The topology and computations
here are exact FOR THOSE stated singularity/parameter profiles. At infinity
(u,v)=(t^(s-r),t^s); the toric blowup lists (k,b) in (3) are

    B4: (1,1), (2,1), (2,1), (2,1),
    L5: (1,2), (2,2), (2,1), (2,1).

The final strict curve is transverse to one exceptional divisor away from all
corners. In the orthogonal total-exceptional basis (H,E1,E2,E3,E4),

    B4: T_a=(4a-2, 1-a, -a, -a, -a),
        T_a^2=12a^2-14a+3,     T_1^2=1;
    L5: T_a=(5a-2, 1-2a, -2a, -a, -a),
        T_a^2=15a^2-16a+3,     T_1^2=2.

The checker also constructs every strict prime class and recomputes K+D+aC
independently from them. These are raw squares, not positive-part squares.

**VERIFIED — exact Zariski decompositions, closing the old target checkpoint.**
All blowups are at torus fixed points of the projective plane with axes
u=0,v=0. Thus W is a smooth projective toric surface. The cone of effective
curves is generated by its seven invariant primes: specialize an effective
curve successively under the two commuting one-parameter tori in the proper
Chow space; the invariant limit is an effective sum of invariant curves with
the same numerical class. It follows that nonnegative intersection against
these seven primes certifies nefness. This is an exact finite cone argument,
not a bounded search over Keller sources.

For B4, put V=H-(E1+E2+E3+E4)/4. For a>=7/12,

    P=(4a-7/3)V,
    N=(1/3)L' +(3/4)E1' +(1/2)E2' +(1/4)E3',
    N^2=-13/12,    P^2=3(4a-7/3)^2/4.

Here primes denote strict exceptional curves, while the coordinates of V use
TOTAL exceptional classes. The displayed N has negative definite support,
P.N=0, and P is nef by all seven invariant intersections. For B4 at a=1/2,
the nef class 4H-E1-E2-E3-E4 has T_a-intersection -1, proving that T_a is
not pseudoeffective. The threshold 7/12 also follows from that same nef witness.

For L5, put V=H-(2E1+2E2+E3+E4)/5. For a>=8/15,

    P=(5a-8/3)V,
    N=(2/3)L' +(3/5)E1' +(1/5)E2' +(1/3)E3',
    N^2=-19/15,    P^2=3(5a-8/3)^2/5.

Again the exact support matrix is negative definite and all nef and
orthogonality checks pass. At a=1/2 the nef class
5H-2E1-2E2-E3-E4 has T_a-intersection -1/2, proving nonpseudoeffectivity.
These decompositions have rational effective N and rational nef toric P;
nef toric classes are effective (their divisor polytope is nonempty, or their
rational cone is generated by globally generated toric classes). In the
strictly positive-P cases below P^2>0, so kappa(T_a)=2; its integral multiple
has sections. At the thresholds P=0 and kappa=0. No source decomposition is
inferred from a target decomposition after the change (5).

**VERIFIED — local orbifold numbers from a read primary formula.** Langer
Theorem 9.4.2, pp.30–31, gives the central resolution formula. For
v^2=u^b, b=3 or 5, the weighted blowup ray (2,b) has central rational
self-intersection -1/(2b), cyclic arms of orders 2,b and one strict curve arm
of order 1. In that theorem alpha=1-a+1/2+1/b, beta=min(1-a,1/2,1/b).
The balanced branch applies at all weights below, so

    epsilon(A_(b-1),a)=(b+2-2ba)^2/(8b),
    a<=1/2+1/b;  epsilon(node,a)=(1-a)^2.

This use of the resolution type and the central self-intersection checks the
adapter, instead of recalling a finite-group order. Independent a=1/2 check:
the double cover of the cusp has equation (v-w)(v+w)=u^b, the explicit cyclic
quotient A_(b-1) of order b. Composing with the degree-two branch cover gives
local orbifold order 2b, hence epsilon=1/(2b). Langer Proposition 9.3.1 and
Corollary 3.7 supply that calculation. Ordinary cusp values also agree with
the explicit formula in Section 11.2, p.36. The lc thresholds follow directly
from the weighted discrepancy b+2-2ba and its resolution arms.

**VERIFIED — no raw-BMY exclusion of these retained-sheet profiles.** Here
chi_0=1 and chi(C^o)=-3. Since source chi(A2)=1 and the cover off C has
Euler number mu, additivity gives

    sum_(three singular p) n_p=3h-mu+1.                     (9)

Set ell=min epsilon_p. For the source raw BMY slack S=3E_+-(K+B_+)^2,
(6) and (8) give the universal algebraic lower bound

    S >= A mu+B h+3ell,
    A=3-T_1^2-3ell,
    B=T_1^2-T_a^2-9(1-a)+9ell,
    S >= [A+min(0,B)]mu+3ell,                              (10)

using J>=0, n_p>=0, 0<=h<=mu. This is an inequality for ALL sheet counts
satisfying (9), not a finite census. Its exact standard-weight evaluations are:

| curve | m | T_a^2 | E_t | rigorous lower bound for S |
|---|---:|---:|---:|---:|
| B4 | 2 | -1 | 1/12 | mu/2+1/2 (target not pseudoeffective) |
| B4 | 3 | -1 | 7/36 | 5mu/4+1/8 |
| B4 | 4 | -3/4 | 1/3 | 25mu/16+1/32 |
| B4 | 5 | -13/25 | 133/300 | 173mu/100+1/200 |
| B4 | 6 | -1/3 | 19/36 | 11mu/6 |
| L5 | 2 | -5/4 | 1/60 | 7mu/20+3/10 (target not pseudoeffective) |
| L5 | 3 | -1 | 7/45 | 119mu/120+1/120 |

These exhaust nonzero standard weights allowed by their AFFINE lc thresholds:
B4 a<=5/6 and L5 a<=7/10. m=1 has a=0 and negative log degree. In the big
rows target BMY and its target negative-part correction both hold; none
enforces a restriction on h or mu through the source RAW inequality. Even
mu=4,h=1,n_p=0 satisfies this bookkeeping: its m=2 slacks are 11/2+J/4 and
11/4+J/4, respectively, although the target effectivity hypothesis fails there.
This is an abstract sheet profile, not a verified Keller realization or a
certificate of consistency with every reviewed pole restriction. To exploit
the stronger (2) on the SOURCE, its negative part N_+ is still needed. The
target N above is not that missing source datum.

## 4. Controls and traced failures

**VERIFIED — separate full non-Keller source controls.** In the lawful source
frame s=x-y^2 (inverse x=s+y^2), keep the complete pairs

    G0:    P=s+s^2y,  Q=y,
           mu=2, J=1+2sy;
    polar: P=s+s^2y,  Q=y-sy^2+3y^4/2,
           mu=8, J=1-3s^2y^2+6y^3+12sy^4.

For each, the actual missing chart s=1/t, y=t^2g-t has P=g and Q of order
one in t (leading -t and -2t, respectively). The nonproper image is Q=0.
G0 has one retained and one missing generic sheet. For polar, Q factors
-y(sy-1-3y^3/2): y=0 contributes one retained sheet and the other component
contributes six, leaving exactly one missing sheet of index one. Hence m=1,
a=0 for the proposed missing-index weights on BOTH controls. On the target
P2 the divisor is K+L_inf=-2H, square 4, Euler 1. The putative inequality
4<=3 is FALSE precisely because pseudoeffectivity fails; it cannot be used.

Neither control supplies (4)–(7): G0 has a retained critical point
(s,y)=(1,-1/2), mapping off Q=0; for polar at y=1 the critical equation is
3s^2-12s-7=0, relatively prime to Q(s,1). Thus both have critical values
outside S_F and the restricted map off S_F is not etale. The true Hurwitz
formula has an additional retained ramification divisor R_crit:

    K_Y+B_cr(formal missing/retained weights)
       =f^*T_a+R_crit,

when the formal boundary is supported only over S_F and infinity.
One must add the critical-image curves and their ramification data before
using a crepant finite-cover formula. Euler multiplicativity off S_F is
not justified (it happens accidentally on these two earlier controls).
No source fragments from different controls have been combined.

**VERIFIED — ramified non-Keller variant and mutation.** For the whole pair
P=s^b+s^(2b)y, Q=y, b>=2, mu=2b, J=b s^(b-1)(1+2s^b y).
The missing chart y=t^(2b)g-t^b, s=1/t has e=b. Its retained divisor s=0
also has index b, rather than one; the corresponding meridian cycle is NOT
fixed. The crepant coefficient there is 1-b/b=0, rather than a=1-1/b.
The checker rejects the deliberate mutation assigning it Keller retained
weight a. There are also critical values away from Q=0. This identifies
exactly the absent Keller input; this control is not an orbifold cover with
only nonproperness boundary.

**VERIFIED — fold germ calibration and an archived erroneous hypothesis.**
The finite proper map (z,w)->(z^3+wz,w) is NON-Keller and has S_F empty.
Its branch cusp, not its nonproper set, is 4w^3+27u^2=0, with pullback

    (w+3z^2)^2(4w+3z^2).

Calling Z={w+3z^2=0} missing requires deleting it, which changes the source
from A2 to A2\Z (Euler 0). It is only a marked local calibration. Z and
R={4w+3z^2=0} have contact two. Two point blowups give lc for Z+aR iff
a<=1/2. The archived interpolated local defect (b-a)^2 is rechecked exactly;
its positivity is a local identity, not proof of any global BMY hypothesis.

The claim that T_(2/3) is Q-effective in
research/coord-20260922/w4r2-bmy-interpolated-local-cost/proof.md:57
(and the all-hypotheses assertion at line 10) is false on its stated
infinity-resolved model. For the cubic infinity germ (t,t^3), (3) gives

    T_a=(3a-2,1-a,-a,-a),    T_a^2=6a^2-10a+3.

The nef toric class V=3H-E1-E2-E3 has V.T_a=6a-5; at a=2/3 it is -1.
Equivalently the degree-zero divisor there is
E1'/3-E2'/3-E3', which cannot have an effective multiple. The exact nef
certificate is in checks.json. The earlier w4r1 argument at proof.md
section 5 established only the NECESSARY pushforward condition a>=2/3;
it did not prove sufficiency on W. Thus the claimed global fold control
in the interpolated packet cannot be inherited, while its local slack
identity survives. This correction was traced to those lines before use.
It creates no new Keller exclusion.

**VERIFIED — positive orbifold BMY calibration.** On P1xP1, take coefficient-one
fibres x=0,infinity and y=0,1,2,infinity, plus coefficient-1/2 fibres x=1,4.
The SNC pair is lc, with log divisor (1,2), nef and big, square 4 and
orbifold Euler 2. Under (u,v)->(u^2,v^2), the source has coefficient-one
fibres u=0,infinity and v=0,infinity,+/-1,+/-sqrt(2), plus coefficient-1/2
fibres u=+/-1,+/-2. It has log divisor (2,4), square 16, Euler 8, and
both BMY slacks scale by four (2 and 8). For example the target factors
have weighted Euler numbers -1 and -2; the source factors have -2 and -4.
This is an explicit genuine finite orbifold cover, not a Keller map or a
substitute for its nonproperness curve.

**VERIFIED — unrestricted-degree genuine automorphisms, vacuous boundary.**
For any m,k>=2, P=x+y^m, Q=y+P^k has J=1, with inverse
y=Q-P^k, x=P-(Q-P^k)^m, checking both compositions. Since S_F is empty,
there is no missing-index fractional boundary and no missing-sheet test.
The target/source P2 log divisor K+L=-2H is not pseudoeffective. The
checker calibrates three exponent pairs; the displayed identities prove
the unrestricted-exponent statement. No bound on polynomial degree or
geometric degree is inferred from those samples.

**VERIFIED — dimensional limit.** The three-variable Keller map is OUT OF
SCOPE for this inequality: f would be a cover of threefolds, and neither
surface c1^2<=3c2 nor these plane intersection/Zariski computations applies.
It has not been tested against a surface inequality or treated as a
counterexample to one.

## 5. Decision, archive comparison, and the first gap

**VERIFIED — archive check.** Both live docs/proof-graph.yaml and
`git show c63b7036:docs/proof-graph.yaml` were searched for orbifold/BMY,
retained sheets and the two packet names; the matching graph lines and
SHA256 hashes are recorded in archive-audit.json. Live graph had no such
keyword match; the archived graph's 17 matches concern other orbifold
mechanisms, not a new BMY exclusion. The equivalent old source calculations
are preserved as archived packets even though those graph searches do not
index them: w4r1-keller-orbifold-bmy/proof.md sections 2–4 already contain
(4), (5), and the one-component (8). w4r2-bmy-interpolated-local-cost/proof.md
sections 2–4 already contain the interpolated local-slack identity and its
cost-one positivity. Both, and the named target-side oracle, are byte
identical in the live tree and at c63b7036. They were read, not inferred
from their titles. No rediscovered formula is claimed as a new restriction.

**VERIFIED — actual increment.** The retained-sheet correction has been
written for multiple components; the original P2 lc issue is explicit; the
old target infinity-resolution/Zariski checkpoint is now computed exactly
for its stated B4/L5 curve profiles; all standard affine-lc weights there
have strictly positive RAW source slack under their Euler sheet budget.
The archived fold effectivity assertion has been corrected with a separating
nef certificate. These are hypothesis audits and computations, not a new
surviving-class exclusion. A negative raw square has never been called a
negative volume. No claim is made that all fractional BMY variants are
vacuous; the source negative-part correction could change the analysis.

**HYPOTHESIS — FIRST unproved implication.** The global Keller hypotheses
have NOT been shown to force log canonicity of the RAISED pair (Y,B_+) at
points of missing divisors over affine singularities, including the required
Q-Cartier property of K_Y+B_+. The crepant pair's lc property proves neither.
Without that producer one cannot apply (1)/(2) to B_+ on every hypothetical
source. Resolving a non-lc point with reduced exceptional boundary changes
K+B by a negative log-discrepancy term, so effectivity cannot simply be
carried across that repair. Even on the lc subclass, a useful strengthened exclusion needs the
actual source negative part and/or a bound on marked missing-retained
intersections and point fibres; no such input is produced here.

**VERIFIED — verdict OPEN.** BEFORE/AFTER remains unchanged: no profile is
removed from PLAN section 2. In particular no claim excludes small mu or
few retained sheets. Recommended next step: first require a source-forced
local lc/discrepancy statement for (Y,B_+) at an unavoidable affine missing
point; only if it is available evaluate its actual source negative-part
correction. Do not restart the old target resolution computation or use the
archived fold's false effectivity assertion as a global calibration.

**VERIFIED — execution.** check.py passes 113 exact assertions, rejects 12
mutations, and records seven target-profile rows and eight exact Zariski/nef
certificates. zariski.py uses rational matrices and positive-definiteness,
nef intersections and orthogonality, not floating arithmetic. No test failed.
The failed PDF-skill read used the nonexistent path
/Users/ert/.codex/skills/pdf/SKILL.md (catalog location was subsequently read).
The optional Jelonek primary-PDF fetch returned a 403 at web result line 0;
this did not change its imported/recalled read status. The initial owned-dir
ls reported absence before mkdir; no mathematical claim used that symptom.
No agent/model delegation, commit, push, cluster run, shared-file edit, GUI,
or new third-party download was performed. Independent review belongs to
the controller.
