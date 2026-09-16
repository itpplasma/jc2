# Finite-w ends are ramified: the transverse derivative, not the top gcd

Date: 2026-09-16. Author: GPT-6 Astra Pro.
Status: PROVED-HERE at author-proof scope, independent review pending, for the precise local theorem below. Universal plane FE is OPEN. No polynomial Keller counterexample is supplied.

## 1. Prior correction that must not be lost

The exact transverse formula and rational falsifier in `research/oneshot-continuation-20260916/02-actual-finite-end-order.md`, commit 22d4f70d076d5e85e0618c957a982adfb118cffd, were read. They already disprove an identification of finite-end ramification with reduced maximal weights in the rational Poisson field. They are IMPORTED-AUTHOR-PROOF / NEGATIVE-CONTROL, not new discoveries of U3.

There are three different notions: ramification of a map to a normalized curve; failure of a parametrization of a singular plane curve to be immersive; ramification of Q on the normalized generic P-fibre. For example t -> (t^2,t^3) is birational to its image and induces the identity on its normalization, but its plane differential vanishes at zero. None of these facts identifies the third invariant.

## 2. Uniform theorem retaining repeated roots and all lower rows

Let n>=2 and F,G in B_n=C[q,w,r]/(q^n r-w(w-1)) satisfy {F,G}=kappa!=0. Let b>0 be the maximal q-weight of F. Work over an algebraic extension of C(p), on a normalized geometric generic F=p branch with

    q=t^-a, a>=1, w=W(t,p) in K[[t]].                    (1)

Here t is a uniformizer and the derivation d/dp of C(p) is extended to the coefficient field K. Such normalization is possible after algebraic coefficient extension and extraction of the unit in q. It is local bookkeeping, NOT a polynomial source automorphism. Only branches where w is finite are covered by (1).

Then G is finite at this end and, writing G=G_0(p)+c(p)t^e+..., c!=0,

    e=a(n-1)+ord_t(W_p) >= a(n-1)+1 >=2.                (2)

No simple-root, binomial-face, coefficient-genericity or finite-support bound is assumed; actual polynomial membership of F,G is retained.

Proof. Set u=1/q and A(u,w)=u^b F. Finite Laurent support makes A a polynomial in u,w, with A(0,w)=H_b(w)!=0. From A(t^a,W)=p t^(ab), the constant term of W must be a root of H_b. It is consequently an algebraic constant in C, independent of p. Thus ord_t(W_p)>=1 unless W_p is identically zero.

At fixed t, differentiating F(t^-a,W)=p gives F_w W_p=1, so W_p is not zero. The exact two-form equation is

    dF wedge dG=kappa q^-n dq wedge dw.

In coordinates (t,p), this gives

    G_t=kappa a t^(a(n-1)-1) W_p.                       (3)

The right hand side has order at least a(n-1)>=1. Since the actual rational function G has a Laurent expansion with finite principal part on the normalized curve, a pole of G would force a negative order in G_t. Hence G has no pole. Characteristic zero gives ord_t(G_t)=e-1, proving (2). QED.

If H_b is constant nonzero, there is no branch of type (1); the constant-term equation itself rules it out. If H_b is nonconstant, formal branches through its roots can be obtained by the usual algebraic Newton-Puiseux construction after adjoining algebraic functions of p. Their coefficient fields need NOT be C(p) or C[p]; no polynomial residue graph is inferred.

## 3. Why this is not a proof of FE and not a counterexample to it

The theorem says that every such end of a HYPOTHETICAL actual surface Darboux pair is ramified. It does not assert existence of that pair. Thus it cannot falsify FE for genuine plane Keller pairs. Conversely a proof of FE applicable to the decoded plane ends would have to rule out the entire end, not infer unramifiedness from the same local equation: the equation forces (2).

The finite-w restriction is material. If instead w=t^-c V(t,p), c>=1 and V a unit, the exact formula is

    G_t=kappa a t^(a(n-1)-1-c) V_p.

At a finite G end this gives e=a(n-1)-c+ord_t(V_p). Its sign and size no longer follow from (2). Arbitrary weights and branches with w tending to infinity remain outside the uniform bound.

## 4. Exact repeated-root rational calibration

For arbitrary b,ell>=1, alpha in C, and M=b+ell(n-1), take

    F=q^b(w-alpha)^ell,
    G=q^(1-n-b)(w-alpha)^(1-ell)/M.                    (4)

Native differentiation in C(q,w) gives {F,G}=1. With h=gcd(b,ell), a=ell/h, delta=b/h, p=rho^ell, the primitive branch is

    q=t^-a, w=alpha+rho t^delta,
    G=rho^(1-ell)t^(a(n-1)+delta)/M.

Thus e=a(n-1)+delta>=2, including repeated roots ell>1. These are rational controls, not B_n pairs: for ell>1 G has a w-denominator, and for ell=1 its negative-weight constant coefficient fails the compulsory w(w-1) divisibility.

The imported simpler control F=q^b w, G=F^m+q^(-(b+n-1))/(b+n-1) has divisible top weights (b,mb) but e=b+n-1>=2. This is why the proposed JD/FE equivalence cannot be used without a new global theorem.

## 5. Direct plane consequence of FE, without the invalid bridge

Note 04 constructs the normalized geometric generic fibre for EVERY polynomial plane Keller pair and proves

    sum_(finite missing z)(e_z-1)=2 genus-2+degree+#Q-poles.

If every finite missing end is unramified, that identity forces generic degree one. Note 03 supplies polynomial inverse extraction. This bypasses top weights entirely. It does not prove the needed individual-end statement; the remaining task is genuinely global.

## Evidence

The checker verifies (4) by direct differentiation, independently substitutes the branch, and compares its exponent with (3). It also reruns the imported rational falsifier with explicit failure of B_n membership. These computations are NEGATIVE-CONTROLS and exact regressions, not existence certificates for a polynomial pair.
