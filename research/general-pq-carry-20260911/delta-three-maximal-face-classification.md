# Delta=3: the complete maximal-face classification and the polynomial primitive root

13 September 2026. **PROVED HERE at face scope, independently audited 14
September (GPT Luna, max effort, own oracle: the mixed-face ODE identity
solved from the definitions at u=x^2 y^3, p=2; log
`controller-uniform/reviews/delta-three-audit.md`): CONDITIONAL-PASS with the
hypotheses an actual degree-sum-minimal Keller pair, its nonmonomial actual
maximal face, the audited full-window power theorem and source bound, and the
strict-slope theorem; conclusions restricted to the face equation, the
compatible arithmetic, the polynomial primitive root and the function-field
chart statement ([C(x,y):C(D,y)]=alpha, (D,1/y) birational iff alpha=1). The
note's first gap stands as written: nothing here infers polynomial descent of
the transformed pair from birationality (its own control P_good becomes
D^2+v^-3+v^-1+1). Citation defect noted by the audit: "both complete face
proofs" names no files and full-window-left-face-power.md section 6 is Delta=2
only; the Delta=3 face proof is this note's own. Original header: AUTHOR PROOF
(Astra one-shot, self-reviewed; 214 exact SymPy checks in the companion
checker, including independently solved pole systems, actual Jacobian
identities, fifteen rejected configurations and 529 integer multiplicity
configurations).**
Outcome of worker packet MC-7, the first classification outside g*Delta=2.
Durable content, each at its stated scope:

1. **Classification theorem (face-equation scope).** With F=x^l y^r
   prod_i (u-c_i)^(S_i), u=x^h y^e, delta=e-h, a=(r-l)/(pK),
   b_i=delta S_i/(pK), a+sum b_i=3/K, the rational slice f=-3p*phi
   satisfies u f'+[a+sum b_i u/(u-c_i)]f=3/K. Every actual pole has exact
   positive integer order, every nonpole level is a simple zero, a rational
   homogeneous solution exists iff all weights are integers. This gives
   exactly ten K=1 types (three all-integer patterns (2;1),(1;2),(1;1,1)
   with a free constant, and seven unique-solution patterns with up to four
   distinct nonzero levels) and three K=2 types (up to two levels), with
   complete level conditions and the converse at the face equation.
2. **Arithmetic.** alpha*delta=3h-K, beta*delta=3e-K, so 3 does not divide
   delta and alpha,beta are coprime. K=1: delta divides 2g, and types II,
   VII, VIII permit even delta not dividing g (the face (xy^4-cy)^p has
   delta=2, nu=1), so a universal delta|g conclusion is false; K=2: delta
   is odd and divides g. Complete corner tables for g<=6.
3. **Polynomial primitive root.** D=(P^(1/p))_+ in C[x,y] for every Delta=3
   type: the strict-slope theorem covers K<e; the sole equality case
   K=e=2 forces F=(xy^4-cy^2)^p, whose normalized root Z^4-cZ^2 has zero
   constant term, which is precisely the only possible x^(-1) coefficient.
   The control P_bad=R^2+y^4, R=xy^4-y^2, has root pole R+1/(2x) and fails
   the slice equation.
4. **Birationality.** [C(x,y):C(D,y)]=alpha, so the chart (D,1/y) is
   birational iff alpha=1, i.e. delta=3h-K; every type admits alpha=1 for
   some g, tabulated with the g<=6 occurrences.
5. **Calibration.** The GGV Remark 7.14 corners (1,4) and (2,5) occur (type
   K=1,II) with consistent multiplicities; the published (2,7,8,12) survivor
   has Delta=5 and is outside the classification. Jacobian-zero composition
   controls (R^2,R^3) with Delta=3 directions satisfy all face statements and
   are retained.

First unsupported inference toward the terminal target: the necessary face
restrictions and polynomial D have not been turned into a Keller reduction
or contradiction for the complete original pair; a rational chart inverse
does not make the transforms polynomial (P_good=(xy^4-y^2)^2+y^3+y+1 has
polynomial D but D^2+v^(-3)+v^(-1)+1 in (D,v=1/y)), and face data do not
produce the missing regularity hypothesis. JC2 remains OPEN.

Frozen lane files: candidate SHA256 `e0039434feac4f80ac96c144946dd1a8f7a5af672095b9e14c44beec6fcf7ebb`, checker SHA256 `6d9c0496067b558dab5aee19384115dbc5de65ea2f7b0daf89c61c488a1cb04d` (copied
verbatim as `check_delta_three_face_classification.py`).

The lane text follows unchanged.

---

# Delta=3 maximal left-face classification: working candidate

Repository input: branch `chris`, commit `ec366795d8ea931e36a011563a1bac9c1a74dd4d`.
All repository inputs are read-only. This is one bounded, independent research lane.

## Working packet (frozen at start)

TERMINAL CLAIM: Original unrestricted plane JC2 over C, with all four polynomial inverse identities, or an exact genuine plane Keller counterexample. The terminal target remains OPEN.

ESTABLISHED: The supplied maximal-face rational-slice ODE, pole resonance conditions, full-window N=p/g power theorem, and h*ell0 <= g*K. Their exact hypotheses will be checked against the specified repository proofs. Here Delta=beta-alpha=3 and K is 1 or 2.

FIRST GAP: Classify all rational solutions of the face ODE compatible with the Delta=3 corner, polynomial face multiplicities, and full-window power; do not infer realization by a Keller pair.

FALSIFIER: An explicit rational-slice face outside the proposed list, failure of a proposed rational phi at any pole, or promotion of a Jacobian-zero composition control to a Keller statement.

FORBIDDEN INFERENCES: Finite computation is not universal proof; effective-root descent is not plane polynomial descent; retain zero and repeated-root strata; never promote face-level necessity or sufficiency to existence/exclusion of Keller pairs.

CHECK: Analytic rational-ODE classification, exact symbolic verification of each family, eliminated-configuration pole/residue tests, corner/divisibility enumeration, and Jacobian-zero controls. Predictions will be recorded before any computational probe.

MODE: DISCOVER, followed by FALSIFY/REVIEW of this same bounded classification.

## Incremental reading and prediction

Started with AGENTS.md and the exact repository base. Reading the specified proofs before freezing the computational prediction.

### Named prediction, before computation

Normalize a=(r-l)/(p*K), b_i=delta*S_i/(p*K), so a+sum b_i=3/K. I expect **ten resonance types for K=1 and three for K=2**, counting distinct integer-resonance patterns and numbers of nonresonant levels separately. I expect **delta is not forced odd**. This count is a prediction, not a theorem; it must survive the exact rational differential equation, including pole cancellation and collisions of levels.

For K=1, the predicted ten patterns are: three all-integer patterns (a;b)=(2;1),(1;2),(1;1,1); a=2 with two noninteger b's; a=1 with one b=1 and two noninteger b's; a noninteger with one simple pole and one other level; a noninteger with one double pole and either one or two other levels; and a noninteger with two simple poles and either one or two other levels. For K=2, the expected patterns are an origin pole, a sole nonzero pole without another level, and a nonzero pole with one other level.

### First arithmetic warning (derived before the CAS probe)

The requested conclusion `delta | g` cannot be assumed in Delta=3. The prospective K=1 integer pattern (a;b)=(1;2), at h=1,e=3,delta=2, gives alpha=1,beta=4 and F=[y*(x*y^3-c)]^p. Its initial denominator is nu=1. Thus this pattern would permit g=1 although delta=2. The exact rational ODE must check this control; the correct general divisibility may be delta/gcd(delta,2) | g, with stronger conclusions by type. No terminal inference is made from this pure-power face.

### Analytic classification mechanism

For K=1 set f=-3*p*phi. Then f tends to 1 at infinity and satisfies

    u*f' + [a + sum b_i*u/(u-c_i)]*f = 3,
    a=(r-l)/p>0, b_i=delta*S_i/p>0, a+sum b_i=3.

Every actual finite pole has the exact positive integer order a (at zero) or b_i (at c_i). At each nonzero level that is not a pole, f has a simple zero. Away from all levels, a zero is also simple. A rational homogeneous solution exists iff a and every b_i are integers; then the full solution has one arbitrary complex constant. In every other stratum the solution, if it exists, is unique and has total pole order at most two. This bounds the number of levels and yields the ten predicted patterns without finite enumeration.

### Corner arithmetic and the root threshold

The upper corner and weight give, for both K:

    alpha*delta = 3*h-K, beta*delta = 3*e-K.

Thus 3 does not divide delta, and alpha,beta are coprime. For K=2 an even delta would force h even, contrary to gcd(h,delta)=1, so delta is odd. For K=1 there is no such parity constraint.

A stronger primitive-root conclusion appears available: K<e except when K=2,h=1,e=2,alpha=1,beta=4. At that exceptional slope the K=2 origin-pole type forces F=(xy^4-cy^2)^p. The normalized p-th root of the face is Z^4-cZ^2 and has zero constant term. Finite root extraction permits only one possible negative-x monomial at equality, namely x^(-1)y^0; its coefficient is precisely that zero constant term. Thus it too should be excluded, giving polynomial D for every Delta=3 face type. The checker will distinguish this from a non-square face that really produces an x pole.

## Classification theorem at the face-equation scope

**PROVED HERE, conditional on the repository's audited actual-source premises.** The maximal face of any hypothetical degree-sum-minimal counterexample with Delta=3 belongs to precisely one of the ten K=1 types or three K=2 types below, after labeling its distinct nonzero levels. Conversely, the displayed data with their stated arithmetic and level conditions construct polynomial faces with rational slices. This converse concerns the face equation only. It does not construct an original Keller pair, an actual Magnus window, or its active gcd.

The count is by resonance pattern and number of distinct nonzero levels. Several types have continuous moduli; “ten” does not mean ten isolated polynomials. All constant multiples of the face are harmless; the literal monic corner fixes that scalar.

The reading basis is AGENTS.md, docs/target.md, the relevant PLAN.md and proof-graph entries, both complete face proofs, the higher-root note §§1–2, the strict-slope theorem in active-gap-two-finite-source-model.md §5, the calibration note §§7 and 23, and the required route/handoff/obstruction audits. The more recent calibration overrides the handoff's obsolete unverified `(75,125)` attribution. No external theorem beyond the supplied repository statements is imported, and no web access is used.

Write

    F=x^l y^r product_i (u-c_i)^S_i, u=x^h y^e,
    delta=e-h, omega=p*K,
    a=(r-l)/(p*K), b_i=delta*S_i/(p*K), T=3/K,
    f=-3*p*phi.

Here l>=0, r>l, S_i>0 are integers; the c_i are distinct and nonzero, and there is at least one c_i. Then

    a+sum b_i=T,
    u*f' + [a+sum b_i*u/(u-c_i)]*f=T.                 (1)

The conversion back to the requested slice is always

    phi=-f/(3*p), tau=x*y*phi(u).                     (2)

### Exhaustiveness by actual poles and zeros

At infinity (1) forces f to tend to 1: a positive polynomial degree j has nonzero multiplier j+T, and a negative degree cannot produce the nonzero constant T. At any actual finite pole, the order is exactly a at zero or exactly b_i at c_i. Thus every actual pole order is a positive integer. There are no poles elsewhere.

At a level c_i which is not a pole, f must vanish. This zero is simple: for a zero of order k, the first nonzero term on the left has order k-1 and coefficient c_i*(k+b_i) times the leading zero coefficient. Positivity of b_i rules out cancellation. At zero, if regular, f(0)=T/a is nonzero. Every ordinary zero away from zero and the levels is also simple. A reduced numerator and denominator therefore have the same degree M, the total actual pole order, and there are at most M nonpole levels. At least one pole is necessary.

The homogeneous equation has solution proportional to

    u^(-a) product_i (u-c_i)^(-b_i).

It is rational if and only if a and every b_i are integers, by integer valuations at all distinct points. For K=1 its positive integer partitions of total 3 are exactly `(2;1)`, `(1;2)`, `(1;1,1)`. The integrating factor is a polynomial of degree 3 divisible by u, so integration of its quotient by u supplies the full one-constant family in Types I–III. For every other K=1 stratum some weight is noninteger, so the sum of the integral weights, and hence M, is at most 2. The rational solution is then unique.

For a=2 outside Type I, the only possible pole is the double pole at zero. The remaining b-mass is 1 and requires exactly two noninteger levels: Type IV. For a=1 outside Types II–III, a pole only at zero cannot accommodate the required zeros. Exactly one b_i=1 and two further levels are necessary; both available poles are used: Type V.

For noninteger a, the nonzero resonances have total weight 1 or 2. One resonance b=1 requires exactly one other level, giving VI. Total resonance weight 2 consists either of a double pole (VII–VIII) or two simple poles (IX–X). There must be one or two other levels, and 0<a<1. This exhausts all possibilities without a computation. The coefficient identities below then prove necessity and sufficiency of the level relations.

### K=1: ten complete types

In this table a=(r-l)/p and b_i=delta*S_i/p. Every displayed level is nonzero; levels in the same row are distinct. The letter z denotes an extra numerator zero in VII and IX, not an additional face level. A free constant C ranges over all of C, including every cancellation value.

| Type | a and the nonzero levels with their b-weights | f=-3p phi | Complete level condition |
|---|---|---|---|
| I | a=2; c:1 | `[u^3-(3/2)c*u^2+C]/[u^2(u-c)]` | c arbitrary nonzero |
| II | a=1; c:2 | `[u^3-3c*u^2+3c^2*u+C]/[u(u-c)^2]` | c arbitrary nonzero |
| III | a=1; c:1, d:1 | `[u^3-(3/2)(c+d)u^2+3cd*u+C]/[u(u-c)(u-d)]` | arbitrary distinct c,d |
| IV | a=2; c:b, d:1-b; 0<b<1 | `(u-c)(u-d)/u^2` | `(2-b)c+(1+b)d=0` |
| V | a=1; c:1, d:b, e:1-b; 0<b<1 | `(u-d)(u-e)/[u(u-c)]` | `(2-b)d+(1+b)e=3c` |
| VI | 0<a<2, a!=1; c:1, d:2-a | `(u-d)/(u-c)` | `c=(a/3)d` |
| VII | 0<a<1; c:2, d:1-a | `(u-d)(u-z)/(u-c)^2` | `2z+(1+a)d=6c`, `a*d*z=3c^2` |
| VIII | a>0,b>0,a+b<1; c:2, d:b, e:1-a-b | `(u-d)(u-e)/(u-c)^2` | `(2-b)d+(1+a+b)e=6c`, `a*d*e=3c^2` |
| IX | 0<a<1; c:1, d:1, e:1-a | `(u-e)(u-z)/[(u-c)(u-d)]` | `2z+(1+a)e=3(c+d)`, `a*e*z=3cd` |
| X | a>0,b>0,a+b<1; c:1, d:1, e:b, z:1-a-b | `(u-e)(u-z)/[(u-c)(u-d)]` | `(2-b)e+(1+a+b)z=3(c+d)`, `a*e*z=3cd` |

Every parameter a,b is rational in the actual integer-multiplicity application. The algebraic identities hold for all real parameters in the displayed open ranges, but no irrational multiplicity is claimed.

The conditions specify all ratios, up to common scaling of the levels. For explicit quadratic formulas, put c=1 in VII or VIII. In VII,

    a*(1+a)*d^2-6*a*d+6=0,
    d = [3*a +/- sqrt(3*a*(a-2))]/[a*(1+a)],
    z = 3-(1+a)*d/2.                                (3)

In VIII set A=2-b, B=1+a+b. Then

    a*A*d^2-6*a*d+3*B=0,
    d=[3*a +/- sqrt(9*a^2-3*a*A*B)]/(a*A),
    e=(6-A*d)/B.                                    (4)

Both signs are retained. For IX, after c=1 and d=t, the admissible nonresonant level e solves

    a*(1+a)*e^2-3*a*(1+t)*e+6*t=0,
    z=[3*(1+t)-(1+a)*e]/2.                          (5)

For X, again c=1,d=t and A=2-b,B=1+a+b,

    a*A*e^2-3*a*(1+t)*e+3*B*t=0,
    z=[3*(1+t)-A*e]/B.                              (6)

Equations (5)–(6) include a zero discriminant. Only actual coincidences/zeros of face levels must be re-canonicalized; a zero discriminant of the equation for their ratio is not a reason to remove a solution.

To verify sufficiency for VII, write N=(u-d)(u-z). Cancellation of the resonant denominator gives

    u*N'+a*N+(1-a)*u*(u-z)-3*(u-c)^2
      =[6c-2z-(1+a)d]*u + a*d*z-3c^2.

For VIII replace the left side by

    u*N'+a*N+b*u*(u-e)+(1-a-b)*u*(u-d)-3*(u-c)^2,
    N=(u-d)(u-e).

Its coefficients are `6c-(2-b)d-(1+a+b)e` and `a*d*e-3c^2`. For IX and X the same identities replace `(u-c)^2` by `(u-c)(u-d)`, giving exactly the printed conditions. These are polynomial identities over the full parameter fields, so they prove both directions. Direct cancellation gives I–VI.

None of the ten rows is empty as a complex level family for its allowed rational weights. In IV choose c=1 and use the negative prescribed ratio. In V choose d=1,e=2; c is strictly between them. VI is immediate. In VII the discriminant in (3) is negative for 0<a<1, and its roots are nonzero and different from 1. In VIII, `A*B-3a=(1+b)(2-a-b)>0`, so (4) likewise has two nonreal roots. Its d,e cannot coincide or equal c: substitution would require a=3, contrary to a<1. For IX choose e=1,z=2 and define c,d as the roots with the printed sum and product. Their discriminant is `(a^2-14a+25)/9>0`, and neither root equals 1 or 2. For X choose e=1,z=2 similarly; its pole discriminant is `[(4+2a+b)^2-24a]/9>0`, and neither pole is a numerator zero. Thus integer data meeting the arithmetic conditions do have admissible complex levels; no hidden existence assumption enters the corner tables.

### K=2: three complete types

Here a=(r-l)/(2p), b_i=delta*S_i/(2p), and T=3/2. Every possible pole is simple and exactly one location can be resonant. There is never a rational homogeneous solution, because the total 3/2 is not integral.

| Type | Normalized data | f=-3p phi | Level condition |
|---|---|---|---|
| A | a=1; c:1/2 | `(u-c)/u` | c!=0 |
| B | a=1/2; c:1 | `(u-3c)/(u-c)` | c!=0 |
| C | 0<a<1/2; c:1, d:1/2-a | `(u-d)/(u-c)` | `c=(2a/3)d`, d!=0 |

If the origin is the pole, at most one nonzero level can be a zero, giving A. If a nonzero level is the pole, there can be zero or one further level, giving B or C. The value at zero fixes the ratio in C. These formulas satisfy (1), so the three alternatives are exhaustive and sufficient at face scope.

## Integer multiplicities and the initial power denominator

The corner relations, derived directly from `alpha*p=l+h*sum S_i`, `beta*p=r+e*sum S_i` and `h*r-e*l=p*K`, are

    alpha*delta=3h-K, beta*delta=3e-K.               (7)

In particular `gcd(delta,3)=1`. Since any common divisor of alpha,beta divides both 3 and K, their required coprimality follows. For K=1, `gcd(h,delta)=1` follows from (7). For K=2 the same gcd divides 2; primitivity therefore excludes even delta, and for odd delta it is automatic. There is no K=1 oddness theorem.

All multiplicities below are those of F, with no division by the number of Z-roots of a level. The roots of A0(Z)=F(1,Z) have multiplicity r at zero and S_i at each of the e distinct roots of Z^e=c_i. Hence

    nu = p/gcd(p,r,S_1,...,S_s).                    (8)

The quoted full-window theorem says `nu|g`, including all active negative Magnus indices. Equivalently N=p/g divides every displayed exponent. It says nothing about constructing a full source pair with these exponents.

### K=1 multiplicity table

For I, III, IV, V, VI, IX and X one necessarily has `delta|p`. Set

    v=p/delta in Z_{>0}, j=(r-l)/delta in Z_{>0},
    l=h*j-v, r=e*j-v.                              (9)

The table lists every integer condition in addition to l>=0. An empty gcd entry is not used.

| Type | j | (S_i), in the order of the level table | Extra integer ranges | nu |
|---|---|---|---|---|
| I | 2v | (v) | none | delta |
| III | v | (v,v) | none | delta |
| IV | 2v | (k,v-k) | 0<k<v | `delta*v/gcd(v,k)` |
| V | v | (v,k,v-k) | 0<k<v | `delta*v/gcd(v,k)` |
| VI | j | (v,2v-j) | 0<j<2v, j!=v | `delta*v/gcd(v,j)` |
| IX | j | (v,v,v-j) | 0<j<v | `delta*v/gcd(v,j)` |
| X | j | (v,v,k,v-j-k) | j>0,k>0,j+k<v | `delta*v/gcd(v,j,k)` |

Here a=j/v and each b_i=S_i/v. In particular Type I has `l=(2h-1)v,r=(2e-1)v`; III and V have `l=(h-1)v,r=(e-1)v`. All these seven types force `delta|g`, with the stronger nu conditions printed above. The condition l=0 is retained.

The remaining three types are the important even-delta branch. Set

    epsilon=gcd(delta,2), delta0=delta/epsilon,
    V=p/delta0 in Z_{>0}, v=V/epsilon=p/delta.

Thus v is allowed to be a half-integer. Requiring v to be an integer here would incorrectly delete faces. Put t=sum of the multiplicities of the nonresonant levels, so

    S_c=2v,
    l=(h-1)v-h*t, r=(e-1)v-e*t,
    a=1-t/v.                                       (10)

| Type | Other multiplicities | Range | nu |
|---|---|---|---|
| II | none, t=0 | none | delta0 |
| VII | S_d=t | t integer, 0<t<v | `delta0*V/gcd(V,t)` |
| VIII | S_d=k,S_e=t-k | k,t-k positive integers, t<v | `delta0*V/gcd(V,k,t-k)` |

Again l>=0 is essential. If delta is even, (7) forces h,e odd, so `(h-1)v` and `(e-1)v` are integers even when v is not. If delta is odd, v=V is integral. These formulas therefore retain all integer and half-integer scaling strata.

For (9), a level of multiplicity v, or the sum of the IV multiplicities, proves v is integral; the weight equation and `gcd(h,delta)=1` then prove j is integral. Taking the gcd in (8) gives the printed formulas, using `gcd(h,e)=1`. For (10), `2v` is integral. If delta is odd, `gcd(delta,e-1,2)=1`, and the gcd in (8) is `gcd(V,other multiplicities)`. If delta is even, the multiplicity 2v=V gives the same gcd directly. This proves every nu entry, without an assumption about generic coefficients.

Consequently the uniform K=1 conclusion is

    delta | 2g, equivalently delta/gcd(delta,2) | g. (11)

The stronger `delta|g` holds except possibly in II, VII and VIII. The claimed universal `delta|g` would be false: at h=1,e=3,delta=2, Type II gives

    F=(xy^4-cy)^p, nu=1,
    phi=-(u-c)/(3p*u), u=xy^3.

This is compatible with g=1 and the face/source bound. It is also a valid rational-slice composition control, not a Keller counterexample.

### K=2 multiplicity table

Now delta is odd, and `delta|p` in every type. Put `v=p/delta` and `j=(r-l)/delta`. Then

    l=h*j-2v, r=e*j-2v.

| Type | j | Multiplicities | Polynomial-face restriction | nu |
|---|---|---|---|---|
| A | 2v | S_c=v | `l=2(h-1)v>=0`, `r=2(e-1)v` | delta |
| B | v | S_c=2v | h>=2, `l=(h-2)v`, `r=(e-2)v` | delta |
| C | 0<j<v | S_c=2v, S_d=v-j | h*j>=2v; `c=(j/(3v))d` | `delta*v/gcd(v,j)` |

In C, the a of the normalized level table is j/(2v). The gcd calculation in B and C uses odd delta; it must not be replaced by an unjustified cancellation of a factor 2. Thus every K=2 type forces

    delta odd, delta|g.                              (12)

A quick independent derivation of (11)–(12) is useful. Divide all multiplicities by N. A nonzero pole of order k gives `delta*(S_i/N)=g*K*k`. An origin pole gives `delta*sum(S_i/N)=g*(3-K*k)`. The only possible orders are k=1,2 for K=1 and k=1 for K=2. Therefore delta|2g in K=1; in K=2 oddness improves delta|2g to delta|g. The full table gives the sharper denominators.

## Source restriction and the complete corner lists for g<=6

Write l=N*L, r=N*R and S_i=N*T_i, with N=p/g. The quoted source bound is

    h*ell0 <= g*K, ell0>=1,
    h*ell0 < g*K if L>0.                            (13)

If L=0, the nonzero constant term of the level product makes the face contain `y^r` with nonzero coefficient. The weight bound excludes any higher zero-x term, so `ell0=R` and equality holds in (13). This retains the boundary stratum; using strict inequality unconditionally would lose valid types.

The following are exact lists permitted by the face ODE, full-window denominator and (13). They are not lists of realized Keller pairs. Other repository or published restrictions may impose additional conditions. Each list is uniform in p,q subject to the original chart restrictions and `g|gcd(p,q)`, `g<gcd(p,q)`; no fixed degree pair is used.

For K=1 the exact slope criterion for existence of some listed face data is:

* For `1<=h<g`, take any delta with `delta/gcd(delta,2)|g` and `delta|(3h-1)`. Type II constructs such data.
* At `h=g`, delta is 1, or delta is 2 and g is odd. For delta=1 use II if g=1 and VI if g>1. For delta=2 use II if g=1 and VII if g>1.

For necessity in the boundary case, (7) and (11) give `delta|gcd(3g-1,2g)=gcd(g-1,2)`. Conversely at h=g,delta=1,g>1 choose effective exponents `L=0,R=1,T=(g,2g-1)` in VI. At h=g,delta=2,odd g>1 choose `L=0,R=1,T=(g,(g-1)/2)` in VII. These are positive integers, have nu|g, and their level equations have solutions by the preceding proof. For h<g, Type II's exponents are integral because even delta forces odd h,e; when h>1 choose ell0=1 to satisfy the strict bound. At h=1,L=0 the exact value ell0=g satisfies equality. Thus no merely necessary arithmetic test has been mistaken for sufficiency at face scope.

For K=2 the exact slope criterion is

    delta an odd divisor of g,
    1<=h<=2g, delta|(3h-2).                          (14)

Primitivity follows automatically. Type A supplies every h<2g. At h=2g, (14) forces delta=1; B supplies g=1, and C supplies g>1 with `L=0,R=1,T=(2g,g-1)`. This proves completeness of the finite arithmetic lists below.

### K=1 corners

| g | Complete possible (alpha,beta) |
|---|---|
| 1 | (1,4), (2,5) |
| 2 | (1,4), (2,5), (5,8) |
| 3 | (1,4), (2,5), (4,7), (5,8), (8,11) |
| 4 | (1,4), (2,5), (4,7), (5,8), (8,11), (11,14) |
| 5 | (1,4), (2,5), (4,7), (5,8), (7,10), (8,11), (11,14), (14,17) |
| 6 | (1,4), (2,5), (4,7), (5,8), (7,10), (8,11), (11,14), (14,17), (17,20) |

### K=2 corners

| g | Complete possible (alpha,beta) |
|---|---|
| 1 | (1,4), (4,7) |
| 2 | (1,4), (4,7), (7,10), (10,13) |
| 3 | (1,4), (4,7), (7,10), (10,13), (13,16), (16,19) |
| 4 | (1,4), (4,7), (7,10), (10,13), (13,16), (16,19), (19,22), (22,25) |
| 5 | (1,4), (2,5), (4,7), (5,8), (7,10), (10,13), (13,16), (16,19), (19,22), (22,25), (25,28), (28,31) |
| 6 | (1,4), (4,7), (7,10), (10,13), (13,16), (16,19), (19,22), (22,25), (25,28), (28,31), (31,34), (34,37) |

### Distribution among individual types

For compactness this table lists alpha only; every entry means the corner `(alpha,alpha+3)`. A dash means the type has no admissible integer multiplicity data at that g under (13).

| K,type | g=1 | g=2 | g=3 | g=4 | g=5 | g=6 |
|---|---|---|---|---|---|---|
| 1,I | — | 1,2 | 2,5 | 1,2,4,5,8 | 1,2,5,8,11 | 1,2,4,5,7,8,11,14 |
| 1,II | 1,2 | 1,2 | 1,2,5 | 1,2,4,5,8 | 1,2,4,5,8,11 | 1,2,4,5,7,8,11,14 |
| 1,III | 2 | 1,2 | 2,5 | 1,2,4,5,8 | 1,2,5,8,11 | 1,2,4,5,7,8,11,14 |
| 1,IV | — | 2 | 2,5 | 1,2,4,5,8 | 2,5,8,11 | 1,2,4,5,7,8,11,14 |
| 1,V | — | 2 | 2,5 | 1,2,4,5,8 | 2,5,8,11 | 1,2,4,5,7,8,11,14 |
| 1,VI | — | 2,5 | 2,5,8 | 1,2,4,5,8,11 | 2,5,8,11,14 | 1,2,4,5,7,8,11,14,17 |
| 1,VII | — | 5 | 4,5,8 | 4,5,8,11 | 4,5,7,8,11,14 | 2,4,5,7,8,11,14,17 |
| 1,VIII | — | — | 8 | 5,8,11 | 5,7,8,11,14 | 4,5,7,8,11,14,17 |
| 1,IX | — | 5 | 5,8 | 4,5,8,11 | 5,8,11,14 | 4,5,7,8,11,14,17 |
| 1,X | — | — | 8 | 5,8,11 | 5,8,11,14 | 4,5,7,8,11,14,17 |
| 2,A | 1 | 1,4,7 | 1,4,7,10,13 | 1,4,7,10,13,16,19 | 1,2,4,5,7,10,13,16,19,22,25 | 1,4,7,10,13,16,19,22,25,28,31 |
| 2,B | 4 | 4,7 | 4,7,10,13 | 4,7,10,13,16,19 | 2,4,5,7,10,13,16,19,22,25 | 4,7,10,13,16,19,22,25,28,31 |
| 2,C | — | 10 | 7,10,13,16 | 7,10,13,16,19,22 | 7,10,13,16,19,22,25,28 | 7,10,13,16,19,22,25,28,31,34 |

The checker enumerates integer effective exponents directly: `1<=h<=gK`, `L=(h(R-L)-gK)/delta>=0`, `R-L>0`, and `delta*sum T_i=3g-(R-L)`, with positive partitions into at most four levels. It checks all 529 admissible multiplicity configurations for g<=6 against the independent closed slope formulas above, the exact nu formulas and all signed indices from `1-p` through `p+1` at p=2g. The finite enumeration certifies this finite table only; the exhaustion of ODE types and the slope criteria were proved first.

## Polynomial primitive root in every Delta=3 type

**PROVED HERE:** at the stated actual maximal-face/source hypotheses,

    D=(P^(1/p))_+ belongs to C[x,y]

for every Delta=3 source pair, with no restriction on g beyond the existing source hypotheses. This conclusion is stronger than merely knowing the effective root. It does not make D a Keller coordinate or erase any later coefficient of P.

For K=1, e>=2 gives K<e, so the quoted strict-slope theorem applies directly. For K=2 it applies whenever e>=3. The only remaining slope is h=1,e=2,delta=1. Equation (7) forces `(alpha,beta)=(1,4)`. Type B has l=-p and is not a polynomial face; Type C has l=j-2p<0. Therefore only A remains, and

    F=y^(2p)*(xy^2-c)^p=(xy^4-cy^2)^p.              (15)

Here is the required equality argument, rather than an illicit use of the strict inequality. Set

    A(t,Z)=t^(2p)*P(t^2,t^(-1)*Z).

The maximal-face property makes A polynomial in t,Z and monic in Z. Finite extraction of its monic p-th root gives

    E(t,Z)=(A^(1/p))_+
          =t^2*D(t^2,t^(-1)*Z) in C[t,Z].           (16)

The coefficients of the original D lie in C[x,x^(-1)], since root extraction divides only powers of its monomial leading coefficient. A monomial `x^i*y^j` with i<0,j>=0 would have exponent `2+2i-j` in (16). Nonnegative exponent is possible only for i=-1,j=0, and then it is exactly zero. But (15) gives

    A(0,Z)=[Z^2*(Z^2-c)]^p,
    E(0,Z)=Z^4-cZ^2,

whose constant coefficient vanishes. Thus the sole candidate `x^(-1)` coefficient vanishes. Every negative x exponent is excluded. This uses the exact face coefficient, not an estimate from a leading D degree. The proof needs the rational face classification and the finite monic extraction; it does not assume full-P power or infer later-face powers from the maximal face.

The root check uses the formal monic binomial series. An initial implementation using SymPy's analytic principal square root returned `sqrt(x^2)/x` and failed four root comparisons; replacing that branch-ambiguous operation by the prescribed formal monic extraction resolved the failures. This was an oracle implementation issue, not a mathematical inference about x.

The exact hostile control

    R=xy^4-y^2,
    P_bad=R^2+y^4,
    (P_bad^(1/2))_+=R+1/(2x)

really has the forbidden root pole at equality. Its face has two distinct levels `1+i` and `1-i`, each normalized b=1/4, with a=1 at K=2. One origin pole cannot supply their two required zeros, so its face fails the rational-slice equation. In contrast `P_good=R^2+y^3+y+1` has the same permitted maximal face R^2 and primitive root R. Thus the coefficient argument discriminates the obstruction rather than incorrectly asserting a non-strict slope theorem.

## Exactly when the chart (D,1/y) is birational

Since deg_x D<=alpha and its leading y term is `x^alpha*y^beta`, its x degree is exactly alpha. Over C(y), the polynomial map x -> D has degree alpha, so

    [C(x,y):C(D,y)]=alpha.

One elementary proof is that `D(X)-T` is irreducible over C(y)(T): the polynomial `T-D(X)` is prime and primitive in C(y)[X,T], and Gauss's lemma gives the assertion. Therefore `(D,1/y)` is birational **if and only if alpha=1**. For alpha=1 write `D=x*C(y)+B(y)`, with C monic of degree 4. Its rational inverse is

    y=1/v, x=[D-B(1/v)]/C(1/v).

This proves a function-field statement; it is not a claim that the transformed P,Q are polynomial at v=0 or at every zero of C(1/v).

In all type tables the exact alpha=1 stratum is

    delta=3h-K.                                     (17)

For K=1, types I–V satisfy their nonnegative-l condition automatically at (17). Type VI additionally requires `a>=1/h` with a!=1; VII–X require `a>=1/h` with a<1, so necessarily h>=2. Here a is the K=1 table parameter. For K=2, (17) and odd delta require odd h. Type A permits h>=1, B requires h>=3, and C requires `j/v>=2/h` with j/v<1, hence h>=3. In every case the relevant nu|g and source bound still apply.

No one of the thirteen resonance types intrinsically forces alpha>1 for all g. To make this precise, the following are witnesses at the level of full-window-compatible multiplicity data and (13); they do not assert source-pair existence. The parameters a,b are those in the normalized level tables.

| Type | One (h,delta,g) with alpha=1 | Parameters where needed | g<=6 admitting alpha=1 |
|---|---|---|---|
| 1,I | (1,2,2) | a=2 | 2,4,5,6 |
| 1,II | (1,2,1) | a=1 | 1,2,3,4,5,6 |
| 1,III | (1,2,2) | a=1 | 2,4,5,6 |
| 1,IV | (1,2,4) | b=1/2 | 4,6 |
| 1,V | (1,2,4) | b=1/2 | 4,6 |
| 1,VI | (1,2,4) | a=3/2 | 4,6 |
| 1,VII | (2,5,10) | a=1/2 | none |
| 1,VIII | (2,5,20) | a=1/2,b=1/4 | none |
| 1,IX | (2,5,10) | a=1/2 | none |
| 1,X | (2,5,20) | a=1/2,b=1/4 | none |
| 2,A | (1,1,1) | a=1 | 1,2,3,4,5,6 |
| 2,B | (3,7,7) | a=1/2 | none |
| 2,C | (3,7,21) | a=1/3 | none |

Every other corner in the g<=6 tables has alpha>1, and the proposed chart has exactly that field degree rather than being birational.

## Zero strata, repeated levels and calibration controls

The factorization uses the *actual* distinct nonzero levels. Coincident nonzero levels are combined by adding their multiplicities; a level tending to zero contributes its full factor `u^S=x^(hS)y^(eS)` to l,r. These operations preserve the complete equation and the total weight, so the resulting nonmonomial face is classified again. If all nonzero levels disappear, the face becomes monomial and is outside the expressly nonmonomial-face premise; it is not “excluded” by a theorem whose premise has disappeared. A zero multiplicity is removed from the list of actual factors, never by saturation.

For example III with c=d becomes II, with the full C-family preserved. In V a zero pole level c=0 moves its unit weight to the origin, giving IV with a=2. VII–VIII include arbitrary repeated polynomial factors at their pole levels. If the two pole levels of IX–X collide, their multiplicities add to 2 and give VII–VIII. If their nonresonant levels collide while staying separate from all poles, the forced simple-zero condition detects failure; if a pole collides too, one must first re-canonicalize and then apply the smaller type. This is an explicit exclusion by the ODE, not omission of a discriminant stratum.

I retains C=0 (origin cancellation) and C=c^3/2 (nonzero-pole cancellation). II retains C=0 and C=-c^3. III retains C=0, `C=c^2(c-3d)/2`, and `C=d^2(d-3c)/2`, including their coincidences when c=3d or d=3c. In IX the ratio quadratic can have zero discriminant with distinct actual levels. For example a=1/2,c=1,d=3+2*sqrt(2), e=1+d, z=3(1+d)/4 satisfies the equation; the checker retains it. No all-integer homogeneous constant or repeated-factor multiplicity has been discarded.

The supplied GGV Remark 7.14 corner list, as transcribed in the local calibration audit, contains exactly these Delta=3 primitive directions:

| Primitive (alpha,beta) | A0 values in that list | d=gcd(A0) | Proper divisors g<=6 compatible with the listed d |
|---|---|---|---|
| (1,4) | (5,20), (9,36), (10,40) | 5; 9; 10 | {1}; {1,3}; {1,2,5} |
| (2,5) | (6,15), (10,25), (12,30), (14,35) | 3; 5; 6; 7 | {1}; {1}; {1,2,3}; {1} |

Both directions occur in this classification with fully consistent multiplicities for every displayed proper g divisor. For `(1,4)` use K=1,II, h=1,e=3,delta=2 and

    l=0, r=p, S=p, nu=1, ell0=g.

For `(2,5)` use K=1,II, h=1,e=2,delta=1 and

    l=0, r=p, S=2p, nu=1, ell0=g.

Take arbitrary p=d*m,q=d*n in the original degree hypotheses, retaining g|d and g<d; all exponents are divisible by p/g and h*ell0=gK. This is compatibility of necessary face data, not a Keller construction or a claim that GGV's listed corners are realized. The audit itself labels Remark 7.14's list “submitted without proof”; this lane does not strengthen its external evidence class.

The published surviving `(alpha,beta,p,q)=(2,7,8,12)` has Delta=5 and ordinary degrees 9*8=72, 9*12=108. It is outside the classification by its exact Delta, not by a failed residue test or a purported exclusion. For comparison, the compatible Delta=5 face `(y*(xy^3-c)^2)^p` has normalized K=1 data a=1,b=4 and rational `f=(u-c)/u` at total T=5. It satisfies the T=5 equation and fails the T=3 equation by the constant 2. This is a compatible control, not an assertion that the literature fixes that precise level factorization.

## Checks, evidence class and the first remaining gap

The self-contained checker solves the complete allowed-pole linear system independently of the proposed formulas for an explicit positive-integer face in every type. It then differentiates the actual x,y polynomials to verify `J(F,tau)=F`, checks every actual pole order and every regular level zero, retains all homogeneous constants and selected cancellation/coalescence strata, and proves that the fifteen listed removed configurations have no rational solution of the complete ansatz. Symbolic polynomial coefficient identities test the full parameter families, while the analytic proof supplies exhaustion.

The composition controls

    R=xy^4-y, R=xy^4-y^2, or R=y*(xy^2-1)^2,
    P=R^2, Q=R^3

have Delta=3 leading directions and satisfy their applicable rational face equations and polynomial-root identities. Direct differentiation gives J(P,Q)=0. They are intentionally retained. The classification and root theorem never claim that a rational slice, a face power, or a polynomial primitive root forces a Keller pair or rules out those controls.

**First unsupported inference toward the terminal target:** these necessary face restrictions and polynomial D have not been turned, for the full original pair and every remaining coefficient stratum, into a genuine polynomial Keller degree reduction or contradiction. In particular, a rational chart inverse is not a proof that the transforms of P,Q are polynomial, and face data do not produce the missing regularity hypothesis. The polynomial support control `P_good=(xy^4-y^2)^2+y^3+y+1` has polynomial D=xy^4-y^2 but becomes `D^2+v^(-3)+v^(-1)+1` in (D,v=1/y). This demonstrates the failure of that inference from root/face data alone; it does not contradict the additional integrality conclusions available for actual pairs in specified repository subfamilies.

There is no unproved implication inside the displayed face classification, denominator calculations, finite corner lists, or equality-case primitive-root argument. They remain a single-run proof candidate with self-review and exact checks; no independent model audit was requested or performed and no authoritative repository state is promoted. Original unrestricted JC2 remains OPEN. No inverse identity, global descent, actual-pair realization or terminal exclusion is claimed.

The current checker run reports **214 PASS, 0 FAIL** under SymPy 1.14.0. Its finite evidence is kept distinct from the symbolic proof. The checker can be run directly with `python3 -B check_candidate.py`; it writes no files.

### Final provenance audit

This lane started at ec366795d8ea931e36a011563a1bac9c1a74dd4d and made no repository edits or state-changing Git calls. Concurrent external work advanced chris to 8f16db3ba9258a70b51f0b98d28b708867db9b41 during the run. A read-only diff against the requested base confirmed that every primary mathematical proof note used here, AGENTS.md, docs/target.md and the calibration note remained identical; the relevant established PLAN/proof-graph premises also remained unchanged. The added concurrent results are not premises of this candidate. Only candidate.md, check_candidate.py and report.md were written by this lane, all in the requested scratch directory. The checked X family also retains an explicit zero ratio-discriminant example with distinct actual levels; the final 214-check run includes this, all thirteen alpha=1 witnesses, and simultaneous Type III pole cancellations.
