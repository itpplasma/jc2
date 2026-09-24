# m=7 residual control: resultant and source capacity

24 September 2026. **PRECISE NO-GO FROM THE REVIEWED IDENTITIES.** This note
answers only whether eliminating the common (Y)-coordinate of the two
marked cubics bounds the full (T_{iB}) on actual primes (B\to\Gamma_3).
It does not refute a stronger theorem using additional structure of the
original Keller source.

## Elimination calculation

Put
\[
 U=Y-\theta X-\zeta,\qquad
 S_i(X)=\lambda^2(X-\beta_i)(X+\alpha+\beta_i/2)^2.
\]
Then (g_i=U^2-S_i). Direct subtraction, using the definitions in the
source packet, gives
\[
 S_1-S_0=g_0-g_1=c(X-x_*),\qquad
 c=\lambda^2(\beta_1-\beta_0)A\ne0.
\]
For two monic quadratics with the same center, their resultant is
\[
 \operatorname{Res}_Y(U^2-S_0,U^2-S_1)=(S_0-S_1)^2
 =c^2(X-x_*)^2.                                      \tag{R}
\]
For example, after translating (Y\mapsto U), the roots of the first
quadratic are (\pm\sqrt{S_0}); evaluating the second at both roots gives
\((S_0-S_1)^2). Thus the common zero scheme in the target plane is supported
on (X=x_*). Away from this line there is no common zero of the two cubics.

For each actual missing prime (B\to\Gamma_3), compose with its finite map
and write
\[
 \ell_B=(p-x_*)\circ q_B,\qquad h_i=g_i(p,q)\circ q_B.
\]
The exact identities are
\[
 h_1-h_0=c\ell_B,
 \operatorname{Res}_Y(g_0,g_1)(p\circ q_B)=c^2\ell_B^2,
 \deg\operatorname{div}_0(\ell_B)=2n\delta_B.       \tag{1}
\]
At a point (b\in\widetilde B) with \(\ell_B(b)\ne0\),
\(h_1(b)-h_0(b)=c\ell_B(b)\ne0\). Hence if (h_i(b)=0), the other
restriction is nonzero. This is a genuine necessary condition on every
actual (B), since it is an identity in the common source frame. It is only
the target-equation condition: it gives no bound on the number or multiplicity
of zeros of either restriction separately. The target-curve control in the
frozen packet explicitly has off-line zeros, so no claim that the line divisor
contains either cubic zero divisor is valid from these equations.

On the line \(\ell_B=0\), both restrictions agree, and the already reviewed
ideal identity
\[
 (h_i,\ell_B)=(R(Q_B),\ell_B),\qquad
 (h_0,h_1)=(R(Q_B),\ell_B)
\]
keeps the common support and local multiplicities, including a double-root
fiber. The square in the ambient resultant records the two common-root
branches counted with intersection multiplicity. After restriction to a
particular B, the common-scheme multiplicities are those in the ideal
identity, not automatically 2 ord_b(ell_B). This controls only common zeros
on the line, not off-line zeros of an individual h_i.

## Full divisor and capacity ledger

Retain, for each (i\in\{0,1\}) and every actual (B\to\Gamma_3), the full
reviewed equality
\[
 \delta_Bd_i=3I_{iB}+T_{iB},\qquad T_{iB}\ge0,\qquad d_i\le6n-1.
                                                               \tag{2}
\]
Here (T_{iB}) is the sum with multiplicity of every non-(M_i) term in the
common total-transform divisor: retained-source intersections, each other
missing prime, and all exceptional contacts, including exceptional terms from
resolving contact with (M_i). No such term is removed or combined with a
signed coefficient. Consequently the only immediate per-prime estimate is
\[
 0\le T_{iB}\le(6n-1)\delta_B-3I_{iB}.                \tag{3}
\]
It still grows with \(\delta_B\). Resultant (R) supplies no stronger
estimate for (2): it describes the common zero scheme of (h_0,h_1), whereas
off-line zeros contributing to (T_{0B}) and (T_{1B}) are disjoint and are
not counted by that common scheme.

Keep the signed source data (a_B=v_B(xy)) for every such (B), including
zero and negative values. The complete source CAP identity has the positive
sector bound
\[
 C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B.           \tag{4}
\]
All other positive-(a) primes remain in the full CAP equality and can only
consume additional capacity. But the reviewed chart gives no upper bound for
\(C(P); (4) therefore gives no uniform upper bound for this sector. For
\(a_B\le0\), CAP supplies no upper control at all. Since every term of
\(T_{iB}\) is nonnegative and appears separately in (2), no cancellation
across signed (a_B)'s is available from these identities. In particular,
neither summing (3) over all (B) nor multiplying by (a_B) yields a bound
that covers all signs while preserving the complete residual.

## Disposition

Elimination proves the source-valid statement that the two cubic restrictions
cannot vanish together off (P=x_*). This is a restriction on common support,
not on every off-line zero individually beyond its exclusion from the other
cubic's zero set. It imposes no source incidence between such a zero and the
retained-source, missing, or exceptional divisors in (T_{iB}). The CAP
identity controls only a weighted positive-(a_B) aggregate, with no reviewed
upper bound on (C(P)), and leaves (a_B\le0) uncontrolled. Thus the
resultant plus actual CAP do **not** produce a source-valid upper bound for
the full (T_{iB}) under the stated information.

The first missing input remains a same-source incidence estimate for the
individual off-line cubic-zero divisors on each actual (B), or a direct
inequality controlling all terms in (T_{iB}) for every sign of (a_B).
This is a no-go for the proposed elimination/CAP route, not a counterexample
to a stronger theorem from the full Keller pair.
