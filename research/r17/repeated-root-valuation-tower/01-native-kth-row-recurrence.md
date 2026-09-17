# Exact all-k row recurrence and resonance arithmetic

Status: `PROVED-HERE` for the identities derived below. The R17 RNS top-edge setup and the already-established first two rows are imported only as `AUTHOR-PROOF` pending independent promotion.

## 1. Native coefficient rows

Write

\[
P=\sum_{i\ge 0}x^{N-i}p_i(y),\qquad
Q=\sum_{j\ge 0}x^{M-j}q_j(y),
\]

with

\[
N=ru,\qquad M=su,
\]

and finite original support. Direct differentiation gives the coefficient of
`x^(N+M-k-1)` in `J(P,Q)` as

\[
E_k=\sum_{i+j=k}\bigl((N-i)p_iq_j'-(M-j)p_i'q_j\bigr). \tag{1}
\]

This identity is `PROVED-HERE`: it is just the Cauchy product of `P_x Q_y-P_y Q_x`; no division or genericity is used.

For a Keller pair `J(P,Q)=kappa`, putting

\[
K=N+M-1,
\]

one has

\[
E_k=0\quad(0\le k<K),\qquad E_K=\kappa, \tag{2}
\]

and all lower original rows vanish.

The RNS edge theorem (`AUTHOR-PROOF`) supplies

\[
p_0=a^r,\qquad q_0=\beta a^s. \tag{3}
\]

## 2. First common-power residual: an exact inhomogeneous all-k formula

In the formal Laurent field `C(y)((x^-1))`, define

\[
R=Q-\beta P^{s/r}=\sum_{k\ge1}x^{M-k}R_k(y). \tag{4}
\]

Since `J(P,P^(s/r))=0`, one has `J(P,R)=J(P,Q)`. Substituting (4) into the native Jacobian rows yields, for every `1<=k<K`,

\[
\boxed{
 r a^{r-1}\bigl(uaR_k'-(M-k)a'R_k\bigr)
 +\sum_{i=1}^{k-1}
 \bigl((N-i)p_iR_{k-i}'-(M-k+i)p_i'R_{k-i}\bigr)=0.
} \tag{5}
\]

This is `PROVED-HERE`. It is the exact native triangular recurrence before further correction. At `k=1` it is precisely the first residual equation. At `k=2` the extra `p_1 R_1` term is the off-shell term seen by the current RNS checker.

Thus the desired recurrence does exist, but the clean homogeneous pattern requires the full formal rectification below; the source term in (5) is not to be silently discarded.

## 3. Exact formal rectification of P

Put

\[
H=\frac{P}{a^r x^N}
 =1+\sum_{i\ge1}\frac{p_i}{a^r}x^{-i},\qquad
\xi=xH^{1/N}. \tag{6}
\]

This is only a formal Laurent change over `C(y)`; it is **not** claimed to be a polynomial source automorphism. It satisfies identically

\[
P=a^r\xi^N. \tag{7}
\]

Re-expand the actual polynomial Q in this coordinate:

\[
Q=\beta a^s\xi^M+\sum_{k\ge1}T_k(y)\xi^{M-k}. \tag{8}
\]

The `T_k` are in `C(y)` in general. They need not be polynomials.

The first two corrected residuals are

\[
T_1=R_1, \tag{9}
\]

\[
T_2=R_2-\frac{M-1}{N}a^{-r}p_1R_1, \tag{10}
\]

which is exactly the RNS second corrected residual because `(M-1)/N=(su-1)/(ru)`. This supplies an independent derivation of the correction rather than guessing it from row 2.

Because `y` is unchanged,

\[
J_{x,y}(P,Q)=\xi_x J_{\xi,y}(P,Q). \tag{11}
\]

Direct differentiation of (7)-(8) gives

\[
J_{\xi,y}(P,Q)
=r a^{r-1}\sum_{k\ge1}
\bigl(uaT_k'-(M-k)a'T_k\bigr)\xi^{N+M-k-1}. \tag{12}
\]

On the other hand the Keller equation gives

\[
J_{\xi,y}(P,Q)=\frac{\kappa}{\xi_x}. \tag{13}
\]

From (6),

\[
\xi=x+c_0(y)+c_1(y)x^{-1}+\cdots,
\]

so

\[
\xi_x=1+O(x^{-2})=1+O(\xi^{-2}). \tag{14}
\]

Therefore the right side of (13) has no positive powers of `xi`, and its constant coefficient is exactly `kappa`.

Comparing coefficients in (12)-(13) proves the all-k theorem

\[
\boxed{uaT_k'-(M-k)a'T_k=0,
\qquad 1\le k<K=N+M-1.} \tag{15}
\]

This is `PROVED-HERE`. In the fully corrected coordinate the forcing term is exactly zero. Equation (5) is its native-coordinate pullback.

## 4. Exact homogeneous resonance kernel

Fix `1<=k<K`. If `T_k != 0`, equation (15) gives

\[
\frac{T_k'}{T_k}=\frac{M-k}{u}\frac{a'}a,
\]

hence

\[
T_k^u=C a^{M-k}. \tag{16}
\]

Let

\[
g_k=\gcd(u,k)=\gcd(u,M-k),\qquad
 e_k=\frac{u}{g_k},\qquad
 h_k=\frac{M-k}{g_k}. \tag{17}
\]

Because `gcd(e_k,h_k)=1`, a nonzero **global rational** solution exists iff every root multiplicity of the monic polynomial `a` is divisible by `e_k`, equivalently iff

\[
a=t^{e_k}
\]

for a monic polynomial `t`. In that case

\[
\boxed{T_k=c_k t^{h_k}.} \tag{18}
\]

This proves the conjectured gcd arithmetic with

\[
\boxed{g_k=\gcd(u,k)}.
\]

No formula was assumed.

Locally at a root `alpha`, let

\[
m=\operatorname{ord}_\alpha(a).
\]

A nonzero local rational homogeneous channel has

\[
\boxed{\operatorname{ord}_\alpha(T_k)=\frac{m(M-k)}u.} \tag{19}
\]

Thus its Laurent valuation is integral iff

\[
u\mid mk. \tag{20}
\]

Writing `delta=gcd(u,m)`, the allowed resonance levels are precisely multiples of

\[
\frac{u}{\delta}. \tag{21}
\]

Equations (19)-(21) are `PROVED-HERE`. They classify the local repeated-root resonance arithmetic completely, but by themselves do not constrain the native `p_j` enough to invoke U2 BP.

## 5. The constant Jacobian row is different and stronger

At

\[
k=K=N+M-1,
\]

the power of `xi` in (12) is zero, so coefficient comparison gives

\[
r a^{r-1}\bigl(uaT_K'+(N-1)a'T_K\bigr)=\kappa. \tag{22}
\]

Set

\[
W=a^rT_K,\qquad c=\kappa/r. \tag{23}
\]

Then (22) is exactly

\[
\boxed{uaW'-a'W=ca.} \tag{24}
\]

This equation is the first place where the nonzero constant Jacobian enters the rectified tower. It will be the main repeated-root consumer in the local valuation note.

## 6. Scope

- `PROVED-HERE`: (1), (5), the formal rectification (6)-(15), the gcd resonance theorem (16)-(21), and constant-row equation (22)-(24).
- `AUTHOR-PROOF`: the RNS common edge (3), used as input.
- `OPEN`: convert the rational corrected tower into sufficiently strong divisibility of the **native polynomial** rows `p_j,q_j`, or obtain a contradiction by coupling the constant row with the finite original support / second edge.

The terminal verdict is not changed by this note.