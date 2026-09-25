# Independent review: norm of the different

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The exact codimension-one norm formula (1), projective Riemann–Hurwitz formula (2), and the good-locus adjunction/conductor comparison (4)–(7) are valid with their stated hypotheses. The packet correctly keeps the transverse index, residue degree, and pointwise curve index distinct, includes all primes in (1), and leaves omitted-point, conductor, resolution, and infinity corrections signed and unknown. It proves no new bound on (T_{i,B}), (delta_B), or (mu), and does not close `NORMALIZER_DIVISOR_BRIDGE`.

## First defect and repair

The exact-claim prose calls (3) a full principal-divisor identity and says the infinity term is visible, but (3) displays only finite zeros. For (d_i=\deg\varphi_i), on the completed target and source the complete identity is
\[
\operatorname{div}(\varphi_i)=\sum_{\alpha\in Z_i}m_i(\alpha)[\alpha]-d_i[\infty],\qquad
\operatorname{div}(\varphi_i\circ\bar q_B)=\sum_{\alpha\in Z_i}\sum_{b\mapsto\alpha}m_i(\alpha)e_b[b]-d_i\bar q_B^*[\infty].
\]
Thus the displayed finite-root equality and degree sum in (3) are correct, and the pole degree is already compatible with them, but the assertion that (3) itself displays the full principal divisor should be narrowed or these pole terms stated. Formula (2) does explicitly include ramification over target infinity.

## Formula and hypothesis audit

- At the generic point of a target curve, finite flatness makes the localized normal algebra finite semilocal over a DVR; its factors are DVRs. In characteristic zero the residue extensions are separable, so the different exponent is \(\epsilon_D-1\). The discriminant valuation is \(\sum_D\delta_D(\epsilon_D-1)=\mu-\sum_D\delta_D\), using \(\mu=\sum_D\epsilon_D\delta_D\). Here \(\delta_D\) is the residue degree. This is the codimension-one trace/duality different calculation; identifying it with the Kähler different beyond this DVR calculation would require the appropriate lci hypotheses, which the packet does not assume globally.
- For \(\bar q_B:\mathbb P^1\to\mathbb P^1\), the ramification divisor has degree \(2\delta_B-2\), and its norm coefficient at each target point sums \(e_b-1\) over that fiber. Finite roots, other finite points, and infinity therefore exhaust the budget. The finite zero-divisor part of (3) is correct: each root of \(\varphi_i\) pulls back with multiplicity \(m_i(\alpha)e_b\), and the total is \(\delta_B\deg\varphi_i\). Its componentwise intersection expression is understood on the reviewed smooth source completion/resolved total divisor, where intersections are defined; it should not be read as an intersection of arbitrary non-Cartier Weil primes on the normal surface \(Y\).
- Cartier adjunction in (4) requires the open locus where \(Y\) is Gorenstein and \(B_i\) is Cartier; the target curve \(\Gamma\) is Gorenstein (as a plane curve). These hypotheses make the relevant dualizing sheaves invertible and the adjunction restriction meaningful. Normalization then contributes the displayed source and target conductor divisors. The candidate makes no lci assertion and correctly does not extend (5) across bad points by finite flatness alone.
- The coefficient cancellation \((\epsilon_i-1)+1-\epsilon_i=0\) is correct. Other components of the same fiber contribute \(-1\) each, and components over other target curves contribute their different coefficient. Exceptional/discrepancy terms and omitted branch, conductor, and infinity data remain in the signed correction. Consequently (6)–(7) are not a global componentwise formula asserted for all of \(Y\); they are a conditional completed bookkeeping identity with the unknown correction retained. No sign argument bounds that correction or the positive contacts.

## Freeze check and scope

The candidate SHA-256 and `candidate.patch` SHA-256 both match `freeze.json`; base commit `3b455ae1cb7dda56aad4e6fce8a3cca7a5420094` exists. All listed input hashes match the current worktree except `docs/proof-graph.yaml` and `docs/queue/row8c-geometry.yaml`, whose current bytes differ from the frozen manifest. The candidate and its relevant mathematical source results/reviews match their listed hashes. Treat this as a review of the content-pinned candidate and matching source files, with those two authority snapshots not independently reproducible from the present worktree.

The valid suffix is (1), (2), the finite-zero part of (3), and the good-locus comparison with signed completion terms. The first substantive missing source input remains complete source-specific control of those terms strong enough to bound the full contact ledger; this packet supplies none.
