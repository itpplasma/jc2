# G07: log Kodaira dimension on the finite-etale open pair

**Mode:** FALSIFY one proposed separator; bounded pilot.  
**Result:** the log-Kodaira-dimension equality for the open cover is not a
plane-source discriminator. The Dubouloz–Palka pseudo-plane self-map satisfies
the same equality. No covering hypothesis is removed.

## Claim and exact scope

Let (F=(P,Q):\mathbb A^2\to\mathbb A^2) be a plane Keller map, let
(S_F\) be its nonproper-value set, and put

\[
 U_F=\mathbb A^2\setminus S_F,\qquad
 V_F=\mathbb A^2\setminus F^{-1}(S_F).
\]

The restriction (F:V_F\to U_F) is finite étale of degree
\(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\).  The selected invariant is the
logarithmic Kodaira dimension \(\bar\kappa(W)\) of a smooth
quasi-projective surface (W), defined as the Iitaka dimension of
\(K_{\bar W}+D_W\) on a smooth projective SNC compactification
\((\bar W,D_W)\).  The conclusion is

\[
                         \bar\kappa(V_F)=\bar\kappa(U_F).
\]

This conclusion uses only that the restricted map is finite étale. It is not
an extra plane-source condition.

## Compatible compactification and boundary ledger

Start on the target plane with \(\mathbb P^2\), and let
\(D_U\) be the reduced union of the line at infinity and the projective
closure of (S_F). Resolve this boundary to SNC by blowups centered on the
boundary. Call the resulting smooth pair \((\bar U,D_U)\). Normalize
\(\bar U\) in the source function field \(\mathbb C(x,y)\), using the field
inclusion induced by this very (F^*:\mathbb C(P,Q)\hookrightarrow
\mathbb C(x,y)\). This gives a finite normal compactification
\(\bar V_0\to\bar U\); over (U_F), it is exactly (V_F\to U_F\), since
that restriction is finite and (V_F) is normal. Thus its boundary is the
full reduced inverse image of (D_U). Resolve \(\bar V_0\) only over that
boundary to obtain a smooth SNC compactification of (V_F\).

At the generic point of a target boundary component, choose a local parameter
\(t\). For a source boundary component above it with ramification index
\(e\), the local valuation has \(t=s^e\cdot\text{unit}\). The canonical
ramification coefficient is (e-1), the pullback boundary coefficient is
(e), and the reduced source boundary coefficient is (1). Hence the
log-pair discrepancy in that valuation is

\[
                (e-1)+1-e=0.
\]

This calculation requires that the source boundary be the **full reduced
inverse image** of the target boundary and that the cover be unramified off
it. There is no branch divisor over (U_F), because the map there is
etale. In characteristic zero the codimension-one ramification coefficient
is exactly e-1. Consequently, in codimension one,
\[
 K_{\bar V_0}+D_{V_0}=\pi^*(K_{\bar U}+D_U),
\]
as Weil divisors (the right side is Cartier). The equality is for the log
pair; it does not assert that the ordinary canonical divisors have zero
ramification. This crepant finite pullback makes the normal source pair
log-canonical; resolving it over the boundary computes the same log
Kodaira dimension.

For the resolution and for any other smooth SNC completion of the same open
surface, the blowup ledger is explicit. If \(\pi:\bar W'\to\bar W\) blows
up a boundary point through (r) SNC boundary branches, where (r=1) at a
smooth boundary point and (r=2) at a crossing, and (D'\) is the reduced
total transform, then
\[
 K_{\bar W'}+D'=\pi^*(K_{\bar W}+D)+(2-r)E.
\]
For (r=1) this adds (E), but \(\pi_*\mathcal O(mE)=\mathcal O\) for
every (m\ge0), so it changes none of the log-plurigenus spaces. For (r=2)
the log divisor is exactly pulled back. Centers in the interior are excluded:
they would change the open surface. These formulas give the required
boundary-supported resolution accounting, including infinitely-near SNC
centers.

Since a finite surjective pullback preserves Iitaka dimension, the log-pair
formula yields \(\bar\kappa(V_F)=\bar\kappa(U_F)\). The same proof applies
to any connected finite-etale cover of smooth quasi-projective surfaces.

## Adverse control: Dubouloz–Palka pseudo-plane

Take (X=S(n,n,1)), (n\ge2), in the presentation
\[
 X=\operatorname{Spec}\mathbb C[u,q,r]/(q^n-u-u^2r),
 \qquad u(1+ur)=q^n.
\]
The cited Dubouloz–Palka paper gives nonproper etale endomorphisms
\(\phi:X\to X\) (Theorem C; the pseudo-plane form is equation (5.1)). Pick
one of its nontrivial maps, let (S_\phi\) be its nonproper-value set, and
put
\[
 U_X=X\setminus S_\phi,\qquad
 V_X=X\setminus\phi^{-1}(S_\phi).
\]
Removing the nonproper values makes the quasi-finite etale restriction
\(V_X\to U_X\) proper, hence finite etale; it is a nontrivial cover for the
chosen map. To make the compactification explicit, choose a smooth SNC
projective completion \((\bar X,D_\infty)\) of (X), resolve the union of
\(D_\infty\) with the closure of (S_\phi) to compactify (U_X), and
normalize that target completion in \(\phi^*\mathbb C(X)\). Its open over
\(U_X\) is exactly (V_X). The ramification and boundary-blowup ledger is
the same one above. The same log-pair construction gives
\[
                         \bar\kappa(V_X)=\bar\kappa(U_X).
\]
Thus the exact proposed invariant has the same open-cover consequence on the
pseudo-plane control. This does not calculate the individual values of
\(\bar\kappa(U_X)\) or \(\bar\kappa(V_X)\), and does not infer that they
equal \(\bar\kappa(X)\).

The control satisfies: smooth affine surface; nonproper etale self-map;
finite etale restriction after removing the nonproper locus; and the same
log-Kodaira equality. It does **not** supply a map between affine planes or
two polynomial coordinates in one \(\mathbb C[x,y]\) with constant
Jacobian, and it is not a Keller realization or a JC2 counterexample. The reviewed D0 handoff records \(\pi_1(X)=\mathbb Z/n\mathbb Z\)
and explicitly distinguishes these self-maps \(X\to X\) from the missing
map \(X\to\mathbb A^2\).

## Verdict, first gap, and non-claims

The invariant is retired only as a proposed discriminator / route to deleting
a universal covering hypothesis. Finite-etale log-Kodaira equality is true
for the Keller open pair, but it is already true for the adverse
pseudo-plane pair, so it supplies no source-plane-specific exclusion.

The first missing datum is the **joint plane-boundary valuation data of the
same two polynomial coordinates**. The reduced log boundary and its
log-canonical divisor forget the ordered pole vectors
\((v_E(P),v_E(Q))\), their common origin in \(\mathbb C[x,y]\), and their
incidence with the line at infinity and every component over \(S_F\). A
useful refinement must constrain that labeled data using the full polynomial
map and show that the pseudo-plane control cannot satisfy the resulting
condition. No such refined condition is proved here.

**Surviving conditional suffix:** if an independent plane-source theorem
constrains those labeled boundary valuations, it may still feed a covering
obstruction. The log-Kodaira calculation neither supplies nor contradicts
such a theorem.

**Non-claims:** no value of the log Kodaira dimension of either open surface
is computed; no implication from finite etale to degree one; no exclusion of
any Keller source; no JC2 result; no update to authoritative proof status.

## Source and provenance

The primary-literature control is pinned in `docs/literature.md` to
Dubouloz–Palka, arXiv:1701.01425v2, equation (1.1), Theorems A–C and
Corollary 1.2 (pp. 2–3), and Lemma 2.16 (p. 9). The repository's audited
surface comparison is `research/autonomous-20260922/literature-surfaces-topology/audit.md`;
the exact identification \(X_n=S(n,n,1)\) and separation of self-maps from
maps to the plane are in
`research/frontier-parallel-20260920/D0/21-terminal-pseudoplane-equivalence-and-handoff.md`,
with its independent scoped review beside it. No PDF was downloaded or
duplicated; these pinned primary-source statements had already been read in
the repository literature audit.
