# Independent Luna review: three-chart support at the first-free stage

**VERDICT: PASS, WITH THE PACKET'S NARROW SCOPE.**

**Reviewed scope:** the support-cone identity, the exact E and M coefficient conditions, the transformed all-layer Jacobian identity, the unbounded-degree support-only family, and its critical-point exclusion from every Keller pair. Also checked the stated limitation of the Orevkov comparison.

**Frozen inputs:** base read `e139e0e69ff17b5eee083daa69748fcc315b24e4`; packet head at freeze `f58ffcaab7684a2bcaa0d5b30c13d675bf46145f`. Exact SHA256 values:

```text
proof.md   fa4a5afe6f85d0016fa791e0cc4e0744db19efb6af79b8e2a0045ec4e5a11c28
check.py   cb9ec006a29f4f0f29695703cd2a61d5cfed33c148ca93b5f5b28451e0ac3099
GI proof   8ef56944104b3bcd7ea63129ab71ab360b5b903a76292dd51e502ee4f380997f
control    8d7d24aae5aa07c0b066bb03c8af2e4f725ab58386b48f987752b4869bb8f3b6
```

## Evidence

The exponent conversion is bijective on the integer lattice:

```text
x^i y^j = t^k B^n,  k=(m+1)j-mi, n=i-j,
i=k+(m+1)n, j=k+mn.
```

Thus the original polynomial subring consists exactly of finite Laurent sums supported at points satisfying both cone inequalities. There is no lost monomial or extra lattice point.

For `B=c+ts`, a term `t^k a_k(B)` has expansion `sum_j A_kj t^(k+j)s^j`. At each fixed t-order, distinct k yield distinct s-powers, so cancellation between layers cannot lower the E valuation. This proves the stated E condition in both directions. Substituting `s=ell+tw` gives the displayed M expansion. For any negative t-order q, the constraints `j+h=q-k` and `0<=h<=j` leave only finitely many pairs; requiring each w coefficient to vanish is therefore exactly equivalent to M-regularity. In the special case `ell=0`, the only surviving terms have `h=j`, giving the stated ceiling bound.

On the same chart, direct differentiation gives `dx wedge dy=-dt wedge dB/B`. Therefore `dP wedge dQ=kappa dx wedge dy` is equivalent to coefficient `-kappa/B` at t-order zero and zero at every other order. Expanding finite Laurent sums gives precisely (K), with `k+l=n`; the index `n=1` is correct because differentiation in t lowers its exponent by one. I independently checked this identity by substituting 16 random pairs of original polynomials (degrees at most three in each variable) for m=2,3 and comparing the original-coordinate Jacobian with the chart expression. All agreed. The packet checker also passes.

For the proposed tail control at `m=2,c=1,ell=0`, direct substitution yields

```text
S_E = t^-1(-B s + B^3 s^2),
S_M = -B w + B^3 t w^2,  with B=1+t^2w on M.
```

Hence `S` has exact E pole one and is M-regular with restriction `-w`; `P_N=S^2-y+y^N` and `Q=S^3+S-(3/2)xy` have exact E poles two and three, are M-regular, and restrict to `(w^2,-w^3-w)`. On D0 the top t-poles remain `t^-6 B^6(B-1)^4` and `t^-9 B^9(B-1)^6`. The added `y^N=t^(3N)B^-N` has positive order 3N at all three named charts D0, E, and M. Thus for any prescribed finite jet order in those charts, choosing N sufficiently large preserves that jet and the listed support/valuation/leading-face data while making `deg P_N=N` for N>deg(S^2). The “any fixed boundary jet” statement should be read for these named charts; the construction alone says nothing about additional, unlisted boundary valuations.

This support-only family is not a full-Keller control, and the proof correctly says so. Along x=0, `S=0`, `P_x=0`, and `P_y=-1+N y^(N-1)`. Since N>=2, this derivative has a complex root. At that point `grad P_N=0`, so `J(P_N,Q)=0` there for every polynomial Q. This excludes every possible mate degree, not merely the displayed mate. The displayed Jacobian restriction is an additional check, not the reason for the all-mate conclusion.

The GI primitive check on these D0 leading layers is consistent: both roots reduce to `B(B-1)^(2/3)`, whose product with `dB/B` has primitive `(3/5)(B-1)^(5/3)` in the indicated algebraic extension. The stronger “visible y=0 monomial” corollary of GI does not apply here, since the leading layers have no y-degree-zero monomial.

The Orevkov comparison is accurately limited. In *Counter-examples to the “Jacobian Conjecture at Infinity”*, Section 4.1 first uses the resolved fibre data of that specific immersion to obtain `deg P=600`, `deg Q=90` and resulting Newton-polygon bounds; Lemma 4.2 itself assumes two bounded Newton-polygon quadrangles. It is not a general implication from two local pole charts to a support bound. Source: [Orevkov PDF](https://www.math.univ-toulouse.fr/~orevkov/jci-e.pdf), especially Section 4.1 and Lemma 4.2.

## Conditional suffix that survives

The precise route diagnosis is established: support-cone membership plus the E/M conditions, fixed D0 leading data, and any fixed finite jet in the three named charts do not bound original polynomial degree. Any bounded CAS scan needs an added hypothesis that bounds other support layers. The full equation (K) is an exact finite nonlinear system once actual supports are bounded, but this packet gives no bound on those supports.

## Non-claims

No polynomial Keller pair of unbounded degree is constructed. No local row-8c data is admitted to the original-plane carrier. No universal chart-admission implication or JC2 conclusion follows. The high-degree family is explicitly killed as a possible first coordinate by its critical point.

## Reopening condition

Reopen a bounded-support computation only after an independent theorem supplies a support bound or a finite support region from complete actual-source/covering data or from the full Keller equation. A finite cutoff inferred from the local E/M data alone is contradicted by this family.
