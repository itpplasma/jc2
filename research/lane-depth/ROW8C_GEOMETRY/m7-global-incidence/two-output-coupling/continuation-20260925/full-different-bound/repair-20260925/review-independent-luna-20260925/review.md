# Independent Luna review: repaired m=7 different/incidence candidate

**Verdict: INDEPENDENT-PASS-WITH-SCOPE.** The repaired finite-zero formulas, completed divisor accounting, full Riemann–Hurwitz count, and incidence-gap disposition are supported by the pinned inputs. No unsupported step remains within the stated registered m=7 distinct-image literal split-chart scope.

## Freeze and provenance

The reviewed candidate is `../result.md`, SHA-256 `f012c10aef419c05dc63fbc772b5e6f56fbc0eccb4fa780ee5f6dadeeb12bc7e`. Its change note hashes to `c9ece9218b2640cd7cd74867a3044d444f3742ef80cc6c05dc3dbff320a5dfd0`, and its freeze hashes to `249ff947b6e73999c2f023936afc4eb1315d000d81a65d1f431701f5d8da09d5`. The frozen input digests were checked against the working files during the initial source pass. The shared checkout then changed `docs/queue/row8c-geometry.yaml` and `docs/proof-graph.yaml` while this review was being written; their current hashes are recorded separately in the adjacent review freeze, and the candidate freeze retains the hashes of the versions originally read. The queue version also matches the candidate base commit. The proof-graph digest is pinned by the candidate freeze but is not recoverable from its stated base commit, so I do not treat the current graph as that frozen input. The same-source rational-boundary/RH packet and its independent review were read; their exact hashes are in the adjacent review freeze.

## Audit

Let `f_i=g_i o nu_3` be a nonzero polynomial on the affine normalization, `D_i=div_{0,aff}(f_i)`, and `h_i=f_i o q_B`. For an affine point `b` over a finite zero `xi`, valuation under a finite map gives

`ord_b(h_i)=s_b m_i(xi)`.

Thus `div_{0,aff}(h_i)=q_B^*D_i` and its degree is `delta_B d_i`. The multiplicity-weighted split

`tau_{iB,b}=m_i(xi)(s_b-1)+(m_i(xi)-3 iota_{iB,b})`

subtracts the marked coefficient exactly. Its summation and the stated subset identity range over `Supp(q_B^*D_i)`, so neither poles nor arbitrary nonzero points enter `T_{iB}`. For `d_i=0`, distinct-image scope makes `f_i` a nonzero constant and both finite zero divisors empty. This repairs the prior scope issue.

On projective completions the candidate correctly distinguishes the signed principal divisor: `div(f_i)=D_i-d_i[infinity]` and `div(h_i)=qbar_B^*D_i-d_i qbar_B^*[infinity]`. Every point above target infinity has order `-s_zeta d_i` for positive `d_i`; those pole coefficients are not part of `T_{iB}`. The same-source completion packet establishes rationality of every actual normalized `B` in this carrier. Hence `qbar_B:P^1 -> P^1` has degree `delta_B`, and full RH is `sum_{zeta in bar B}(s_zeta-1)=2 delta_B-2`. This complete count includes infinity. It is kept separate from the signed pole divisor and from the finite residual. The candidate also correctly leaves the completed Wronskian, target-resolution, exceptional, bad-locus, and conductor terms separate.

## Incidence gap and exact scope

The different controls only `sum m_i(q_B(b))(s_b-1)`. At an unramified finite zero this contribution is zero, while the residual is `m_i-3 iota`; the pinned line-scheme and Wronskian formulas do not determine that individual marked incidence. Therefore the reviewed identities do not yield a sharper source-valid upper bound for complete `T_{iB}` from the curve different alone. This is an evidence-relative no-go for that proposed bound in the specified actual-source carrier. It does not prove that no additional same-source incidence theorem can supply a bound, does not upgrade the formal Kummer example to an original-plane Keller source, and implies no m=7 parent, row-8c, or JC2 closure.

**First unsupported step:** none in the candidate's stated identities or scoped conclusion.

**Repair:** none required. Keep the result narrowed exactly as written.
