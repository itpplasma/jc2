# R30 note 19 — q=3 `[2,2,2]` generic two-zero g5/g6 saturation

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; independent
review pending.** This note records a bounded generic-position closure for the
literal packet-13 two-zero stratum. The full q=3 frontier and JC2 remain
**OPEN**. Companion checker:
`check_q3_two-two-two_two_zero_g56_generic.py`.

## Full-scope goal and exact scope

Use the literal \([2,2,2]\) packet

\[
 W=(u-a)(u-a-h)(u-a-k),\qquad A_0=W^2,\qquad
 B_0=b(u-a)(u-a-h),
\]
with \(b\,h\,k(h-k)\ne0\), \(\lambda=b_1+d_0\ne0\), the packet-13 bands,
the submersion hypothesis, and the fixed opposite-face budget 24. The
third root \(a+k\) is a nonzero \(B_0\)-root.

This note treats the generic simple-zero pivot
\[
 h\,k(h-k)(h-2k)\ne0.
\]
It excludes only the explicit midpoint/rank-drop position \(h=2k\), the
root-collision strata, \(h=0\), \(b=0\), and the illegal leakage
\(\lambda=0\). No condition on the absolute position \(a\) is imposed.
The midpoint \(h=2k\) remains a separate stratum; it is not removed by a
generic-dimension assertion.

The preceding exact bridge in note 17 gives
\[
 I_a+I_{a+h}=23,\qquad I_a,I_{a+h}\ge6,
\]
and hence simultaneous \(g_5=0\) at the two \(B_0\)-zeros. Here \(I_\rho\)
is the order of \(G=4\Psi-s\Psi_s\) on the smooth critical graph at
\(u=\rho\). The present note supplies the next exact contact filter and a
separate genus/intercomponent contradiction for the only remaining
allocation.

## 1. Position-honest normalization

Set
\[
 u=h\tilde u,\quad a=h\tilde a,\quad k=h\tilde k,\quad
 b=h^{7/2}\tilde b,\quad s=h^{1/2}\tilde s .
\]
The literal packet reconstruction has weights
\[
 A_0:h^6,\quad B_0:h^{11/2},\quad C_0:h^5,\quad
 D_0:h^{9/2},\quad E_0:h^4.
\]
Therefore \(\Psi=h^6\widetilde\Psi\) and every vanishing contact equation is
unchanged after putting
\[
 p=\frac ah,\qquad q=\frac kh,\qquad T=\frac{b^2}{h^7}.
\]
A square root of \(h\) is used only to explain the scaling; the resulting
equations lie in \(\mathbb Q[p,q,T]\), so the normalization is independent of
that choice. The generic conditions become
\[
 T\,q(q-1)(2q-1)\ne0.
\]
This is a change of variables in the fixed packet, not a claim of translation
or position invariance for another packet family.

The checker works with \(h=1\), renames \(p\) as \(a\) and \(q\) as \(k\),
and reconstructs \(A_0,B_0,C_0,D_0,E_0\) from the literal packet. At the
two simple \(B_0\)-zeros it solves \(J_2=J_3=0\). The pivot is
\[
 \frac{1-2k}{2k^2(1-k)^2},
\]
equivalently the unnormalized determinant
\[
 -\frac{b\,h^2(h-2k)}{2k^2(h-k)^2}.
\]
No \(\lambda\), \(a\), \(a+1\), or leading coefficient is divided out.

## 2. Exact residual system

The checker computes the critical graph through the order needed for \(g_5\)
and \(g_6\), composes the literal \(G=4\Psi-s\Psi_s\), and takes primitive
numerators over \(\mathbb Q[a,k,T]\). In the order
\[
 (g_{5,a},g_{6,a},g_{5,a+1},g_{6,a+1}),
\]
the exact fingerprints are

\[
\begin{array}{c|ccc}
 & \deg_{\rm total} & \#\text{terms} & \deg_T\\ \hline
g_{5,a} &20&63&2\\
g_{6,a} &30&180&3\\
g_{5,a+1}&20&66&2\\
g_{6,a+1}&30&179&3
\end{array}
\]

The only nonconstant denominator factors in the rational contact
coefficients are \(k\), \(k-1\), and \(2k-1\). The packet leakage is
\[
 \frac{\lambda}{b}
 =\text{(a nonzero rational unit on the generic chart)}\cdot
 L,\qquad
 L=4a(a+1)k^3(1-k)^3+T(1-2k).
\]
The checker obtains the primitive numerator \(-L\) directly from the
reconstructed packet. Thus the legal saturation divisor is
\[
 D=T\,k(k-1)(2k-1)L. \tag{1}
\]
In particular, all absolute positions \(a\) remain in the system, and no
leakage or rank-drop factor is silently inverted.

Introduce \(z\) and form the exact characteristic-zero ideal
\[
 {\cal I}=\left\langle
 g_{5,a},g_{6,a},g_{5,a+1},g_{6,a+1},\ zD-1
 \right\rangle
 \subset\mathbb Q[z,T,a,k].                                      \tag{2}
\]
The checker writes these five integer polynomials to the msolve input format
and runs msolve with characteristic line \(0\). The output is
\[
 \texttt{[-1]},
\]
meaning no solution in an algebraic closure of \(\mathbb Q\). This is an
exact characteristic-zero saturation result, not a finite-field replay or a
generic-dimension inference. Re-running the checker from a clean checkout
regenerates the packet and the five input polynomials; it does not read the
Astra scratch system.

Consequently, on the legal generic chart, the two simple \(B_0\)-zeros cannot
simultaneously satisfy \(g_5=g_6=0\) at both roots.

## 3. Contact allocation after the exact filter

The note-17 bridge supplies \(I_a+I_{a+h}=23\) and \(I_a,I_{a+h}\ge6\).
At each root, \(g_5=0\) gives \(I_\rho\ge6\), while \(g_6\ne0\) gives
\(I_\rho=6\). If both \(g_6\)'s were nonzero, the budget would give
\(I_a+I_{a+h}=12\), impossible. The exact saturation (2) rules out both
\(g_6\)'s being zero. Therefore, up to exchanging the two roots, the only
remaining contact allocation is
\[
 (I_a,I_{a+h})=(6,17).                                      \tag{3}
\]

## 4. Genus/intercomponent contradiction for \((6,17)\)

This is a separate geometric lemma, using only the packet fiber data already
checked in note 17.

Choose \(K_{\rm high}\) to be the \(s^4\)-coefficient of the critical value
at the order-17 root. On the compactified fiber
\[
 F_{K_{\rm high}}:\quad \Psi(s,u)-K_{\rm high}s^4=0
\]
(or equivalently \(P-K_{\rm high}=0\) in the \((x,u)\)-chart), the order-17
point has local Morse form
\[
 y^2+\eta s^{17},\qquad \eta\ne0,
\]
so it is unibranch with \(\delta=8\). At the order-6 root, if its \(s^4\)
critical-value coefficient were also \(K_{\rm high}\), its local delta would
be \(3\), giving away-corner delta at least \(8+3>10\), contrary to the
note-17 capacity. Hence the coefficients differ there, and the local form
starts as \(y^2+\eta' s^4\); its delta is exactly \(2\), with intercomponent
intersection multiplicity at most \(2\). At the third root \(a+k\),
\(B_0(a+k)=b\,k(k-h)\ne0\), so the fiber is smooth and contributes no
intercomponent intersection.

The fiber has bidegree \((4,6)\), arithmetic genus \(15\), corner delta \(6\),
and at most two global components. The two marked deltas already equal the
away-corner capacity \(10\). If the fiber were irreducible, the normalization
formula would give total delta at most \(15\), contradicting
\(6+8+2=16\). Thus it has exactly two components and no further singularity
or intercomponent intersection.

For completeness, the exact corner expansion from note 17 has
\[
 H(X,X^2)=X^{12}(-K+\lambda X+\cdots),\qquad
 H_V(X,X^2)\in X^8\mathbb C[X],\qquad H_{VV}(0,0)=2.
\]
Here \(K=K_{\rm high}\ne0\), since \(K=0\) has only one corner branch and
would force the preceding irreducible contradiction. The two corner branches
have \(V=X^2+O(X^3)\) and separate at order \(X^6\); hence each component has
\(x\)-degree \(2\). If their \(u\)-degrees are \(e_1,e_2\), then
\(e_1+e_2=6\), and the intersection number on
\(\mathbb P^1_x\times\mathbb P^1_u\) is
\[
 (2,e_1)\cdot(2,e_2)=2e_1+2e_2=12.
\]
The corner accounts for \(6\) of these intersections. The order-17 point is
unibranch, the order-6 point accounts for at most \(2\), and the third root is
smooth. There is therefore no place for the remaining six intersections.
This contradiction excludes (3) on the generic chart.

## Status, failure criterion, and nonclaims

Subject to the literal packet reconstruction, submersion, fixed 24-unit
budget, and the checked compactified-fiber hypotheses, the generic
\(h\,k(h-k)(h-2k)\ne0\) two-zero \([2,2,2]\) stratum is excluded by the
position-honest bridge, the exact QQ saturation (2), and the
genus/intercomponent lemma above. The note is an author result awaiting
independent review.

The midpoint/rank-drop stratum \(h=2k\) is not covered by (2); note 17's
midpoint calculation records legal simultaneous \(g_5\) survivors with a
nonzero \(g_6\) at its tested positions, but does not provide this generic
certificate. Root collisions, \(b=0\), \(\lambda=0\), one-zero/double-zero
strata, other multiplicity partitions, finite fields, and unrestricted JC2
are outside scope. A failure of the msolve replay, a legal root of (2), or an
unaccounted intercomponent intersection would invalidate this bounded
generic-position conclusion and is the next review target.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_g56_generic.py
```

The note-17 bridge and corner identities replay independently with

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py
```
