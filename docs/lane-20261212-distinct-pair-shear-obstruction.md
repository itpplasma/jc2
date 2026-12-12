# Divisorial midpoint escape survives transverse shears on \((x,y)\mapsto(x,y+1/x)\)

This note executes the cheapest falsifier for Packet 8 of
[idea-inbox.md](idea-inbox.md#8-distinct-inverse-points) and refutes the
shear-finiteness argument without a common polynomial output.

## 1. Two transverse shears on the rational area-preserving translation

Start with the graph of the area-preserving rational map
\(z=(x,y)\), \(w=(x,y+1/x)\) (so \(dz_1\wedge dz_2=dw_1\wedge dw_2\) and
\(dm_1\wedge dd_2+dd_1\wedge dm_2=0\)). Apply two transverse area-preserving
shears:
\[
 \sigma_1(x,y)=(x+y^2,\ y),\qquad
 \sigma_2(X,Y)=(X,\ Y+X^N)\quad(N\ge2).
\]

**Proposition 1 (Persistent divisorial escape through \(d=0\)).** For every
integer \(N\ge2\), let \((z',w')=(\sigma_2(\sigma_1(z)),\ \sigma_2(\sigma_1(w)))\),
with displacement \(d=w'-z'\) and midpoint \(m=(w'+z')/2\). Then:
1. At \(N=2\),
   \[
    d_1=\frac{2xy+1}{x^2},\qquad
    d_2=\frac{4x^4 y+4x^3 y^3+3x^3+6x^2 y^2+4xy+1}{x^4}.
   \]
   Setting \(x=1/t\) (\(t\to0\)) with any fixed \(y\in\mathbb{C}\) gives
   \[
    d_1=2ty+t^2+O(t^3)\to0,\qquad
    d_2=4y+O(t)\to 4y,
   \]
   while \(m_1=t^{-1}+y^2+O(t)\to\infty\) and
   \(m_2=t^{-2}+2y^2 t^{-1}+O(1)\to\infty\).
2. For any \(N\ge2\), setting \(x=1/t\) (\(t\to0\)) and \(y=c\,t^{N-2}\) with
   arbitrary \(c\in\mathbb{C}\) gives
   \[
    d_1 = 2c\,t^{N-1}+t^2\to0,\qquad
    d_2 = 2Nc+O(t)\to 2Nc,
   \]
   while \(m_1=t^{-1}+O(t^{2N-4})\to\infty\) and \(m_2=t^{-N}+O(1)\to\infty\).

In every case the midpoint escapes to infinity along a full divisor mapping
onto the line \(\{d_1=0\}\) passing through the origin \(d=(0,0)\).

**Proof.** Direct substitution of \(z_1=(x+y^2,y)\) and
\(w_1=(x+(y+1/x)^2,y+1/x)\) gives \(d_1=2y/x+1/x^2\) and
\(m_1=x+y^2+y/x+1/(2x^2)\). Under \(\sigma_2\),
\(d_2=1/x+(m_1+d_1/2)^N-(m_1-d_1/2)^N=1/x+N m_1^{N-1}d_1+O(m_1^{N-3}d_1^3)\).
Along \(x=1/t\), \(y=c\,t^{N-2}\), we have \(m_1=t^{-1}+O(t^{\min(1,2N-4)})\)
and \(d_1=2c\,t^{N-1}+t^2\), so \(N m_1^{N-1}d_1=2Nc+O(t)\) for \(N\ge2\)
(and at \(N=2\), \(d_2=4y+O(t)\) directly). Thus \((d_1,d_2)\to(0,2Nc)\)
sweeps out the entire line \(\{d_1=0\}\) while \(m_1,m_2\to\infty\). \(\square\)

## 2. Conclusion

Transverse polynomial shears together with the closed \(1\)-form condition
\(dm_1\wedge dd_2+dd_1\wedge dm_2=0\) do not remove divisorial escape of the
midpoint over curves through \(d=0\). Packet 8's shear route is **refuted**
without an additional constraint from the common polynomial output \(F\).
