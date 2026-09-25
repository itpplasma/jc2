# Independent audit: even-diagonal pure-power exception

**Verdict: PASS WITH SCOPE.** No unsupported bridge found in the requested chain. The packet's use of literal q=2 all-row membership correctly excludes the nonzero-Z solution on the pure-power diagonal under its stated hypotheses. The (Z=0) branch remains possible; the displayed (J_2,J_3) equations are valid rows but are not used to eliminate that branch.

## Frozen input and scope

Audited `result.md` with SHA-256 `4525e8fb3b1873f49cd5faed485bbb01b77c4539b7111b40076ea3cb13040bba`, supplied as a frozen worktree packet against base `f6d2a1a5e06aa30465aa9f8e92e60f89f881f294`. The packet is not tracked at that base; its exact digest matched the requested frozen digest in the current workspace. The two named q=2 source results were read from the specified base. The job scope is `W16_SCOPE_ASSEMBLY`, conditional on an actually admitted (q=2,e=1,\beta=w^2) chart and the stated terminal profile; it owns only the even (R=d) diagonal.

## Membership degree bounds and cancellation

For a fixed output (F), the exact membership theorem gives, for every positive weight \(\nu\), divisibility of \(C_{(\nu,F)}(z)\) by \((z+1)^{\lceil\nu/2\rceil}\), and parity \(C_{(\nu,F)}(-z)=(-1)^\nu C_{(\nu,F)}(z)\). Thus any nonzero weight polynomial has degree at least \(2\lceil\nu/2\rceil\). This is the literal all-row criterion, not an intersection or stabilizer surrogate.

For (A(X)), a term (X^mY^{p-1}) with (m\ge p-1) has positive odd weight \(\nu=2m-(p-1)\ge p-1\), since (p) is even. In that weight polynomial the coefficient of (z^{p-1}) is exactly the coefficient of (X^mY^{p-1}): for fixed (j=p-1) and weight \(\nu\), the (X)-exponent is uniquely (m=(\nu+j)/2\). Therefore it cannot be canceled by another monomial. The polynomial has degree at most (p-1), whereas membership requires degree at least \(2\lceil\nu/2\rceil\ge p), contradiction. This rules out every such term, even if lower terms at the same or other weights are present. Hence \(\deg A\le p-2\), including (A=0). The identical argument gives \(\deg B\le s-2\) for even (s).

## Infinity order and ODE

Here \(a=a_0(X-\xi)^p\), \(b=b_0(X-\xi)^s\) with nonzero constants and (p=dh,s=dk). Thus \(\deg a=p\), \(\deg b=s\). The membership bounds imply (A/a=O(X^{-2})), (B/b=O(X^{-2})) as rational functions at infinity in the original (X) coordinate, and therefore (Z=kU-hV=O(X^{-2})). This uses no translation of the marked source.

Writing (t=X-\xi), the exact ODE is (dZ'+(d/t)Z=0), equivalently ((tZ)'=0). Its rational solutions are exactly (Z=C/t). If (C\ne0), then (Z=C/X+O(X^{-2})) at infinity, incompatible with (Z=O(X^{-2})). Thus (C=0). There is no lost nonzero solution through division: this equation was applied to rational (Z), and its complete solution includes the zero solution.

## (J_2,J_3) row check

The general coefficient row stated in the packet follows by expanding the same-source Jacobian with normalized coefficients (U_i,V_i). For (r=2), the ((i,j)=(2,0),(0,2),(1,1)) terms give exactly the displayed (J_2); for (r=3), the four pairs ((3,0),(0,3),(2,1),(1,2)) give the displayed (J_3), including their derivative and (1/t) coefficients. Substitution (V=(kU-C/t)/h), (V'=(kU'+C/t^2)/h) is consistent with (Z=kU-hV=C/t). These are conditional same-pair source-Jacobian rows. Since membership already forces (C=0), the claim that (J_2,J_3) cannot restore the (C\ne0) branch is sound. No conclusion is established about further restrictions from these rows on (Z=0).

## Non-claims and surviving branch

The surviving first-subleading branch is (Z=0), equivalently (V=(k/h)U), or (B=(k b/(h a))A). This audit does not eliminate arrays on that branch, prove an actual chart realization/admission, produce a full Keller pair, close W16, or imply JC2. It preserves (\mathbb C(w^2,y)\subsetneq\mathbb C(w,y)).
