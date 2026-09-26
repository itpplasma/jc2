# All-degree polar bound for the GI1–GI7 repaired row-8c tail

**Worker result:** theorem-sized exact packet for one fixed base polynomial; no authority-file update, stage, commit, or push. Frozen source checkout: `4e601b78827b83f23b7fc3112a83a352ccf6854a` (main at packet freeze). Independent review remains outstanding.

## Claim

Let

```text
B=x^3 y^2,  W=x^2 y,
S=x(1-B)+W^3(B-1)^2,
K=29/729,  L=15883/839808,
M=-69853933/2754990144,
A=S^2-y + (3/2)x^4 y(B-1)^4
       + K x^3 y(B-1)^2 - L x(B-1)^2 + M x^5 y^3(B-1).
```

For every $H\in y^2\mathbb C[y]$, $P_H=A+H(y)$ has an affine critical point. Hence no polynomial $Q$ can satisfy $J(P_H,Q)\in\mathbb C^*$. This covers every degree of the invisible tail while fixing all displayed $k\le -1$ Laurent layers and taking the $k=0$ layer to be zero.

The constants and terms are the corrected $m=2,c=1,\ell=0,r=6$ carrier: $h=-(B+3)/2$, $j=1$, and the triangular GI4–GI7 constants $K,L,M$. The tail $H(y)$ begins at original $t$-order $k\ge6$, so it does not change those layers.

## Component and projective boundary census

Put $C=V(A_x)\subset\mathbb A^2$. Exact absolute factorization in Singular (`absolute-factor.sing`, `absolute-factor.out`) returns one nonconstant absolute factor, with multiplicity one. Thus $C$ has one irreducible component over $\mathbb C$; it is not a vertical-line component.

The degree is 37 and the top homogeneous form is

\[
(A_x)_{37}=24X^{23}Y^{14}.
\]
Therefore the projective closure meets the line at infinity only at ([1:0:0]) and ([0:1:0]), with total intersection multiplicities 14 and 23. The two local Newton–Puiseux charts below account for all 37 normalization branches counted with their ramification indices. The exact substitution checker is `newton_puiseux_oracle.py`; `projective_oracle.sage.py` independently reconstructs $A,A_x,A_y$, resolves both repeated $a=\pm1$ branches and the marked $M$-place in a second chart, and verifies the projective faces and divisor-degree counts in Sage.

At $[1:0:0]$, take $z=1/x$ and
\[
F(z,y)=z^{23}A_x(1/z,y),\qquad F(0,y)=24y^{14}.
\]
Thus every place there has finite $y$-limit $0$. The first Newton face, with $z=t^2$ and $y=t^3V$, is
\[
12V^6(V-1)^3(V+1)^3(2V^2-1)=0.
\]
The roots $V=\pm1/\sqrt2$ are simple and conjugate under $t\mapsto-t$, giving one normalized place with ramification index 2 and
\[
\operatorname{ord}(A_y)=-9.
\]

The conjugate repeated roots $V=\pm1$ split into three normalized places total. For $V=1+ct+\cdots$, the next face is $12c(2c-1)(4c-1)$. Its two nonzero simple roots give the following places; the $V=-1$ expansions are their $t\mapsto-t$ conjugates:

| Representative Puiseux expansion | First coefficient of (A_y) | \(\operatorname{ord}(A_y)\) |
|---|---:|---:|
| $V=1+\frac12t-\frac{13967}{5832}t^2+\frac{18565530371}{1377495072}t^3+\cdots$ | $-2245/4374$ | $-4$ |
| $V=1+\frac14t+\frac{2165}{23328}t^2+\cdots$ | $-1/24$ | $-5$ |

The residual root $c=0$ continues at weight 3. Its next face is
\[
12c-\frac{69853933}{918330048}=0,
\qquad c=-M/4\ne0.
\]
This is the marked $M$-place. In coordinates $t_0=xy$, $B=x^3y^2$, set $B=1+t_0^2w$. The equation $A_x=0$, after multiplication by $t_0^2$, has local form
\[
6w+3Mt_0+O((t_0,w)^2)=0.
\]
Since the $w$-derivative is 6, this gives one smooth normalized place $w=-Mt_0/2+\cdots$. Exact substitution into $A_y$ gives
\[
A_y=-\frac{M^2}{6t_0}+O(1),
\]
so this place also has a pole.

The remaining multiplicity-six root $V=0$ first separates at weight $8/5$: with $z=t^5$, $y=at^8$, its face is $6a(1+2a^5)$. The five nonzero roots $a^5=-1/2$ are one normalized place (ramification 5), and direct substitution gives $A_y=-\frac32t^{-20}+\cdots$. The residual root separates at weight 2: $z=t$, $y=at^2$ gives $2+6a=0$, hence $a=-1/3$, one place of ramification 1, and $A_y=\frac32t^{-4}+\cdots$.

| Newton branch representative | Ramification index | ord(A_y) |
|---|---:|---:|
| V=±1/√2 | 2 | -9 |
| V=±1, c=1/2 | 2 | -4 |
| V=±1, c=1/4 | 2 | -5 |
| V=±1, residual c=0, then c3=-M/4 | 2 | -1 |
| V=0, a^5=-1/2 | 5 | -20 |
| V=0, residual a=-1/3 | 1 | -4 |

These six normalized places comprise four of index 2, one of index 5 and one of index 1; their indices sum to $8+5+1=14$. Every finite-$y$ boundary place has an $A_y$-pole, with orders
\[
9,4,5,1,20,4.
\]

At $[0:1:0]$, put $z=1/y$ and $G(z,x)=z^{14}A_x(x,1/z)$. Here $G(0,x)=24x^{23}$. Its successive nonzero Newton faces are:

| $(p,q)$ for $x=at^p,z=t^q$ | Face equation for $a\ne0$ | $-\operatorname{ord}(y)=q$ | $\operatorname{ord}(A_y)$ |
|---|---|---:|---:|
| $(9,16)$ | $a^{16}=69853933/8264970432$ | 16 | 0 |
| $(2,3)$ | $a^3=5/8$ | 3 | 0 |
| $(3,4)$ | $a^4=104208363/698539330$ | 4 | 0 |

Each edge root is simple; the roots on each edge are conjugate into one place because $\gcd(p,q)=1$. The residual multiplicities pass successively from 7 to 4 to 0, so this list exhausts the 23 intersection multiplicity over $[0:1:0]$. These are exactly the $y$-pole places, with pole orders $16,3,4$; $A_y$ is regular and nonzero at all of them.

As a separate divisor check, $A_x(x,0)=2x-15883/839808$, so $y$ has one simple affine zero at $x=15883/1679616$. Its other zeros have order 3 at each of the four index-2 finite-$y$ places, order 8 at the index-5 place, and order 2 at the index-1 place. Total zero order is $1+4\cdot3+8+2=23$, equal to the total pole order $16+3+4=23$. The line-at-infinity intersection check is likewise $14+23=37=\deg A_x$.

## The polar bound and critical point

Write $g=A_y|_{\widetilde C}$ and $y=y|_{\widetilde C}$ on the projective normalization. The complete boundary census shows

\[
M_0:=\max_{p:\operatorname{ord}_p(y)<0}
\frac{\max(0,-\operatorname{ord}_p(g))}{-\operatorname{ord}_p(y)}=0,
\]

because $g=-1+O(t)$ at all three $y$-pole places. Thus every nonconstant $H\in y^2\mathbb C[y]$, for which $\deg H'\ge1>M_0$, makes $g+H'(y)$ have a pole at every $y$-pole place. At every finite-$y$ boundary place $g$ has a pole while $H'(y)$ is regular, so $g+H'(y)$ also has a pole there. If $H=0$, $g$ itself has poles at the six finite-$y$ places and is regular nonzero at the $y$-pole places.

Consequently $g+H'(y)$ is a nonconstant meromorphic function on the complete irreducible curve $\widetilde C$ and has a zero. It has no zero at infinity, since it has a pole at every boundary place. That zero therefore lies on affine $C$, where $A_x=0$ and $A_y+H'(y)=0$. This is an affine critical point of $P_H$.

## Controls and scope

The bn1 multi-root second-layer packet varies general P,Q layers and finds its finite-layer equations underdetermined without a support bound. The independently reviewed three-chart support control likewise shows that fixed local poles and finite jets allow unbounded original degrees. This theorem fixes all layers in one A and varies only the one-variable tail H(y); its exact polar-divisor argument needs no degree scan, but it does not bound the general ansatz or establish row-8c admission.

The c3 admission no-go is the negative control: for P0=S^2-y, P0_x=2SS_x and S=(1-B)(x+x^6y^3(1-B)), so B=1 is a component of P0_x=0. The parametrization x=u^2, y=u^-3 has finite y-limit 0 as u tends to infinity, while P0_y=-1 identically on S=0. Thus the uncorrected c3 carrier has a finite-y boundary place where the polar function is regular, so this criterion does not apply there. The GI2–GI7 corrections change the divisor calculation. No coordinate-admission implication or unrestricted JC2 conclusion is asserted.

## Reproduction

- `timeout 120 python3 research/autonomous-20260923/campaign-row8c-tail/newton_puiseux_oracle.py`
- `timeout 120 sage -python research/autonomous-20260923/campaign-row8c-tail/projective_oracle.sage.py`
- `timeout 120 Singular --quiet research/autonomous-20260923/campaign-row8c-tail/absolute-factor.sing`

These exact computations are independent of any degree scan. SymPy checks the repeated-root Newton substitutions and marked-place expansion; Sage independently recomputes both projective charts, resolves the repeated ±1 roots and M-place in different coordinates, and checks the divisor-degree balances; Singular computes the absolute component factorization from the original A. The positive control is the fixed repaired A, the negative control is c3, and the SymPy oracle deliberately changes M to M+1 and verifies that the marked Newton-face residual shifts by exactly 3. All arithmetic is exact over Q, in source variable order x,y; Puiseux roots are taken over the algebraic closure. No saturation is used. The reciprocal projective charts localize at the indicated nonzero leading coordinates; the M-chart uses tau≠0 and B=1+tau²w, which is a unit near the place. The repeated roots ±1 and V=0 are treated separately, and all line-at-infinity points are exhausted by the two top-form coordinate points. Scripts, outputs, and SHA-256 source locks are listed in freeze.json.
