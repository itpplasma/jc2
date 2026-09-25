# Independent review: corrected m=9 pencil budgets

25 September 2026. **VERDICT: INDEPENDENT-PASS-WITH-SCOPE.** The repair
corrects the retained-prime scope error identified by the prior review. The
map and pole-divisor claims, marked index-three data, and curve-only control
are valid with the stated source adapter. No exclusion follows.

## Freeze and provenance

Reviewed the corrected candidate frozen at base commit
`9d7d8075d31beac80fad690d4210bab43c900e4e`, SHA-256
`64e5ae3619e2af6f555e9feed4a7b8213897bfb31b63e978a556bf1b03aa2b0c`.
All 12 declared working-tree input hashes match their live bytes. These include
the prior refuting review at
`../continuation-20260925/review-independent-luna-20260925/review.md`
(SHA-256 `06d30b0ecff40996961cabf0559cb76d77f0d2b5df3060051fde5a2df517a35b`)
and the source-boundary, retained-classification, and all-root ledger records
and their reviews. The exact candidate and frozen input hashes are recorded in
`freeze.json` here. The prior refutation correctly identified that its
rationality and genus-zero Riemann–Hurwitz result applied only to missing
primes; the repair now respects that boundary.

## Map and complete pole divisor

Direct expansion in the unchanged frame gives
\[
(z^3+z)^2-z^2(z^2-3/4)^2
=\tfrac72z^4+\tfrac7{16}z^2
=\tfrac7{16}z^2(8z^2+1)=\varphi(z).
\]
Thus \(\deg\varphi=4\) and, as a rational function on \(\mathbb P^1_z\),
\((\varphi)_\infty=4[\infty]\). For each actual prime \(B\) dominating
\(\Gamma_3\), the pinned normalizer correspondence supplies a finite
normalization map of degree \(\delta_B\); it extends between smooth projective
normalizations with the same degree. Pullback therefore gives
\[
 h_B=\varphi\circ\bar q_B,\quad \deg h_B=4\delta_B,\quad
 (h_B)_\infty=4\bar q_B^*[\infty]
 =4\sum_j f_j[b_j],\quad \sum_j f_j=\delta_B.
\]
The full pole orders are \(4f_j\). No rationality assumption on \(\bar B\)
is used in this calculation; support and partition remain unspecified.

## Status split and marked data

For a missing prime \(B\subset Y\setminus X\), the pinned source-boundary
completion proves \(\bar B\simeq\mathbb P^1\). Its total ramification is
\(2\delta_B-2\); the pole fiber contributes
\(\sum_j(f_j-1)=\delta_B-r_B\), leaving finite ramification
\(\delta_B+r_B-2\). This is used only for missing primes.

For retained primes the candidate correctly leaves \(g_B\) open and uses
\[
 R_B=2g_B-2+2\delta_B,\qquad
 R_{B,\mathrm{finite}}=2g_B+\delta_B+r_B-2.
\]
The second identity subtracts the pole-fiber contribution
\(\delta_B-r_B\). The pinned chart/classification supports, at each marked
simple root, a unique retained \(B_i\) with
\((\epsilon_{B_i},I_{p_i}(B_i,M_i),e_{b_i},\delta_{B_i})=(1,1,3,\ge3)\)
and \((\rho,\beta,T)=(2,0,0)\). For one or both marks on the same retained
prime, their ramification is included in its genus-dependent RH sum. The
candidate does not impose the invalid \(2k\le2\delta_B-2\) bound there.

## Curve-only arbitrary-degree control

For \(n\ge6\), the displayed \(q_n\) is a polynomial of degree \(n\) when
\(c\ne0\); choosing \(c\) to avoid cancellation of the cubic local terms
makes its local indices exactly three at \(u=0,1\). It has pole fiber
\(n[\infty]\). Riemann–Hurwitz for this rational map gives total defect
\(2n-2\), and composition with \(\varphi\) has degree \(4n\) and pole
\(4n[\infty]\). The candidate explicitly confines this construction and its
numerical all-root assignments to curve maps. The assigned contact values are
not actual source-divisor incidences and yield no actual retained-prime genus
or degree bound.

## Disposition, first remaining bridge, and nonclaims

**First bad bridge in the corrected claims: none found.** The earlier bad
bridge was transfer of missing-prime rationality/RH to retained \(B_i\); the
repair removes it and substitutes the correct genus-dependent identity.

**Surviving suffix:** all displayed claims in the corrected result survive
within their stated scope: the degree-four map and complete pole divisor for
every actual prime, the marked retained index-three data, missing-prime
rational RH, retained-prime genus-dependent RH, and the curve-only arbitrary-
degree control.

**Remaining source adapter, stated exactly:** derive from the same original
\((P,Q)\) and full Jacobian a genus/branch adapter for retained \(B_i\),
controlling the smooth completion of the actual retained source curve, its
points added at infinity, and the divisor of normalized parameter \(z\)
there; equivalently constrain \(g_{B_i}\) and the full ramification partition
of \(\bar q_{B_i}\), including \(z=\infty\), while preserving every other
prime and all contact/divisor terms.

No upper bound on actual \(\delta_B\), pole support, or pole indices is shown;
no actual realization of \(q_n\), m=9 exclusion, source counterexample, or
JC2 conclusion is claimed.
