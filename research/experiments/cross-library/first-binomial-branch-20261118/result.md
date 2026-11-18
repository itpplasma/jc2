# Ramification and the first binomial at a pole of the distinguished coordinate

Let $F=(P,Q)$ be a polynomial map of the complex affine plane with nonzero constant Jacobian $\kappa$ and generic number of sheets $\mu>1$. Use a source frame minimizing $\deg P+\deg Q$. Take $X$ to be the distinguished linear coordinate whose poles on the full projective normalization are all on missing curves over the affine target, and $Y$ an affine-linear complement. Absorb the constant determinant of this coordinate change in $\kappa$. [Distinguished coordinate, equations (1)–(5)](../forced-ramified-direction-20261117/result.md)

Fix an integer $q\ge2$ and $c\in\mathbb C^*$. Assume that in weights $(1,-q)$ the highest parts of $P,Q$ are nonzero constant multiples of $h^b,h^s$ with positive integers $b,s$, where

$$
z=X^qY-c,\qquad h=Xz,\qquad t=1/X. \tag{1}
$$

**Claim.** If $\mu\le 2q+2$, both complete outputs belong to

$$
\mathbb C[Y,XY,\ldots,X^qY,h].
\tag{2}
$$

The cluster $X\to\infty,\ z\to0$ on a general inverse image of a target line then comes from exactly one missing prime. In the birational chart $t,h$, the divisor $t=0$ is this prime, $X$ has pole order one, and the transverse ramification index is $q$. For $q=2,\ c=1$, at five or six sheets this forces the pair into Wright's ring and excludes index three throughout this cluster. The hypothesis on the two highest parts is additional to the existence of a ramified missing curve.

## The branches over a general target line

Write $G=\alpha P+\beta Q-\gamma$ for a general target line pulled back to the source, and $N=\max(b,s)$. On substituting $X=t^{-1},\,Y=t^q(c+z)$, each original monomial of weight $d$ becomes $t^{-d}$ times a polynomial in $z$. Consequently

$$
t^N G(t,z)=\lambda z^N+\sum_{j\ge1}t^j g_j(z),\qquad \lambda\ne0. \tag{3}
$$

Exactly $N$ roots in the field of convergent Puiseux series, with multiplicity, tend to $z=0$. This is Weierstrass preparation at $(0,0)$. Put $w=z/t=h$. The term $\lambda w^N$ now has order zero in $t$. In $G(t,tw)$, the coefficient of $t^{-k}$ for $k>0$ has degree at most $N-k-1$ in $w$, by (3).

If either output has a pole at generic $t=0$ in this chart, a general combination has a pole of order $k>0$. Multiplying by $t^k$ gives a nonzero reduction of degree at most $N-k-1$. The number of bounded $w$-roots is at most that degree, by preparation at each finite root of the reduction. Thus at least one of the $N$ roots has $z\to0$ and $w\to\infty$.

This branch determines an actual affine missing curve $E$. Indeed a general target line avoids boundary crossings, singularities, branch values on each boundary curve and intersections with other components of the divisors of $X,z$. Distinct boundary images intersect in finitely many points. At each boundary intersection the inverse image of the line is transverse because the derivative along the boundary curve is nonzero. This computes orders on the branch by orders on the boundary divisor. Finiteness of the projective normalization accounts for every end, and $X$ has no pole over target infinity. Write $v_E$ for normalized order along $E$. Then

$$
M=-v_E(X),\qquad r=v_E(z),\qquad 0<r<M. \tag{4}
$$

## The cost of a branch with unbounded $w$

At a general smooth point of $E$ take local analytic coordinates $\tau,u$ with $t=\tau^M$ and $u$ a parameter along $E$. This uses an analytic root of a unit. Expand $z=\sum_{j\ge r}a_j(u)\tau^j$. Write $K$ for the first index with $a_K$ nonconstant. The transverse ramification index $e$ determines it. Indeed $dX\wedge dz=X^q dX\wedge dY$, and a finite map in characteristic zero pulls the target area form back with order $e-1$ at a general point of $E$. Hence

$$
K-M-1=e-1-qM,\qquad K=e-(q-1)M. \tag{5}
$$

Let $z_i(t)$ be the $N$ roots from (3). Weierstrass preparation factors $t^NG$ as their monic product times a unit at $(0,0)$. Along $E$, $G$ has order zero since its target line does not contain the image of $E$. On a transverse arc through a general $u=u_0$, the sum of the contact orders of $z(\tau,u_0)$ with the $z_i(\tau^M)$ is therefore $MN$. Each contact is at most $K$, since $a_K(u_0)$ avoids the finitely many fixed coefficients of the roots. If $K=r$, the sum is at most $rN<MN$. Thus $a_r$ is a nonzero constant. Put $m=M/\gcd(M,r)\ge2$. At most $N/m$ of the roots have initial term $a_r t^{r/M}$. Continuation around $t=0$ permutes the roots and takes this coefficient through $m$ distinct values with equal counts. All other contacts are at most $r$. Consequently

$$
MN\le (N/m)K+(N-N/m)r,\qquad
e\ge qM+(m-1)(M-r)\ge 2q+1. \tag{6}
$$

Every affine missing curve satisfies $e\le\mu-2$ here. Orevkov's boundary degree identity gives $\sum_E e_E\le\mu-1$. If $e=\mu-1$, there is just one missing curve. Its normalization is an affine line, and its finite map onto its image cannot take two distinct points of that normalization to the same target point. Indeed the missing curve is unibranch, and each of the two corresponding local degrees is at least $e$, while $2e>\mu$ since $\mu\ge5$. The finite injective parametrization makes the entire nonproper locus homeomorphic to the complex line. Chau's Theorem 1.1 then forces bijectivity. Thus (6) requires $\mu\ge2q+3$. [Orevkov, Lemma 4.2](https://www.mathnet.ru/eng/im1571) · [Normalization and local degrees](../../source-first/one-pole-boundary-cost-20261022/result.md) · [Chau, Theorem 1.1](https://math.ac.vn/uploads/files/9901109.pdf)

## The affine chart at low sheet number

Both outputs are now polynomials in $t,w$, since they were Laurent polynomials with possible denominators only powers of $t$. Their restrictions at $t=0$ have degrees $b,s$ in $w$ by (3) applied separately. In these coordinates

$$
X=t^{-1},\qquad Y=c t^q+t^{q+1}w,\qquad J_{t,w}(P,Q)=-\kappa t^{q-1}. \tag{7}
$$

The residue of $P$ is nonconstant. The $t$-adic valuation therefore gives a height-one prime in the actual finite normalization over the affine target, with $e=q$ by the volume identity. For a general line, the degree-$N$ reduction in $w$ has $N$ simple roots (vary $\gamma$). All $N$ branches of (3) meet this one divisor transversely. For the ring assertion reduce every monomial using $X^{q+1}Y=w+cX$ until it is $X^iY^jw^k$ with either $j=0$ or $i\le q$. Terms with $j>0$ belong to (2) and are regular at $t=0$. The remaining polynomial in $X,w$ is regular there only when it is independent of $X$. This proves (2).

## Exact comparisons

Set $c=1$. The contact bound (6) is sharp for polynomial pairs with the same leading forms and a Jacobian that is a unit along the generic missing curve. Take $H=h^2-X,\ T=Yz$, and outputs $H,H^2+T$. The source field is $\mathbb C(H,h)$, since $X=h^2-H$ and $Y=(X+h)/X^{q+1}$. Then

$$
T=\frac{h(h^2-H+h)}{(h^2-H)^{q+2}}. \tag{8}
$$

At $h=\infty$ over $\mathbb C(H)$, the target coordinate $T$ has zero order $2q+1$. This is an actual prime above $T=0$, with $M=2,r=1,e=2q+1$. Its source area form has order $2q$, since $dX\wedge dY=X^{-q-1}dX\wedge dh$ and $dX\wedge dh=-dH\wedge dh$. The Jacobian is therefore a unit at this prime. On $Y=0$, however, $J(H,T)=1-2X$.

At five sheets the canonical chart itself is also compatible with global polynomial outputs. For $q=2,\ c=1$, put $B=Y+XY^2,\ P=h^2+B,\ Q=P^2+h$. The target field equals $\mathbb C(h,B)$. With $h$ fixed, $B=(X+h)/X^3+(X+h)^2/X^5$ has degree five in $X$ as a rational map. At $X=\infty$ it has zero order two, as (7) predicts. On $Y=0$, $J(P,Q)=1$, whereas on $X=1$ it equals $1-Y-5Y^2$. Both comparisons use the full source polynomial ring. Neither comparison has constant Jacobian.

Earlier prime-wise bounds permitted the smallest resonant row with $M=1,a=2,e=3$. It is excluded at five and six sheets under (1). The index-two case survives, as do leading forms other than (1). The existence of a Keller pair with both outputs in Wright's ring remains open. [Earlier profile](../../source-first/surviving-profile-census-20261021/result.md) · [Wright's ring and the known degree exclusions](../../source-first/series-a-normalizer-20261111/result.md)
