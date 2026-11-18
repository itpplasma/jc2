# A degree-eight trinomial exclusion and the middle coefficient equations

Let $r,v$ be the birational coordinates in which the original plane area
form is $(rv^4+v^2-1)\,dr\wedge dv$. For polynomials $\beta,C\in\mathbb C[r]$
with $\beta(0)=0$ and $\deg C\ge2$, consider the output
$Q=r(v+\beta)^2+C$. A rational mate is a rational function $T$ of the
original plane coordinates $x,y$ with $Q_xT_y-Q_yT_x=1$. The question
is whether the necessary slope $U'(0)=-3$ can occur in a polynomial
solution of the following coefficient equation. Put $n=\deg\beta\ge1$,
$d=2n+1$, $g=r\beta^2$, $K=U-g$, and $\theta=r\,d/dr$. The
[rational-mate reduction](../sparse-shear/result.md) gives

$$
U(0)=1,\quad \deg U=d,\qquad
R=3(K^2-K-r)-(2+\theta)U^2+2U=0. \tag{1}
$$

**Results.** No rational mate exists for $\beta=ar^8+br^7+cr$ with
$abc\ne0$ complex, for any such $C$. For all sufficiently large $n$ divisible
by seven, (1) can hold in every coefficient above degree $d$ and in every
degree below $n/7$, with $U'(0)=-3$, yet fail at degree $n/7$.
Both statements retain the square $g=r\beta^2$.

## The trinomial

Take $\beta=ar^n+br^{n-1}+cr$ for $n\ge4$. Write $u_k=[r^k]U$,
$\lambda=b/a$, $z=c/(a\lambda^{n-1})$, and $\sigma=3[r^d]K/u_d$.
The top equation is $\sigma^2=6(d+1)$. Normalize the reversed coefficients
by $p_j=u_{d-j}/(u_d\lambda^j)$. The analogous coefficients $e_j$ of $g$
are defined using a formal variable $X$ by

$$
e_j=[X^j](1-\sigma/3)(1+X+zX^{n-1})^2,\qquad q_j=p_j-e_j. \tag{2}
$$

Set $p_0=1$, $q_0=\sigma/3$ and $N_j=2d+2-j$. Comparing coefficients
at degree $2d-j$ in (1) determines $p_1,\ldots,p_{d-1}$:

$$
2(N_j-\sigma)p_j
=\sum_{i=1}^{j-1}(3q_iq_{j-i}-N_jp_ip_{j-i})-2\sigma e_j . \tag{3}
$$

The denominator is nonzero since $N_j\ge d+3>\sqrt{6(d+1)}$.
Induction gives $\deg_z p_j\le\lfloor j/(n-1)\rfloor$. In particular
every $p_j$ used here is at most quadratic in $z$.

At zero the first equations give $u_1=u_2=-3$. Put $A=p_{d-1}$,
$B=p_{d-2}$, $D=p_{d-3}$, $F=p_{d-4}$, $E=e_{d-3}$ and
$h=[r^3]g=c^2$. Since $A,B\ne0$, their ratio fixes $\lambda=B/A$.
The coefficients of degrees three and four in (1) give

$$
5u_3+3h+36=0,\qquad 18u_3-7u_4+18h-27=0. \tag{4}
$$

Substitute $u_3=-3AD/B^2$, $h=-3AE/B^2$ and $u_4=-3A^2F/B^3$.
The resulting necessary equations, after eliminating $D$ from the second, are

$$
f=A(5D+3E)-12B^2=0,\qquad
k=35A^2F-36AEB-261B^3=0. \tag{5}
$$

At $n=8$, $d=17$ and $\sigma^2=108$. Reduce (2)–(5) in the field of
59 elements by sending $\sigma$ to $7$. The divisors in (3) are
$2(29-j)$ for $1\le j\le16$, all units. In descending powers of $z$ the
two coefficient lists and their resultant are

$$
\begin{aligned}
f&=(26,19,21,6,-24),\\
k&=(-28,-26,-15,-8,1,-14,28),\\
\operatorname{Res}_z(f,k)&=21\pmod {59}.
\end{aligned} \tag{6}
$$

The degree bounds four and six are attained in (6). The Sylvester
determinant is therefore nonzero over $\mathbb Q(\sqrt{108})$. Its
conjugate is also nonzero, covering the other leading sign. Thus (5)
has no common complex root. This tests arbitrary coefficients of the
trinomial. It uses no reduction of an unknown complex $z$.
[Exact determinant](check.py)

## The two ends in unbounded degree

For all sufficiently large integers $N$, put $n=7N$, $d=14N+1$.
We construct complex polynomials satisfying (1) in degrees below $N$ and
above $d$, with nonzero coefficient at $N$. Take

$$
\beta=r^{7N}+r^{3N}+r+\sum_{k=1}^{N} b_k r^{N+k-1}. \tag{7}
$$

Choose $\sigma=\sqrt{6(d+1)}$ and $u_d=(1-\sigma/3)^{-1}$. Use (3)
with $\lambda=1$ and the reversed coefficients of (7) in place of the
trinomial in (2). This determines every positive coefficient of $U$ and
annuls every coefficient of $R$ above $d$. Set $U(0)=1$.

To control $u_1,\ldots,u_N$, give each lower coefficient of $\beta$ the
weight equal to its offset from $7N$. These weights are $4N$, $7N-1$
and $6N-k+1$ for $b_k$. Equation (3) makes $p_j$ homogeneous of weight
$j$ in the marked lower coefficients. At weight $d-k$, $1\le k\le N$,
one variable weight leaves $8N+i-k$. Of the sums using only $4N,7N-1$,
only $8N$ is in that range. Two variable weights leave between $N+1$
and $4N-2$, below the smallest positive weight. Three exceed $d$.
The only variable term is therefore $b_k$ times the square of the
coefficient at offset $4N$. Thus $u_k/u_d$ is a constant plus $M_{N,k}b_k$.

To determine that multiplier, mark the two offsets $4N$ and $6N-k+1$ by
formal variables $S,T$ and drop all other lower terms. In this paragraph
$P$ denotes the normalized reversed series with constant one. A monomial
$S^iT^h$ has offset $j=4Ni+(6N-k+1)h$. Equation (3) before isolating
its linear term reads

$$
(2d+2-j)[S^iT^h]P^2
=3[S^iT^h]\big(P-(1-\sigma/3)(1+S+T)^2\big)^2. \tag{8}
$$

Use only $0\le i\le2$, $0\le h\le1$. Along any sequence for which
$(k-1)/N\to t\in[0,1]$ the coefficients of $P$ in this rectangle stay
bounded: the denominator in (3) grows linearly in $N$ and the known
coefficients of the reversed $K$ are $O(\sqrt N)$ by induction on $i+h$.
Divide (8) by $2d+2=28N+4$. Terms containing $P$ on the right then
vanish in the limit. Since $3(1-\sigma/3)^2/(2d+2)\to1$, the limiting
coefficients $H_{ih}$ of $P^2$ are

$$
H_{ih}=\frac{28}{28-4i-(6-t)h}\,[S^iT^h](1+S+T)^4. \tag{9}
$$

Taking the square root with constant one recovers the coefficients
of $P$ successively from those of $P^2$. In particular

$$
\lim M_{N,k}=[S^2T]\sqrt{H}=
\frac{28(6-t)(t+158)}{15(t+14)(t+18)(t+22)}>0. \tag{10}
$$

If some multiplier vanished for arbitrarily large $N$, compactness of
$[0,1]$ would give a subsequence contradicting (10). Thus all $N$
multipliers are nonzero simultaneously for sufficiently large $N$.

At low degrees (7) gives $g=r^3$ through degree $N$. Starting
at $U(0)=1$, the coefficient $[r^k]R$ contains $(1-2k)u_k$ and terms
already determined by $u_1,\ldots,u_{k-1}$ and $g$. Thus there is a unique
choice of low coefficients making $[r^k]R=0$ for $k=1,\ldots,N$.
Use (10) to prescribe these values for $1\le k<N$ and to increase
the value for $k=N$ by one. The resulting coefficient there is
$1-2N\ne0$. At $k=1,2$ the constant parts of the two prescriptions
vanish by the offset count, so $u_1=u_2=-3$ forces $b_1,b_2\ne0$.
The previous necessary support condition is met: the offsets $4N,6N,6N-1$
generate $14N$ and $14N-1$, precisely the required two integers when
$\operatorname{ord}_0\beta=1$. [Support condition](../sparse-shear/result.md)

## Remaining implication

For the quadratic output family, (6) removes the support $\{1,7,8\}$
that passed the earlier support and degree restrictions. General
degree-eight shears remain open. The construction (7)–(10) refutes a
uniform test using all equations above $d$ and the first $n/7-1$ positive degrees at zero:
the exact square and the imposed slope survive every such test.
Excluding the slope for full polynomial solutions still requires other
information, for example from coefficients between the two ranges.
