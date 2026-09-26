# Independent review: conductor cutoff for L1

## Verdict and scope

L1's local assertion is correct under its stated hypotheses. At each actual marked point, if the completed local ring is reduced and pure of dimension one, has finite normalization with every branch retained, and the marked ideal $I$ has finite colength, then the stated branch cutoff lies in $I$. The finite computation gives the exact local length and correction in $[-\delta,0]$, without a Gorenstein assumption.

This review does not instantiate L1 at a Keller marked point. The supplied input is an abstract ring and ideal; no actual marked chart supplies its normalization map, conductor, or source-derived generators. Source-specific certification remains conditional, and this local correction does not bound complete $T_iB$.

## Inclusion and quotient recipe

Choose $h=\sum_j\lambda_j f_j\in I$ outside the finitely many proper hyperplanes where a branch's leading coefficient at $m_b=\min_j\operatorname{ord}_b(f_j)$ cancels. Then $\operatorname{ord}_b(h)=m_b$ on every branch, and extension to the product of branch DVRs gives

$$IB=\bigoplus_b t_b^{m_b}B_b=hB.$$

Since $cB=\bigoplus_b t_b^{c_b}B_b\subset O$ is the conductor and $h\in I$,

$$T:=h(cB)=\bigoplus_b t_b^{m_b+c_b}B_b\subset I\cap O.$$

Unit factors in $h$ do not change the principal branch ideals. Also $T\subset cB\subset O$, since $m_b\ge0$. The quotient map $B/T\to B/cB$ is therefore defined. Form the inverse-image subalgebra

$$O_T=\{x\in B/T:x\bmod cB\in O/cB\}.$$

Let $I_T$ be the span of products of each generator image with a full vector-space basis of $O_T$. Since $T\subset I\subset O$, $O_T/I_T\simeq O/I$, and

$$\operatorname{length}(O/I)=\dim O_T-\dim I_T.$$

A finite certificate lists a basis of $B/T$, the inverse-image basis of $O_T$, its complete multiplication table, generator coordinates, and the rank of the multiplication span $I_T$. The branch lengths give $\sum_bm_b$; subtracting it from the computed length gives $\kappa$. Independently, division by $h$ embeds $I/hO$ into $B/O$, yielding $\kappa=-\operatorname{length}(I/hO)$ and $-\delta\le\kappa\le0$.

## Complete control tables

In each example below the table says every product among basis elements other than $1$ is zero at the chosen cutoff; multiplication by $1$ fixes each basis element. Thus it gives the complete multiplication table.

* **Cusp.** $O=\mathbb C[[t^2,t^3]]$, $B=\mathbb C[[t]]$, conductor exponent $c=2$, and $\delta=1$. For $I=(t^2,t^3)$, $m=2$, $T=t^4B$, and $O_T$ has basis $1,a=t^2,b=t^3$ with $a^2=ab=b^2=0$. The ideal products span $I_T=\langle a,b\rangle$, so $\dim O_T-\dim I_T=3-2=1$ and $\kappa=1-2=-1$. For $I=(t^2)$, the same table has $I_T=\langle a\rangle$, length $3-1=2$, and $\kappa=0$.
* **Node.** $O=\{(f(t),g(u)):f(0)=g(0)\}$, $B=\mathbb C[[t]]\oplus\mathbb C[[u]]$, conductor $(t,u)B$, and $\delta=1$. Write $a=(t,0)$, $b=(0,u)$. For $I=(a,b)$, branch orders are $(1,1)$, $T=(t^2B_1,u^2B_2)$, and $O_T$ has basis $1=(1,1),a,b$ with $a^2=ab=b^2=0$. The products span $\langle a,b\rangle$, giving length $3-2=1$ and $\kappa=-1$. For the principal ideal $I=(a+b)$, they span $\langle a+b\rangle$, giving length $3-1=2$ and $\kappa=0$. Both branches over the point are included.
* **Non-Gorenstein control.** $O=\mathbb C[[t^3,t^4,t^5]]$, $B=\mathbb C[[t]]$, conductor exponent $c=3$, and $\delta=2$. Its numerical semigroup has pseudo-Frobenius gaps $1,2$, so its Cohen--Macaulay type is two and it is not Gorenstein. For $I=(t^3,t^4,t^5)$, $m=3$, $T=t^6B$, and $O_T$ has basis $1,a=t^3,b=t^4,c'=t^5$; every product among $a,b,c'$ vanishes modulo $t^6$. The ideal products span $\langle a,b,c'\rangle$, giving length $4-3=1$ and $\kappa=1-3=-2=-\delta$. For $I=(t^3)$, $I_T=\langle a\rangle$, length $4-1=3$, and $\kappa=0$. No duality or Gorenstein property enters the sign proof.

## Source-family jumps and first missing datum

For a symbolic actual-source family, stratify parameter space by the full normalized local algebra: branch count and attachment over the marked point, normalization map, conductor exponents $c_b$, and leading orders $m_b$ of the actual two generators. Include every locus where a branch appears or splits, a conductor changes, or a leading coefficient cancels, including intersections of these jump loci. On each stratum derive the conductor from the integral closure of the source-defined local algebra and the orders from the actual generator expansions. Then quotient by precisely $\bigoplus_b t_b^{m_b+c_b}B_b$, recover $O/cB$ inside $B/cB$, and compute the full multiplication table and both generator multiplication matrices. Their rank and minor conditions subdivide any further rank-jump strata. This derives the needed expansions from $m_b+c_b$; a guessed fixed jet order or unrelated branch jets cannot certify the family.

The first missing normalization datum for a source-scoped result is the actual normalization morphism of the local marked curve germ from the same source chart, retaining every branch over the marked point. Without it the branch set, $c_b$, and actual expansions from $P,Q$ are unknown. After that, the computation needs the conductor, full $O/cB$ multiplication data, and both actual generator expansions through the derived per-stratum cutoffs.

No scalar Euler calculation was used. No m7 adapter or complete-residual conclusion follows from this local review.
