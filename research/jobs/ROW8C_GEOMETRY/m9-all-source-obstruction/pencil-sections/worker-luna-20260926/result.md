# Pointwise infinity coupling on one actual pullback factor

26 September 2026. **SOURCE-SCOPED NARROWING; NO EXCLUSION.** For every actual irreducible factor $h$ of the unchanged pullback $G(P,Q)=Q^2-P(P+1)^2=hC$, the full cofactor and both factor gradients satisfy a joint valuation law at every point over target infinity. The law is stricter than two aggregate pole totals, but leaves an arbitrary factor-degree parameter and does not force a line factor.

## Exact transfer and the infinity law

Fix one factor $h$, with its full complementary cofactor $C=G/h$, and normalize its projective closure. On $h=0$, set $z=Q/(P+1)$. The curve equation gives $P=z^2$, $Q=z^3+z$. Because the source Jacobian is the same nonzero constant $\kappa$ throughout this one source, the chain rule applied to $G=hC$ gives on this normalization
\[
CJ(P,h)=2\kappa z(z^2+1),\qquad
CJ(Q,h)=\kappa(z^2+1)(3z^2+1).                 \tag{1}
\]
These are source identities: (h,C,J(P,h),J(Q,h)) all come from the same affine pair and the same factor, rather than independently chosen functions on the target curve.

At any point $p$ over $z=\infty$, put $e_p=-\operatorname{ord}_p(z)>0$. The roots of the displayed target factors are finite, so (1) gives the complete local infinity conditions
\[
\operatorname{ord}_p C+\operatorname{ord}_pJ(P,h)=-3e_p,\qquad
\operatorname{ord}_p C+\operatorname{ord}_pJ(Q,h)=-4e_p.       \tag{2}
\]
Subtracting, which removes the unknown cofactor at each individual place, yields
\[
\boxed{\operatorname{ord}_pJ(Q,h)-\operatorname{ord}_pJ(P,h)=-e_p.} \tag{3}
\]
Thus a proposed source-specific bound on the infinity split must hold pointwise and obey (3); a bound only on sums over all infinity branches misses this constraint. Summing (2) gives $3\delta_h$ and $4\delta_h$, where $\delta_h=\sum_{z=\infty}e_p=\deg(z|_h)$. Neither (2) nor (3) bounds $\delta_h$.

The finite-place allocation is also exact. Write $e_p=\operatorname{ord}_p(z-z(p))$ at a finite value and $(c_p,j_{P,p},j_{Q,p})=(\operatorname{ord}_pC,\operatorname{ord}_pJ(P,h),\operatorname{ord}_pJ(Q,h))$. Then the full profiles forced by (1) are

| $z(p)$ | $(c_p,j_{P,p},j_{Q,p})$ |
|---|---|
| $0$ | $(0,e_p,0)$ |
| $i$ or $-i$ | $(c_p,e_p-c_p,e_p-c_p)$, with $0\le c_p\le e_p$ |
| $i/\sqrt3$ or $-i/\sqrt3$ | $(0,0,e_p)$ |
| any other finite value | $(0,0,0)$ |

The four target roots are simple. Over $z=\pm i$, the common zero permits the only finite cofactor allocation. This supplies the complete exact-J factor/cofactor condition on this normalization, including all finite support and every infinity branch.

## Graph edge, missing bridge, and hostile falsifier

The named graph edge is the admitted **“m9 factor/cofactor exact-J coupling”** into `ROW8C_GEOM_CONSUMPTION`; its graph note says this gates `factorwise-valuation-control` and `root-support`. The consumer node remains open on `source-specific-intersection-upper-bound` or a paired-fibre source obstruction. The transfer bridge here is (G=hC) plus the chain-rule identities (1), transported on the normalization of each actual factor of the unchanged Keller source. The missing implication is from (1)–(3) and the full finite support to either (a) existence of an actual affine-line factor, or (b) a source-derived bound on the nonlinear factor's degree / infinity split strong enough to close the consumer edge. No such implication follows from the valuation equations alone.

The hostile falsifier for any claimed line-forcing or degree-bound step is the arbitrary-degree scalar family in the frozen Astra artifact: it keeps the reviewed pullback support, chart restrictions, and sharp infinity contact for every $N\ge46$, while its line restrictions have complementary degree $16$ (and $16+j$ after extension), rather than the exact-J-required quadratic. This decisively falsifies an inference from the scalar/geometric ledger to a line. It is **not** a same-source Keller falsifier: it has no common $(P,Q)$ with nonzero constant Jacobian. I found no hostile control satisfying that same-source premise, so the requested same-source falsifier remains the precise unresolved item; promoting this scalar control as one would violate source-transfer rules.

For a genuine line factor $h=l$, the independent line adapter from the frozen artifact applies to this same source: parameterizing $l\simeq\mathbb A^1_u$, integral closedness makes $z(u)\in\mathbb C[u]$, and the nonzero Jacobian forces $z'(u)\ne0$ everywhere, hence $z'=c\ne0$. Restricting (1) before division then gives $C|_l=\text{nonzero constant}\cdot(z^2+1)$, so the full cofactor has degree exactly two and two simple zeros. The line test is conditional and does not supply the missing line-existence implication.

## Independent behavioral oracle and disposition

An independent valuation oracle is the ratio form of (1),
\[
\frac{J(Q,h)}{J(P,h)}=\frac{3z^2+1}{2z},
\]
on the same normalization. At every infinity place its right side has order $-e_p$; any claimed cofactor/gradient ledger that fails (3) is false even if its aggregate pole sums are $3\delta_h,4\delta_h$. This check is independent of a genus or Riemann–Hurwitz budget and retains every branch separately. It verifies consistency of a proposed actual ledger; it does not establish existence of an actual source realizing a chosen ledger.

**Disposition: NARROWED / PRECISE BLOCK.** The exact-J transfer supplies the joint finite and infinity valuation condition for every actual factor. The graph edge stays open because neither a line factor nor a useful nonlinear-factor bound follows. Required next input: a same-source theorem coupling (2)–(3) to the full polynomial degrees and the complete projective source support, or a same-source hostile example showing that the proposed strengthening cannot hold. No m=9 exclusion, m=7 transfer, or JC2 conclusion is claimed.
