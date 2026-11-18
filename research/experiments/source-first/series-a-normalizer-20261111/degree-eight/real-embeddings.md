# The leading sign at real embeddings

For a normalized output $Q=r(v+\beta(r))^2+C(r)$ with $\beta(0)=0$ and
$\deg C\ge2$, suppose that $Q$ admits a rational Jacobian mate. Which
leading coefficients can occur if the shear is real?

Write $n=\deg\beta\ge1$, $d=2n+1$, $K=U-r\beta^2$, and let $u_d,k_d,b_n$
be the leading coefficients of $U,K,\beta$. The [source reduction](../sparse-shear/result.md)
gives $U(0)=1$, $U'(0)=-3$ and

$$
3(K^2-K-r)=2U(U+rU'-1),\qquad (3k_d/u_d)^2=12(n+1). \tag{1}
$$

The coefficients of $U$ belong to the field generated over $\mathbb Q$
by the coefficients of $\beta$. Indeed, after substituting $K=U-r\beta^2$,
the coefficient of $u_j$ in the degree-$j$ equation with all earlier
coefficients known is $1-2j$ for $j\ge1$.

**Theorem.** For a real shear the sign in (1) is always positive. If the
shear coefficients lie in a totally real number field, $n=3m^2-1$ for
some positive integer $m$. A number field is totally real if every
embedding into $\mathbb C$ has real image.

For real $s>0$ put $Y(s)=U(-s)$ and $L(s)=K(-s)=Y(s)+s\beta(-s)^2$.
Then $Y(0)=1$, $Y'(0)=3$. Whenever $Y\ge1$, we have $L\ge Y$, and (1)
gives

$$
\begin{aligned}
2sY Y'&=3(L^2-L+s)-2Y(Y-1),\\
       &\ge Y(Y-1)+3s>0. \tag{2}
\end{aligned}
$$

Thus $Y>1$ and $Y'>0$ on the entire positive axis. A first return to
one would have nonpositive derivative there. Since $d$ is odd, $Y>0$ for
large $s$ forces $u_d<0$. Consequently

$$
\sigma=3k_d/u_d=3(1-b_n^2/u_d)>3. \tag{3}
$$

In a totally real coefficient field (2) applies after every embedding,
so every conjugate of $\sigma$ is positive. Both embeddings of a real
quadratic subfield extend to the coefficient field. Thus $\sigma^2=12(n+1)$
forces $\sigma$ to be rational. Since $3(n+1)$ is then an integer square,
$n+1=3m^2$.

For instance degree nine would require the two signs of $\sqrt{120}$
in a totally real field. Equation (3) excludes it, even with dense support
and algebraic coefficients. Degree eleven has $12(n+1)=144$, so this
argument leaves its positive sign possible.
