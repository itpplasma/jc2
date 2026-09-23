# Independent Luna review: special-infinity \((4,6)\) I=1 multibranch cell

**VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** I find no invalid bridge in the frozen claim. The special-infinity cusp cutoff, the actual-source entrance, and the bounded end-cover consumer compose at the stated scope. The result excludes the actual Keller-source cell with a complete irreducible A1-normalized divisor of degree frame \((4,6)\), special infinity, intrinsic finite excess \(I=1\), and at least one finite multibranch point. It proves no other R6 cell and no JC2 conclusion.

Together with the separately reviewed NODE_FREE_EXCLUSION below, this also closes the complementary no-multibranch branch. Under the same complete irreducible A1-normalized hypotheses, the union of the two scoped results therefore excludes the entire special-infinity (4,6), I=1 source cell.

**FIRST INVALID BRIDGE:** none within that scope.

## Frozen inputs and independence

I reviewed the packet at base commit `602882fdcca26424199ba4f2d0246aef7f6ff7c0`, proof SHA-256 `8f5589472f0417de7eb82d4a92481effb39c1209cdf21806fb408fcde8bf7069`, and frozen patch SHA-256 `8124d52dcbb0898de1bffffc5acd168341c87ad68d3bbd0a0f25ffcc03aaddd2`. The packet's four content hashes match `pin.json`; all 18 listed source inputs match their pinned Git blobs and SHA-256 values at the frozen base. The worktree inputs I read also match those frozen hashes.

The parent source extension, CAP-SI audit, and SI cover census were reviewed independently before this packet. I checked their claims only at their recorded scopes. I did not use the later unreviewed `bb1-r6-sp-producers` composition as a premise. That proof overlaps on SP1/SP3 production and is consistent with this packet: its coarse \(e\le 9\) bound for (4,6) is sharpened here to \(e\le 4\) in the special-infinity subcase.

## The special-infinity cusp bound

For a degree-\((4,6)\) polynomial normalization \((p(t),q(t))\), write the leading coefficients as \(p_4,q_6\ne0\). In the literal frame \(u=q^{-1/6}\), inversion at infinity gives

\[
t=\lambda u^{-1}-\frac{q_5}{6q_6}+O(u),\qquad
u^4p(t)=p_4\lambda^4+\lambda^3\left(p_3-\frac{2p_4q_5}{3q_6}\right)u+O(u^2),
\]

with \(\lambda=q_6^{-1/6}\). Thus the special-infinity condition is exactly \(2p_4q_5=3p_3q_6\). Under \(t=\alpha s+\beta\), its defect is multiplied by \(\alpha^9\), so moving a finite branch to parameter zero preserves it. Scaling outputs and replacing \(q\) by \(q+c p\) also preserve its vanishing.

For a multiplicity-two branch of type \((2,N)\), \(N\) odd, one coordinate of order two is a formal square coordinate. The other therefore has the form \(H(x)+O(t^N)\) in the first coordinate. If \(\operatorname{ord}_0p=2\), subtracting a multiple of \(p\) from \(q\) kills its quadratic term and gives

\[
p=t^2+A t^3+B t^4,\qquad q=c_3t^3+c_4t^4+c_5t^5+c_6t^6,
\]

where \(B c_6\ne0\). Matching \(q=H(p)+O(t^9)\) through degree seven gives

\[
c_3=0,\quad c_4=h_2,\quad c_5=2Ah_2,\quad
c_6=(A^2+2B)h_2+h_3,\quad 2ABh_2+3Ah_3=0.
\]

When \(A\ne0\), the last equality gives \(h_3=-2Bh_2/3\); special infinity and \(c_5=2Ah_2\) give \(c_6=4Bh_2/3\). Comparing with the expression for \(c_6\) forces \(A^2h_2=0\), hence \(c_6=0\), a contradiction. When \(A=0\), the matching equations give \(c_3=c_5=0\), so both coordinates are even and \(\mathbb C(p,q)\ne\mathbb C(t)\).

If \(\operatorname{ord}_0p=3\), then \(\operatorname{ord}_0q=2\); after removing the linear term in \(H(q)\), \(H(q)\) has order at least four and cannot match \(p\) modulo \(t^9\). If \(\operatorname{ord}_0p=4\), normalize \(p=t^4\). The infinity relation removes the \(t^5\) term of \(q\), and \(p=H(q)+O(t^9)\) forces its \(t^3\) term to vanish as well. Then both coordinates are even. These cases exhaust the multiplicity-two branch because \(\deg p=4\). Therefore no birational special-infinity (4,6) normalization has a finite cusp of type \((2,N)\) for odd \(N\ge9\).

## All end levels and the CAP-SI frame

After scaling leading coefficients and translating to remove the cubic term of \(p\), relation \((1)\) removes the quintic term of \(q\). Write

\[
p=t^4+a t^2+b t,\qquad q=t^6+d t^4+v t^3+f t^2+g t.
\]

For the branch \(s\sim-t\) of \(p(s)=p(t)\), put \(U=t+s, V=ts\). If \(b=0\), then \(s=-t\); birationality forces an odd term of \(q\), whose leading exponent in \(w=p^{1/4}\) is \(\beta=3\) or \(\beta=1\). If \(b\ne0\), the divided difference of \(p\) gives

\[
V=\frac{U^3+aU+b}{2U},\qquad U\sim-\frac b{2t^2}.
\]

Substitution in the divided difference of \(q\) gives \(Dq=R(U)/(4U)\), where \(R(0)=b(3b-2v)\). If \(R(0)=0\), then \(v=3b/2\) and the \(U^3\) coefficient of \(R\) is \(b\ne0\); otherwise its order is zero. Thus \(\operatorname{ord}_0R\in\{0,1,2,3\}\) and \(q(t)-q(s)\) has leading exponent \(\beta=3-2\operatorname{ord}_0R\in\{3,1,-1,-3\}\). This is the first odd term of \(q(w)\), since the paired roots correspond to \(w\) and \(-w\).

Passing from the even part of \(q(w)\) to its sixth-root coordinate is an odd invertible Laurent change; inversion of \(q^{1/6}\) then puts the first odd relative term of \(u^4p\) at exponent \(j=6-\beta\). Hence every special (4,6) end has \(j\in\{3,5,7,9\}\). CAP-SI's Lemma A' applies because \(m'=2\) and each such \(j\) is odd. Its actual cable is

\[
C_{2,a}(T(2,3)),\qquad a=2\cdot2\cdot3-j=12-j\in\{3,5,7,9\}.
\]

All these positive levels occur in the reviewed census. This establishes the necessary actual cable levels without assuming a general approximate-root positivity theorem or importing a negative-cable argument.

## Actual-source entrance and bounded consumer

For the actual complete irreducible source divisor, the reviewed source identities are

\[
c=e-J=\sum f_j\ge1,\qquad \mu-1=e+IJ-L,\qquad
n_y=\mu-b_y e-\Delta_y,\quad \Delta_y\ge0.
\]

With \(I=1\), they give \(\mu\le2e\). A point with at least three branches has negative source count. The unique multiplicity-two branch cannot share a point with a smooth branch: nonnegative source count would force \(\mu=2e\), then \(J=e-1,c=1,L=0\), while its local defect at that point is \(e-1>0\). So any multibranch point has exactly two smooth branches. Each has defect zero; its nonnegative source count forces \(\mu=2e,J=e-1,c=1,L=0\). Since \(c=\sum f_j=1\), there is one missing prime, residue degree one, and normal index \(e\ge2\). The source extension's independently passed local-normalizer suffix then gives the same finite normalizer smooth, \(M\simeq\mathbb A^1\), and the unique cusp type \((2,2e-1)\), with one source preimage. Arbitrary contact orders among the other smooth branches are within the reviewed scope.

Applying the new lemma gives \(2e-1\le7\), hence exactly \((\mu,e)=(4,2),(6,3),(8,4)\). All lie in the Luna-reviewed SI census range: \(\mu\le6\) with all \(2\le e<\mu\), or \(\mu\in\{7,8\}\) with \(e\le4\). The review preserves the bounded exclusion of every source-consistent cover after rejecting the separate Proposition 6.1 argument in the unknot/solid-torus branch. This packet uses only the preserved bounded theorem, not that rejected divisibility formula.

The cover induced by the original source over \(\mathbb A^2\setminus C\) is connected, as its domain is a nonempty open subset of \(\mathbb A^2\), so its monodromy is transitive. The end link action is also transitive: a generic linear projection of the polynomial curve gives a punctured-line fibre whose meridians generate the complement group by van Kampen; choose that generic fibre over a first coordinate of arbitrarily large modulus. Its generators lie outside a large ball, and the outer complement retracts to the link exterior. Thus the actual end inclusion surjects onto the full complement action. This applicability survives the non-coprime degree pair: it uses the generic curve projection and actual source, while CAP-SI supplies the special-infinity end frame.

The C3 control in `docs/control-normalization.md` is untouched. It has a three-dimensional source, a branch surface rather than an A1-normalized plane curve, and no source-end S3/cable cap of this type. The proof's finite-branch and marked three-manifold inputs are specifically two-dimensional; it draws no dimension-free conclusion that would imply the C3 control invertible.

## Complementary no-multibranch branch

The frozen claim assumes a finite multibranch point. If there is none, every finite point of the irreducible curve is unibranch. The independently reviewed NODE_FREE_EXCLUSION applies to exactly this actual-source situation: its source file at the frozen base has blob 477c1dc34ecbdbf5dc4078cb9a020c13ca451f91 and SHA-256 44121edffac84f0a5ce18981e91e928cff39db8ca89bc83ebcd1585ae17e0085; the Luna review has blob 1c6f86d6fadc538dec0509553fb8f177c5ac544f and SHA-256 370ee80e307a49ee7b89cd51c39d9ec9aba27ea674740b1768a3b835317e5796. Its exact scope is a nonempty complete irreducible nonproper divisor of an actual polynomial Keller map, with finite normalization A1 and every finite point unibranch. It places no coordinate-degree or infinity-type restriction.

The reviewed argument uses the finite bijective normalization to make the target curve contractible, applies the checked Lin-Zaidenberg/Abhyankar-Moh-Suzuki target reduction while preserving the original source subring, and combines the actual-source Euler identity with the weighted-cone product of the monomial complement. This makes the source's local inverse sheet globally fixed, contradicting transitivity in degree greater than one. These are the precise source and target hypotheses of the R6 cell. Since the multibranch and everywhere-unibranch cases exhaust its finite analytic germs, this reviewed result and the frozen packet compose to exclude the full special-infinity (4,6), I=1 cell. This composition uses neither the later bb1 author composition nor its coarse e bound.

## Computation and evidence boundaries

I replayed `timeout 120 python3 research/autonomous-20260923/r6-special-infinity-max/check.py`; it returns `PASS` over `QQ`, Groebner saturation `[1]`, and the five stated rational controls. The saturated divided-difference computation is a useful independent algebraic cross-check for the generic local case \(A B c_6\ne0\); the handwritten coefficient proof is decisive and also treats \(A=0\), orders three and four. The sharp special cusp \((2,7)\), generic-infinity cusp \((2,9)\), and nonbirational even control validate the relation and scope changes. The printed `infinity_level_indices` list is hard-coded in the checker; Appendix A, rather than that field, proves exhaustiveness. I did not rerun the prior end-cover census; I rely on its independently reviewed enumeration, which specifically includes all (4,6) levels.

The novel author result is the special-infinity finite-cusp cutoff. The actual-source source identity and SP1/SP3 conclusion are an unchanged reviewed dependency, and the marked cap and bounded census are separate reviewed consumers at their exact scopes. The earlier full `I\le1` composition failed at its cap-contract interface; CAP-SI now supplies that contract for this special-infinity class. The no-multibranch branch comes from the separate reviewed NODE_FREE_EXCLUSION. The later `bb1-r6-sp-producers` work is neither required nor incorporated here.

The packet's `pin.json` pins the exact base revision and its direct source files. Its transitive source identity includes C31 through the reviewed C287/C288 and source-index packets; C31 is fixed by the same base revision even though it is not a separate entry in the manifest. That is sufficient for this frozen review, though a literal transitive-file inventory could add C31's blob and hash.

**Exact scope:** the frozen theorem excludes an actual plane Keller map whose complete reduced nonproper divisor is irreducible, has normalization A1 with birational polynomial degrees (4,6), satisfies the special-infinity relation, has I=1, and has at least one finite multibranch point. The separately reviewed NODE_FREE_EXCLUSION rules out the complementary no-multibranch case, so together they close this entire (4,6), I=1 special-infinity cell. They do not cover I>=2, reducible support, other degree types, deeper R6 cells, or unrestricted JC2.
