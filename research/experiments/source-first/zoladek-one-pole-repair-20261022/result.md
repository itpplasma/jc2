# Heitmann 1.10 and the one-pole repair question

Read base revision: 45f449f9d8132cbdf5debaeb76c99956172a2455.

**HYPOTHESIS (first implication under test).** For the SAME actual polynomial
Keller pair P,Q in S=C[x,y], Heitmann Proposition 1.10 forces the strict
power loss asserted in Żołądek Proposition 5.11 even in a primitive one-pole
chart. If this fails, can the reviewed restrictions exclude that exceptional
chart? The nearest failure is the full-text audit dated 20261022, especially
its Sections 3–4. The cheapest falsifier is Heitmann's exceptional clause,
then the exact one-variable primitive; no new finite degree census is needed.

**VERIFIED (scope and loss audit).** Passing from P,Q to leading coefficient
functions forgets joint global polynomial membership and the actual full
normalization A of C[P,Q] in C(x,y). Consequently scalar controls below
test an analytic inference, never existence of a Keller counterexample.
Changing Q to Q/J(P,Q) is a lawful target scaling and preserves A and mu.
Missing primes with e=1 are retained in the discussion. An intermediate
Abhyankar/transitory divisor need not itself be an affine missing prime.

**VERIFIED (BEFORE / AFTER).** The admitted hypothetical
noninvertible Keller class has mu>=5 and all existing reviewed restrictions.
No exclusion is proved in this experiment; the class is unchanged.

**VERIFIED (source handling).** The supplied Heitmann PDF journal pp.42–43
were inspected as images rendered in memory; no page images or third-party
extracts were written to this directory. The supplied text is used with
line locations to expose OCR ambiguities. All experiment writes are confined
to this owned directory. No agents or other models are used.

## 1. Primary statement, including the exception

**VERIFIED (QUOTED-CHECKED transcription).** R. C. Heitmann, *On the
Jacobian conjecture*, J. Pure Appl. Algebra 64 (1990), 35–72, Proposition
1.10, journal **pp.42–43** (PDF pages 8–9). The following is the full
statement, with mathematical typography transcribed to LaTeX. In particular
the PDF says \(i^*\geq0\), not the OCR's apparent \(i^*\ne0\), and the
leading term in (3) belongs to \(\tau^\circ\), not \(\tau'\).

> **Proposition 1.10.** (1) Suppose \((v,z,w)\) is a monomial valuation and
> \(\tau\) is the approximation in \(\mathbb C[f^{(1/q)},f^{-(1/q)}]\)
> to \(g\). Then there is a neighborhood \(U\) of \(v\) such that for all
> \((v',z,w)\in U\), the corresponding approximation
> \(\tau'=\tau+\tau^\circ\), where
> \(v'(\tau^\circ)>v'(f^{(p/q)})\) for all
> \(f^{(p/q)}\in\operatorname{supp}(\tau)\). In other words, the
> approximation sum \(\tau'\) begins with \(\tau\) but may contain
> additional terms.
>
> (2) Using the same notation, if we further assume that \(v(f)<0\),
> \(w^s\) is the \(v\)-leading form of \(J(f,g)\), \(z^iw^j\) is the
> \(v'\)-leading form of \(f\), and
> \([i(s+1)-j][v'(w)v(z)-v'(z)v(w)]>0\), then \(\tau^\circ=0\).
>
> (3) Use the same notation as (1). Assume \(f\) has property LDM for
> \(v\), \(v(f)<0\), \(w^s\) is the \(v\)-leading form of \(J(f,g)\),
> \(z^iw^j\) is the \(v'\)-leading form of \(f\),
> \([i(s+1)-j][v'(w)v(z)-v'(z)v(w)]<0\),
> \([i(s+1)-j]v(w)<0\), \((1+s)v(w)+v(z)<0\), and \(|v(w)|\ne1\).
> Also assume \(F\) is not a monomial and \(i^*\geq0\) whenever
> \(z^{i^*}w^{j^*}\in\operatorname{supp}(F)\). Then
> \(\tau^\circ\ne0\). Moreover, if \(\xi f^{(p/q)}\) is the leading
> term of \(\tau^\circ\), \(F\) does not have a \(q\)th root in
> \(\mathbb C[z,w,z^{-1},w^{-1}]\).
>
> (4) Assume we delete the hypothesis \(|v(w)|\ne1\) from part (3) and
> the conclusion fails. Then \(F\) has the form
> \(\nu w^c(zw^{-b}-\omega)^i\).

**VERIFIED (inherited definitions).** Section 1, pp.36–37, fixes
\(L=\mathbb C(x,y)\); a monomial valuation requires
\(L=\mathbb C(z,w)\) and takes the minimum of the monomial values on
\(\mathbb C[z,w]\). Capital letters denote leading forms. Proposition
1.8, p.41, defines the approximation by
\(J(F,\operatorname{in}_v(g-\tau))=\operatorname{in}_vJ(f,g)\),
with each term in \(\tau\) having value strictly smaller than
\(v(g-\tau)\). Proposition 1.9 and the definition on p.42 say LDM
means that the denominator has monomial leading form. Thus an arbitrary
meromorphic alteration with a larger function field is not automatically
a Heitmann monomial chart. The exact exception in (4), not a missing PDF,
is the relevant read boundary now. Text locations: heitmann-1990.txt
746–773 (statement), 902–927 (end of proof and exceptional case).

## 2. Dictionary and what Proposition 1.10 does not say

**VERIFIED (local dictionary).** Write Żołądek's right chart as
\(y=a_1x^{-\gamma_1}+\cdots+u x^{-\gamma}\),
\(P=x^p\phi(u)+\cdots\),
\(Q-\sum b_jP^{\delta_j}=x^{q_N}\psi_N(u)+\cdots\).
Here \(q_N=1-\gamma-p\), \(\delta=q_N/p\), and
\(c(u)=\psi_N(u)/\phi(u)^\delta\). These are (2.7), (3.7)–(3.14),
pp.435,440–441. Heitmann's \(f,g\) are these same outputs expressed
in birational coordinates; \(\tau\) is their constant-coefficient
fractional-power approximation \(\sum b_jP^{\delta_j}\), not the
nonconstant coefficient \(c(u)\). Adjacent edge valuations are \(v,v'\);
\(\tau^\circ\) is the newly arising constant part. His leading form
\(F\) is the homogeneous expression represented by \(x^p\phi(u)\).
His exponent \(s\) in \(w^s=\operatorname{in}_vJ_{z,w}(P,Q)\)
is a Jacobian exponent in the birational chart: it is NOT the positive
integer s in Żołądek's predecessor calculations below.

**VERIFIED (primitive denominator test).** In a birational monomial
chart take primitive integer values \(v(z)=A,v(w)=B\), gcd(A,B)=1.
The primitive residue monomial is \(z^Bw^{-A}\), up to inversion;
the sign can be chosen for the edge being considered. If \(|B|=1\),
the residue parameter is \(u=zw^{-b}\) with integral b. Heitmann's
exception is exactly one finite root in this parameter:
\(F=\nu w^c(u-\omega)^i\), so \(\phi(u)\) is a single power.
The local characteristic denominator relative to this preceding chart
is one. Żołądek explicitly retains this possibility in Proposition
4.2(a), pp.444–445: \(k_d=1\),
\(\phi=\mathrm{const}(u-u_0)^\epsilon\), \(u_0\ne0\).
The total denominator \(K=k_1\cdots k_d\) can nevertheless exceed one.
Rescaling the valuation to replace |B|=1 by |B|>1 cannot remove this
exception; the primitive value group has to be used.

**VERIFIED (application boundary).** To apply (3) in any particular
higher-depth chart one must exhibit rational generators z,w of L,
the monomial Jacobian leading term, the support condition and all three
signs. The multivalued alteration (2.8) alone does not do this. Even
granting these adapters and signs, (4) leaves precisely the single-factor
form that has to be excluded here. It gives a necessary exceptional shape,
not its impossibility. Thus 1.10 is NOT an independent repair of the
one-pole assertion in 5.11, and it supplies no nonzero-limit theorem for
5.5. No later corollary is substituted for the missing hypothesis.

**VERIFIED (lawful coordinate reductions and their limit).** At the
original root, an integral \(0\leq\gamma<1\) is \(\gamma=0\).
The source translation \((x,y)\mapsto(x,y-u_0)\), inverse
\((x,Y)\mapsto(x,Y+u_0)\), turns \((y-u_0)^i\) into a monomial;
it does not establish the strict power loss for later charts. More generally
subtracting a polynomial prefix B(x) is a lawful source shear, inverse
y=Y+B(x). The shift \(u\mapsto u-u_0\) at a later fractional positive
\(\gamma\) would require subtracting \(u_0x^{-\gamma}\), which is not
a polynomial shear of S. We have no proof that some other global polynomial
automorphism removes every such later chart. These coefficient profiles
are not asserted to be normalized realizable counterexample profiles.

**VERIFIED (sharp rational full-J control).** In \(L=\mathbb C(z,w)\) set

\[
 F=w^5(z-1)^{10},\quad a=w(z-1)^2,\quad
 H=\tfrac15w^{-4}(z-1)^{-9},\quad G=a^{-4}+H.
\]

Then \(J_{z,w}(F,G)=J(F,H)=1\), \(F=a^5\), and \(J(F,a^{-4})=0\).
Take \(v(z)=0,v(w)=-1\) and nearby \(v'(z)=-\varepsilon,v'(w)=-1\),
\(\varepsilon>0\). At v the approximation is \(\tau=0\). At v' it
is \(\tau'=a^{-4}\): its value \(4+8\varepsilon\) precedes the
residual value \(4+9\varepsilon\), whose leading forms have Jacobian
one. In (3), \(i=10,j=5,s=0\), so all three strict signs hold, f is
polynomial and LDM, and every z-exponent of F is nonnegative. But the
new exponent is -4/5 and F DOES have a fifth root. Only the omitted
\(|v(w)|\ne1\) hypothesis fails. G is rational with genuine poles,
so this is not a polynomial Keller source. It decisively refutes deleting
the exceptional clause on the local/rational carrier; the next step must
consume global polynomial membership in the SAME original S. In
particular this control is never combined with the polynomial control below.

## 3. Exact residual one-pole possibilities at the printed small budgets

**VERIFIED (complete local integration).** Put
\(\phi=(u-w_0)^H\), H a positive integer, \(p>0\),
\(\delta=(1-\gamma)/p-1\), and
\(\kappa=H(1-\gamma)/p=H(1+\delta)>0\). Here w_0 is a root,
not Heitmann's coordinate w. The SAME leading Jacobian equation is

\[
 p\phi\psi_N'-q_N\phi'\psi_N=1,\qquad
 c'=p^{-1}(u-w_0)^{-\kappa},\qquad c=\psi_N/\phi^\delta.
\]

If \(\kappa\ne1\), its complete solution on an algebraic branch is

\[
 c=C_0+\frac{(u-w_0)^{1-\kappa}}{p(1-\kappa)},\qquad
 \psi_N=C_0(u-w_0)^{H\delta}
       +\frac{(u-w_0)^{1-H}}{p(1-\kappa)}.
\]

The second term of psi_N has integral exponent. Thus rationality of
psi_N forces either C_0=0 or H*delta integral, the latter equivalent to
kappa integral. This is a proof by the order at u=w_0, not a finite search.
For kappa=1 the unavoidable logarithm has nonzero residue and psi_N is
not rational. For kappa>1, C_0 is the limit c(infinity), and can be zero.
For 0<kappa<1 rationality forces C_0=0 and c diverges. Therefore a
single-pole primitive provides neither the nonzero-limit assertion of
5.5 nor the noninteger assertion used on p.465.

**VERIFIED (local budget enumeration, scope explicit).** At the
predecessor steps parametrized on p.465 in Cases 3 and 4, retain the
printed relations

\[
 1-\gamma=(s+h)/K,\quad p=Hs/K,\quad
 \kappa=1+h/s,\quad k_d=1.
\]

Here s is a positive integer, K the TOTAL source denominator, H the
already accumulated target denominator. The residual sheet budget is
h=2 in Case 3 (and the degree-two suffix), or h=3 in Case 4. Initially
H=5. This enumeration concerns the one-pole alpha form under these
relations. It does not assert that the earlier 5.5-dependent chart chain
has been established for every actual mu=5 source.

If C_0 is nonzero, rationality requires s|h. The added target
denominator eta is 1, the divisor map is c itself, its degree is h/s,
and Proposition 6.9 gives mu_D=Kp/H=s. These are ALL integral-kappa
possibilities at these two budgets:

| Case / h | s | kappa | added eta | mu_D | degree(c) | local order of c-C_0 at infinity |
|---|---:|---:|---:|---:|---:|---:|
| 3 / 2 | 1 | 3 | 1 | 1 | 2 | 2 |
| 3 / 2 | 2 | 2 | 1 | 2 | 1 | 1 |
| 4 / 3 | 1 | 4 | 1 | 1 | 3 | 3 |
| 4 / 3 | 3 | 2 | 1 | 3 | 1 | 1 |

They all satisfy mu_D*degree(c)=h. The degree-one rows resemble the
regular Möbius suffix; this calculation does not prove that they introduce
a new obstruction. The degree-two/three rows are precisely omitted by
asserting nonintegral kappa. At a right chart with gamma>=0 the displayed
relations additionally require K>=s+h. In particular these rows cannot
occur as the first such chart with K=1; this alone does not exclude a
later one with earlier ramification.

**VERIFIED (zero-limit family that precedes that recurrence).** If
C_0=0, every positive integer s is allowed by the local differential
equation and rationality of psi_N. Write g=gcd(s,h). The least added
target denominator is eta=s/g because H*eta*delta is integral exactly
when s divides eta*h. Then

\[
 c^\eta=\mathrm{const}(u-w_0)^{-h/g},\quad
 \deg\widetilde c=h/g,\quad \mu_D=g,\quad
 \mu_D\deg\widetilde c=h.
\]

This is an exact infinite parametrized LOCAL list, not a finite search
or a realization theorem. More fundamentally, C_0=0 removes the new
nonzero constant term that 5.8 uses to create the next target chart; its
occurrence requires revisiting that construction rather than simply
continuing the old recurrence. For C_0=0 the formulas above are only the
conditional divisor bookkeeping if a target chart with the stated
accumulated H is available. The first gap is earlier than any conclusion
about its predecessor.

**VERIFIED (the requested datum).** At h=2,s=1,H=5,K=6 take
p=5/6, gamma=1/2, delta=-2/5. Then

\[
 \phi=(u-1)^5,\quad
 \psi_N=\tfrac35\frac{u(u-2)}{(u-1)^4},\quad
 c=\tfrac35\frac{u(u-2)}{(u-1)^2}.
\]

Exact differentiation gives the displayed leading Jacobian equation with
q_N=-1/3. The unscaled datum has c'=2/(u-1)^3, limit one, and
degree two. The scale 3/5 makes c'=1/[p(u-1)^3]. The local typical
index is one, and the degree-two sheet budget is attained. It is scalar
coefficient data, not a pair P,Q in the original polynomial source.
The audit's integer-kappa kill test is preserved correctly.

## 4. Reviewed restrictions: scope test, not a synthetic counterexample

**VERIFIED (retrieval before any restriction claim).** Searched
docs/restriction-library.md and both graphs (live and
git show c63b7036:docs/proof-graph.yaml), including one-pole, one pole,
Heitmann, Abhyankar, dicritical, puncture and missing prime. The exact
graph hashes and matching node IDs are recorded in checks.json. Also ran
proof_context.py job mu-ladder and ideas 'Heitmann one-pole Abhyankar'.
The latter retrieves the preceding audit, not an accepted repair. The
registry's HEIT90-L12/T112/P113 entries concern different results.
There is no quoted Proposition 1.10 exclusion in the searched registry.

**VERIFIED (restriction applicability matrix).** These are the binding
scope comparisons with the rows and graph statements read in this run:

| Reviewed row / ID | Why it does not yet exclude this intermediate one-pole chart |
|---|---|
| C1–C4; BALANCED_MISSING_PRIME_EXCLUSION_20261007; R30_NATIVE_TR_KELLER_UNIT_COORDINATE_RESTRICTION | They concern actual AFFINE missing primes in global polynomial frames. Here p>0 so P has a pole on the intermediate divisor; it is not such an E. No lawful global-frame adapter or (M,a,e) at an actual E has been produced from the one-pole primitive. |
| F1–F3; W16_RAMIFICATION_FITTING_BOUNDARY_CLASS; R30_Y2_ZM_BOUNDARY_CLASS_GROUP; ROW8C_M9_ACTUAL_MISSING_PRIME_SEPARATION | Constant units, nonprincipal ramification and disjoint missing curves constrain the actual full affine normalization. One root of phi at one intermediate infinity divisor does not mean that the full affine missing set is one curve, principal, or intersecting. |
| D2; CI_20260921_POLE_DICRITICAL_SECTION_THEOREM | A P-dicritical with a Q-pole maps NONCONSTANTLY to the P-line and is a section. Our p>0 divisor maps to P=infinity, so it is not a P-dicritical of that kind. One finite pole of c is not a Q-pole end of a finite P-fibre. |
| C5, G1–G3, G6–G7; C_20260922_EVERY_COORDINATE_RAMIFICATION_BOUND; C_20260922_TWO_POLAR_SOURCE_EXCLUSION; UNBLOCK_20260920_FIBRE_RIEMANN_HURWITZ_AND_ESCAPE_IDENTITY | Fibre genus, complete polar ends and escape sums concern complete fibres and all their ends. A single root of phi supplies no complete genus or puncture count, and c is a target-chart coefficient, not Q restricted to a whole fibre. |
| B10–B12, B16 and G4 | Non-simple P, rational-fibre exclusions, >=4 generic Q punctures, and Kaliman's selected-coordinate reduction require full pencils or lawful target reductions. None is implied or contradicted by this one coefficient primitive. The target reduction may change the very chart under discussion. |
| B18 / HEIT90-T112 | Both original coordinate values must be negative; the theorem itself allows a single binomial factor with unequal multiplicities. It is not an exclusion of Heitmann 1.10(4). |
| Oc3 / R20_DICRITICAL_RAMIFIED | This is AUTHOR-PROOF with an explicit totally-ramified branch assumption (H-gen), not a reviewed universal exclusion. A single distinct root of multiplicity H does not imply H-gen or prevent later Puiseux splitting. |
| A2, D1 | A2 fixes primes over the line at infinity of the original target P2, with both target coordinates of pole order e; m_W is the maximum source-coordinate pole order. An intermediate divisor over a subsequently blown-up target boundary point is not automatically such a W. The cofactor rows likewise require their actual polynomial frame and source initial forms. Substituting mu_D or the pole count of c into these bounds supplies no adapter. |

**VERIFIED (precise negative conclusion).** These restrictions do not
supply the missing implication at their stated interfaces. This is NOT
a proof that their conjunction has a realizable mu=5 model, nor a claim
that no ingenious combination can ever repair the theorem. It locates
the absent source adapter; assigning compatible numerical data to
different rows cannot replace it. In particular we never infer e>1
for every missing prime. The mu_D=1 row above is over target infinity,
and remains allowed by the local formula.

## 5. Whole-source kill tests and what is verified

**VERIFIED (whole polynomial non-Keller control).** Take the SAME pair
\(P=[x(y-1)]^5,Q=y\) in S. Its field degree is five: with
Z=x(y-1), the extension C(Z,y)/C(Z^5,y) has degree five (use the
Z^5-coordinate's valuation, or Eisenstein for T^5-r over C(y)[r]).
Its full normalization is A=C[Z,y]. Indeed A is finite over
R=C[Z^5,y], is integrally closed, and has fraction field L=C(x,y);
any element integral over R is integral over A and hence belongs to A.
The source map to Spec A is (x,y)->(x(y-1),y). On y=1 it contracts an
entire line; its image misses every (Z,1) with Z nonzero. Thus it is
not the open immersion furnished by the Keller hypothesis.
The path (x,y)=(1/t,1+t) tends to infinity while (P,Q)=(1,1+t)
converges. The right chart y=u has p=5,gamma=0,phi=(u-1)^5,
a genuine single-factor chart. But

    J(P,Q)=5*x^4*(y-1)^5,

so it is rejected by the SAME constant-J gate. Its kappa for a putative
constant-J leading equation would be one, with an impossible logarithmic
primitive. This control neither contradicts the reviewed Keller theorems
nor repairs the missing argument: it identifies their absent premise
on a whole polynomial degree-five source. The translation y->y-1 is
lawful with inverse y=Y+1, reducing P to x^5 Y^5; accordingly no claim
is made that this chart is an irreducible normalized Keller profile.

**VERIFIED (genuine automorphisms are vacuous).** For every integer
m,n>=2 the SAME pair

    P=x+y^m, Q=y+P^n

has J=1 and inverse (r-(t-r^n)^m,t-r^n). Substitution proves separately
both inverse-on-source and both inverse-on-target identities for arbitrary
m,n. Consequently R=S=A and there are no affine missing primes. Tests
at (m,n)=(2,3),(7,4),(11,13) check implementation only; the universal
statement follows from those displayed substitutions, not those samples.
No one-pole assertion premised on an actual counterexample is applied
to them.

**VERIFIED (69 exact checks).** check.py uses SymPy rational arithmetic
and differentiation; checks.json records each successful check, the four
integral cases, and both graph retrieval hashes/node lists. Positive
controls include exact primitives, the rational J=1 host, and the
automorphisms. Negative controls include a nonzero logarithmic residue
and the whole polynomial non-Keller map. Deliberate mutations of the
primitive, leading coefficient mate, and rational host are rejected.
The proof of the local classification is above; finite test counts are
not promoted to a universal theorem or a Keller realization.

**VERIFIED (failure tracing).** No arithmetic check failed. A draft
append patch failed because it expected the unwrapped sentence
"No agents or other models are used."; inspecting result.md:28–29
located the actual line wrap before continuing, and the corrected patch
used the exact line. Initial in-memory rendering requested two PDF pages
in one pdftoppm call (inline Python, line 1); stdout contains concatenated
PNG streams and the image display showed only p.42. Rendering p.43 alone
fixed the inspection boundary before transcribing the proposition. Neither
tool issue is mathematical evidence. No third-party page/extract files
were created in the experiment.

## 6. Verdict and exact first gap

**VERIFIED (verdict): NOT REPAIRABLE BY THESE TOOLS (first gap).** This
means that Proposition 1.10 plus the reviewed rows at their recorded
interfaces do not currently give the missing producer, not that mu=5 is
possible or the theorem is false. The specific proposed repair "invoke
Heitmann 1.10 to force strict power loss without treating its exception"
is invalid: the original statement explicitly retains that exception,
and the rational exact-J control realizes its failed strict-loss conclusion.

**HYPOTHESIS (first implication left).** From the SAME global polynomial
Keller pair and its actual chart construction/full normalization, exclude
the primitive one-factor case, or prove a replacement comparison that
also handles C_0=0 and the integer-kappa rows above. Already the assertion
that every such actual chart has c(infinity) finite and nonzero is
unsupported at Lemma 5.5 (p.451, text 1919–1926). Assuming it does not
repair the next assertion: the nonintegrality used at p.465, text 3208,
fails for the exact degree-two datum. Heitmann 1.10(4) is an exceptional
shape detector, not the needed source exclusion.

**VERIFIED (BEFORE / AFTER).** BEFORE: hypothetical noninvertible
polynomial Keller sources with mu>=5 and all existing admitted restrictions.
AFTER: **unchanged**. No actual Keller counterexample is constructed and
mu=5 is not excluded. The new result is the exact scope decision for the
suggested independent repair, a rational sharpness control, and the
parametrized local residual list with its source-admission boundary.

**HYPOTHESIS (recommended bounded next step).** Work at the first
unremovable one-pole chart after a ramified source prefix. Exhibit its
birational generators, the actual P,Q in the original S, and the residual
approximation with its fixed additive constant; try to obtain a
polynomiality obstruction there. Require the argument to reject the
rational exact-J host using precisely its forbidden denominator, and the
whole polynomial host using precisely its nonconstant Jacobian. Do not
repeat the noninteger recurrence until this first producer is supplied.
No mu>=6 literature exclusion entry is justified. A QUOTED-CHECKED entry
for Heitmann 1.10 alone must retain all three signs, LDM, support and
primitive-weight hypotheses plus part (4); its quotation does not accept
Żołądek's claimed repair. Independent review of this author analysis is
still required before the controller promotes it.
