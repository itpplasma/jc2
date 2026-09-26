# Supplement: the local valuation bound is the trace-dual criterion

25 September 2026. This supplement resolves the trace-membership bridge
challenged in the fresh review of `result.md`. The frozen original result,
freeze, and candidate patch are unchanged. The original argument stated the
codifferent valuation and compared derivative poles to it; the proof below
makes explicit why that valuation condition is equivalent to the trace
criterion, including residue extensions and the semilocal localization.

## Trace-dual calculation over one target DVR

Let \(V\) be a complete equal-characteristic-zero DVR, with fraction field
\(K_0\), residue field \(k\), and uniformizer \(s\). Let \(E/K_0\) be a
finite separable field extension, with valuation ring \(O\), ramification
index \(e\), and residue extension \(\ell/k\). The residue fields have
characteristic zero, so \(\ell/k\) is finite separable.

Choose a primitive element \(\bar u\) of \(\ell/k\), and let
\(\bar g\in k[T]\) be its monic minimal polynomial. Lift \(\bar g\) to a
monic polynomial \(g\in V[T]\). A lift of \(\bar u\) to \(O\) is an
approximate root of \(g\), and \(g'(\bar u)\ne0\); Hensel's lemma in the
complete DVR \(O\) gives a root \(u\in O\) reducing to \(\bar u\). Put
\(K'=K_0(u)\), and let \(V'\) be its valuation ring. Since
\(\bar g\) is irreducible and separable, \(g\) is irreducible over \(K_0\)
and \(g'(u)\) is a unit. Thus \(V[u]\simeq V[T]/(g)\) is a finite étale
local DVR over \(V\), with residue field \(\ell\); it is the full valuation
ring \(V'\) of \(K'\). Hence \(V'/V\) is unramified of degree
\([\ell:k]\). Complete DVR extensions with residue characteristic zero are
defectless, so \([E:K_0]=e[\ell:k]\). It follows that \(E/K'\) is totally
ramified of degree \(e\).

Choose a uniformizer \(t\) of \(O\). Its minimal polynomial \(F(T)\) over
\(K'\) belongs to \(V'[T]\) and is Eisenstein of degree \(e\). It generates
the whole valuation ring: \(1,t,\ldots,t^{e-1}\) are a field basis, and the
valuations of terms \(a_i t^i\), for \(a_i\in K'\), are pairwise distinct
modulo \(e\). Thus a sum \(\sum_i a_i t^i\) is integral exactly when every
\(a_i\) lies in \(V'\): if \(v_{V'}(a_i)\le -1\), then
\(v_O(a_i t^i)=e v_{V'}(a_i)+i<0\) for \(0\le i<e\). Hence
\(O=V'[t]\).

For this monogenic extension, the trace-dual lattice is
\[
 \{z\in E:\operatorname{Tr}_{E/K'}(zO)\subseteq V'\}
   =F'(t)^{-1}O.
\]
To verify this directly, if \(\alpha_1,\ldots,\alpha_e\) are the roots of
\(F\), Lagrange interpolation gives, for every polynomial \(h\) of degree
less than \(e\),
\[
 \operatorname{Tr}_{E/K'}\!\left(\frac{h(t)}{F'(t)}\right)
   =\sum_j\frac{h(\alpha_j)}{F'(\alpha_j)}
   =[T^{e-1}]h(T).
\]
For \(0\le m\le 2e-2\), reduce \(T^m\) modulo \(F\); the remainder belongs
to \(V'[T]\) and has degree less than \(e\). The identity therefore shows
that \(\operatorname{Tr}_{E/K'}(t^m/F'(t))\in V'\), that it is zero for
\(m<e-1\), and that it is one for \(m=e-1\). Consequently the pairing of
the bases \(1,t,\ldots,t^{e-1}\) and
\(1/F'(t),t/F'(t),\ldots,t^{e-1}/F'(t)\) has an anti-triangular matrix with
unit anti-diagonal and all entries in \(V'\). Its determinant is a unit,
so the pairing is perfect and the displayed lattice is exactly the dual.

Write \(F(T)=T^e+\sum_{i<e}c_iT^i\), with \(c_i\) in the maximal ideal of
\(V'\). Its maximal ideal has \(O\)-valuation \(e\), and every nonzero
integer is a unit because the residue characteristic is zero. Thus
\[
 F'(t)=e t^{e-1}+\sum_{1\le i<e}i c_i t^{i-1},
 \qquad v_O(F'(t))=e-1.
\]
The leading term has valuation \(e-1\); every remaining term has valuation
at least \(e\). So the trace dual for \(O/V'\) is
\(t^{-(e-1)}O\).

The unramified extension \(V'/V\) has perfect trace pairing: reduction
modulo the maximal ideal is the nondegenerate trace pairing of the
separable field extension \(\ell/k\), so the determinant is a unit. For
\(z\in E\) and \(a\in O\), set \(b=\operatorname{Tr}_{E/K'}(za)\).
If \(\operatorname{Tr}_{E/K_0}(zO)\subseteq V\), testing the trace on \(ca\)
for every \(c\in V'\) gives
\(\operatorname{Tr}_{K'/K_0}(cb)\in V\) for every \(c\in V'\). Since the
unramified trace dual is exactly \(V'\), this implies \(b\in V'\).
Conversely, if every such inner trace lies in \(V'\), its outer trace lies
in \(V\). Therefore the trace dual for \(O/V\) is the same as for \(O/V'\).

This proves the local criterion
\[
 \operatorname{Tr}_{E/K_0}(zO)\subseteq V
 \quad\Longleftrightarrow\quad v_O(z)\ge -(e-1).
\]
The residue degree contributes no extra valuation term; it is handled by
the unramified trace pairing.

## Several primes above one target divisor

Let \(R=\mathbb C[P,Q]\), \(K=\operatorname{Frac}(R)\), and let
\(\mathfrak p\subset R\) have height one. In the fixed Keller carrier,
\(L=\operatorname{Frac}(S)\) is finite separable over \(K\), so trace
identifies each \(\operatorname{Hom}\) lattice with a fractional lattice in
\(L\). Put \(V=R_\mathfrak p\), a DVR with fraction field \(K\). The actual
finite normalization \(A\) is a normal surface, so \(A_\mathfrak q\) is a
DVR for every height-one \(\mathfrak q\); any quotient or other singular
points have codimension two and are outside this codimension-one trace test.
Since \(A\) is finite over \(R\), \(A_\mathfrak p\) is finite
torsion-free, hence free over \(V\). It is a one-dimensional
normal semilocal ring, so it is Dedekind; its maximal ideals are precisely
the primes \(\mathfrak q\) of \(A\) above \(\mathfrak p\). The completion
\(\widehat V\) is faithfully flat over \(V\), and
\[
 A_\mathfrak p\otimes_V\widehat V
   \simeq \prod_{\mathfrak q\mid\mathfrak p}\widehat{A_\mathfrak q},
\]
the product of the completed DVRs. This is the usual decomposition of a
finite semilocal algebra over a complete DVR; the fraction algebra
\(L\otimes_K\widehat K\) decomposes into the corresponding completed fields.

The trace on this product is the sum of the component field traces. Its
dual is the product of the component duals: the idempotent supported on any
one factor lets the trace test that factor alone, so no cancellation between
distinct \(\mathfrak q\)'s can weaken the criterion. Applying the complete
DVR calculation above to each factor, the completed trace dual consists
exactly of tuples satisfying
\[
 v_\mathfrak q(z_\mathfrak q)\ge -(e_\mathfrak q-1)
 \quad\text{for every }\mathfrak q\mid\mathfrak p.
\]

Let \(\mathfrak C_\mathfrak p=\operatorname{Hom}_V(A_\mathfrak p,V)\),
embedded in \(L\) by the trace pairing. Finite presentation and flat
completion identify
\(\mathfrak C_\mathfrak p\otimes_V\widehat V\) with the just-computed
product dual. For \(z\in L\), membership in that product dual says that
for every \(a\in A_\mathfrak p\), the trace \(\operatorname{Tr}_{L/K}(za)\)
maps into \(\widehat V\). This trace is in \(K\), and
\(K\cap\widehat V=V\) inside \(\widehat K\), because the completed valuation
restricts to the original DVR valuation. Hence the trace lies in \(V\).
The converse follows by completion. This proves localization descent:
\(\mathfrak C_\mathfrak p\) is exactly the intersection, inside \(L\), of
the local codifferent lattices for all \(\mathfrak q\mid\mathfrak p\).
In particular,
\[
 \mathfrak C_\mathfrak q
   =\pi_\mathfrak q^{-(e_\mathfrak q-1)}A_\mathfrak q.
\]
Finally, \(z\in\mathfrak C\) iff
\(\operatorname{Tr}_{L/K}(zA)\subseteq R\). If this trace condition holds
after localization at every target height-one \(\mathfrak p\), then for each
\(a\in A\) the trace \(\operatorname{Tr}_{L/K}(za)\) lies in every
\(R_\mathfrak p\). Since \(R\) is normal,
\(\bigcap_{\operatorname{ht}\mathfrak p=1}R_\mathfrak p=R\); this descends
the trace condition globally.

## Applying the criterion to the two source derivations

At an actual missing prime \(\mathfrak q\), choose the reviewed completed
frame \(O=\ell[[t]]\) with separating residue parameter \(u\). The
derivation-boundary matrix has determinant valuation \(e_\mathfrak q-1\)
and a unit entry. Its inverse expresses \(\delta_P,\delta_Q\) in the frame
\((\partial_t,\partial_u)\): every coefficient has valuation at least
\(-(e_\mathfrak q-1)\), and one coefficient has exactly that valuation.
Both frame derivations send \(O\) into \(O\), so the values of
\(\delta_P,\delta_Q\) on every element of \(O\) have valuation at least
\(-(e_\mathfrak q-1)\). Applying the derivation with the exact coefficient
to \(t\) or \(u\) attains the bound.

To realize the equality with an element of the actual localization
\(A_\mathfrak q\), use its density in the completion. If \(h\in t^N O\),
the inverse-matrix coefficient bound and the frame derivations give
\(v(\delta_i(h))\ge N-e_\mathfrak q\); hence an approximation of \(t\) or
\(u\) to sufficiently high \(t\)-adic order preserves the leading pole.
Write that approximant as \(a/s\), with \(a,s\in A\) and
\(s\notin\mathfrak q\). The quotient rule shows that at least one of
\(\delta_P(a),\delta_Q(a),\delta_P(s),\delta_Q(s)\) attains the same
valuation: otherwise both terms in the quotient-rule numerator would have
strictly larger valuation. For \(e_\mathfrak q=1\), the local map is étale,
both derivations preserve \(A_\mathfrak q\), and
\(\delta_P(P)=1\) supplies a unit in the derivative span. These statements
also hold at every height-one prime in the source open, where the map is
étale.

For any \(z\in J_\delta=A\delta_P(A)+A\delta_Q(A)\), multiplication by
elements of \(A\) and addition preserve the lower bound at every
\(\mathfrak q\). The just-proved local trace criterion then puts each
component of \(z\) in the local trace dual. The product decomposition above
gives
\(\operatorname{Tr}_{L/K}(zA_\mathfrak p)\subseteq R_\mathfrak p\) for
every height-one \(\mathfrak p\subset R\). For every \(a\in A\), the
element \(\operatorname{Tr}_{L/K}(za)\in K\) therefore lies in all
height-one localizations \(R_\mathfrak p\). Since \(R\) is normal,
\(\bigcap_{\operatorname{ht}\mathfrak p=1}R_\mathfrak p=R\), proving
\[
 J_\delta\subseteq\{z:\operatorname{Tr}_{L/K}(zA)\subseteq R\}
 =\mathfrak C.
\]

The same local trace criterion turns the exact derivative pole at each
ramified \(\mathfrak q\) into equality
\((J_\delta)_\mathfrak q=\mathfrak C_\mathfrak q\). At unramified primes
both localizations equal \(A_\mathfrak q\). Since \(\delta_P(P)=1\),
\(J_\delta\) contains \(A\); together with the proved inclusion in the finite
module \(\mathfrak C\), it is a finite rank-one \(A\)-module. For a normal
noetherian domain its reflexive hull is the intersection of its height-one
localizations. Moreover,
\(\mathfrak C=\bigcap_{\operatorname{ht}\mathfrak q=1}\mathfrak C_\mathfrak q\):
one inclusion follows by localization, and the reverse follows by the same
local trace criterion followed by normality of \(R\). Thus \(\mathfrak C\)
is reflexive over \(A\), and
\[
 (J_\delta)^{**}
 =\bigcap_{\operatorname{ht}\mathfrak q=1}(J_\delta)_\mathfrak q
 =\bigcap_{\operatorname{ht}\mathfrak q=1}\mathfrak C_\mathfrak q
 =\mathfrak C.
\]

## Disposition

The review identified a missing written bridge, not a counterexample: the
valuation statement alone had not displayed the componentwise trace test.
The complete-DVR trace calculation and the idempotent decomposition above
prove that bridge for the actual two-dimensional finite normalization,
including arbitrary finite separable residue extensions and all actual
primes over each target divisor. The original scoped no-go disposition
stands: the trace-dual comparison is still exactly the ordinary different
ledger and supplies no new relation between distinct missing primes. The
source-open conclusion \(\mathfrak C\subseteq S\) remains the one stated in
the frozen result; neither \(A=S\), derivation stability, nor reciprocal
membership is asserted.
