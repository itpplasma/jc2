# Simultaneous split-chart coefficient gluing for row 8c

24 September 2026. **AUTHOR-PROOF; fresh independent review required.**
This is a necessary source-global restriction on one literal polynomial
Keller pair. It is not a construction or exclusion of such a pair.

## Claim and exact carrier

Let $F=(P,Q):\mathbb A^2_{x,y}\to\mathbb A^2_{P,Q}$ be one hypothetical
polynomial pair with $J(P,Q)=1$, in its original unchanged source
coordinates and target outputs. Use its full finite normalizer
$\pi:Y\to\mathbb A^2_{P,Q}$, with the original source plane as its actual
open subset; retain every missing prime in $Y\setminus\mathbb A^2$.
Assume the reviewed split-first-free carrier in the exact common chart

$$
t=xy,\qquad B=x^3y^2=1+ts,\qquad
x=(1+ts)t^{-2},\quad y=t^3(1+ts)^{-1}
$$

has exact $P,Q$ pole orders $2,3$, and the $P$-leading coefficient is
$h(s)^2$, where $h=s(s-1)$. Assume also the complete same-output
projection hypothesis used by the reviewed root-to-prime application:
every active image component $W$ satisfies $n_P(W)\ge2$. The reviewed
full-J root-to-prime theorem then supplies two distinct actual missing
primes $M_0,M_1$, centered at $(t,s)=(0,0),(0,1)$. More precisely, the
reviewed application constructs them as the actual first-exceptional
divisors in the blowup charts $s-r=tw$; $w$ is the generic affine
coordinate on each $M_r$. Their invariants are

$$
\nu_{M_r}(t)=\nu_{M_r}(s-r)=1,\quad e(M_r)=3,\quad f(M_r)=1,
\quad (n_P,n_Q)(M_r)=(2,3).
$$

No assumption says these exhaust the boundary. On the common $E$-chart,
the same unchanged source polynomials have expansions

$$
P=t^{-2}h^2+t^{-1}C(s)+F(s)+tT(s)+O(t^2),\qquad
Q=\lambda t^{-3}h^3+t^{-2}D(s)+t^{-1}E(s)+G(s)+O(t),
\tag{1}
$$

with $\lambda\ne0$ and all displayed coefficient functions in
$\mathbb C[s]$. The coefficient-polynomial assertion follows directly
from the original plane: a monomial $x^iy^j$ becomes
$t^{-2i+3j}(1+ts)^{i-j}$, whose coefficient at any fixed $t$-order
is polynomial in $s$, also when $i-j<0$ by formal expansion. This uses
all of $P,Q\in\mathbb C[x,y]$, not finite-jet data.

**Conclusion.** There are $R,S,U\in\mathbb C[s]$ and constants
$\theta,\eta,\zeta\in\mathbb C$ such that

$$
C=hR,\quad D=h^2S,\quad E=hU,
$$
$$
S=\tfrac{3\lambda}{2}R+\theta,\qquad
U=\tfrac{3\lambda}{8}R^2+\theta R+\tfrac{3\lambda}{2}F+\eta,
\tag{2}
$$
$$
G=-\tfrac{\lambda}{16}R^3+\tfrac{3\lambda}{4}RF+
\tfrac{\eta}{2}R+\theta F+\tfrac{3\lambda}{2}hT+\zeta.
\tag{3}
$$

Consequently, if the two actual image cubics are distinct, their projective
intersection multiplicity at their common infinity point is exactly
$m=7$ or $m=9$. The first case occurs when
$\alpha+\tfrac34(\beta_0+\beta_1)\ne0$; the second when it is zero,
where $\alpha=\eta/\lambda$ and $\beta_r$ is defined below.

## Proof of the common coefficient identities

At $M_r$, write $s=r+tw$ and
$\sigma_r=h'(r)=2r-1\in\{-1,+1\}$. Then
$h(r+tw)=\sigma_rtw+O(t^2)$. Regularity of $P$ on both actual primes
forces $C(r)=0$, so $C=hR$. For Q, the coefficient of $t^{-2}$ first
forces $D(r)=0$. At order $t^{-1}$, regularity forces
$D'(r)w+E(r)=0$ in the residue field $\mathbb C(w)$. Since $w$ is
transcendental there, $D'(r)=E(r)=0$. Thus
$D=h^2S$ and $E=hU$. These are polynomial divisibilities since the two
roots of $h$ are distinct.

The exact form identity is
$$
dx\wedge dy=-\frac{t}{1+ts}\,dt\wedge ds,\qquad
P_tQ_s-P_sQ_t=-\frac{t}{1+ts}.
\tag{4}
$$
In particular the coefficients at $t^{-5},t^{-4},t^{-3}$ vanish.
Substitution of (1), with the just-proved divisibilities, gives those
coefficients respectively as
$$
h^4(-2S'+3\lambda R'),\quad
h^3(-2U'+2R'S-RS'+3\lambda F'),
\tag{5}
$$
$$
h^2(-2G'+R'U-RU'+2F'S+3\lambda(hT)').
\tag{6}
$$
Here prime is $d/ds$. These are polynomial identities. Since
$\mathbb C[s]$ is a domain, divide by the displayed powers of $h$.
Integrating the first equation gives the formula for $S$ in (2).
Substituting it into the second gives
$$
U'=\tfrac{3\lambda}{4}RR'+\theta R'+\tfrac{3\lambda}{2}F',
$$
which gives the formula for $U$ in (2). After that substitution,
$$
R'U-RU'+2F'S
=\bigl(-\tfrac{\lambda}{8}R^3+\tfrac{3\lambda}{2}RF+
\eta R+2\theta F\bigr)',
$$
and (6) integrates to (3). The full constant-J equation (4), rather
than a leading Jacobian term, is the source of all three coefficient
relations. Higher $t$-orders cannot enter (5)–(6).

## Common-frame images and contact

Restriction to the two first blowup divisors, followed by the same shift
$v=w+\sigma_rR(r)/2$, gives in the original target frame
$$
X=v^2+\beta_r,\qquad
Y=\lambda\sigma_rv^3+\theta v^2+\Delta_rv+\epsilon_r,
$$
where
$$
\beta_r=F(r)-\tfrac14R(r)^2,\quad
\delta_r:=\Delta_r/(\lambda\sigma_r)=\tfrac32\beta_r+\eta/\lambda,
\quad \epsilon_r=\theta\beta_r+\zeta.
\tag{7}
$$
Here $\gamma_r$ denotes the $v^2$ coefficient, $\Delta_r$ the $v$
coefficient, and $\epsilon_r$ the constant coefficient of $Y$.
For example the unshifted restriction is
$P=w^2+\sigma_rR(r)w+F(r)$ and
$Q=\lambda\sigma_rw^3+S(r)w^2+\sigma_rU(r)w+G(r)$;
(2)–(3) give every coefficient in (7), including the signs
$\sigma_0=-1,\sigma_1=+1$.

The two actual image equations are therefore
$$
g_r(X,Y)=(Y-\theta X-\zeta)^2-
\lambda^2(X-\beta_r)(X+\alpha+\tfrac12\beta_r)^2=0,
\quad \alpha=\eta/\lambda.
\tag{8}
$$
Their three shared-coefficient restrictions are explicitly
$$
\gamma_0=\gamma_1=\theta,\qquad
\delta_1-\delta_0=\tfrac32(\beta_1-\beta_0),\qquad
\epsilon_1-\epsilon_0=\theta(\beta_1-\beta_0).
\tag{9}
$$
These are source-global identities for the two actual expansions of one
pair; separate prime valuation ledgers do not compare these coefficients.

Put $d_\beta=\beta_1-\beta_0$ and $\Sigma_\beta=\beta_0+\beta_1$.
Expanding (8) gives the exact difference
$$
g_1-g_0=\lambda^2 d_\beta\left[
(\alpha+\tfrac34\Sigma_\beta)X+
\alpha^2+\alpha\Sigma_\beta+\tfrac14(\beta_0^2+\beta_0\beta_1+\beta_1^2)
\right].
\tag{10}
$$
If $d_\beta=0$, the equations coincide. If $d_\beta\ne0$, they are
distinct. When $A:=\alpha+\tfrac34\Sigma_\beta\ne0$, (10) cuts their affine
intersection at one $X$; since each equation is monic quadratic in $Y$,
that intersection scheme has length two. Both projective cubics are
smooth at their unique common infinity point $[0:1:0]$; Bezout then gives
infinity contact $9-2=7$. When $A=0$, the bracket's constant term in
(10) is $d_\beta^2/16$, so the cubics have no affine intersection and
Bezout gives contact $9$.

The local branch expansion checks the contact convention and sign.
Choose the branch with
$$
Y=\theta(X-\beta_r)+\epsilon_r+
\lambda(X-\beta_r+\delta_r)\sqrt{X-\beta_r},
$$
with $u=X^{-1/2}$ and the square root asymptotic to $X^{1/2}$. Then
$$
Y_r^+=\lambda u^{-3}+\theta u^{-2}+\lambda\alpha u^{-1}+\zeta
-\lambda\bigl(\tfrac38\beta_r^2+\tfrac12\alpha\beta_r\bigr)u+O(u^3).
\tag{11}
$$
The first four terms agree. The difference of the $u$-coefficients is
$-\tfrac{\lambda}{2}d_\beta A$. In chart
$\xi=X/Y,\upsilon=1/Y$ at $[0:1:0]$,
$\xi\sim u/\lambda,\upsilon\sim u^3/\lambda$. More precisely, if
$Y_1-Y_0=c u^k+O(u^{k+1})$ at equal $X=u^{-2}$, then at equal $u$ the
differences in $\xi$ and $\upsilon$ begin with
$-c\lambda^{-2}u^{k+4}$ and $-c\lambda^{-2}u^{k+6}$; reparametrizing to
equal $\xi$ changes the latter leading coefficient to
$2c\lambda^{-2}$, not to zero. Thus the graph contact is $k+6$.
Here $k=1$ when $A\ne0$, giving contact seven. The $A=0$ case has
already been settled exactly by (10), with contact nine.

## Consumer, limits, and first gap

The reviewed third-component joint-contact result at
research/coord-20260924/strategy-execution/row8c-third-component-geometry/result.md
branches on these same cubic coefficients. Relations (9) force its
common-$\gamma$ stratum and sharpen the two-cubic contact: for distinct
images, $m\in\{7,9\}$, with the endpoint $m=9$ exactly the affine-disjoint
case. The consequence is a joint target-contact restriction, not a
source-side bound for $g_i(p,q)$ on a third component. In particular it
does not provide the still-missing correspondence between actual source
divisors and $\Gamma_3$ divisors required by the row-8c intersection audit.

It also does not adapt G17. A complete explicit normalizer together with
all image equations could in principle recover the complete nonproper
set $S$ as the union of images of every missing prime, but the current
multichart/valuation packets give neither those equations nor an exhaustive
image list; the two cubics in (8) are not all of $S$. The joint link at
infinity of the fixed original fibres $P^{-1}(0)\cup Q^{-1}(0)$ requires
a common compactification/resolution of those source curves with marked
incidence. The first-free charts and normalizer prime valuations record no
such graph. Thus neither exact G17 input follows from this gluing theorem
or the current full-normalizer ledgers.

The two contact cases are algebraically attainable as target-curve data:
$(\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1)$ gives
$m=7$, while $(1,0,0,-3/4,0,1)$ gives $m=9$. These are curve controls
only, not polynomial Keller sources; hence (9) alone does not remove the
affine-disjoint endpoint. No all-prime exhaustion, $\Gamma_3$ divisor
correspondence, G17 adapter, source construction, or contradiction is
claimed. The result remains **OPEN** as a source restriction until a new
consumer uses (9) or an actual source is built.

## Frontier record

- **Mode/result:** DISCOVER; proved three simultaneous coefficient
  identities and exact $m=7/9$ contact split under the stated carrier.
- **Closest controls:** separate all-prime root/CAP/signed ledgers; the
  reviewed same-normalizer local control lacks original-plane polynomiality
  and the common split chart; the negative-$xy$ full-J control is rational
  on the torus. None has the coefficient tower (1) for one original pair.
- **First remaining gap:** turn this target-contact information into a
  source-side constraint, or compute the two actual G17 inputs from one
  original source. Current chart data provide neither bridge.
- **Next test:** independently audit (5)–(11), then test whether a
  source-to-$\Gamma_3$ divisor formula can consume (10), including the
  $m=9$ case.
- **Non-claims:** finite jets, arbitrary Laurent termination, isolated
  local models, the two cubic curves alone, and signed scalar budgets do
  not establish an actual Keller source or polynomiality on the complete
  source plane.
