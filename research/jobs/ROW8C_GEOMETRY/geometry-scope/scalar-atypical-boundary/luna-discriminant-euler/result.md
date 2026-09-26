# Complete scalar discriminant and Euler test

26 September 2026. **NARROWING; the actual divisor and Euler terms remain
undetermined.** Scope is the one unchanged $m=9$, $d=0$ hypothetical Keller
source and fixed target frame in the capsule. No $m=7$ transfer is claimed.

## Exact test for the full finite nonproper divisor

Let $D=A_F$ be the complete reduced nonproper-value divisor of that source.
For each irreducible component $D_i$, use its polynomial normalization

$$
\nu_i(z)=(s_i(z),V_i(z)),\qquad h_i(z)=V_i(z)^2-
\lambda^2s_i(z)(s_i(z)+\rho)^2.
$$

The componentwise finite critical-value set is exactly
$$
\mathrm{CV}(h_i)=
\begin{cases}
\varnothing,&h_i\text{ constant},\\
\{h_i(a):h_i'(a)=0\},&h_i\text{ nonconstant}.
\end{cases}
$$
For nonconstant $h_i$, it can be computed as the finite roots in $t$ of
$\operatorname{Res}_z(h_i(z)-t,h_i'(z))$. Repeated roots of this resultant
do not change the set. Singular values are obtained by evaluating $g(s,V)$
at every affine singular point of the union $D$, including component
intersections. Thus the complete candidate discriminant is
$$
\Delta_D=\{0,\kappa\}\cup g(\operatorname{Sing}D)
                 \cup\bigcup_{h_i\text{ nonconstant}}\mathrm{CV}(h_i).
$$
Constant components of the actual nonproper divisor contribute only $0$ or
$\kappa$: a constant $h_i=c$ makes $D_i$ the irreducible cubic $g=c$; all
other such cubics are smooth genus one and cannot be components of this
plane-map nonproper divisor, whose components are rational. This does not
constrain critical values of nonconstant $h_i$.

The finite-discriminant compactification argument in the capsule gives a
smooth locally trivial fibration of the original $H=g\circ F$ over
$\mathbb A^1\setminus\Delta_D$. It includes target-infinity ends and point
strata, but it does not assert that every element of $\Delta_D$ is actually
atypical. Each extra critical value or singular-image value is a candidate
only; its local source-boundary stratum must be checked before calling it
atypical.

## Full-source Euler equation

Write $N=|\Delta_D|$, and let $e=\chi_c(H^{-1}(c))$ for any
$c\notin\Delta_D$, which is well-defined by the fibration above. Additivity
of compactly supported Euler characteristic over the complete base
stratification gives the exact equation
$$
1=(1-N)e+\sum_{c\in\Delta_D}\chi_c(H^{-1}(c)).
$$
Here $\chi_c(\mathbb A^2)=1$ and
$\chi_c(\mathbb A^1\setminus\Delta_D)=1-N$. If a candidate in $\Delta_D$
is locally regular for the full resolved pair, its summand is simply $e$;
the equation does not promote it to an atypical value. A two-level equation
using only $\{0,\kappa\}$ follows only after proving that every additional
component critical value, every $g(\operatorname{Sing}D)$ value, and every
finite source-boundary stratum over target infinity contributes no further
atypical value. No such proof is in the named same-source evidence.

## Precise block on numerical evaluation

The reviewed reduction supplies the marked $D_0=\{g=0\}$ component and the
forced $D_\kappa=\{g=\kappa\}$ component for the no-contact branch, but
expressly leaves all other actual components and primes in the source without
equations. It provides neither the polynomials $s_i,V_i$ for those components
nor the singular/intersection locus of the complete union. The source also
has no classified resolved boundary curves and point strata over target
infinity. Consequently the actual set $\Delta_D$, each Euler summand at its
possible extra values, and the Euler/end-degree contradiction (if any) cannot
be evaluated from the frozen evidence. Setting unknown components to absent,
or dropping their resultant roots, would violate the complete-divisor
requirement. The identity-map and target-only curve controls do not supply
those missing same-source data.

**Outcome:** the universal finite-discriminant and Euler mechanism is
available in exact form, but the requested actual-source test is precisely
blocked by the absent complete divisor and infinity-stratum data. This is a
scoped block, not evidence for or against existence of the hypothetical
Keller pair, and it gives no $m=7$, historical-gate, or unrestricted JC2
conclusion.

## Inputs

- Capsule job and its frozen source statement:
  `research/jobs/ROW8C_GEOMETRY/geometry-scope/scalar-atypical-boundary/`.
- Same-source full-boundary reduction and independent scope review:
  `research/lane-depth/ROW8C_GEOMETRY/strategy-refresh-20260925/children/shortlist-15-infinity-atypical/`.
- The finite-set theorem, proof, controls, and explicit residual gap are
  recorded in the capsule's `astra-xhigh-20260926T013522Z/result.md`.
