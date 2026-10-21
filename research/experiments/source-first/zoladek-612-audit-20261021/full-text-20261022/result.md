# Full-text audit of Żołądek 2008, Theorem 6.12

Read base: f0db0d82fc87d6e67f612f3039343535e9328c91.

**Verdict: GAP FOUND.** The printed proof has an independent one-pole
scope gap at Lemma 5.5 / Proposition 5.11, carried into p.465, parts K–L.
It does **not** depend on the inclusion criticized in Lemma 4.10.
This verdict concerns the supplied proof, not a counterexample to its theorem.

**HYPOTHESIS (initial question).** The proof of the geometric-degree-five
exclusion avoids the criticized inclusion in Lemma 4.10, and its separate
degree-five calculation is complete. The nearest previous attempt is the
parent result.md: its obstruction was missing primary text, now supplied.
The cheapest relevant falsifier is an exact dependency and rational-function
check of Corollary 6.11 and proof parts L–M, not a new monodromy search.

**VERIFIED (scope).** One worker, no delegation, no commits; all writes are
inside this directory. The original PDF stays at its supplied location.
The local Python environment lacks PyMuPDF (`import fitz`, stdin line 1,
ModuleNotFoundError); PDF inspection uses the available Poppler tools instead.
This is a tool availability failure, not a mathematical result.

**VERIFIED (primary quotation).** Henryk Żołądek, *An application of
Newton–Puiseux charts to the Jacobian problem*, Topology **47** (2008),
431–469, DOI 10.1016/j.top.2008.04.001, journal **p.461**:

> Theorem 6.12. Any Jacobian map P with degₜₒₚ P ≤ 5 is invertible.

Here the map symbol in the PDF is transcribed as P; the subscript “top”
is typographical. The supplied text extract has the statement at line 2753.
The definition of Jacobian map is at p.431, lines 34–47: a polynomial
map C²→C² with determinant one. The introduction pp.432–433, lines 147,
173–175, identifies geometric degree and the four-/five-sheeted conclusion.

**VERIFIED (BEFORE / AFTER).** The repository's admitted
hypothetical noninvertible plane Keller class has μ≥5. It is **unchanged**
by this audit: the degree-five proof is not promoted. No shared
literature registry or proof graph is changed here.

## 1. Degree, source adapter, and the published criticism

**VERIFIED (degree convention and adapter).** The degree in 6.12 is the
generic number of sheets, not max(deg f,deg g). Besides the introduction
pp.432–433, see p.457, Definition 6.3 (extract 2322–2336), and pp.457–459,
Proposition 6.5 and Lemma 6.8 (2359–2399, 2505–2509): the degree is counted
by preimages of a typical point. For the actual P,Q in S=C[x,y] with the
same J(P,Q)=κ≠0, algebraic independence follows from dP∧dQ≠0. Generic
finiteness and characteristic-zero separability identify that count with
μ=[C(x,y):C(P,Q)]. Replacing Q by Q/κ makes J=1, leaves R and its full
normalization A in C(x,y) identical, and transports both inverse equations
in each direction. Theorem 3.2's source and target polynomial automorphisms
preserve the function-field degree; their ring isomorphisms transport the
whole source and normalization. They do not substitute an anonymous cover.
No missing prime is assumed to have index >1.

**VERIFIED (criticism freshly checked).** C. Valqui, J. A. Guccione and
J. J. Guccione, *On the shape of possible counterexamples to the Jacobian
Conjecture*, J. Algebra **471** (2017), 13–74,
[DOI](https://doi.org/10.1016/j.jalgebra.2016.08.039), printed **p.15**,
paragraph referring to [12, Theorem 4.12], identify the unproved inclusion
I₂⊂(1/m)Γ(f₂) in [12, Lemma 4.10]. The publisher-version page was read
through [the primary PDF](https://ri.conicet.gov.ar/bitstream/handle/11336/38635/CONICET_Digital_Nro.5361919d-1a91-4d1e-bf2a-cd79712aa9a2_A.pdf?isAllowed=n&sequence=2).
Their B is a minimum gcd of polynomial degrees. They do not there criticize
geometric degree five or trace 6.12. The corresponding Żołądek locations
are p.447, Lemma 4.10 (1609–1627), and p.448, Theorem 4.12 (1645–1654).

## 2. Dependency trace, including what can be bypassed

**VERIFIED (internal read depth).** I read the complete printed proof of
6.12, pp.461–465, parts A–M (2753–3261), and the supporting proofs in
Sections 2–6 and Appendix listed below. Page numbers are journal pages;
line numbers refer to the supplied `literature/external/zoladek-2008.txt`.
The original PDF's pp.461,465,467 were also rendered and inspected, so the errors
identified there are not inferred from OCR alone. This is an audit with
external input boundaries, not a claim to reprove every cited book theorem.

| Consumer | Premises actually used | Primary locations / audit boundary |
|---|---|---|
| 6.12 A–C | 6.11, 6.9; comparison of adjacent expansions, power divisibility, finite NP path | pp.461–463, 2754–2895; 5.1, 5.8, 5.11, 5.13 below |
| 6.12 D–I, degree-four Case 1 | 6.11; 6.9; A.5 and A.7; 6.7, 6.5 for nodal side branches; left dicritical | pp.463–464, 2896–3133 |
| 6.12 J–K, degree-four Case 2 | no-node conclusion; A.7; deg c=0 from 5.5; recursive predecessor calculation | pp.464–465, 3135–3213 |
| 6.12 L, degree-five Case 3 | Case 2 calculation with H=5; same A.7 / 5.5 inputs | p.465, 3214–3234 |
| 6.12 M, degree-five Case 4 | same inputs; one extra degree-three rational function before the degree-two recurrence | p.465, 3235–3261 |
| 6.11 | 6.10; actual-chart lattices; m/n∉Z from 3.2; polynomial equation 3.15(c); degree 2,3 exclusion | pp.460–461, 2607–2750 |
| 6.10 | 6.8, 3.14, 3.15(c), primitive charts; roots simple and disjoint | pp.459–460, 2553–2606 |
| 6.8, 6.9 | primitive source and target uniformizers and the actual residue parameters z=u^k, W=U^η | p.459, 2505–2551; 2.6, 2.11–2.12, pp.436–438 |
| 6.5–6.6 | Orevkov's Euler/local-degree identity; smoothness/local-degree jump; rectification of an affine line in the degree-three case | pp.457–458, 2358–2486; Orevkov [27] |
| 6.7 | SAME J=1 and primitive transverse parameter give index l−k | pp.458–459, 2488–2504 |
| 5.1, 5.8 | joint formal expansions of the same f,g, shared leading vertex, 3.6, 3.9, 5.3 and 5.5 | pp.450,452–453, 1780–1820,1979–2045 |
| 5.5 | A.5 and A.7 asserted to imply deg c=0 | p.451, 1919–1926: first unsupported one-pole bridge |
| 5.9, 5.11, 5.13–5.14 | vertex geometry; 5.8; rationality implies powers; A.7 used to assert strict loss of power | pp.453–454, 2046–2143; 5.11 at 2063–2083 |
| 3.6, 3.9 | formal binomial expansion, then the same Jacobian differential equation | p.441, 921–1005 |
| 3.14–3.15 | 3.2, 3.4, 3.11–3.12, Newton–Puiseux resolution | pp.442–443, 1016–1178 |
| 3.11 | Heitmann [14]; internal proof via 4.3–4.4 and 4.2 | pp.445–446, 1411–1470; NOT 4.10 or 4.12 |
| 4.2 | A.3–A.8 for numerical restrictions; A.10 only for unused finiteness-of-orbits statement | pp.444–445, 1279–1343 |
| A.3–A.8 | elementary integration, local orders, rationality; scope (A.4) requires ≥2 finite factors with exponents outside Z≥0 | pp.467–468, 3428–3585 |

**VERIFIED (cited inputs and read-depth limits).** The original external
roots are Abhyankar [1] for polynomial coordinate reduction in 3.2,
Heitmann [14] for 3.11 and the power observation 5.11, Newton–Puiseux
theory and the primitive-coordinate facts reconstructed in Section 2,
and Orevkov [27] for 6.5 and degree 2,3. Section 2's Theorem 2.2 cites
[27] and Lê–Michel–Weber [17] for the resolution/bamboo description;
Eisenbud–Neumann [11] supplies terminology/characteristic pairs, not an
additional numerical exclusion. The degree-three and simply-connected-left
curve alternatives also invoke Zaidenberg–Lin [33] (5.4, p.451) and
Abhyankar–Moh rectification (6.6, p.458). The paper's direct proof of
6.5(b) replaces Orevkov's Mumford/Milnor argument by a deck transformation
argument; no independent new audit of that replacement is used here.
These external texts were not all freshly reconstructed. Their exact roles
are exposed rather than silently certified by reading 6.12.

**VERIFIED (specific external repair boundary).** Proposition 5.11 is
attributed to Heitmann [14, Proposition 1.10], J. Pure Appl. Algebra
**64** (1990), 35–72, DOI 10.1016/0022-4049(90)90005-3. A faithful
independent application of that original proposition might bypass its
defective internal proof. No current local copy was found; the publisher
request returned 403 and the API request did not return readable text.
The archived r18 receipt and current registry cover other Heitmann results,
not Proposition 1.10. Thus this audit does not declare that an independent
Heitmann-based repair is impossible or absent from the literature. Its
GAP FOUND verdict is for the displayed analytical argument, and its
acceptance recommendation remains withheld at this explicit read boundary.

**VERIFIED (clean bypass).** For μ≤4 use the repository's already admitted
AUDIT-OREV87-T11 and AUDIT-DOM00-T1. Then only degree-five Cases 3 and 4,
not the new degree-four proof D–K, need to work. Orevkov's
AUDIT-OREV87-L42 is precisely the imported local-degree/Euler identity
behind 6.5; it does not repair an analytic asymptotic assertion in 5.5.
The independent degree-five path still uses 5.5 and the same invocation
of A.7 through “as in Case 2” in L. Domrina therefore bypasses the
degree-four casework but not the one-pole issue.

**VERIFIED (answer about the criticized inclusion).** No dependency above
requires 4.10, 4.12, their gcd improvement, or their web-diagram inclusion.
Theorem 3.11's proof is earlier, using 4.3–4.4, and Section 5 proves
comparison statements which Section 4 consumes in the opposite direction.
It would be incorrect to infer 6.12→4.12 merely because both use Section 5.
The actual-chart lattice in 6.11 is not the criticized assertion that an
edge of the reduced web diagram stays an edge of the full f₂ diagram.

## 3. First bad bridge: the one-pole case is not covered

**VERIFIED (exact appendix counterexample).** On p.467, equation (A.6)
and Lemma A.5, extract 3490–3521, allow k=1, ν₀=0, s=1, w₁=1,
ν₁=−2. Thus Φ(u)=(u−1)⁻². The primitive with lower limit 2 is

    Ψ(u) = (u−2)/(u−1),    Ψ'(u) = Φ(u),    Ψ(2)=0.

It is a Darboux function under Definition A.1: a product of integer powers
of linear factors. A.5 asserts Ψ=u R(u)/(u−1) with polynomial R, but that
would require R=(u−2)/u. This is an exact counterexample to A.5 **as
printed**, without any appeal to Keller sources. Adding a constant can
sometimes repair that representation, but the constant in the actual
quasi-Puiseux coefficient is fixed, not freely adjustable at this step.

**VERIFIED (charitable interpretation).** The appendix introduces Darboux
integrability modulo an additive constant. If A.5 is intended only as
an existential assertion after choosing that constant, this example is
not a counterexample to that weaker interpretation. The audit verdict
does not depend on rejecting that interpretation: the integer-exponent
one-pole example below still defeats the invocation of A.7, even with
a nonzero limit at infinity and a polynomial numerator of the A.5 form.

**VERIFIED (where the proof loses the hypothesis).** The proof of A.5
substitutes z=u^k and invokes A.4. The transformed exponent at z=0 is
(ν₀+1)/k−1. In this example it is zero, so z=0 is not a pole or branch
point. Removing it leaves ONE finite factor. Starting at extract 3430,
assumption (A.4) requires s≥1 and s+1 actual factors with exponents outside
Z≥0, hence at least TWO. A.6 and A.7 explicitly inherit that assumption.
They cannot be used to infer that this one-pole primitive has a noninteger
exponent. A.7 itself is not refuted on its stated two-factor domain.
The degree formula for R printed in A.6 is also off by one relative to its
displayed s+1 factors, but that typographical issue is not the verdict.

**VERIFIED (first unsupported Keller implication).** Lemma 5.5, p.451,
extract 1919–1926, claims c(u)→a finite nonzero constant for every stated
right Abhyankar/transitory chart with γ<1, and gives only A.5 and A.7 as
proof. But 4.2(a), pp.444–445, extract 1290, explicitly permits
k_d=1 and φ=const·(u−u₀)^ε. Its Schwarz–Christoffel integrand has one
finite pole when ε(1−γ)/p>1. The primitive −1/(u−1), whose derivative
is (u−1)⁻², instead tends to zero at infinity. Thus the cited analytic
argument does not force the asserted nonzero constant on its entire scope.
No separate exclusion of one-pole Abhyankar charts was found in the
dependency proofs. In particular they are retained in the non-node form
φ=(u^k−w)^H used in 6.12 when k=1.

**VERIFIED (second occurrence, closer to μ=5).** Proposition 5.11,
p.454, extract 2074–2083, invokes A.7 to exclude the case when the next
φ remains a power and its integrand exponents are negative integers.
Again a one-factor integrand is not excluded by A.7. On p.465, extract
3208, part K says κ cannot be an integer by A.7. Part L, the μ=5 Case 3,
imports that assertion by “As in Case 2” (3216–3217). This is a concrete
load-bearing occurrence, not just an unused defect in an appendix.

**VERIFIED (an omitted degree-two coefficient map).** Even assuming the
nonzero limit asserted in 5.5 does not justify that use of A.7. Set

    k=1, h=2, s=1, κ=1+h/s=3,
    φ=(u−1)^H,  c(u)=u(u−2)/(u−1)^2.

Then c'=2(u−1)⁻³, c(∞)=1, and c is a rational Darboux map of degree two.
The new target denominator is η=1 and the local multiplicity formula
gives μ_D=1, so μ_D deg(c)=2, exactly the Case 3 budget.
This is the excluded integer-κ branch, not a failed numerical test.
For example, take H=5, primitive denominator K=6, p=5/6, γ=1/2,
δ=−2/5, and ψ_N=(3/5)u(u−2)/(u−1)^4. Exact differentiation gives

    p φ ψ_N' − (−1/3) φ' ψ_N = 1,
    K p/(5·1)=1,   H(1−γ)/p=3.

This even preserves the leading SAME Jacobian equation, γ≥0 and
the degree-two budget. These are scalar/Puiseux coefficient data, **not**
two global polynomial outputs in S. They neither construct a hypothetical
counterexample nor prove the data occur in its full normalization.
They refute the analytic inference used to exclude that case.

**HYPOTHESIS (repair needed).** A repair must show, from the actual joint
polynomial Keller source and full chart construction, that the exceptional
one-pole charts are absent or have the needed asymptotics, or explicitly
handle them without those conclusions. Merely requiring k>1 is a change
of hypothesis until proved. Integer one-pole primitives have a simple
classification C₀+C₁(u−w)^(1−κ), so an expanded recurrence could plausibly
handle them; a complete source/adjacent-chart repair is not supplied here.
No evidence is given that the theorem itself is false or unrepairable.

## 4. What the degree-five calculation does, conditionally

**VERIFIED (Corollary 6.11's four numerical controls).** With a=1 and
b≠0, its listed (φ,ψ) have leading Jacobian constants 3b³, −12b²,
−20b², −15b³ respectively. Scaling supplies determinant one. This
check uses the same φ,ψ in each case, not independent pieces of controls.
The induced rational functions c̃=ψ^m/φ^n in z=u^k have the following
degrees; all orders here were checked exactly in check.py.

| Case | Geometric degree | Finite solutions of c̃=c̃(∞), with multiplicity | Local order at ∞ / next sheet budget |
|---|---:|---:|---:|
| 1 | 4 | 1 | 3 |
| 2 | 4 | 2 | 2 |
| 3 | 5 | 3 | 2 |
| 4 | 5 | 2 | 3 |

**VERIFIED (Case 3, p.465).** Here c̃=(z+4b)^5/[z(z+5b)^4].
Subtracting 1 cancels the z⁵ and z⁴ terms. Three finite roots are counted
and a double root remains at infinity, so the predecessor budget is TWO.
The printed μ_D=3 at extract 3216 is a separate typo: with
s=2t, k=η₁=t, p=10/K, Proposition 6.9 gives
μ_D=(Kt)(10/K)/(5t)=2. It multiplies a degree-one c̃, as required.
Correcting this typo alone does not close the one-pole gap.

**VERIFIED (omitted nodal estimates, at their conditional scope).** Write
H for the accumulated target denominator and a=(1−γ)/p. For a factor
of φ of multiplicity m, the primitive has a pole of order ma−1 whenever
ma>1. Its weighted contribution to the degree of the divisor map is
μ_D times that order, with the residue-coordinate quotient included.
At the distinguished factor which leads to the chosen next chart, the
paper's parameters give precisely h=2 in Case 3, h=3 in Case 4. Every
other essential factor in β,γ,δ has multiplicity at least H and
Ha=1+h/s>1, so contributes a strictly positive extra pole. Thus its
weighted degree exceeds h. For a zero at u=0 the conversion z=u^k
divides its pole order by k; the distinguished weighted contribution is
still h. Polynomial numerator cancellation cannot remove a genuine pole
of a primitive of order ma−1. This supplies the abbreviated nodal
exclusion under the power-divisibility and chart identifications used in
parts B–C; it does not supply those hypotheses or exclude the one-pole
non-node case.

**VERIFIED (regular noninteger suffix).** In the remaining α case,
φ=(u^k−w)^H and κ=1+h/s. Assuming the appendix representation and
deg c=0, write c=uR(z)/(z−w)^(h/s). If d=deg R then

    h/s = d+1/k,   η=s/gcd(s,h),   μ_D=gcd(s,h).

For h=2 and noninteger κ the only possibility is d=0, s=2t,
k=η=t, giving a degree-one Möbius c̃ and μ_D=2. For h=3 one gets
the regular d=0, s=3t, k=η=t, μ_D=3, or the exceptional
s=k=η=2, d=1, μ_D=1. The finite d≥1 branch is complete because
d≥1 implies s<h; check.py enumerates only that proved finite set.
This classification explicitly omits the integer-κ one-pole branch above.

**VERIFIED (Case 4's exceptional suffix).** The exceptional map is
c̃=z(z−3w/2)^2/(z−w)^3. Its primitive equation is checked by
differentiating before taking fractional powers. The numerator of c̃−1
has degree one, so the local order at infinity is two; the next stage
uses h=2. Its deficit is 1−γ=5/(2K), already >1 if this is the first
chart (K=1). Otherwise it enters the preceding degree-two recurrence.

**VERIFIED (the actual killing mechanism, conditional on the gap).**
For either regular h=2 or h=3 the predecessor identities propagate

    1−γ = h(t+1)/(t K),    p=h H/K,
    Δγ=(t s'−h)/(t K),
    1−γ_previous=(s'+h)/K,    p_previous=(Ht)s'/K.

The noninteger α classification can then be repeated. At the first
right chart, K=1 gives 1−γ₁=h(t₁+1)/t₁>1, hence γ₁<0.
This contradicts the right-chart restriction γ₁≥0 from 3.11–3.12.
Part L uses h=2; part M uses h=3 or switches once from h=3 to h=2.
The last displayed formula in part M has a different t indexing, but
the recursive identities above directly give the same strict inequality.
This is the contradiction the paper reaches; it is not monodromy-group
emptiness, an assumed ramification of every missing prime, or a bound
on polynomial degree.

**VERIFIED (ladder limitation).** The recurrence only follows after the
small sheet budgets exclude extra factors and force this very limited
set of Darboux primitives. Increasing μ admits larger contributions,
more transitory charts and more factors; those reductions cease to follow.
The formal end-of-chain inequality is independent of chain length, but
its production is not uniform in μ. Neither Orevkov's identity nor
fixed-sheet normal generation supplies the missing analytic exclusion.
The previous audit's marked monodromy screen remains only necessary
combinatorics, with missing unramified fixed points allowed.

## 5. Comparison with Domrina; publication decision

**VERIFIED (fresh primary comparison).** A. V. Domrina, *On Four-Sheeted
Polynomial Mappings of C². The General Case*, Math. Notes **65** (1999),
386–389, [DOI](https://doi.org/10.1007/BF02675082), was fetched in memory
and all four pages read. Its SHA256 matches the earlier packet:
fd73196e85aefd93764fb3994c78bd8d763da03820e3beff623e698e90cfd43a.
The saved text is `domrina-1999.txt`. Proposition 1, p.386, reduces the
remaining case to two dicriticals with ramification orders one and two.
Propositions 2–5, pp.387–389, restrict target and source splice diagrams.
For each placement of the first dicritical, p.389 forces the root onto the
path between them and contradicts canonical-divisor coefficient equations
at both dicriticals (local text 191–194). It is a global diagram and
canonical-divisor obstruction, rather than the negative-slope recurrence.
Both methods rely on a small-degree classification; neither gives a uniform
μ ladder. This announcement explicitly omits detailed equations and cites
the preceding joint paper; the full 2000 companion is the already admitted
AUDIT-DOM00-T1, not a newly reconstructed 33-page proof in this run.

**VERIFIED (status decision).** No ACCEPTED μ≥6 entry is supplied. A
statement-only QUOTED-CHECKED receipt could now record the exact theorem
and page, but must retain `proof-audit: GAP FOUND` and must not assert that
its proof was accepted. Reading the theorem exactly and accepting every
inference in its proof are different assertions. Shared literature files
remain controller-owned. The recommended verdict is **GAP FOUND**, not
DEPENDS ON CRITICIZED STEP: the latter would identify a dependency which
this audit did not find.

**HYPOTHESIS (first implication left and bounded next step).** Resolve
the one-pole Abhyankar-chart exception on the actual full Keller source:
does joint polynomiality exclude it, force the required constant at
infinity, or allow a corrected predecessor induction including η=1 and
integer κ? Start with 4.2(a), 5.5 and 5.11, not a new μ=6 census.
A complete replacement must preserve the source-chart/target-chart
dictionary, and cannot assume local coefficient controls extend to S.

## 6. Exact checks, failures traced, and non-claims

**VERIFIED (72 exact checks).** `check.py` checks all four leading
Jacobian polynomials and divisor maps, the finite/infinite fibre counts,
the Case 3 index typo, symbolic recurrence identities, the complete bounded
noninteger α exceptional branch, and the one-pole counterexamples. It
includes a valid two-pole primitive, a logarithmic negative control,
deliberately mutated primitives, genuine two-shear polynomial automorphisms
with all four inverse compositions and J=1, and the non-Keller degree-five
power map. The arbitrary-degree automorphism formula is the usual
(x+y^m,y+(x+y^m)^n); the three exact instances check implementation, not
a universal theorem by finite sampling. No finite search proves μ=5
exclusion, and no local control is promoted to a Keller source.

**VERIFIED (check failures located and corrected).** The first run failed
at then-check.py:111 because it compared the degree of the finite numerator
of c̃−1 with the local multiplicity at infinity. Those are 1 and 2,
respectively, in the exceptional degree-three map. The corrected check
uses 3−deg(numerator)=2. The second run failed at then-check.py:132
because the positive-control calculation still had symbolic w instead of
w=1; substitution corrects that test fixture. Both failures were traced
before continuing, and neither is counted as evidence against the paper.
All 72 checks pass at the frozen final revision.

**VERIFIED (retrieval and editing failures).** `read_sources.py:18` made
the direct GGV publisher-PDF request which timed out; `source-reads.json`
records it. The web-tool primary PDF p.15 supplied the actual page read.
The Domrina fetch succeeded. A final append patch initially failed because
its expected line contained a backslash absent from the actual result.md
ladder paragraph; a later wording patch used lower-case “the” where the
actual rendered-PDF sentence began “The”. Reading the exact lines located
both mismatches and corrected patches succeeded. Neither failure is
mathematical evidence.

**VERIFIED (what was and was not learned).** The missing-primary-text
obstruction is closed: the exact statement, degree convention, printed
dependencies, and conditional killing mechanism are now available.
The criticized web-diagram inclusion is not a dependency of 6.12. The
one-pole appendix application is an exact, separately located proof gap;
the index typo is not the gap. The surviving hypothetical Keller class
is **unchanged** (μ≥5 under the repository's existing literature imports).
This is neither a claim that μ=5 occurs nor a claim that the published
μ≤5 theorem is false. Independent controller review remains necessary
before promotion of this worker's audit verdict.
