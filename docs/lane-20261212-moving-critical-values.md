# Moving critical-value equation and split-cluster wall

This note executes Packet 2 of
[idea-inbox.md](idea-inbox.md#2-a-moving-critical-value-equation-for-the-inverse-branches).
We verify the differential evolution identities and generic squarefreeness of
\(P_X+tQ_X\), compute the cheapest-falsifier automorphisms, and isolate the
exact wall blocking the extension of a cluster's divergent translation to all
roots.

## 1. Exact evolution law and generic squarefreeness

Let \(P,Q\in\mathbb{C}[X,Y]\) satisfy \(J(P,Q)=P_X Q_Y-P_Y Q_X=\kappa\in\mathbb{C}^\times\).
For \(t\in\mathbb{C}\), set \(F_t(X,Y)=P(X,Y)+tQ(X,Y)\).

**Proposition 1 (Squarefreeness and root-motion law).**

1. In \(\mathbb{C}(t,Y)[X]\), the polynomial \(P_X+tQ_X\) is squarefree.
2. On the simple-root locus of \(P_X(r,Y)+tQ_X(r,Y)=0\), let
   \(H(t,Y)=P(r(t,Y),Y)+tQ(r(t,Y),Y)\). Then
   \[
    H_t = Q(r,Y),\qquad
    Q_X(r,Y) = -\frac{\kappa}{H_Y},\qquad
    r_t = -\frac{H_Y H_{tt}}{\kappa}. \tag{1}
   \]
   In particular \(H_Y\ne0\) everywhere on the affine critical curve, and at
   \(t=0\) polynomial division gives
   \[
    \frac{Q_X}{P_X}=B-\kappa\sum_i\frac{1}{c_i' P_{XX}(r_i,Y)(X-r_i)},
    \qquad c_i(Y)=P(r_i(Y),Y). \tag{2}
   \]
3. If a root branch \(r(t,Y)\) has a Puiseux expansion as \(Y\to\infty\) on
   which \(H(t,Y)=H_0(t)+O(Y^{-\alpha})\) (\(\alpha>0\)) is bounded for \(t\)
   in a nonempty open set, then \(r_t=O(Y^{-1-\alpha})\). Consequently every
   term of \(r(t,Y)\) of \(Y\)-exponent strictly greater than \(-1-\alpha\)
   (in particular the entire divergent principal part \(r_0(Y)\)) is
   independent of \(t\).

**Proof.** For (1), \(P_X Q_Y-P_Y Q_X=\kappa\in\mathbb{C}^\times\) implies
\(\gcd(P_X,Q_X)=1\) in \(\mathbb{C}[X,Y]\). By Gauss's lemma, any nonconstant
factor \(g\in\mathbb{C}(Y)[t,X]\) dividing both \(P_X+tQ_X\) and
\(\partial_X(P_X+tQ_X)\) must be primitive in \(t\) of degree \(0\) (since
\(P_X+tQ_X\) is linear in \(t\)), hence divides both \(P_X\) and \(Q_X\),
impossible.

For (2), differentiating \(H(t,Y)=F_t(r,Y)\) with \(F_{t,X}(r,Y)=0\) gives
\(H_t=Q(r,Y)\) and \(H_Y=F_{t,Y}(r,Y)\). Evaluating
\(\kappa=J(F_t,Q)=F_{t,X}Q_Y-F_{t,Y}Q_X\) at \(X=r\) gives
\(\kappa=-H_Y Q_X(r,Y)\), so \(Q_X(r,Y)=-\kappa/H_Y\). Differentiating
\(H_t=Q(r,Y)\) in \(t\) yields \(H_{tt}=Q_X(r,Y)r_t=-(\kappa/H_Y)r_t\),
which is (1). At \(t=0\), the residue of \(Q_X/P_X\) at \(X=r_i\) is
\(Q_X(r_i,Y)/P_{XX}(r_i,Y)=-\kappa/(c_i' P_{XX}(r_i,Y))\), giving (2).

For (3), \(H=H_0(t)+O(Y^{-\alpha})\) implies \(H_Y=O(Y^{-1-\alpha})\) and
\(H_{tt}=O(1)\), so (1) gives \(r_t=O(Y^{-1-\alpha})\). Integrating in \(t\)
shows that all terms of \(r(t,Y)\) of exponent \(>-1-\alpha\) are independent
of \(t\). \(\square\)

## 2. Cheapest-falsifier automorphisms

1. For \(F_1=(X+(Y+X^2)^2,\ Y+X^2)\) (\(J=1\)),
   \(P_X+tQ_X=4X^3+(4Y+2t)X+1\). As \(Y\to\infty\) at fixed \(t\), the three
   roots split into two clusters:
   - \(r_1(t,Y)=-\frac{1}{4Y}+O(Y^{-2})\), with \(H=Y^2+tY+O(Y^{-1})\) and
     \(H_t=Y+O(Y^{-2})\) both unbounded;
   - \(r_{2,3}(t,Y)=\pm i\sqrt{Y}\bigl(1+\frac{t}{4Y}+O(Y^{-2})\bigr)+\frac{1}{8Y}\),
     with \(H_t=Q=-\frac{t}{2}+O(Y^{-1/2})\) bounded while
     \(H=\pm i\sqrt{Y}-\frac{t^2}{4}+O(Y^{-1/2})\) is unbounded.
2. Composing with the linear change \(X\mapsto X+Y\) and the target shear
   \(Q\mapsto Q+P^2\) gives \(F_3\) with \(\deg_X(P_X+tQ_X)=7\). Numerically
   at \(Y=1000\) (\(t=1,2\)), all seven roots share leading term \(-Y\) and
   split into three sub-clusters at scale \(\sqrt{Y}\) (one root near \(-Y\),
   three near \(-Y+i\sqrt{Y}\), three near \(-Y-i\sqrt{Y}\)), with
   \(|H|\sim 10^8\text{--}10^{12}\) and \(|Q|\sim 10^7\text{--}10^{12}\)
   unbounded on every root.

This confirms that split divergent clusters occur freely in genuine
automorphisms whenever \(H\) is allowed to be unbounded.

## 3. Exact wall for the split-cluster extension

Suppose \(F=(P,Q)\) is a hypothetical counterexample in generic linear source
coordinates \((X,Y)\).

1. **Slope separation by C23.** At any affine missing prime \(E\) with adapted
   coordinates \((X_0,Y_0)\) of orders \((-M_E,a_E)\) (\(a_E>M_E\)), expressing
   generic linear coordinates \(X=\alpha X_0+\beta Y_0\),
   \(Y=\gamma X_0+\delta Y_0\) gives
   \[
    \frac{X}{Y}=\frac{\alpha}{\gamma}+O(Y^{-(a_E+M_E)/M_E}),
   \]
   so the escaping cluster's \(t\)-independent divergent translation is simply
   the linear term \(r_0(Y)=(\alpha/\gamma)Y\) (whose removal is the linear
   coordinate \(Y_0\)). Meanwhile, by the
   [forced-coordinate theorem](../research/experiments/cross-library/forced-ramified-direction-20261117/result.md),
   all primes \(W\) over target infinity share a single linear direction
   \(\ell\) linearly independent of \(Y_0\), so the infinity-line roots carry a
   **different** linear slope \(c_W Y\ne(\alpha/\gamma)Y\). Thus a bounded-\((H,H_t)\)
   cluster's divergent translation cannot extend to all roots in a hypothetical
   counterexample; proving that it must extend is equivalent to ruling out
   missing primes.
2. **Local-evolution obstruction.** The globally polynomial family
   \(P=u_N^2+s_N\), \(Q=u_N^3+\frac{3}{2}s_N u_N\) of
   [lane-20261212-tangent-tree-obstruction.md](lane-20261212-tangent-tree-obstruction.md),
   rewritten in generic linear coordinates \(X_{\mathrm{new}}=X\),
   \(Y_{\mathrm{new}}=X+Y\), has exact affine \(t\)-dependence in
   \(P_{X_{\mathrm{new}}}+tQ_{X_{\mathrm{new}}}\), a bounded-\((H,H_t)\)
   cluster at \(X_{\mathrm{new}}=Y_{\mathrm{new}}+O(Y_{\mathrm{new}}^{-3/2})\)
   satisfying \(r_t=-H_Y H_{tt}/\kappa+O(Y_{\mathrm{new}}^{-N/2})\) to
   arbitrary finite order \(N\), and separate roots near \(X_{\mathrm{new}}=0\).

**Wall.** Extracting a contradiction from (1) requires coupling the bounded-\((H,H_t)\)
escaping cluster to the **unbounded** target-infinity clusters through a global
identity (such as the symmetric sums of \(r_i(t,Y)\) or the global partial-fraction
sum (2) over **all** roots simultaneously), not local analysis of the bounded
cluster plus affine \(t\)-dependence alone.
