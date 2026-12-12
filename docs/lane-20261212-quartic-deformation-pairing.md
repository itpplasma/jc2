# Full rank of the infinitesimal deformation pairings on a plane quartic pencil

This note executes the cheapest falsifier for Packet 7 of
[idea-inbox.md](idea-inbox.md#7-inverse-sheets-over-a-line) and refutes the
velocity-law-only route.

## 1. Exact computation on the Fermat quartic

Consider the smooth plane quartic \(F(p,q)=p^4+q^4-1=0\) intersected with the
moving line \(p+tq=c\) (so \(p=c-tq\)). The four branch values
\(b_1,\dots,b_4\) are the roots of
\[
 f(q)=(c-tq)^4+q^4-1=0.
\]
Differentiating \(f(b_j)=0\) gives \(b_{j,t}=-b_j b_{j,c}\) and
\(b_{j,c}=-F_p(c-tb_j,b_j)/f'(b_j)\). On the genus-\(1\) double cover
\(w^2=\prod_{j=1}^4(Q-b_j)\), the space \(H^0(C,\Omega^1_C)\) is
\(1\)-dimensional, spanned by \(\omega=dQ/w\). The two infinitesimal
deformation pairings on \(H^0(C,\Omega^1_C)\) are the \(1\times1\) scalars
\[
 M_c=\sum_{j=1}^4\frac{b_{j,c}}{\prod_{k\ne j}(b_j-b_k)},\qquad
 M_t=-\sum_{j=1}^4\frac{b_j b_{j,c}}{\prod_{k\ne j}(b_j-b_k)}.
\]

**Proposition 1 (Full rank of both pairings).** At \((t,c)=(1,1)\) on
\(p^4+q^4=1\), the branch polynomial factors as
\(f(q)=2q(q-1)(q^2-q+2)\) with distinct roots
\(0,\ 1,\ \frac{1\pm i\sqrt{7}}{2}\), and exact evaluation gives
\[
 M_c = -\frac{6}{7}\ne0,\qquad M_t = \frac{3}{7}\ne0.
\]
Both pairings therefore have full rank \(1\) on \(H^0(C,\Omega^1_C)\), leaving
zero common kernel.

## 2. Conclusion

The velocity law \(b_t=-b b_c\) alone does not force a common kernel of the
two infinitesimal deformation pairings. Packet 7 is **refuted** without an
additional relation derived from the polynomial source.
