# Degree-eight quadratic shears in Wright's ring have no rational mate

Let $Q=r(v+\beta(r))^2+C(r)$ in the birational coordinates $r,v$ of Wright's
ring, with $\beta,C\in\mathbb C[r]$, $\beta(0)=0$ and $\deg C\ge2$. Can $Q$
have a rational mate, a function $T\in\mathbb C(x,y)$ with
$Q_xT_y-Q_yT_x=1$ in the original plane coordinates?

**Theorem.** No rational mate exists when $\deg\beta=8$, for any support
or complex coefficients. Together with the [lower-degree exclusions](../higher-n/notes.md)
this settles every shear of degree at most eight.

## Coefficients from the highest power

The [original-source reduction](../sparse-shear/result.md) gives
$U(0)=K(0)=1$, $K=U-r\beta^2$, and, with $n=\deg\beta$, $d=2n+1$,

$$
\deg U=d,\qquad 3(K^2-K-r)=(2+r\partial_r)U^2-2U. \tag{1}
$$

Let $u_d,b_n$ be the leading coefficients of $U,\beta$, put $A=1/u_d$,
and introduce the reversed polynomials in $z$,

$$
P=A z^d U(1/z),\quad D=A z^d K(1/z),\quad B=z^n\beta(1/z)/b_n
=1+\sum_{i=1}^{n-1}x_i z^i. \tag{2}
$$

Write $\sigma=3D(0)$. The top equation gives $\sigma^2=6(d+1)$.
Define $E=(1-\sigma/3)B^2$. Then $D=P-E$, since
$A b_n^2=1-\sigma/3$. The coefficients $p_j,q_j,e_j$ of $P,D,E$ satisfy
$p_0=1$, $q_0=\sigma/3$, and $p_d=q_d=A$. Equation (1) reads

$$
3D^2-(2d+2-z\partial_z)P^2+A z^d(2P-3D)-3A^2 z^{2d-1}=0. \tag{3}
$$

For $1\le j\le d$ put $N_j=2d+2-j$ and
$H_j=\sum_{i=1}^{j-1}(3q_iq_{j-i}-N_jp_ip_{j-i})$. Comparing coefficients
in (3) eliminates every coefficient of $P$, including $A$:

$$
\begin{aligned}
p_j&=(H_j-2\sigma e_j)/(2(N_j-\sigma)) &&(1\le j<d),\\
A=p_d&=H_d/(2d+2-\sigma),\qquad q_j=p_j-e_j. &&
\end{aligned} \tag{4}
$$

The second denominator accounts for the term $A z^d(2P-3D)$ at $j=d$.
For $d<j<2d-1$ the remaining necessary equations are

$$
F_j=[z^j](3D^2-N_jP^2)+A(2p_{j-d}-3q_{j-d})=0. \tag{5}
$$

Giving $x_i$ weight $i$ makes $e_j,p_j,q_j$ homogeneous of weight $j$
and $F_j$ homogeneous of weight $j$. If all $x_i$ vanish, (4) gives
$A=0$, contrary to its definition. Thus every solution gives a nonzero
common zero of (5). Discarding the coefficient at $2d-1$ is valid for
this implication.

## Exact calculation and characteristic-zero lift

For $d=17$ reduce the coefficients of (4)–(5) modulo 59 by sending
$\sigma$ to 7. Indeed $7^2=108\pmod{59}$. The denominators are
$2(29-j)$ for $1\le j\le16$ and $29$ for $j=17$, all units. Every nonzero
point of weighted affine space over an algebraically closed field can be
scaled so its first nonzero coordinate is one. These seven substitutions
exhaust the common zeros away from the origin.

| First nonzero index $m$ | Free variables after $x_1=\cdots=x_{m-1}=0$, $x_m=1$ | Reduced basis of $F_{18},\ldots,F_{32}$ over $\mathbb F_{59}$ |
|---|---:|---|
| 1 | 6 | $1$ |
| 2 | 5 | $1$ |
| 3 | 4 | $1$ |
| 4 | 3 | $1$ |
| 5 | 2 | $1$ |
| 6 | 1 | $1$ |
| 7 | 0 | nonzero constant |

The [replay](check.py) uses exact finite-field arithmetic and deterministic
linear algebra in msolve. Thus (5) has only its trivial zero over the
algebraic closure of the residue field.

To lift, a complex solution would give an algebraic point of the same
coefficient equations with $A\ne0$, by the Nullstellensatz. The two choices
of $\sigma$ are conjugate over $\mathbb Q$. Choose a place above 59 at which
$\sigma$ reduces to 7, allowing a conjugation, and extend its valuation $w$
to the field of the point. Set
$t=\min_{x_i\ne0} w(x_i)/i$. In a finite extension choose $c$ with
$w(c)=-t$. All $c^i x_i$ are integral and at least one is a unit.
Homogeneity preserves (5) under this scaling. Reduction gives a nonzero
common zero in residue characteristic 59, contradicting the table. This
excludes every complex solution of (1) with the required square.

The first unresolved shear degree in this quadratic family is nine.
The recursion (4) works in every degree in characteristic zero, but the
residue-field calculation above certifies degree eight only. Other outputs
in Wright's ring and the full plane Jacobian conjecture remain open.
