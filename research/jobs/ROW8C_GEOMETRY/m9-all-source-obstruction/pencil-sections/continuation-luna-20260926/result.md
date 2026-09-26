# Divisor module for the exact-J factor identities

26 September 2026. **SOURCE-SCOPED NARROWING; NO EXCLUSION.** On each actual irreducible factor of the complete reduced pullback, the factor-gradient/cofactor identities assemble into two exact divisor equations on that factor's normalization. They classify all finite-place orders and fix the aggregate infinity pole orders. They still do not bound the degree of the normalization map or split the prescribed infinity orders among the cofactor and gradients.

## Same factor and its normalization

Fix the unchanged m=9 Keller pair, (F=Q^2-P(P+1)^2=hC), with (h) an actual irreducible factor and (C) its full cofactor. Let (
u:widetilde H	o(h=0)) be the normalization. The target normalization parameter (z) satisfies
\[
 P=z^2,\qquad Q=z^3+z
\]
on (widetilde H). Write (q:widetilde H	o\mathbb P^1_z) for this map and (delta=deg q). It is nonconstant because (P,Q) are nonconstant together on a curve under a map with nonzero Jacobian. The exact-J reductions already established for this same pair and full cofactor are
\[
 C J(P,h)=2\kappa z(z^2+1),\qquad
 C J(Q,h)=\kappa(z^2+1)(3z^2+1)
 \quad\text{on }\widetilde H. \tag{1}
\]
All three left-side entries are restrictions of the original affine polynomials to this one factor; none is independently interpolated.

Equation (1) is an identity of rational functions, so it gives the complete principal-divisor ledger, including every finite point and every point over target infinity:
\[
\begin{aligned}
 \operatorname{div}(C|_{\widetilde H})+\operatorname{div}(J(P,h)|_{\widetilde H})
   &=q^*([0]+[i]+[-i]-3[\infty]),\\
 \operatorname{div}(C|_{\widetilde H})+\operatorname{div}(J(Q,h)|_{\widetilde H})
   &=q^*([i]+[-i]+[i/\sqrt3]+[-i/\sqrt3]-4[\infty]). \tag{2}
\end{aligned}
\]
Here divisors on the left mean divisors of the indicated nonzero rational functions; constants have zero divisor. In particular, the common node-normalization fibers (z=\pm i) occur in both ledgers. At each infinity point (p), if (e_p=-\operatorname{ord}_p z), (2) gives the joint orders
\[
\operatorname{ord}_p C+\operatorname{ord}_pJ(P,h)=-3e_p,\qquad
\operatorname{ord}_p C+\operatorname{ord}_pJ(Q,h)=-4e_p. \tag{3}
\]
The total (e_p) over the infinity fiber is δ, so the two aggregate pole orders are exactly (3\delta) and (4\delta), respectively. This does not discard branches even when several lie over the same projective source point.

## Finite-place order profile

Every affine point of ~H maps to finite (z): the normalization coordinate (z) is integral over the affine source curve from (z^2=P) and (Q=z(P+1)), hence regular there. The restrictions of (C,J(P,h),J(Q,h)) are regular at these points. Let (e_p) be the local degree of (q) at (p), and write (c_p,j_{P,p},j_{Q,p}) for their nonnegative orders. Since the four finite roots in (2) are simple, the complete possibilities are:

| value (z(p)) | (c_p) | (j_{P,p}) | (j_{Q,p}) |
|---|---:|---:|---:|
| (0) | (0) | (e_p) | (0) |
| (i) or (-i) | (c_p\in[0,e_p]) | (e_p-c_p) | (e_p-c_p) |
| (i/\sqrt3) or (-i/\sqrt3) | (0) | (0) | (e_p) |
| any other finite value | (0) | (0) | (0) |

Thus no finite affine place outside the two node fibers can absorb order into the cofactor. The only finite splitting freedom is the common integer (c_p) over (z=\pm i). Summing over all points in the fibers gives total orders δ on each of (z=0,i,-i) in the first product, and δ on each of (z=i,-i,i/\sqrt3,-i/\sqrt3) in the second. These totals are compatible for every δ; they do not yield a ceiling.

## Disposition and nearest falsifier

This is a uniform divisor/module mechanism for the exact-J coupling: it determines the full finite support, gives pointwise finite order allocations, and pins the complete infinity sums for one actual factor with its actual cofactor. It also sharpens what an additional source input would have to do. It must bound δ or control the distribution of the three pole divisors in (3) among (C,J(P,h),J(Q,h)); another aggregate genus or scalar degree balance cannot do that. Existing line-factor specialization remains conditional: if (h) is a line then (C|_h) is quadratic with two simple zeros, but (2) does not force such an (h).

The scalar arbitrary-degree controls are not substituted into (1), since they are not Keller pairs and have no actual (h,C) satisfying this source adapter. The positive and mutated line examples in the prior exact-J packet likewise calibrate only the conditional line test. No new control here upgrades the exact identities to a line factor or a uniform δ bound.

**Scope:** one unchanged actual m=9 pair; every actual factor separately, with its full cofactor and every normalization place. No m=7 adapter, no m=9 exclusion, and no JC2 conclusion. Decisive mathematics is a candidate for fresh independent Luna review before any controller promotion.
