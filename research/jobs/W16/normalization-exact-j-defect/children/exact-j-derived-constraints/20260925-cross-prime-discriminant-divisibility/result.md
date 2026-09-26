# Common denominator dominates the actual discriminant

25 September 2026. Independent derivation for `W16_SCOPE_ASSEMBLY`. This gives
one cross-prime consequence of the monic minimal-polynomial identities and the
reviewed actual exact-J derivation/discriminant ledger. It is conditional on
the reviewed actual-source normalization and complete-boundary hypotheses; it
does not exclude the source.

## Carrier and claim

Fix one hypothetical source
\[
 R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\qquad
 J(P,Q)=\kappa\in\mathbb C^*.
\]
Write \(K_0=\operatorname{Frac}(R)\) for the target field and
\(L=K_{\rm source}=\operatorname{Frac}(S)\). Let \(A\) be the finite
integral closure of \(R\) in \(L\), with the reviewed open immersion
\(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\) and nonempty
complete boundary \(D=Y\setminus X=\bigcup_{i=1}^r M_i\). Put
\(p_i=I(M_i)\subset A\), and \(b=\bigcap_i p_i\). Use the actual
ramification index \(e_i=e(M_i/\Gamma_i)\) and residue degree
\(f_i=[\mathbb C(M_i):\mathbb C(\Gamma_i)]\), where
\(\Gamma_i=\pi(M_i)\) for \(\pi:Y\to\operatorname{Spec}(R)\). All \(p_i\)
are retained in every sum, including unramified primes and coincident image
curves. No Kummer chart field is substituted for \(L\).

Choose any finite generating set \(b=(g_1,\ldots,g_m)\). The reviewed
source-open denominator theorem gives, for each \(g_\alpha\), its monic
minimal polynomial
\[
 F_\alpha(T)=T^{d_\alpha}+\sum_{j<d_\alpha}
 r_{\alpha j}(P,Q)T^j\in R[T]
\]
and the nonzero element
\[
 D_b=\prod_{\alpha=1}^m F_\alpha'(g_\alpha)\in A.
\]
It proves \(D_b\delta_P(g_\alpha),D_b\delta_Q(g_\alpha)\in A\), but does
not assert that \(D_b\) is a unit or that either derivation preserves \(A\).

**Claim.** At every actual boundary prime,
\[
 v_{p_i}(D_b)\ \ge\ e_i-1.
\]
Consequently, for the actual target discriminant divisor
\[
 \Delta_\pi=\sum_i f_i(e_i-1)[\Gamma_i],
\]
which includes aggregation when images coincide, one has
\[
 \operatorname{div}_R\!\bigl(N_{L/K_0}(D_b)\bigr)\ \ge\ \Delta_\pi.
\]
Equivalently, if \(\delta_\pi\in R\) is a discriminant equation, then
\[
 \boxed{\quad N_{L/K_0}(D_b)/\delta_\pi\in R.\quad}
\]
This is a simultaneous divisibility consequence for the same fixed
(nonprincipal) boundary ideal and all its actual missing primes.

## Proof

Fix an actual \(p_i\), and localize the boundary ideal there. Distinct
height-one primes are incomparable, so
\[
 bA_{p_i}=p_iA_{p_i}.
\]
Since \(A_{p_i}\) is a DVR and the \(g_\alpha\) generate \(b\), the
orders \(m_{i\alpha}=v_{p_i}(g_\alpha)\) have minimum one. Choose
\(\alpha_i\) with \(m_{i\alpha_i}=1\).

Use the reviewed exact-J boundary-lattice calculation at this same actual
prime. After a constant invertible linear recombination of \(P,Q\), take a
separating residue coordinate \(V\) and transverse target coordinate \(U\).
In the completed local frame \(A_{p_i}^{\wedge}=\ell[[t]]\), with
\(z=V\), write \(U=H(t,z)\). The local calculation gives
\(v_{p_i}(H_t)=e_i-1\), and the exact-J derivation dual to \(U\) is
\(\delta_U=H_t^{-1}\partial_t\). This recombination is by constants, keeps
\(R=\mathbb C[U,V]\), and makes \(\delta_U\) a constant linear combination
of the original \(\delta_P,\delta_Q\).

For any generator \(g_\alpha=t^{m_{i\alpha}}u\) with \(u\) a unit,
characteristic zero gives
\(v_{p_i}(\partial_t g_\alpha)=m_{i\alpha}-1\). Hence
\[
 v_{p_i}(\delta_U(g_\alpha))=m_{i\alpha}-e_i.
\]
Differentiating \(F_\alpha(g_\alpha)=0\) by \(\delta_U\) gives
\[
 F_\alpha'(g_\alpha)\delta_U(g_\alpha)
 =-\sum_{j<d_\alpha}(\partial_U r_{\alpha j})(U,V)g_\alpha^j\in A.
\]
Indeed \(\partial_U r_{\alpha j}\in R\subset A\) and
\(g_\alpha\in A\). This identity follows by taking the same constant linear
combination of the two reviewed monic identities, so it does not extend the
derivation to all of \(A\). For \(\alpha=\alpha_i\), integrality of the
right side forces
\[
 v_{p_i}(F_{\alpha_i}'(g_{\alpha_i}))\ge e_i-1.
\]
Every other factor \(F_\alpha'(g_\alpha)\) lies in \(A\), hence has
nonnegative valuation. Their product proves the claim. If \(e_i=1\), the
claim is just integrality and still includes that actual missing prime.

Now \(D_b\in A\) is nonzero, so its field norm belongs to \(R\): it is
integral over the normal ring \(R\) and lies in \(K_0\). For any target
height-one curve \(\Gamma\), the norm valuation formula is
\[
 v_\Gamma(N_{L/K_0}(D_b))
 =\sum_{Z\mid\Gamma} f(Z/\Gamma)v_Z(D_b).
\]
All terms are nonnegative. The terms from actual missing primes above
\(\Gamma\) are at least \(f_i(e_i-1)\), by the claim; all other primes,
including retained primes and any primes whose images coincide, contribute
nonnegatively. Thus this coefficient dominates the coefficient of
\(\Delta_\pi\) at \(\Gamma\). Since \(R=\mathbb C[P,Q]\) is factorial,
\(\Delta_\pi\) has an equation \(\delta_\pi\); the rational quotient has
nonnegative valuation at every irreducible target curve, so it lies in \(R\).

## Scope and first remaining gap

The theorem retains \(R\subset A\subset S\), uses \(L=K_{\rm source}\)
for the norm and \(K_0=K_{\rm target}\) for the discriminant, and uses every
actual \(p_i\). It does not make \(b\) principal: the reviewed theorem still
gives that \(b\) is nonprincipal, so every generating set has at least two
members. The generator selected for the valuation-one argument may depend on
\(p_i\), while \(D_b\) is the product for one fixed generator list.

This new divisibility does not force \(D_b\) to be a unit, give a degree or
infinity bound on its norm, or imply preservation of \(A\) or \(b\) by either
exact-J derivation. A discriminant dividing another polynomial in the
factorial target ring is compatible with the reviewed norm/discriminant
ledger. The first missing bridge to a contradiction is a source-derived
restriction on \(N(D_b)/\delta_\pi\) (for example a proved degree or target
infinity bound), or an additional relation among the monic factors for
several generators. None is supplied by the cited ledger, which records only
the actual tame different exponents \(e_i-1\) and their residue-degree-weighted
aggregates.

## Evidence and status

The local input is the independently reviewed actual-boundary derivation
lattice: \(v_{p_i}(\det d\pi)=e_i-1\), with a unit entry, and in the
adapted frame \(\delta_U=H_t^{-1}\partial_t\). The algebraic input is the
corrected, independently reviewed source-open denominator theorem. The target
aggregation is the reviewed norm/discriminant ledger. This packet derives a
new consequence from those inputs; it is not itself independently reviewed.
