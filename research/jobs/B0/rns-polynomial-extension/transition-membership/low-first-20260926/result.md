# Matched-center transition law for literal RNS

**Outcome:** genuine narrowing; the exact transition is proved for centers
with the same target image. No source-global sign or elimination theorem is
obtained.

## Statement and proof

Let \(F=(P,Q)\) be the literal RNS map, and for a source center
\(a=(a_1,a_2)\) write

\[
 F_a(w)=F(w+a)-F(a),\qquad T_a=Q_a^r-\beta^rP_a^s.
\]

For two centers \(a,a'=a+d\) in the same fiber, \(F(a')=F(a)\). Therefore

\[
 F_{a'}(w)=F(w+a+d)-F(a')=F_a(w+d),
 \quad T_{a'}(w)=T_a(w+d).
\]

Thus the source translation \(\tau_d(w)=w+d\) identifies the complete
polynomials, not just their normal jets. It carries each irreducible factor
of \(T_a\) to the corresponding factor of \(T_{a'}\), and carries
\(H_i=T/T_i\), the factor normalization, the residue differential
\(\eta_i\), and all contact and ramification data with it. Since the
translation has identity linear part, the residue differential is transported
without a scalar. The induced source automorphism also transports marked
source valuations. In particular,

\[
 \operatorname{ord}_p(\eta_i)-\operatorname{ord}_p(H_i)
\]

is unchanged at corresponding points. This applies among the \(\mu\) points
of the generic fiber in packet 25.

For centers with different images, set \((p,q)=F_a(d)\). The exact law is

\[
 P_{a'}=P_a\circ\tau_d-p,
 \qquad Q_{a'}=Q_a\circ\tau_d-q.
\]

Then \(T_{a'}=(Q_a\circ\tau_d-q)^r-\beta^r(P_a\circ\tau_d-p)^s\);
additive binomial terms generally change its factorization. The evidence does
not provide a same-factor normalization/contact transition in this case.

## Scope and first gap

Matched-center charts form an exact transition system over one target fiber,
but they copy each adjunction defect unchanged. They cannot force positive
finite defect to vanish. The archived review identifies the first unsupported
implication as: the full polynomial Keller source forces total positive finite
defect to vanish or be balanced using all factors and the complete source
boundary tree. At transverse clean contacts, the reviewed formula gives
\(\Delta=e-1\), and the reviewed lower bound ensures some positive defect for
a nonbirational survivor.

## Next distinct test

Use the literal RNS support and the complete source boundary tree to compute
the aggregate divisor contributions of \(\eta_i/H_i\) at infinity across
all factors. Test whether these support-constrained contributions yield a
signed global relation with the positive clean finite defects beyond the
tautological total-degree/Riemann--Hurwitz identity. This must retain the same
source and factorization; a separate-factor estimate or another finite-jet
row does not answer it.

## Provenance and nonclaims

- `25-translation-stable-rns-and-generic-equilibrium-fibre.md`, immutable
  source `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7:`
  `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md`;
  SHA-256 `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`.
- `42-global-cross-factor-adjunction.md`, same immutable source commit and
  path `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md`;
  SHA-256 `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`.
- `43-independent-review-cross-factor-adjunction.md`, same immutable source
  commit and path
  `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md`;
  SHA-256 `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`.
- Archived Luna review supplied at `/tmp/jc2-low-first-20260926/B0-archived-review.md`,
  SHA-256 `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`;
  its cited primary evidence is at immutable source commit
  `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`.

No global sign, B0 closure, or JC2 conclusion is claimed. No repository state,
proof graph, queue, or Git history was changed.
