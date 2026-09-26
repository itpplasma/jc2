# Finite-normalizer criterion for the decoded source pair

## Result

For the decoded Keller pair \(F=(P,Q)\), put

\[
R=\mathbb C[P,Q]\subset S=\mathbb C[x,y],\qquad
K=\operatorname{Frac}(R),\quad L=\operatorname{Frac}(S),
\]
and let \(A\) be the integral closure of \(R\) in \(L\). The coordinate-ring map is
\[
F^*:R\longrightarrow S,\qquad P\mapsto P(x,y),\quad Q\mapsto Q(x,y),
\]
so geometrically \(F:X=\operatorname{Spec}(S)\to Z=\operatorname{Spec}(R)\). Since \(J(P,Q)=\kappa\ne0\), \(P,Q\) are algebraically independent and \(L/K\) is finite of degree \(\mu\).

The exact criterion is
\[
F\text{ is finite}
\iff S\text{ is integral over }R
\iff x,y\in A
\iff S=A.
\]

Indeed, finiteness of \(F\) makes \(S/R\) integral, hence \(S\subseteq A\). Also \(S=\mathbb C[x,y]\) is integrally closed in \(L\), so every element of \(A\), being integral over \(R\subseteq S\), is integral over \(S\) and belongs to \(S\). Thus \(A=S\). Conversely, if \(A=S\), finiteness of normalization for the finite-type \(\mathbb C\)-domain \(R\) gives that \(S\) is finite over \(R\), so \(F\) is finite.

The normalization map \(\nu:Y=\operatorname{Spec}(A)\to Z\) is finite independently of whether \(F\) is finite. It represents the polynomial source precisely when \(A=S\). If \(A\ne S\), the source coordinates do not both extend as regular functions on this finite normalizer; a negative divisorial valuation of \(x\) or \(y\) on \(Y\) records an affine pole. Thus finiteness of normalization alone gives no finiteness conclusion for \(F\).

## General ring counterexample only

Take \(P=x\), \(Q=xy\). Then \(R=\mathbb C[x,xy]\cong\mathbb C[u,v]\) is normal and \(K=L=\mathbb C(x,y)\), so \(A=R\). But \(y\notin R\), hence \(S\ne A\) and the map is not finite. This illustrates the ring-theoretic distinction only; it is not a Keller pair and is not a counterexample in the literal RNS source class.

## Relation to the archived RNS evidence

Packet 25 gives \(\mu=[L:K]\) and a generic target open over which the Keller map is finite etale of degree \(\mu\); it does not assert global finiteness. Packets 42/43 and review 52 work on the normalizations \(\bar C_i\) of the individual source factors \(T_i=0\), with the component function \(z\) satisfying \(P=z^r, Q=\beta z^s\). Their adjunction identity measures clean-contact ramification on those curves. The finite map \(z:\bar C_i\to\mathbb P^1\), and the resulting divisor relation, do not establish \(A=S\) for the two-dimensional source. Review 52 leaves the required source-global exclusion open.

## Next test and scope

For the actual literal RNS pair, construct or characterize the full normalizer \(A\) of \(R\) in \(L\), and test whether both original source coordinates \(x,y\) lie in \(A\). Equivalently, on the normal affine surface \(Y=\operatorname{Spec}(A)\), check their valuations at every codimension-one prime: nonnegative valuations everywhere give \(x,y\in A\) and hence a finite polynomial map; a negative valuation gives an affine pole and disproves finiteness. This must use the complete source and its boundary data, not just the normalizations of selected \(T_i\). No claim that the test can currently be decided from the reviewed RNS identities, and no RNS counterexample or JC2 closure is claimed.

## Provenance

All archived paths below are at commit `c63b7036a0d3ce3ff2b20e36649fd5b22a43c7d7`; each SHA-256 was checked against the retrieved blob.

- `research/frontier-parallel-20260920/B0/25-translation-stable-rns-and-generic-equilibrium-fibre.md` — `e38d9564c993919dbc953243960711072e9b8345185318503481520b632c4cd7`
- `research/frontier-parallel-20260920/B0/42-global-cross-factor-adjunction.md` — `64c8ac7bd66c5056dfe26553352bce66b219f78ee41ededb862db7d8055dd2dd`
- `research/frontier-parallel-20260920/B0/43-independent-review-cross-factor-adjunction.md` — `5b7c9a4a5bef60314471e7429992d73ee825e65a09d77259fd7fc95ef3835ae1`
- `research/frontier-parallel-20260920/B0/52-luna-review-adjunction-sign-strata.md` — `124617dd77eb08853a97988d69c646786efe0d24d62c462308a287afd04d84ec`
