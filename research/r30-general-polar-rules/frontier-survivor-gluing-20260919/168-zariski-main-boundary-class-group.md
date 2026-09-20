# Zariski–Main boundary class-group lemma

20 September 2026. **INDEPENDENT-PASS WITH SCOPE.** This is a source-global
structural lemma for a hypothetical Keller map; it does not exclude a mixed
retained/missing boundary and does not prove JC2.

## Setup

Let (A=\mathbf C[P,Q]), (B=\mathbf C[x,y]), (J(P,Q)=1), and assume the
map (F:\operatorname{Spec}B\to\operatorname{Spec}A) is nonproper. Since the
Jacobian matrix is invertible, (F) is quasi-finite and etale (flatness uses
the equal-dimensional regular miracle-flatness criterion). Zariski–Main
gives

\[
 X=\operatorname{Spec}B\;\xhookrightarrow{j}\;\bar X=\operatorname{Spec}\bar B
 \xrightarrow{g}\;Y=\operatorname{Spec}A,
\]

where \(\bar B\) is normal and finite over \(A\). Put \(E=\bar X\setminus X\)
and let \(E_i\) be its codimension-one components. A target divisor may have
both retained primes in \(X\) and missing primes in \(E\).

## Lemma: units and class group

\[
\boxed{\bar B^{\times}=\mathbf C^{\times},\qquad
 \operatorname{Cl}(\bar X)\cong\bigoplus_i\mathbf Z[E_i].}
\]

Restriction along the dense open immersion sends every unit of \(\bar B\) to
a unit of \(B=\mathbf C[x,y]\), hence to a constant; equality on the dense
function field gives \(\bar B^{\times}=\mathbf C^{\times}\). Normal
localization gives

\[
\bar B^\times\to B^\times\to
 \bigoplus_i\mathbf Z[E_i]\to \operatorname{Cl}(\bar X)\to
 \operatorname{Cl}(X)\to0.
\]

Both unit groups are \(\mathbf C^\times\), the valuation map is zero, and
\(\operatorname{Cl}(X)=0\). Thus the displayed free boundary group injects
and surjects onto \(\operatorname{Cl}(\bar X)\). Codimension-two omitted
points do not enter this localization sequence.

## Ramification consequence

The finite map \(g\) is etale at every codimension-one point of \(X\), so its
different/ramification divisor is supported on \(E\). In codimension one,

\[
 K_{\bar X}\sim g^*K_Y+R_g\sim R_g,
\]

with the usual reflexive/canonical-divisor interpretation if \(\bar X\) is
singular. Retained divisors have zero generic ramification coefficient;
missing boundary divisors may carry positive coefficients. Pullbacks of a
target equation \(h\) still have principal divisors containing *both* the
retained and missing primes over \(h=0\), so this lemma does not separate
the two classes.

## Controls and exact boundary

The localized Jacobian-one control has nonconstant units and therefore fails
the unit step. A finite cover

\[
\bar X=\mathbf A^2_{s,t}\to\mathbf A^2_{s^n,t},\qquad X=D(s),
\]

has a finite map etale on \(X\), but \(\mathcal O(X)^\times\) contains
\(s^{\pm1}\); its boundary class is killed by that unit. Automorphisms have
no boundary. The signed \(f_n\), formal \(s^4\), \(P_c\), \(F_m\), \(G_N\),
node and cusp controls do not satisfy the same finite-normalizer/source
hypotheses and cannot be promoted to counterexamples.

## FIRST UNSUPPORTED IMPLICATION

\[
\boxed{
\operatorname{Cl}(\bar X)=\bigoplus_i\mathbf Z[E_i],\quad
K_{\bar X}\sim R_g\text{ supported on }E
\Longrightarrow E=\varnothing
\text{ or no mixed retained/missing primes}.}
\]

No such implication is proved. The lemma is a precise source-global input
for a future boundary/intersection/section-algebra argument; it is not a
trace-regularity reformulation and not a JC2 proof.

