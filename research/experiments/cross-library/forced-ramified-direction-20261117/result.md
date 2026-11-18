# A source coordinate with poles only on ramified missing curves

Does every hypothetical counterexample to the complex plane Jacobian conjecture have a missing curve where one source coordinate tends to zero faster than the other grows? The answer is yes after minimizing the sum of the two output degrees. One linear coordinate detects such curves simultaneously.

## The source and the polar divisor

Let `F=(P,Q)` be a polynomial map on the complex affine plane with constant Jacobian determinant κ ≠ 0. Suppose its generic number of sheets μ exceeds one. Fix the target coordinates. Among polynomial coordinate systems of the source choose one minimizing deg P + deg Q, which is a positive integer. Expressing F in any such system preserves the polynomial source, both outputs as functions and the nonzero constant Jacobian condition.

Let `Z` be the normalization of the target projective plane in the source function field. It is projective and contains the source plane as an open set over the affine target. Write E for a boundary prime divisor over the affine target and W for one over the target line at infinity. Denote normalized order of vanishing by v, transverse ramification index by e and residue field degree by f. The image of E is a curve Γ_E of projective degree δ_E.

**Theorem.** In the chosen source frame there is a linear form ℓ, unique up to nonzero scalar by the construction below, regular at every W. Its polar divisor on Z is nonempty. Every component E of that divisor admits affine-linear source coordinates X,Y with

$$
  v_E(X)=-M<0,qquad v_E(Y)=a>M,qquad v_E(\ell)=-M,
  \qquad e_E\ge a-M+1\ge2.                                      \tag{1}
$$

The vanishing form Y and the numbers M,a may depend on E. Every W and every affine missing prime with M>a has the same regular linear direction ℓ. Here a linear direction denotes the linear part of a regular affine coordinate, up to scalar. Different primes can give ℓ different finite values.

## The direction determined by the leading form

In the minimizing frame, at each boundary prime an invertible affine-linear change puts the orders in the form v(X)=-M<0<v(Y)=a. Indeed the positive-pole descent after linear adaptation would otherwise lower both output degrees. In that descent the shear is `X'=X-cY^k, Y'=Y`, with inverse `X=X'+cY'^k, Y=Y'`. A regular coordinate of order zero has constant residue and can be translated. At W one has M-a ≥ 2e_W+1. At E the case M=a is excluded. These facts hold prime by prime before identifying any common linear form. [Affine descent and review](../../source-first/weighted-pole-descent-20261007/independent-review-20261007.md) · [Descent at target infinity](../../source-first/target-infinity-source-gap-20261007/review.md) · [Balanced affine case](../../source-first/balanced-missing-prime-exclusion-20261007/review.md)

Consider any of these primes with M>a. Put g=gcd(M,a), p=M/g, q=a/g and assign weights p,-q to X,Y. Thus p>q>0. For either output G, its restriction to Y=0 has degree at least two in X. A linear restriction would make F injective there. For a constant restriction, the other restriction has derivative nowhere zero by the Jacobian condition, hence is linear. In either case injectivity on the line would make F invertible. In particular both weighted degrees are at least 2p. [Gwoździewicz, Theorem 1.1](https://arxiv.org/pdf/alg-geom/9305008)

We use the polynomial cofactor calculation for these weights. At W its hypotheses have already been checked. At E both outputs are regular. Their positive-weight tops must cancel on leading evaluation. The weight-zero monomial U=X^q Y^p has nonzero residue. If this residue were transcendental, evaluation on each homogeneous weight would be injective, ruling out the required cancellation. Thus its residue is c ∈ ℂ*, and U-c divides both tops. The sum of their weights exceeds p-q, so their leading bracket vanishes. Weighted Euler gives tops proportional to powers h^b and h^s of the same primitive polynomial h, of positive weight D. Explicitly Euler gives proportional logarithmic differentials of the tops with ratio their weights, and factorization gives the common powers.

These are exactly the inputs to §§2–3 of the cofactor calculation. Those sections use the polynomial eigenvector field built from the same P,Q and their constant Jacobian. No valuation or target pole is used in them. With A,B the exponents of the unique highest ordinary-degree monomial of h, they give

$$
  D=pA-qB>0,\qquad B-A=D\deg R>0.                              \tag{2}
$$

Here the cofactor is XY R(U). Each root of the U-factor of h is a root of R, hence deg R ≥ 1. This verifies the application at E independently of any residue degrees. [Cofactor calculation, §§2–3](../../source-first/mixed-cofactor-polynomial-cost-20261007/result.md) · [Independent derivation, §§2–4](../../source-first/mixed-cofactor-polynomial-cost-20261007/review.md)

For a monomial X^i Y^j of highest ordinary degree d_P in P, comparison with the monomial X^(bA) Y^(bB) gives

$$
  i+j=d_P\ge b(A+B),\qquad pi-qj\le b(pA-qB).                  \tag{3}
$$

Eliminating i gives

$$
  j-i\ \ge\ b(B-A)+\frac{p-q}{p+q}\bigl(d_P-b(A+B)\bigr)>0.    \tag{4}
$$

Thus the linear part of Y divides the ordinary highest homogeneous form of P with multiplicity strictly greater than d_P/2. A binary form has at most one such factor. Translations preserve the highest form and linear changes transport its factors. A prime W exists over the target line at infinity. Its factor therefore identifies a single ℓ in the fixed frame and (4) identifies that same direction at every prime with M>a.

The function ℓ is nonconstant on the normal projective surface Z. If it had no divisorial pole, normality would make it globally regular and projectivity would make it constant. It is polynomial on the source and regular at every W, so it has a pole on some E. At any such E the alternative M>a would make ℓ regular by (4), and M=a is excluded. Hence a>M. The regular direction Y there is independent of ℓ, which gives v_E(ℓ)=-M. Finally v_E(dX∧dY)=e_E-1. The first possible order a-M-1 gives e_E ≥ a-M. Equality would make the leading residue of X^(a/g)Y^(M/g) transcendental and every nonzero weight component would evaluate without cancellation. Since P,Q are regular, neither could contain a positive pure power of X. Both would be constant on Y=0, contrary to the Jacobian identity. This proves (1). [Local strict inequality, §3](../../source-first/unconditional-realization-20261021/result.md)

## The degree carried by these curves

Complete v=ℓ to linear coordinates u,v and set d=max(deg P, deg Q), n=max(deg_u P, deg_u Q). Write M_E and m_W for the maximum pole order of the two source coordinates at E and W respectively. In the same minimizing frame,

$$
  n=\sum_{v_E(\ell)<0} M_E f_E\delta_E,                          \tag{5}
$$

$$
  d-n=\sum_W m_W f_W+\sum_{v_E(\ell)\ge0}M_E f_E\delta_E
      \ \ge\ 2\mu+2\sum_W f_W.                                  \tag{6}
$$

For a general target line the pullback C has degree d. On its smooth projective model v has degree n, counted by its intersections with v=constant. A general line meets Γ_E at δ_E distinct smooth affine points, away from branch values of E → Γ_E and other boundary images. Above each it meets E transversely at f_E points since the restriction to E has nonzero tangential derivative. The same argument at the generic intersection with the line at infinity gives f_W points on each W. Finiteness of Z over the target accounts for all ends. Summing the poles of v on C gives (5). A generic linear source form has pole M_E or m_W at every boundary prime and degree d on C. Subtracting (5) gives (6) by m_W ≥ 2e_W+2 and Σ_W e_W f_W=μ. [Full degree accounting](../../source-first/nonproper-degree-field-budget-20261007/result.md) · [Bound at W](../../source-first/target-infinity-source-gap-20261007/review.md)

Borisov's Theorem 3.5(1) gives f_W=1 for every W. His finite surface in the Stein factorization is Z, and his type 1 curves are exactly the primes over the original target line at infinity. Thus the last sum in the lower bound counts these primes. Chau's Corollary 2 also gives this conclusion. Off the single point where the nonproper set meets the infinity line, a normalized cover of a transverse punctured bidisc is locally (t,w) ↦ (t^e,w). The normalization of W gives a connected unramified cover of the remaining affine line, so its degree is one. [Borisov, Theorem 3.5(1)](https://people.math.binghamton.edu/borisov/documents/papers/ampleramification.pdf) · [Chau, Corollary 2, p. 204](https://www.impan.pl/shop/en/publication/transaction/download/product/85283)

The point [1:0:0] in source coordinates [u:v:z] has multiplicity d-n on the projective closure of C. Indeed a monomial u^i v^j homogenizes there to v^j z^(d-i-j), of order d-i. Thus one source point carries the entire lower bound (6). For example, in a minimizing frame with output degrees 56 and 140 and highest form proportional to u^35 v^105 for the larger output, this multiplicity is at most 105. Equation (6) gives μ ≤ 51. The previous scalar bound at these degrees allowed μ ≤ 66 with one nonproper component. This comparison assumes the stated highest form and excludes no complete degree pair. Borisov had already located all W above a single point of the original source infinity line. [Borisov, Remark 5.1](https://people.math.binghamton.edu/borisov/documents/papers/divisorialvaluations.pdf) · [Earlier scalar bound](../../source-first/target-infinity-source-gap-20261007/result.md)

## A positive-genus submersion for comparison

The September rational primitive yields the example left open by the November single-fibre calculation. Set

$$
  B=xy^3-1,\quad h=y^8B^2+2yB,\quad V=y^4B+y^{-3},\quad T=h^3 V.
                                                                    \tag{7}
$$

Since y divides h, T is polynomial. On y≠0 use t=1/y and V as coordinates. Direct substitution gives

$$
 x=t^3-t^{10}+t^7V,\quad h=V^2-t^6,\quad J(h,T)=-6h^3.           \tag{8}
$$

Here h has no critical point since t≠0, and h_y=-2 on y=0. For c≠0 the fibre h=c is the double cover V²=c+t⁶ with the points over t=0,∞ removed. Its six simple branch points give genus two, and the four removed points are distinct. The function T=c³V has degree six and is unramified on the affine fibre. Over the generic affine image of t=0 the target function field is ℂ(h,V), the full source field is obtained by t⁶=V²-h, and V²-h is a uniformizer of that image at its generic point. Thus t=0 gives an actual missing prime with (M,a,e)=(1,3,6) in coordinates y,x. The special fibre h=0 carries the Jacobian zeros. This resolves the positive-genus submersion test at the stated fibre data. At generic target infinity put z=1/h and w=T/h. Then V=wz² and t⁶=w²z⁴−1/z. The reciprocal of the right side has a simple zero in z, giving e_W=6 and v_W(t)=-1. Equation (8) now gives v_W(x)=-10 and v_W(y)=1. The source pole order ten falls below the Keller bound fourteen in this frame. [Archived rational primitive and its review](https://github.com/itpplasma/jc2/blob/c63b7036/research/r30-general-polar-rules/92-smooth-family-global-mate-obstruction-luna-review.md) · [November test, §5 and review](../../source-first/plane-curve-law-20261111/review-proof.md)

## Remaining boundary

The previous prime-by-prime bounds allowed every affine missing prime in a minimizing frame to have M>a, even with a ramified member. Equations (1) and (5) exclude that whole distribution and put the full degree n on primes with a>M. Sources with such a prime remain open. For the weights (1,-2) the rational cofactor of h=X(X²Y-1) can have a pole at X²Y=1. The positive-weight-sum pole-removal argument used in (2) ends there. [Exact resonant row](../../source-first/balanced-missing-prime-exclusion-20261007/frontier.md)
