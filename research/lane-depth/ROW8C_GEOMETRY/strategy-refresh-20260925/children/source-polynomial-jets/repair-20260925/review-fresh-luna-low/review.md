# Independent proof audit: finite source-polynomial jets

25 September 2026. Fresh review from the frozen repair packet.

## Verdict

**PASS** for the stated finite-order claim: for each finite (N), the restriction map from (B=A\cap\mathbb C[x,y]) onto the product of the two chart jet rings modulo (t^N) is surjective, and the described finite Jacobian corrections can be realized by source-polynomial pairs with the stated seven local adapters preserved. This does not produce one pair valid for all orders or an exact global Keller pair.

## Frozen-input check

The corrected result and repair match the freeze manifest SHA-256 values. The candidate patch matches its pinned SHA-256. The pinned base commit is `2bbc15bc041e8fed4a4b961c449d4336924e81e5`; the current workspace HEAD is `99e6908c17286b38e0cc497e09fe5fe709efb00a`, as recorded in the freeze file. All five source pins listed in `freeze.json` match their stated hashes. The unrelated untracked workspace contents were not used or changed.

## Audit of the source lift and triangular division

The displayed (e_1,a,b) expand to polynomials in (x,y). Their restrictions on each chart are polynomials, so they belong to both (A_i) and to (B). The combinations (e_0,e_1,u_0,u_1) have the claimed boundary restrictions. Consequently
\[
\mathcal L(p,q)=p(u_0)-p(0)e_1+q(u_1)-q(0)e_0
\]
is an element of (B) whose restrictions agree with ((p(w_0),q(w_1))) modulo (t). No claim of exact chart restriction is needed.

The repair's induction correctly absorbs the higher (t)-terms of each lift. In \(\mathscr C_{N-k}\), subtracting the lift of the constant coefficient leaves zero constant coefficient in each factor, hence an element divisible by (t). Division gives an element of \(\mathscr C_{N-k-1}\). The invariant
\[
H-\sum_{j<k}t^jG_j=t^kR^{(k)}\pmod {t^N}
\]
then gives the desired preimage after the last stage, where the residual is zero modulo (t). Each finite sum \(\sum t^jG_j\) lies in (B), since (t=xy\in B) and (B) is a ring. This repairs the original invalid direct coefficient sum.

## Degree and Jacobian audit

For a source monomial, the identity
\[
x^ay^b=t^{-2a+3b}D_i^{a-b},\qquad D_i=1+c_it+t^2w_i
\]
is correct on both charts. In the (t)-expansion of (D_i^k), for either integer sign of (k), each occurrence of (w_i) costs at least two powers of (t). Together with \(-2a+3b\ge -2(a+b)\), this gives the stated coefficient bound \(d+\lfloor r/2\rfloor\) for total source degree at most (d). The recurrence for (m_j) includes every earlier lift's contribution to residual coefficient (j); multiplying (G_j) by (t^j) adds (2j) to total degree. Thus the displayed finite-(N) bound is valid. It is not uniform in (N).

The chart area-form sign and factor are consistent with the pinned source calculation: \(dx\wedge dy=-t^2D_i^{-1}dt\wedge dw_i\). Given \(\rho_iq_i'-\sigma_ip_i'=1\), the initialization (a_i=-\rho_i/3,b_i=-\sigma_i/3\) yields leading Jacobian coefficient (-t^2\). At a later stage, the first variation from corrections (t^{n+1}(\alpha,\beta)\) is \((n+1)t^n(\alpha q_i'-\beta p_i')\); the selected corrections cancel (R_{i,n}\). Terms involving higher coefficients of the current pair or both corrections have strictly higher (t)-order. Order-zero lifts suffice for these later corrections, and their factor (t^{n+1}\), with (n\ge3\), preserves all coefficients through order three.

The error coefficients are polynomials in (w_i), since (D_i\equiv1\pmod t\) and the chart rings are polynomial rings localized at (D_i). Therefore the recurrence is defined at every finite stage. The seven-root nonvanishing assertion follows from the pinned smooth-boundary and normal-covector calculation: the order-three correction is transverse at each marked point. The double-root adapter needs its stated contact-two input; it is not inferred from transversality alone. The cited common-ring source records that contact calculation and the distinction between the double contact and singularities of the target curves.

The crude Jacobian degree estimate is also consistent: the coefficient at order (n) of the chart Jacobian is a sum of products of chart coefficients whose orders add to (n+1) after one (t)-derivative; their degree bounds give at most (2d_n+\lfloor(n+1)/2\rfloor\). Multiplication by fixed Bezout polynomials of degree at most (C), the lift degree bound \(D(m)=\max(17m,8)\), and the factor (t^{n+1}\) give (7). This is a construction-dependent upper bound only.

## First bad bridge and conditional suffix

There is no bad bridge within the finite-jet surjectivity or finite-stage Jacobian claim as stated. The proof depends on the reviewed chart definitions, boundary maps, unimodular derivative pairs, and seven marked-root/contact data pinned by the packet; this audit does not independently rederive the entire m=9 target-curve classification.

The conditional suffix stops at the claimed finite-order realizations. Passing from a different source-polynomial pair for each (N) to one fixed pair with exact identity \(dP\wedge dQ=dx\wedge dy\) is unsupported. No convergence in \(\mathbb C[x,y]\), fixed degree bound, complete normalizer inventory, or retained/missing/exceptional-prime ledger follows.

## Non-claims

No exact global Keller pair, global source realization of a formal limit, complete normalizer exhaustion, m=9 exclusion, or JC2 conclusion is established. The two-chart finite-jet construction rules out only obstructions determined by these finite chart jets and the preserved local adapters, absent additional global or degree-cap information.

## Reopening condition

Reopen this review if a concrete counterexample is found to the order-zero lift membership/restrictions, the triangular divisibility induction, either chart coefficient-degree estimate, the Jacobian variation formula, or the pinned seven-adapter transversality/contact assumptions. A proposed global conclusion requires a separate argument bridging the (N)-dependent finite pairs to a single source-polynomial pair and supplying the complete global normalizer ledger.
