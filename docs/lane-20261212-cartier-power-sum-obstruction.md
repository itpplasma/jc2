# Obstruction to the Cartier weighted-degree ratio on escaping branches

This note executes the cheapest falsifier for Packet 5 of
[idea-inbox.md](idea-inbox.md#5-poles-of-power-sums). We verify that the
Cartier operator in characteristic \(\ell\) commutes with field trace and
Poincaré residue, and then prove unconditionally that on any branch \(E\) where
one source coordinate has a pole (\(v_E(x)=-M<0\)) and the other tends to zero
(\(v_E(y)=a>0\)), every polynomial \(G\in\mathbb{C}[x,y]\) regular on \(E\)
with restriction degree \(r_E=\deg_E(G|_E)\ge1\) satisfies
\[
 \deg_w(G)\ \ge\ (w_1 a + w_2 M)\,r_E\ \ge\ (w_1+w_2)\,r_E
\]
for **every** pair of positive integer weights \((w_1,w_2)\in\mathbb{Z}_{>0}^2\).
In particular, no target polynomial \(g(p,q)\) can ever satisfy the Cartier
vanishing ratio \((w_1+w_2)\deg_s(g|_\Gamma)>\deg_w(g(P,Q))\) (or \(2r>d\) in
total degree).

## 1. Compatibility of Cartier with trace and residue

Over \(\mathbb{F}_\ell\), let \(C_2\) be the Cartier operator on \(2\)-forms
and \(C_1\) on \(1\)-forms. For a finite separable morphism
\(F:\mathbb{A}^2_{x,y}\to\mathbb{A}^2_{p,q}\), \(C_2\) commutes with
\(\operatorname{Tr}_{L/K}\) (as the dual of Frobenius pullback). Along a
smooth curve \(\Gamma=\{t=0\}\) in local coordinates \((s,t)\), a \(2\)-form
with a simple pole \(\omega=(f_0(s)t^{-1}+f_1(s)+\cdots)\,ds\wedge dt\) has
\(t^{-1}=t^{-\ell}t^{\ell-1}\), while \(t^0,\dots,t^{\ell-2}\) are killed by
\(C_2\) and \(t^{\ell-1}\) maps to a regular form; hence
\(\operatorname{Res}_\Gamma(C_2(\omega))=C_1(\operatorname{Res}_\Gamma(\omega))\).

For positive integer weights \(w=(w_1,w_2)\), \(C_2\) selects monomials
\(x^i y^j\,dx\wedge dy\) with \(i\equiv j\equiv -1\pmod\ell\), so every
surviving monomial has weighted degree \(w_1 i+w_2 j\ge(w_1+w_2)(\ell-1)\).
Thus defeating \(C_1(h(s)g|_\Gamma^N\,ds)\ne0\) via
\(C_2(x^k M(P,Q)g(P,Q)^N\,dx\wedge dy)=0\) for large primes \(\ell\) requires
a target polynomial \(g(p,q)\) with restriction degree \(r=\deg_s(g|_\Gamma)\ge1\)
satisfying
\[
 \deg_w\bigl(g(P,Q)\bigr)\ <\ (w_1+w_2)\,r. \tag{1}
\]

## 2. Universal weighted-degree lower bound

**Proposition 1 (No cheap lift on any \((M,a)\) branch).** Let \(E\) be a
divisorial valuation on \(\mathbb{C}(x,y)\) with \(v_E(x)=-M<0\) and
\(v_E(y)=a>0\) (\(M,a\in\mathbb{Z}_{>0}\)). Let \(G\in\mathbb{C}[x,y]\) be
regular on \(E\) (\(v_E(G)\ge0\)) with restriction degree
\(r_E=\deg_E(G|_E)\ge1\). Then for every pair of positive integer weights
\(w=(w_1,w_2)\in\mathbb{Z}_{>0}^2\),
\[
 \deg_w(G)\ \ge\ (w_1 a + w_2 M)\,r_E. \tag{2}
\]
Consequently, for \(G=g(P,Q)\) on a missing prime \(E\) over \(\Gamma\) with
residue degree \(f_E\ge1\) and \(r=\deg_s(g|_\Gamma)\ge1\) (so \(r_E=f_E r\)):
\[
 \deg_w\bigl(g(P,Q)\bigr)\ \ge\ (w_1 a + w_2 M)\,f_E r\ \ge\ (w_1+w_2)\,r,
 \tag{3}
\]
with strict inequality \(\deg_w(g(P,Q))\ge(2w_1+w_2)r>(w_1+w_2)r\) (and
\(\deg(g(P,Q))\ge 3r>2r\) in total degree) at every pole of the forced
coordinate, where \(a>M\ge1\) by
[C23](../research/experiments/cross-library/forced-ramified-direction-20261117/result.md).

**Proof.** Set \(d_w=\deg_w(G)\). For generic \(c\in\mathbb{C}\), the curve
\(C_c=\{G(x,y)=c\}\) meets \(E\) transversely at \(r_E\) distinct smooth
points, and along each of these \(r_E\) branches a local parameter \(s\)
satisfies \(x=\alpha s^{-M}+\cdots\) and \(y=\beta s^a+\cdots\) with
\(\alpha,\beta\in\mathbb{C}^\times\).

Introduce variables \((T,Y)\) via \(x=T^{-w_1}\), \(y=Y T^{-w_2}\), and form
the polynomial
\[
 \widetilde{G}(T,Y)=T^{d_w}\bigl(G(T^{-w_1},Y T^{-w_2})-c\bigr)\in\mathbb{C}[T,Y].
\]
Every monomial \(x^i y^j\) of \(G\) contributes \(T^{d_w-w_1 i-w_2 j}Y^j\) with
nonnegative \(T\)-exponent, and \(-c\) contributes \(-c T^{d_w}\), so
\(\deg_T\widetilde{G}(T,0)=d_w\). Hence the intersection multiplicity of
\(\{\widetilde{G}(T,Y)=0\}\) with \(\{Y=0\}\) at \((T,Y)=(0,0)\) satisfies
\[
 (\{\widetilde{G}=0\}\cdot\{Y=0\})_{(0,0)}
 =\operatorname{ord}_T\widetilde{G}(T,0)\ \le\ d_w. \tag{4}
\]
On the other hand, lifting each of the \(r_E\) branches of \(C_c\) at \(E\)
along the degree-\(w_1\) cover \(T^{w_1}=x^{-1}=\alpha^{-1}s^M+\cdots\): with
\(g_0=\gcd(M,w_1)\), the cover splits into \(g_0\) branches parametrized by
\(\tau\) with \(s=\tau^{w_1/g_0}\), \(T=\alpha^{-1/w_1}\tau^{M/g_0}+\cdots\),
and
\[
 Y = y T^{w_2} = \beta\alpha^{-w_2/w_1}\tau^{(w_1 a + w_2 M)/g_0}+\cdots.
\]
Summing \(v_\tau(Y)\) over the \(g_0\) lifted branches gives
\(g_0\cdot(w_1 a+w_2 M)/g_0=w_1 a+w_2 M\) for each of the \(r_E\) branches of
\(C_c\) at \(E\). Thus
\[
 (\{\widetilde{G}=0\}\cdot\{Y=0\})_{(0,0)}
 \ \ge\ (w_1 a + w_2 M)\,r_E. \tag{5}
\]
Combining (4) and (5) proves (2), and \(a,M,f_E\ge1\) gives (3). \(\square\)

Sharpness: \(G=x^a y^M-1\) has \(r_E=1\) and \(\deg_w(G)=w_1 a+w_2 M\). On the
\((M,a,e)=(2,3,2)\) branch \(x=s^{-2}+s^{-1}u\), \(y=s^3\), direct symbolic
search confirms \(\max\deg_u(G|_E)=0\) for all \(D\le7\) and \(1\) at \(D=8\)
(realized by \((x^3 y^2-1)x^2 y\), with \(d=8\ge5=(a+M)r_E\)).

## 3. Conclusion

Equation (3) directly refutes the required ratio (1) for every target
polynomial \(g(p,q)\) and every positive weight vector \((w_1,w_2)\) on every
\((M,a)\) branch. Packet 5's Cartier weighted-degree obstruction is therefore
**refuted**.
