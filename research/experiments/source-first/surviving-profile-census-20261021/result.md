# Surviving-profile census, 21 October 2026

Read base: 99051f12edcdfd4173782f9a3c349bbb71d68738. Worker only; no promotion.

**VERIFIED — BEFORE/AFTER: unchanged.** This is a census of necessary constraints,
not a new independently reviewed source theorem or a construction of a noninvertible
Keller source. The conjunction itself rejects the mu=51 scalar endpoint below.
**HYPOTHESIS:** any listed arithmetic or row profile is simultaneously realizable
by one polynomial Keller pair. No such realization is supplied.

## Carrier, status and first missing implication

Fix S=C[x,y], P,Q in S, J(P,Q)=kappa in C*, R=C[P,Q], L=Frac S,
mu=[L:Frac R]>1, and the FULL normalization A of R in L. Normalize the fixed
target P² in L when discussing infinity. E denotes an affine missing divisor;
W denotes a divisor over the generic target infinity line. Their indices e,
residue degrees f, and counts are distinct. Neither kind of prime is assumed
to have e>1 individually.

**VERIFIED:** the first unproved implication is not a missing numerical
inequality. It is “the surviving separate local rows and degree budgets arise
from the SAME global polynomial outputs, Jacobian and full normalization.”
The nearest failure is the resonant row in balanced/frontier.md, and the
unbounded zero-weight tower in weighted/result.md §7. The cheap falsifier is
to differentiate the resonant row exactly before trying to remove its pole.
It survives; positive Hamiltonian degree alone does not remove the pole.

In the table, `nonproper`, `infinity`, `mixed`, `balanced`, `weighted` mean the
respective `research/experiments/source-first/*-20261007/` directories named
in the assignment; paths below are relative to that parent. “PASS” records
an existing independent reconstruction, not a fresh independent review by
this author. The census computations and short arguments below are VERIFIED
at their stated scope. Literature entries are imported at the repository's
recorded QUOTED-CHECKED scope; no new primary-paper audit is claimed.

## One constraint table

| Invariant | Exact constraint | Source file / location | Scope and quantifiers | Status |
|---|---|---|---|---|
| Carrier | S=C[x,y], both polynomial outputs, same kappa, full A | docs/target.md; docs/agent/mathematical-contract.md | Fixed source throughout; source automorphisms transport both outputs | VERIFIED, contract |
| Nonproper support | r>=1, at least one E per component Gamma; M_E=max(0,-v_E x,-v_E y)>0 | nonproper-degree-field-budget-20261007/result.md §1; review.md §1 | All affine missing primes; r counts target components, not primes | PASS |
| Field degree | mu=sum_W e_W f_W | nonproper-degree-field-budget-20261007/result.md (2) | ALL W over fixed target infinity; frame independent | PASS |
| Exact norm budget | d=S+sum_W m_W f_W=mu+eta+S; S=sum_E M_E f_E delta_Gamma; eta=sum_W f_W(m_W-e_W) | same, (1)–(4) | ONE common source frame, d=max(deg P,deg Q); never sum separately optimized poles | PASS |
| Component degrees | delta_Gamma in tau Z_>0, delta_Gamma>=B_tau=tau ceil(3/tau); tau=d/gcd(deg P,deg Q) | nonproper/result.md §§3–4; Chau 2004 Thm 1, local source named there | Fixed output presentation; covering degree retained; no coordinate fibers, lines or conics | PASS |
| Coarse budget | S>=r B_tau; mu<=d-1-r B_tau; S in tau Z; mu+eta=0 mod tau | nonproper/result.md (T),(6) | Common frame only | PASS |
| Infinity volume and gap | v_W(dx wedge dy)=-2e_W-1; m_W>=2e_W+2 | target-infinity-source-gap-20261007/result.md (1),(T); review.md | Every W, EVERY polynomial source frame, including e=1 | PASS |
| Strong common budget | eta>=mu+2H, H=sum_W f_W; mu<=floor((d-2-r B_tau)/2); d>=2mu+5 | infinity/result.md (G), §5 | Sum original-frame inequalities only; H is not number of W | PASS |
| Infinity mixed signs | v_W X=-M, v_W Y=a>0; M-a>=2e+1 | infinity/result.md §4 | **W-DEPENDENT frame** after explicit decreasing shears; not an affine E statement | PASS |
| Infinity common weighted top | w=(p,-q), g=gcd(M,a), p=M/g>q=a/g; Z=X^qY^p; P_top=c1 h^b, Q_top=c2 h^c; D=wt h>0; (b+c)D>p-q | mixed-cofactor-polynomial-cost-20261007/result.md §§1–2; review.md | **W-DEPENDENT mixed frame**, actual W; b,c>=1 | PASS |
| Infinity top factorization | h=X^uY^v phi(Z), phi(0)!=0, k=deg phi>=1; primitive factor multiplicities; D=pu-qv; A=u+qk, B=v+pk | mixed/result.md (H) | Same h and same frame; A,B are exponents of h's ordinary top, NOT complete output degrees | PASS |
| Forced polynomial row | T=XY R(Z); (v-u)phi R+(p-q)Z phi'R-DZ phi R'=C0 phi; C0!=0 | mixed/result.md (1),(2) | **W-DEPENDENT**, p-q>0 and D>0; not imported at affine E or negative sum | PASS |
| Finite row cost | u!=v; B>A; j=(B-A)/D in Z_>0; deg R=j; deg h=A+B=D((p+q)j+2)/(p-q) | mixed/result.md (T), §3 | Same top; lower weighted parts may have larger ordinary degree | PASS |
| Root conditions | R(0)!=0; all roots of R simple/nonzero; roots of phi among them; multiplicity l obeys (p-q)l!=D; number distinct roots(phi)<=j | mixed/result.md §3 | Same polynomial row; these necessary conditions alone are not its coefficient equation | PASS |
| Output cost | deg P>=b deg h, deg Q>=c deg h; e<=g min(b,c)D; e<=(M-a)min(deg P,deg Q)/((p+q)j+2) | mixed/result.md (D), §3 | Degrees in THIS W frame | PASS |
| Balanced E exclusion | v_E X=-M implies v_E Y!=M | balanced-missing-prime-exclusion-20261007/result.md (T); review.md | Every affine missing E, EVERY polynomial source frame; e=1 retained | PASS |
| Varying affine output | e_E<=M_E(deg G-3), for every constant target linear combination G whose residue varies on E | weighted-pole-descent-20261007/result.md §§3–4; independent-review-20261007.md | Fixed source frame. Choosing G can be **E-DEPENDENT** | PASS §§3–6 |
| Two affine poles | For M>n>0: e<=M(deg G-3)-n-1; 2M/gcd(M,n)<=deg G; n divides M | weighted/result.md §§4–5 | **E-DEPENDENT affine-linear adaptation**, same M and output degrees | PASS |
| Affine descent | Explicit X'=X-cY^(M/n), inverse X=X'+cY'^(M/n), lowers both output degrees and M; finite descent to v_E X<0<v_E Y | weighted/result.md §§5–6 | **E-DEPENDENT nonlinear source frame**; no simultaneous adaptation theorem | PASS |
| Sheet loss and some ramification | 1<=sum_(E over Gamma)e_E f_E<=mu-1; SOME E has e_E>=2 | docs/r12-16-fable-terminal-review.md T6–T7, lines 30–31, 62–63 | General point of each Gamma; does NOT say every E ramifies | Existing repaired review; VERIFIED import |
| Low field degrees | mu not in {1,2,3} for a counterexample | docs/literature-statements.yaml BCW82-T21 near line 849; AUDIT-OREV87-T11 near line 993 | Geometric degree, not polynomial degree; Orevkov 1987 Thm 1.1 p.587 | QUOTED-CHECKED; VERIFIED import |
| Total degree filters | gcd(deg P,deg Q)>=16; gcd not prime or twice prime (also not 1,4,8) | same: HEIT90-T223; ABH94-T36; MOSKOWICZ18-T11-TOTAL-DEGREE; GGV17-B16 | Per-pair filters at their stated hypotheses; B=16 or B>20 is ONLY about global minimum B | QUOTED-CHECKED; VERIFIED import |
| Small total degrees | max<125 leaves only (72,108) and transpose | same: GGHV22-125, arXiv:2204.14178v1 Thm 2.1 p.2 | Original polynomial source degrees; preprint theorem imported as recorded | QUOTED-CHECKED; VERIFIED import |
| Degree division | A degree-sum-minimal presentation has neither degree dividing the other | docs/target-coordinate-minimum.md final section; LANG91-T19-IV in ledger | Reduction convention, NOT a universal restriction on every presentation; proof below | VERIFIED elementary reduction; target-coordinate minimum itself pending |
| Ordinary and signed Newton data | Ordinary top has at most two linear factors, with unequal multiplicities if two; signed common-power/eigenrow inputs do NOT force a monomial signed face | ledger HEIT90-T112; LANG91-P43; HEIT90-P113 | Ordinary top differs from mixed h; polygon similarity P113 has minimal-counterexample hypotheses | QUOTED-CHECKED; VERIFIED import at recorded scope |
| Partial-degree exclusions | Exact partial degree 2,3,4 of either output impossible; stronger A,C leading-coefficient filters retain their hypotheses | ledger MOSKOWICZ18-T27-PARTIAL-DEGREE and T26-MATCHED-PARTIAL-DEGREES | Actual source coordinates, not a rational chart; requires actual support/leading coefficients | QUOTED-CHECKED; VERIFIED import |
| Abhyankar–Moh type | Degrees of a polynomial line embedding divide one another; one-place translate results have their own hypotheses | ledger GBP12-ONE-PLACE-PENCIL-AND-EMBEDDING, Thms 6.9,8.4 | Need actual embedding/ring generation; not a missing-curve divisibility theorem. One-place Keller shortcut in docs/literature.md remains SECONDARY | QUOTED-CHECKED conditional input; shortcut pending |
| Nonproper degree upper bound | sum_Gamma delta_Gamma <= floor((deg P deg Q-mu)/min(deg P,deg Q)) | ledger JEL93-T15 | Same source; redundant at the scalar cutoff below since sum delta<=S | QUOTED-CHECKED; VERIFIED import |
| Negative-sum resonance | At (1,-2), h=X(Z-1), T=XY(1-Z/2)/(Z-1), H_h(T)=h; l(p-q)+mD=0 | balanced/frontier.md; review.md §6 | Abstract rational row ONLY, no actual E producer | Independently VERIFIED control, no Keller exclusion |
| Unaccepted global geometry | global-degree-field-slack; minimal-source-multiplicity; weighted §6a | PLAN.md; weighted independent-review.md | Pending sibling geometry cannot strengthen this census | PENDING / NOT USED |

## What a normalized profile means

**VERIFIED definition.** First choose a representative minimizing deg P+deg Q
in the two-sided polynomial source/target automorphism orbit, with constant
Jacobian transported and explicit inverses retained for each operation.
This is an existence convention, not an algorithm that recognizes a given
pair's minimum. Positive integer degree sums have a minimum. Fix its target
coordinates and target P² afterward. When one degree divides the other, the
ordinary leading bracket and weighted Euler give the larger top as a constant
power of the smaller top; subtracting that power by an invertible triangular
TARGET change lowers the sum. This proves the nondivision convention. It
does not prove JC2 or exclude divisible presentations before reduction.

In such a minimum, the reviewed affine E and infinity W positive-pole shears
cannot occur after linear adaptation: they would lower both degrees. Thus each
prime can be put into a mixed frame by affine-linear adaptation and constant
translation. These frames can differ from prime to prime; the linear changes
preserve d, each individual degree and each maximum coordinate pole. This is
a lawful way to remove the proved avoidable pole data without assuming a
single simultaneously mixed frame. No further nonlinear minimization theorem
for unequal mixed signs is available.

A full *constraint profile* records (a,b,mu), a<=b=d; the fixed-frame ordinary
supports/leading-coefficient data needed by the classical tests; components
Gamma_l of degrees delta_l and their missing multisets (M_i,e_i,f_i); all W
with (m_j,e_j,f_j); and, for EACH prime separately, its transported linear
frame, positive integer regular valuation a_i, g_i and primitive (p_i,-q_i),
sign of p_i-q_i, residue of Z, output-top exponents, factor multiplicities,
and polynomial coefficients of phi and of its cofactor row when forced.
Use a different symbol a_i from the output degree a. E and W do not share a
valuation or row. A profile is *allowed by the checkpoints* when it satisfies
all applicable constraints, including the row coefficient identity, with all
frame dependencies retained. It is *realized* only if one full Keller source
produces all those data. Realization is HYPOTHESIS throughout this census.

**VERIFIED additional bookkeeping:** at affine mixed E, the wedge bound gives
`e_E>=a_i-M_i`. Equality is equivalent to nonconstant zero-weight leading
residue; constant residue forces strict inequality. Write X=A(z)t^-M and
Y=B(z)t^a. The coefficient at order a-M-1 is
`-M A B'-a A'B`, zero exactly when A^q B^p is constant. This explains the
resonant e distinction below. It is elementary volume accounting, not a new
producer or a new counterexample-class exclusion.

## Exact finite enumeration and its limits

**VERIFIED:** `check.py` exhausts the *scalar projection* for sorted degrees
`max<=124`, using the recorded classical degree filters, mu>=4, and the two
reviewed global budgets. Its entire output is parametrized without a search
heuristic by

    (a,b)=(72,108), tau=B_tau=3,
    4<=mu<=51,
    1<=r<=floor((106-2mu)/3),
    S in 3 Z, 3r<=S<=106-2mu,
    1<=H<=min(mu,floor((108-S-2mu)/2)),
    eta=108-mu-S, sum_W m_W f_W=108-S.

There are exactly **73,780** tuples (mu,r,S,H). `census.json` lists all of
them in the column order recorded there. A second independently organized
integer enumeration gives the same set. For comparison, omitting Orevkov
would incorrectly retain mu=2,3. The r=1 envelope is exactly mu=4,...,51;
at mu=51 it forces S=3,H=1 and infinity pole sum 105. This scalar endpoint
is rejected by the mixed-top constraints below; the refined necessary envelope
is mu<=50 for the (72,108) degree pair.

For **all** discrete refinements at this degree cutoff, the following finite
parametric enumeration is exact; it avoids expanding huge multiset lists:

1. For each tuple above, partition the affine budget into r labelled blocks
   `delta_l in 3 Z_>=3`, each containing a nonempty multiset of triples
   `(M,e,f) in Z_>0^3`, with `sum_l delta_l sum_(i in l) M_i f_i=S`,
   `sum_(i in l)e_i f_i<=mu-1`, and at least one e_i>=2 globally.
2. Partition `(mu,108-S,H)` as a multiset of positive triples `(e,f,m)`
   with `sum ef=mu`, `sum mf=108-S`, `sum f=H`, `m>=2e+2`.
3. For each E, enumerate `1<=a_i<=M_i+e_i`, a_i!=M_i, and require
   the varying-output bound in its OWN frame (a generic degree-d varying
   target combination gives the necessary scalar inequality e<=M(d-3)).
   For each W, enumerate `1<=a_i<=m_i-2e_i-1`.
4. For each resulting primitive weight, retain the finite top-support and
   coefficient varieties satisfying the table, not just integer degree balance.
   In particular at W enumerate u,v>=0, k>=1 with
   `u+v+(p+q)k<=72`, D>0, b0*deg h<=72, c0*deg h<=108,
   `b0,c0>=1`, e<=g min(b0,c0)D. For every root-multiplicity partition
   of k, impose primitivity, distinct nonzero roots and the EXACT polynomial
   row equation, with deg R=(v-u+(p-q)k)/D in Z_>0.
   Retain the actual support and ordinary-top/partial-degree conditions too.

These are finite integer ranges: M_i<=S/3, e_i f_i<=mu-1, f_i<=mu,
m_i<=108-S; step 3 bounds all regular valuations. Polynomial coefficients
range over C, so a full profile list has continuous coefficient families.
The displayed parameterization specifies those families by exact equations;
it is not a claim that every coefficient variety is nonempty.

**VERIFIED limitation:** the 73,780 records are NOT 73,780 full-conjunction
survivors. Step 4 and same-source realizability were not solved globally.
Calling these records full Keller profiles would repeat the exact scope error
the task is designed to avoid. No finite enumeration of separate inequalities
can certify their simultaneous source realization. The smallest exact row
families are determined below; the smallest REALIZABLE full profile is unknown.

The explicit local enumeration goes through `M<=12, e<=6, deg h<=12` and
lists 96 integer **single-root** skeletons phi=(Z-c)^k satisfying the tested
integer/multiplicity restrictions, of which exactly 54 solve the full polynomial
row. All 54 are checked by exact substitution. This is exhaustive for that
declared stratum and cutoff, not for arbitrary multi-root phi. To solve the
row, set R=(Z-1)U and normalize C0=1. Then U_0=-1/(v-u) and
`(Dn-(v-u))U_n=-D(j-n)U_(n-1)` for 1<=n<j. A zero denominator
in this range is an exact obstruction, since every earlier coefficient is
nonzero. The degree-j leading cancellation closes the row otherwise. The unique smallest skeleton has k=1, so its row solution below
is exhaustive for the first physical-pole/top-degree minimum without that
single-root limitation.

## Minimal targets and what a producer must contradict

There is no invariant total order on profiles with different prime counts and
frames. Here “smallest” means lexicographic (d,mu,r,number E,number W) for
scalar/global data; locally (M,a,e,deg h), where applicable. Other orders need
not select the same local top.

**VERIFIED scalar minimum:** (a,b,mu,r,number E,number W)=(72,108,4,1,1,1)
is compatible with the arithmetic budgets. Taking minimal S gives
`delta=3, M_E=f_E=1, e_E in {2,3}; e_W=4,f_W=1,m_W=105,eta=101`.
The sheet-loss condition leaves respectively two or one retained sheets over
Gamma. The nonproper upper bound is 107, so delta=3 is allowed. At W the
separate mixed data `(M,a)=(105,35), g=35, (p,q)=(3,1)` support the exact
row `h=X(Z-1)^2, D=3, deg h=9, R=Z-1, C0=1`.
This checks a local row and the inequalities, not its realization with those
affine data or the full degree pair.

**VERIFIED — genuine contradiction for the mu=51 scalar endpoint, checked
twice:** its unique scalar tuple forces one W with e=51,f=1,m=105. In any
linear adaptation, both positive poles would trigger the reviewed shear
lowering BOTH output degrees below (72,108), impossible by GGHV22-125.
Hence a mixed frame has M=105 and 1<=a<=105-2*51-1=2. In either case
gcd(105,a)=1, so p=105 and q>=1. The required binomial factor of h has
degree p+q>=106, whereas deg h<=min(72,108)=72. Contradiction. The checker
independently confirms the unique budget tuple and both gcd/top-degree cases.
Thus the refined envelope is 4<=mu<=50; this rejects one scalar tuple already
incompatible with the conjunction of reviewed inputs, not a new producer.
BEFORE/AFTER relative to the FULL reviewed constraints is still unchanged.

The mu=50 endpoint has an exact one-W row witness at (M,a,e)=(105,3,50):
g=3, (p,q)=(35,1), h=X²Y^19(Z-1), D=51, deg h=57, j=1,
R=(1-Z)/17, C0=1. Both top exponents can be 1 within the degree ceilings;
the exact row, strict weight-sum condition and pole inequalities hold. This
witness does not supply the full outputs or show a source exists.

**VERIFIED smallest target-infinity mixed row:** M>=2e+2>=4. At M=4 the
strict wedge gap forces e=1,a=1. Then g=1, w=(4,-1), L0=3, Z=XY^4.
The unique smallest polynomial top permitted by all row tests is

    h=XY^2(Z-1), (u,v,k)=(1,2,1), D=2,
    (A,B)=(2,6), deg h=8, j=2,
    R=(Z-1)(2Z-1), T=XY R(Z), C0=1,
    H_h(T)=h.

Both roots 1 and 1/2 of R are simple/nonzero; phi's sole root 1 has l=1,
and L0*l=3!=2=D. Direct bivariate differentiation checks the identity.
For deg h<8, k>=1 forces k=1 and u+v<=2; the possibilities with D>0
either have u=v or nonpositive/nonintegral j. At degree 8 only (1,2,1)
survives. This short exhaustive argument and the independent integer loop agree.

The transported outputs still have `P_top=c1 h^b0,Q_top=c2 h^c0`, b0,c0>=1,
with b0<=9,c0<=13 in a (72,108) frame. No equality between ordinary output
degree and b0*8 or c0*8 is imposed. Lower-weight parts can supply higher
ordinary degree. At least one leading cancellation at W and all full output
pole orders must be preserved. Coefficients, lower parts, b0,c0, the actual
Euler-field normalization scalar C0, the other W and all affine E remain free
subject to the original source. The row above normalizes C0 to 1; multiply T
by the actual nonzero C0 when using it as the cofactor row. Rescaling a nonzero
root of phi to 1 is an invertible constant source scaling, not a rational shear.

For example the smallest local W row can coexist ARITHMETICALLY with mu=4,
S=3 using two W: `(e,f,m)=(1,1,4),(3,1,101)`. This is not the one-W scalar
minimum above. Its second W is not automatically viable in a degree-minimal
frame: M=101 forces p=101 for every 1<=a<101, hence p+q>72, contradicting
its required binomial factor degree. This deliberately negative refinement
illustrates why scalar projection survival is insufficient.

**VERIFIED affine mixed unequal minima:** positive sum first allows
`(M,a)=(2,1)`, w=(2,-1); negative sum first allows `(1,2)`, w=(1,-2).
The balanced (1,1) is excluded. At a general negative-sum E with (1,2),
e=1 is compatible with NONCONSTANT zero-weight residue; it is not the
constant-residue resonant row case. The positive-sum infinity cofactor
conclusion is NOT imposed at either affine profile by an unreviewed adapter.

**VERIFIED smallest resonant negative-sum row target:** w=(1,-2), Z=X²Y,
`h=X(Z-1), D=1, deg h=4`, phi=Z-1, u=1,v=0. The reviewed rational row is

    T=XY*(1-Z/2)/(Z-1), H_h(T)=h,
    l=m=1, L0=-1, lL0+mD=0.

Its pole is genuine. If attached to an actual E with constant leading Z
residue, its smallest index is **e=2**, not 1: e>a-M=1. The jet
`X=t^-1,Y=t²+t³z` has Z=1+tz, h=z and wedge=-t dt wedge dz,
which verifies this local volume order. It is not a full polynomial Keller
pair or normalizer. With one affine missing prime, e=2 is compatible with
the scalar minimum mu=4 and sheet loss; e=3 is another arithmetic option.
The general resonance condition is `mD=l(q-p)` with m,l positive integers;
no polynomial row T=XYR is forced by the positive-sum theorem here.
A producer must rule out the rational pole using additional simultaneous
polynomial-source information. Declaring T polynomial would assume the
missing conclusion. Lower-weight terms and the actual Euler coefficient
remain unconstrained by this abstract row control.

## Verification, failures located, and next action

**VERIFIED:** 101 exact controls pass with Python 3.14.6 / SymPy 1.14.0.
They include an independent scalar enumeration, positive rows, negative and
mutated rows, local volume jets, a complete non-Keller polynomial host, and
all four inverse compositions for genuine two-shear automorphisms. The
symbolic inverse of `(x+y^m,y+(x+y^m)^k)` is
`y=s-r^k, x=r-(s-r^k)^m` for arbitrary m,k>=2. These automorphisms have no
missing primes and test transport, not missing-prime necessity.

Initial infrastructure failures were located before continuing: the system
Python failed at stdin line 1 (`import sympy`); the repository's existing
`.venv/bin/python` supplies SymPy without installation. The historical path
`research/r18-literature-constraints/01-degree-constraints.md` is absent;
its stale reference is docs/literature.md lines 123–124, while the live
statement ledger supplies the cited source/hypothesis records. A zsh lookup
using `command -v -a` and unmatched globs failed on command line 1; explicit
`.venv/bin/python` resolved it. No mathematical result is inferred from any
of these symptoms. The intentionally wrong infinity jet in check.py is a
negative control whose order is checked as +1; the corrected jet has order -3.

**HYPOTHESIS / first implication left:** these allowed local data can be coupled
to the two original polynomial outputs on S with the same constant Jacobian.
Recommended next action: fix ONE of the explicit minimal local targets, record
its actual prime-to-frame adapter, and seek a new whole-source restriction on
its lower-weight output parts. For the negative-sum target, first consume the
resonance and e>=2 distinction rather than copying positive-sum pole removal.
Do not promote a row or a scalar survivor as a source profile. No JC2 claim,
new exclusion, independent-review promotion, or successor producer is made.

**Controller correction (21 Oct):** the census missed HELALI26-72-108. Its
exact certificates, conditional on GGHV22 Prop. 4.3, exclude (72,108), so the
class enumerated here is empty at that scope
([degree packet](../degree-72-108-attack-20261021/result.md)).
