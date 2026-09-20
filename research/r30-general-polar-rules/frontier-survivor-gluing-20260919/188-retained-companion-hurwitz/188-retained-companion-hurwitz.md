# Retained companion and point-correction Hurwitz record

20 September 2026. **AUTHOR-PROOF; independent Luna review required.**
This packet isolates the retained-companion calculation in
`docs/generic-fiber-mordell-weil.md`, Sections 7.1--7.5. It is a reusable
same-source yellow input for Y1/Y2 gluing. It is not a source-uniform
missing-divisor contradiction and it does not prove JC2.

## Scoped theorem

Let (F=(P,Q):U=mathbf A^2	o Y=mathbf A^2) be a polynomial Keller map in
generic target coordinates, let (X	o Y) be the finite normalization of the
target in (mathbf C(x,y)), and let (D_isubset Y) be an irreducible
nonproper-value curve. Write (mathbf A^1_{t_i}	o D_i) for its normalization
and

\[
C_i=F^{-1}(D_i)\cap U.
\]

If (E_j) are the missing boundary components over (D_i), put

\[
m_i=\sum_{j\to i}e_jf_j,
\]

where (e_j) is the divisorial ramification index and (f_j) the residue
degree. Then:

1. (C_i	o D_i) is étale. The normalization of (C_i) is
   (C_i\times_{D_i}\mathbf A^1_{t_i}), an étale (not necessarily finite)
   curve over (mathbf A^1_{t_i}). This is the base-change statement; it does
   not silently assume that the nonproper restriction is finite.
2. If \(\overline C_i\subset X\) is the closure of the retained companion and
   \(\widehat C_i\) its normalization, then
   \(\widehat C_i\to\mathbf A^1_{t_i}) is finite of degree
   \(\mu-m_i\), where \(\mu=[\mathbf C(x,y):\mathbf C(P,Q)]\). Its finite
   ramification is supported over boundary points (z\in E_j) with
   (j\to i); the point at (t_i=\infty) is kept as a separate Hurwitz term.
3. For a boundary point (z=\nu_j(t)), let (\tau=t) be the selected branch
   of (D_i) at (\pi(z)). If (B(z,\tau)) is the total local degree of
   \(\widehat C_i\) over ((z,\tau)), and (\beta(z,\tau)) is the number of
   points above it, then the own-branch correction in the normalization budget
   is

   \[
   b_j(t)=B(z,\tau)=\sum_{\xi\mapsto(z,\tau)}e_\xi.
   \]

   In particular (b_j(t)=0) exactly when no retained branch reaches (z) on
   the selected image branch. For another branch \(\tau'\ne\tau\) through the
   same target point, (B(z,\tau')-\beta(z,\tau')) is a genuine cross-branch
   Hurwitz contribution and is not included in (b_j(t)).

Writing \(\widehat C_i=\bigsqcup_l\widehat C_{i,l}\) with compactified genera
\(g_{i,l}\) and degrees \(n_{i,l}\), tame Riemann--Hurwitz gives

\[
\sum_l(2g_{i,l}-2)
=-2(\mu-m_i)
+\sum_{z,\tau}\bigl(B(z,\tau)-\beta(z,\tau)\bigr)
+\sum_{\xi\mid t_i=\infty}(e_\xi-1).
\tag{RC-H}
\]

For an own branch, \(B(z,\tau)=b_j(t)\), so its actual Hurwitz summand in
(RC-H) is \(b_j(t)-\beta(z,\tau)\). Nodal or multibranch target points can
contribute additional cross-branch terms \(B(z,\tau')-\beta(z,\tau')\);
dropping those terms is not legal.

## Proof and scope boundary

The proof is the base-change argument in `docs/generic-fiber-mordell-weil.md`,
Proposition 7.1, together with the finite retained-degree identity (B7) in
`docs/normalization-boundary-budget.md` and tame Riemann--Hurwitz on the
normalizations. Étaleness of (C_i\to D_i) comes from the Keller identity on
the affine source. The degree is the total generic source degree (mu) minus
the missing boundary degree (m_i). Finite ramification can only occur where
the closure leaves the affine étale locus, while infinity is included
separately.

The companion is allowed to be disconnected. The open companion over the
affine normalization need not be finite: a model (s\mapsto s^e) on
\(\mathbf A^1_s\setminus\{0\}\to\mathbf A^1_t\setminus\{0\}\) is étale, while
its finite closure has ramification at (t=0). This is why the theorem uses
the closure normalization for degree and Hurwitz rather than asserting a
finite étale map over the whole affine line.

The exact checker exercises this distinction for arbitrary positive ramification
indices, separate own/cross branch labels, and the pointwise correction bound

\[
\sum_{z\mapsto v}b_j(t_z)
\le
\sum_{z\mapsto v}e_jk_j(t_z)(m_z-1),
\tag{RC-B}
\]

which is the quoted-Suzuki consequence (Corollary 7.5), not an additional
claim that all corrections vanish.

The packet does **not** provide the missing adapter from an arbitrary
hypothetical Keller source to complete branch labels, (B(z,\tau)), and a
nontrivial global contradiction. The first unsupported implication remains

\[
\text{actual nonproper Keller source}
\Longrightarrow
\text{incompatible source-labelled companion/Hurwitz record}.
\]

No JC2 conclusion follows.

## Replay

```text
PYTHONDONTWRITEBYTECODE=1 python3 \\
  research/r30-general-polar-rules/frontier-survivor-gluing-20260919/188-retained-companion-hurwitz/check_retained_companion_hurwitz.py
```
