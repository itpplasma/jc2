# Center-chain recurrence for the volume discrepancy

**Disposition: exact chain formula; no UFC_SIGN exclusion.** Let $E=E_N$
be obtained by point blowups over the closed center $(u,\xi)=(0,0)$,
where $u=1/x$, $\xi=v-c$, and $v=y/x$. Write
\[
M=v_E(u),\qquad \rho=v_E(\xi)>0.
\]
Then the source-volume identity remains exactly
\[
\boxed{q=3M-A_E.}
\]
The recurrence below computes $A_E$ and the two parameter values from the
actual blowup centers; a blowup chain by itself is not a Keller source.

## Blowup recurrences

Index the exceptional divisor created by the $i$-th blowup by $E_i$, and
put $A_i=1+\operatorname{ord}_{E_i}(K_{Y/\mathbb P^2})$, the log
discrepancy over the smooth chart. The first blowup is at the closed center,
so
\[
A_1=2,\qquad (v_{E_1}(u),v_{E_1}(\xi))=(1,1).
\]
For $i>1$, let $S_i\subseteq\{1,\ldots,i-1\}$ be the exceptional
divisors through the center $p_i$ of the $i$-th blowup. There are at
most two. The exact log-discrepancy recurrence is
\[
\boxed{A_i=2+\sum_{j\in S_i}(A_j-1).} \tag{1}
\]
Thus at a free point on $E_j$, $A_i=A_j+1$; at a corner
$E_j\cap E_k$, $A_i=A_j+A_k$; with no exceptional through the center,
$A_i=2$.

For a regular function $f$ on the original chart, remove from its total
transform at $p_i$ the exceptional factors through $p_i$, and call the
remaining local function $f_i^{\rm str}$. Put
$m_i(f)=\operatorname{ord}_{p_i}(f_i^{\rm str})$, with value zero if it is
a unit. The valuation recurrence is
\[
\boxed{v_{E_i}(f)=\sum_{j\in S_i}v_{E_j}(f)+m_i(f).} \tag{2}
\]
In particular, apply (2) to $u$ and $\xi$ at every center; at the final
index $N$, $M=v_{E_N}(u)$ and $\rho=v_{E_N}(\xi)$. At a corner
where neither strict transform $u=0$ nor $\xi=0$ passes through the
center, both $m_i$ values vanish and their values add. When one of those strict
transforms passes through the center, its local multiplicity is included in
$m_i(f)$; omitting this term would give an incorrect parameter value.
Combining (1) and (2), the requested chain form of the source identity is
\[
\boxed{q=3v_{E_N}(u)-A_N,\quad
 A_1=2,\quad A_i=2+\sum_{j\in S_i}(A_j-1).} \tag{3}
\]
This does not change or weaken the hypotheses behind the volume identity:
$E$ must be a target-polar divisor of the polynomial Keller source in the
source-volume result, with $P|_E$ finite and nonconstant and $Q$ having
pole order $q>0$.

## Contact and discrepancy excess

The center is $(u,v)=(0,c)$, so $\xi=v-c$ vanishes at the center and
its final valuation is exactly the contact order $\rho$. In the unequal-pole
branch $0<\beta<M$, the source-volume setup has $c=0$ and
\(\rho=M-\beta\); in the equal-pole branch $\beta=M$, it has $c\ne0$
and only \(\rho\ge1\) is automatic. The chain records these cases by the
actual value $v_{E_N}(\xi)$, without identifying it with $M-\beta$ in
the equal-pole case.

The smooth-center inequality becomes
\[
 A_N\ge M+\rho,\qquad
 q=3M-A_N\le2M-\rho. \tag{4}
\]
In a chain using only corner blowups of the two coordinate boundary curves
and their transforms, the valuation is monomial in $(u,\xi)$, and
$A_N=M+\rho$. A free center on a single exceptional component, away from the strict transforms of the coordinate axes, raises the excess
$A_N-M-\rho$; subsequent corner blowups add the boundary values and discrepancies together and preserve that excess. Thus the chain
can refine the known bound only if it supplies a source-specific restriction
on this excess or on the allowable centers. Writing
\[
 e_E=A_E-M-\rho\ge0,\qquad \delta=q-M,
\]
the source-volume identity gives the exact bookkeeping relation
\[
 \delta=M-\rho-e_E.
\]
A positive-gradient candidate therefore requires $e_E<M-\rho$; exclusion
would require a source theorem forcing $e_E\ge M-\rho$ on every
source-valid candidate. The center recurrence itself gives only $e_E\ge0$.
In particular, the relevant missing implication is not a bound for arbitrary
point-blowup chains: it is that polynomial extension together with
$dP\wedge dQ=\kappa\,dx\wedge dy$, finite nonconstant $P|_E$, and
$-v_E(Q)>0$ forces this stronger lower bound. No such implication follows
from the recurrences or the weighted valuation inequality. The next falsifier is
an explicit polynomial Keller pair and target-polar divisor satisfying these
source hypotheses with a computed blowup chain and $e_E<M-\rho$ (equivalently
$q>M$); a formal or toric chain with that inequality is only valuation control
and does not falsify a source restriction.

## Recurrence check (valuation control only)

Take the toric corner chain for weights $(M,\rho)=(3,2)$. Starting with
the coordinate boundary rays $U=(1,0)$, $X=(0,1)$, each with log
discrepancy $1$, the first exceptional ray is $E_1=U+X=(1,1)$,
$A_1=2$. Blow up the corner of $E_1$ with $U$:
$E_2=E_1+U=(2,1)$, $A_2=A_1+1=3$. Then blow up the corner
of $E_1,E_2$: $E_3=E_1+E_2=(3,2)$, $A_3=A_1+A_2=5$.
This verifies both recurrences, gives $A_3=M+\rho=5$, and would yield
$q=9-5=4$ if the independent source hypotheses for (3) held. This is
only a toric valuation arithmetic check; it is not a Keller map or a
realization of a source-valid polar divisor, and no $q$ is asserted for
this control.

## Scope

This is a chain-level restatement of the exact source-volume identity and
contact data. No verified Keller example is available in this capsule. The
calculation does not prove $A_E\ge2M$ for the both-pole profiles, construct
an actual source-valid valuation with $A_E<2M$, or close UFC_SIGN.

Input for the exact identity and chart conventions:
`research/jobs/UFC/global-differentials/volume-poles/continuation-20260925/result.md`.
Consumer: `UFC_SIGN`. This is **T1** work only; it obtains no universal
divisorwise sign. **T2** (sign implying generic degree one) and the conditional
`UFC_CONSUMPTION` terminal remain separate and untouched. No shared state or
promotion is claimed.
