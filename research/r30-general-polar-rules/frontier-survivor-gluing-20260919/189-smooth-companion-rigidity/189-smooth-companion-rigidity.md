# Smooth retained companion rigidity

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**
This packet is a downstream corollary of the reviewed retained-companion
Hurwitz record (packet 188). It isolates a useful Y1/Y2 filter; it is not a
source-uniform contradiction and it does not prove JC2.

## Scoped theorem

Use the notation of packet 188. Assume that, for every finite target point
\(v\) in the image of the boundary part \(\overline C_i\cap Z\), every boundary
point \(z\in\pi^{-1}(v)\cap Z\) has a smooth selected image branch at \(v\)
(equivalently, its selected multiplicity is \(m_z=1\)). This all-branches
hypothesis is stronger than smoothness of \(D_i\) alone: Corollary 7.5 of
`docs/generic-fiber-mordell-weil.md` sums over all boundary points above v,
so a singular image branch from another target component at the same v
cannot be discarded. Under the stated hypothesis Corollary 7.5 gives

\[
\sum_{z\mapsto v}b_j(t_z)=0
\]

at every such finite target value \(v\), hence every own-branch correction for
\(j\to i\) vanishes. There are no other branches of \(D_i\) at a smooth point,
so the companion Hurwitz record has no finite ramification either.

Let \(\widehat C_{i,l}\to\mathbf A^1_{t_i}\) be a connected component of the
finite closure normalization, of degree \(n_l\). Compactify it and apply tame
Riemann--Hurwitz. With no finite ramification, the contribution at infinity is
at most \(n_l-1\), so

\[
2g_l-2\le -2n_l+(n_l-1)=-n_l-1.
\]

Because \(g_l\ge0\), this forces \(n_l=1\). Consequently every nonempty
retained component is an affine line mapping isomorphically to
\(\mathbf A^1_{t_i}\), and

\[
\mu-m_i=\#\{\text{retained companion components over }D_i\}.
\tag{SC-R}
\]

Moreover, a finite retained/missing endpoint over a smooth point of (D_i)
would give a boundary point of \(\overline C_i\) with \(b_j(t)>0\), contradicting
the vanishing above. Thus any retained/missing endpoint supplied by the Y2
premise must lie over a singular (multibranch) point of the selected target
component. This is a filter, not a claim that every nonproper component has a
retained sheet or that every singular point yields a contradiction.

## Proof boundary

The only new step after packet 188 is the elementary Hurwitz estimate. The
vanishing of (b_j(t)) is exactly the quoted Suzuki consequence in Corollary
7.5, applied with \(m_z=1\) for every boundary point above the relevant \(v\); this
all-branches qualification is essential because the corollary is an aggregate
inequality. The support statement for finite ramification is Proposition 7.1.
The argument does not assume that the affine companion is finite before taking
its closure, and it keeps infinity separate.

If \(\mu-m_i=0\), the theorem says nothing about a retained companion. If the
target component is singular, cross-branch terms and positive corrections may
occur and this packet does not bound them. The first unsupported implication
remains the source-uniform construction of a complete companion record and a
global contradiction from the singular endpoint.

## Exact controls

The checker verifies the Hurwitz inequality for arbitrary component degrees,
the power-cover model \(s\mapsto s^e\), the smooth-versus-singular correction
profiles, and rejection of a positive correction on a smooth selected branch.
It is an arithmetic/curve control only; it does not construct a Keller source.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/189-smooth-companion-rigidity/check_smooth_companion_rigidity.py
```
