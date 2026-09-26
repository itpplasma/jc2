# Source-normal-form review — 2026-09-26

## Result

**Narrowing / scoped no-go.** A source translation by itself is covariant with the complete cross-factor adjunction data, so it does not simplify the joint defect. The source translation plus target recentering of B0/25 retains literal RNS support, but changes the cusp-contact polynomial and generally does not preserve the original factor and boundary marking. B0/42 applies again to the newly factored polynomial, with recomputed marks; this yields no sign estimate.

For source translation \(\Theta(x,y)=(x+a,y+b)\), put \(P_0=P\circ\Theta\), \(Q_0=Q\circ\Theta\), \(T_0=Q_0^r-\beta^rP_0^s=T\circ\Theta\). Then each \(T_{i,0}=T_i\circ\Theta\), \(H_{i,0}=H_i\circ\Theta\), and \(z_0=z\circ\Theta\); the residue differential is transported by \(\Theta\). Since \(J(\Theta)=1\), the exact B0/42 identity transports unchanged:

\[
H_{i,0}\,dz_0=\kappa\beta^{r-1}z_0^{(r-1)(s-1)}\eta_{i,0}.
\]

All divisor orders and finite ramification contributions are preserved under this isomorphism (and the induced transport of boundary valuations).

For the B0/25 recentering, with \(A=P(a,b)\), \(B=Q(a,b)\),
\[
P_1=P_0-A,\quad Q_1=Q_0-B,\quad T_1=(Q_0-B)^r-\beta^r(P_0-A)^s.
\]
In general \(T_1\ne T_0\). On an old factor, where \(P_0=z^r\), \(Q_0=\beta z^s\), the new polynomial restricts to
\[
(\beta z^s-B)^r-\beta^r(z^r-A)^s,
\]
which is not identically zero for generic \((A,B)\). Thus old factors/contacts cannot simply be declared to be the new factors/contacts. B0/25 proves the new pair remains literal RNS; B0/42's identity can be applied to its actual new factors, not used to identify them with the old marking.

## Scope and first gap

This rules out the proposed translation/recentering as a simplification that simultaneously retains the old full factor/boundary marking. It does not rule out other source normal forms or a useful relation between the two recomputed divisor systems.

The first unsupported step in a closing argument is either (i) identifying the old marked factors/contacts with those of \(T_1\), absent a divisor comparison, or (ii) deriving \(\operatorname{ord}_p(\eta_i)\leq\operatorname{ord}_p(H_i)\) (or an aggregate substitute) from the transformed equations. B0/52 says positive finite ramification survives the reviewed generic-centred setting and that this sign is itself source-global.

## Next distinct test

On each old normalization, compute the zero divisor of
\[
F_{A,B}(z)=(\beta z^s-B)^r-\beta^r(z^r-A)^s
\]
and its orders at the old finite contacts and boundary points. Compare these restrictions with the factorization of \(T_1\), including multiplicities. This directly tests whether any common-refinement or aggregate divisor relation transports the full marking; do not infer an adjunction sign from total divisor degree alone.

## Sources and provenance

All archived sources below were retrieved read-only with `git show` from commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; listed SHA-256 values were computed on the retrieved bytes.

- `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md` — `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`.
- `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md` — `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`.
- `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md` — `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`.
- `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` — `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`.

No nonclaims of B0/JC2 closure, no proof of a source-global sign, and no claim about arbitrary nonlinear source automorphisms. No repository or Git state was changed.
