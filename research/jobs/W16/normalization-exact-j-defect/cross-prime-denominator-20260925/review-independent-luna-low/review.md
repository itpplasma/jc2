# Independent review: common boundary denominator

25 September 2026. **PASS WITH SCOPE.** I found no invalid bridge in the
cross-prime valuation and norm argument under its frozen actual-source
hypotheses.

## Audit

At each actual height-one prime \(p_i\), the localization of
\(b=\bigcap_j p_j\) is \(bA_{p_i}=p_iA_{p_i}\). For \(j\ne i\),
incomparability gives an element of \(p_j\setminus p_i\), which becomes a
unit in \(A_{p_i}\); localizing the finite intersection therefore leaves
exactly the maximal ideal \(p_iA_{p_i}\). A finite generating list of \(b\)
must consequently contain some \(g_\alpha\) of valuation exactly one at
each \(p_i\). This uses every actual prime and does not select a Kummer
chart prime.

The adapted derivation step is supported by the reviewed local
boundary-lattice calculation. At the generic point, choose a separating
residue coordinate \(z=V\) after a constant invertible recombination of
\((P,Q)\), and a uniformizer \(t\). The local map can be written
\(U=H_i(t,z), V=z\), with
\(v_{p_i}((H_i)_t)=e_i-1\); the target derivation
\(\delta_U\), dual to \(U\) while fixing \(V\), is
\((H_i)_t^{-1}\partial_t\). For \(g=t^a u\), with \(u\) a unit in the
coefficient field completion, \(\partial_tg\) has exact order \(a-1\):
the leading coefficient is \(a\,u(0)\ne0\) in characteristic zero.
Therefore \(v_{p_i}(\delta_Ug)=a-e_i\), including \(e_i=1\).
In particular every valuation-one generator has order \(1-e_i\) under
this same adapted derivation; this step does not assume that the two
original derivations have matching pole orders.

The monic identity remains valid after this target recombination. Since
\((U,V)\) is an invertible constant linear transform of \((P,Q)\),
\(R=\mathbb C[U,V]\), and \(\partial_U r_{\alpha j}(U,V)\in R\).
The derivation \(\delta_U\) is the corresponding constant linear
combination of \(\delta_P,\delta_Q\). Applying it to the same monic
relation gives a right side in \(A\), so
\(v_{p_i}(F'_\alpha(g_\alpha))\ge e_i-1\) for the selected valuation-one
generator. All other factors in \(D_b\) are in \(A\) and have nonnegative
orders. This proves the stated bound for the fixed full product.

For the norm step, \(D_b\in A\) is integral over normal \(R\), so
\(N_{L/K_0}(D_b)\in R\). At every target height-one curve, the norm
valuation is the sum over **all** primes \(Z\) above it, weighted by the
actual residue degrees \(f(Z/\Gamma)\). Every term is nonnegative; the
actual missing primes contribute at least the aggregated coefficient
\(\sum_{\Gamma_i=\Gamma} f_i(e_i-1)\). This remains valid when image
curves coincide or also contain the retained divisor. The source-open
étaleness puts all divisorial ramification among the listed missing primes.
Thus the quotient by an equation of the full discriminant has no negative
height-one valuation and belongs to the normal ring \(R\). No chart-field
norm or chart residue degree is used.

The interior-zero conclusion also follows. If some \(e_i>1\), then
\(\operatorname{div}_A(D_b)\) has a nonzero effective boundary part
coefficientwise dominating \(D_{\rm ram}\). Since \(D_b\in A\), its divisor
has no negative height-one coefficients. The reviewed source-open
class-group result says no nonzero effective combination of actual boundary
components is principal. Hence the full divisor of \(D_b\) cannot be
supported only on the boundary; a zero component must lie in \(X\). Such
zeros are permitted for a source polynomial in \(A\subset S\), and imply
neither derivative stability nor a contradiction.

## Scope

The proof is conditional on the frozen actual-source open
\(\operatorname{Spec}(S)\subset\operatorname{Spec}(A)\), with literal
\(R\subset A\subset S\), the complete set of actual missing primes, and the
reviewed tame different/Fitting ledger. It keeps \(K_0\) and
\(K_{\rm source}\) distinct. It proves \(D_b\) absorbs all actual
codimension-one different orders and that its norm absorbs the target
discriminant. It supplies no target-infinity or degree bound on the
quotient, so it proves no source exclusion or Jacobian-conjecture result.

**First bad bridge:** none found within that scope.
