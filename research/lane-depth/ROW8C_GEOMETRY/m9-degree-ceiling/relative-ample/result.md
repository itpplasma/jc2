# Relative ample intersection test for the remaining m=9 profiles

**Disposition: NO NEW CEILING FROM THE PINNED DATA.** The reviewed
separation removes the specific finite crossings of distinct actual missing
primes. For the remaining no-crossing profiles, the ample-divisor/Hodge-index
estimate has an uncontrolled source intersection on its right side. The
calculation below keeps the complete divisor, including retained and
exceptional components; it does not infer a source-realized counterfamily.

## Setup and complete divisor

Let \(\phi:S\to\mathbb P^2_{P,Q}\) be the same resolved projective map of the
unchanged Keller source, with \(A=\phi^*\mathcal O(1)\). It is nef and big,
and the projection formula gives \(A^2=\mu\). Let \(\bar\Gamma_3\) be the
projective target cubic and write its full pullback, with all components and
multiplicities, as
\[
 \phi^*\bar\Gamma_3=\sum_{C\,\mathrm{horizontal}}\epsilon_C C
                   +\sum_{V\,\mathrm{contracted}}m_VV.
\]
The first sum includes every actual prime over \(\Gamma_3\), retained or
missing, marked or unmarked. The second includes all exceptional components
mapping to points of \(\bar\Gamma_3\). No component is deleted because a
marked crossing is forbidden for a pair of missing primes.

For every horizontal component, the degree of \(C\to\bar\Gamma_3\) is
\(\delta_C\), so \(A\cdot C=3\delta_C\). A contracted component has
\(A\cdot V=0\). Pairing the full equality with \(A\) therefore yields
\[
 3\mu=A\cdot\phi^*\bar\Gamma_3
      =3\sum_C\epsilon_C\delta_C,
 \qquad \mu=\sum_C\epsilon_C\delta_C.
\]
This is the complete generic-DVR identity again. The retained and exceptional
terms have not supplied a second estimate: retained horizontal primes occur
in the sum, while contracted terms vanish under this particular pairing.

## The ample estimate and its missing datum

For any ample divisor \(H\) on \(S\), Hodge index gives
\[
 0<\mu=A^2\le\frac{(A\cdot H)^2}{H^2}.
\]
Thus a ceiling below 24 from this inequality would require a source-valid
uniform estimate \((A\cdot H)^2<24H^2\) for some specified ample \(H\),
or another independent bound on \(A\cdot H\). The frozen m=9 chart,
source-boundary RH, Jacobian-incidence and all-root equations give no such
bound. If instead one pairs \(\phi^*\bar\Gamma_3\) with \(H\), the exact
identity is
\[
 3(A\cdot H)=\sum_C\epsilon_C(H\cdot C)
                         +\sum_V m_V(H\cdot V).
\]
All terms are retained, but neither this weighted horizontal intersection
sum nor the exceptional correction sum has a bounded right side in the
pinned hypotheses. In particular, the local lower bound
\(\epsilon_C\ge4\) for a missing prime meeting a named \(M_i\) is not an
upper bound on any of these sums. The separation theorem only forbids the
specified crossing between distinct actual missing primes; it neither
bounds the remaining prime list nor removes retained or exceptional terms.

Choosing \(H=A\) would make the first displayed inequality tautological and
is not an ample-divisor estimate in general, since \(A\) can contract curves.
For fixed ample \(H\), the missing numerical datum is \(A\cdot H\) (and, if
\(H\) varies with the resolution, a controlled \(H^2\) as well). The
projective projection formula does not provide an independent cap: it
reproduces \(\mu\) exactly.

## Scope and first gap

This is a no-go for the proposed ample-intersection route from the listed
source equations: its only numerical upper estimate contains the
uncontrolled global intersection \(A\cdot H\), while the complete
\(\Gamma_3\)-pairing is the known DVR equality. It is not an abstract
field-extension construction, not a family of Keller sources, and not a
proof that no stronger theorem for actual sources exists. It applies to
no-crossing actual profiles as well as profiles with retained or exceptional
contributions; none of these terms has been silently identified with a
missing prime.

**First gap / required invariant:** a source-derived bound for \(A\cdot H\)
against a specified ample class, or a direct bound on the full weighted
horizontal-plus-exceptional intersection sum. It must control every prime
over \(\Gamma_3\) and every retained/missing/exceptional contribution.

**Non-claims:** no \(\mu<24\) bound, no actual-source unbounded family, no
m=9 exclusion, and no JC2 conclusion.
