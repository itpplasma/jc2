# The common boundary denominator absorbs the actual discriminant

25 September 2026. Author proof for `W16_SCOPE_ASSEMBLY`. This is a
cross-prime consequence of the corrected source-open denominator identities
and the actual finite-normalization different ledger. It does not exclude a
Keller source.

## Carrier

Fix one hypothetical pair
\[
 P,Q\in S=\mathbb C[x,y],\qquad J(P,Q)=\kappa\in\mathbb C^*.
\]
Put \(R=\mathbb C[P,Q]\subset S\), \(K_0=\operatorname{Frac}(R)\)
(the target field), and \(L=K_{\rm source}=\operatorname{Frac}(S)\).
Let \(A\) be the integral closure of this literal \(R\) in \(L\), so
\(R\subset A\subset S\). Use the reviewed actual-source open
\(X=\operatorname{Spec}(S)\subset Y=\operatorname{Spec}(A)\), with its
complete nonempty boundary
\[
 D=Y\setminus X=\bigcup_{i=1}^r M_i,
 \qquad p_i=I(M_i),\qquad b=\bigcap_{i=1}^r p_i.
\]
All \(p_i\) are the actual missing height-one primes. Write
\(\Gamma_i=\pi(M_i)\), \(e_i=e(p_i/\Gamma_i)\), and
\(f_i=[\mathbb C(M_i):\mathbb C(\Gamma_i)]\) for the actual finite map
\(\pi:Y\to\operatorname{Spec}(R)\). No Kummer cover field replaces \(L\).
The source-open result gives that \(b\) is nonprincipal, while its
common-denominator conclusion is stated for any fixed finite generating set.

## Cross-prime denominator theorem

Choose any one finite generating set \(b=(g_1,\ldots,g_m)\). For each
\(\alpha\), let
\[
 F_\alpha(T)=T^{d_\alpha}+\sum_{j<d_\alpha}
 r_{\alpha j}(P,Q)T^j\in R[T]
\]
be the monic minimal polynomial of \(g_\alpha\) over \(K_0\), and set
\[
 D_b=\prod_{\alpha=1}^m F_\alpha'(g_\alpha)\in A\setminus\{0\}.
\]
Then, simultaneously at every actual boundary prime,
\[
 \boxed{v_{p_i}(D_b)\ge e_i-1.}
 \tag{1}
\]
Consequently, for the full target discriminant divisor
\[
 \Delta_\pi=\sum_i f_i(e_i-1)[\Gamma_i],
\]
with terms aggregated when image curves coincide,
\[
 \boxed{N_{L/K_0}(D_b)/\delta_\pi\in R,}
 \tag{2}
\]
where \(\delta_\pi\in R\) is any equation of \(\Delta_\pi\). Thus the
norm of the common denominator is divisible by the actual discriminant in
the literal target ring.

### Proof

Fix \(p_i\). Since distinct height-one primes are incomparable,
\(bA_{p_i}=p_iA_{p_i}\). The local ring \(A_{p_i}\) is a DVR, so the
orders \(v_{p_i}(g_\alpha)\) have minimum one. Choose an index
\(\alpha_i\) with \(v_{p_i}(g_{\alpha_i})=1\).

Use the reviewed exact-J boundary-lattice calculation at this same actual
prime. After an invertible constant linear change of target coordinates,
write them as \((U,V)\), with \(V=z\) a separating residue parameter.
In the completed boundary DVR \(\ell[[t]]\), write \(U=H_i(t,z)\).
The exact different calculation gives
\(v_{p_i}((H_i)_t)=e_i-1\), and the derivation dual to \(U\) is
\[
 \delta_U=(H_i)_t^{-1}\partial_t.
\]
This \(\delta_U\) is a constant linear combination of the original two
exact-J derivations. For an element \(g=t^a u\), with \(u\) a unit and
\(a\ge1\), characteristic zero gives
\[
 v_{p_i}(\partial_tg)=a-1,
 \qquad v_{p_i}(\delta_Ug)=a-e_i.
 \tag{3}
\]
In particular, \(v_{p_i}(\delta_Ug_{\alpha_i})=1-e_i\).

Differentiate the same monic equation by \(\delta_U\). Since the target
coordinate change is constant, this is the same linear combination of the
two source-open monic identities. It gives
\[
 F_{\alpha_i}'(g_{\alpha_i})\delta_U(g_{\alpha_i})
 =-\sum_{j<d_{\alpha_i}}
   (\partial_Ur_{\alpha_i j})(U,V)g_{\alpha_i}^{j}\in A,
\]
using \(R\subset A\) and \(g_{\alpha_i}\in A\). Hence
\(v_{p_i}(F_{\alpha_i}'(g_{\alpha_i}))\ge e_i-1\). Every other factor
of \(D_b\) belongs to \(A\) and has nonnegative valuation. This proves
(1), including the unramified case \(e_i=1\).

The element \(D_b\) is integral over the normal ring \(R\), so its field
norm \(N_{L/K_0}(D_b)\) lies in \(R\). At each target height-one curve
\(\Gamma\), the norm formula is
\[
 v_\Gamma(N_{L/K_0}(D_b))
   =\sum_{Z\mid\Gamma} f(Z/\Gamma)v_Z(D_b).
\]
Every term is nonnegative because \(D_b\in A\). The terms from all actual
\(p_i\) above \(\Gamma\) contribute at least
\(\sum_{i:\Gamma_i=\Gamma}f_i(e_i-1)\), the coefficient of
\(\Delta_\pi\). This remains true if \(\Gamma_0\) or several \(\Gamma_i\)
coincide, since all actual primes are retained in the sum. Therefore the
rational quotient in (2) has no negative valuation at any irreducible
target curve. Since \(R=\mathbb C[P,Q]\) is normal and factorial, that
quotient belongs to \(R\).

## What the consequence does and does not say

This forces the one fixed \(D_b\) to absorb the full different exponent at
every ramified missing prime. In particular, whenever the reviewed
Fitting/different ledger has \(e_i>1\) for some actual \(p_i\), \(D_b\)
is nonunit. Its boundary divisor dominates
\(D_{\rm ram}=\sum_i(e_i-1)M_i\), whose class is a nonzero effective
boundary class. The principal divisor of \(D_b\) therefore cannot be
supported only on the boundary: it must also have a zero component in the
source open \(X\). This is allowed, since \(D_b\in A\subset S\) is a
source polynomial and neither exact-J derivation is known to preserve the
subalgebra \(A\).

The norm quotient in (2) can be a nonconstant polynomial. The reviewed
norm/discriminant ledger imposes no degree bound or target-infinity bound on
it. Thus (1) and (2) are a genuine cross-prime constraint, but they do not
make \(D_b\) a unit, imply \(\delta_P(A)\subset A\) or
\(\delta_Q(A)\subset A\), or contradict nonprincipality of \(b\). The
first missing implication for this route is a source-derived restriction on
the full divisor or target-infinity degree of
\(N_{L/K_0}(D_b)/\delta_\pi\), or an additional relation among the monic
factors for this fixed generator list.

## Evidence boundary

Inputs used: the corrected, independently reviewed source-open denominator
theorem; the reviewed all-chart actual normalization \(R\subset A\subset S\)
and complete boundary; the reviewed common source frame (used only to retain
all actual primes); the reviewed derivation-boundary lattice; the actual
Fitting/different class result; and the actual coordinate norm/discriminant
ledger. A global polynomial primitive for the exact-J volume form is also
reviewed, but it gives no further restriction on the denominator divisor in
these inputs. No chart field is used for a norm, no actual prime is omitted,
and no derivative stability or source finiteness is assumed.

No graph, queue, `PLAN.md`, index, status, promotion, commit, or push was
changed. This new author proof awaits independent review before any
mathematical-status update.
