# 156 — Y6 native/local dual adapter screen

19 September 2026. **AUTHOR-DERIVATION / EXACT ADAPTER CONTROL.** This note
tests whether the reviewed local cyclic dual in notes 140/142 can be lifted to
the complete native mate pencil. It does not redo the local dual, edit project
dashboards, or claim a source-uniform obstruction.

## Frozen inputs and terminal question

The current base is `main@15a44ffe`. The consumed inputs have these hashes:

| input | SHA-256 |
|---|---|
| `140-native-rns-dual-discovery/140-native-rns-dual-discovery.md` | `551333e41a31a0a30c3a7e5ffc091373d6ea58cb27df44c480f70678dde73ee4` |
| `140-native-rns-dual-discovery/check_mixed_resonant_dual.py` | `ff1c8ce4595e088499357448c297c6a4ec7e01245bb1e29e62c990821d3de61c` |
| `142-native-rns-dual-review/142-native-rns-dual-review.md` | `17d0e821b546164f6f2ca57067f3919c6487ad82f8d598d8caa9c042aecf2599` |
| `native-mate-pencil-and-source-bridge-20260919.md` | `7f3150c983f21ff9d4144281afd4a7fc21e34a79b1b891c5da4c6c78620a72c4` |
| `native_mate_pencil.py` | `68f062d7190c07ba2c562905bdb5eb7dc5f22fb437830b84d53f94e999ec5d8a` |

The exact question is whether the local functional
\(\ell_c C_{\rm loc}(c)=0\), \(\ell_c(t^2)=1\) can be transported to a
left dual of the complete native matrix \(C_{P_c}(z)\).

## Established local data

Use the source slice from note 140:

\[
 H=Y(X^2Y^3-1),\qquad
 P_c=H^2+X+c(X^4Y^4-X^2Y).
\]

The reviewed chart is

\[
 X=t^3,\qquad Y=t^{-2}+v/3,
 \qquad \det\frac{\partial(X,Y)}{\partial(t,v)}=t^2.
\]

Its local dual is defined only on regular \(q(t,v)\in\mathbf C[t,v]\) and
on the retained finite weighted output rows. That domain restriction is
essential to the reviewed no-negative-power lemma.

## Exact native-interface obstruction

The literal source \(P_c\) has total degree \(d=12\). The native pencil first
applies the determinant-one shear \(X=x+y,\ Y=y\); this is the first trial
with nonzero \(y^{12}\)-coefficient. Its cutoff is therefore

\[
 B=2d^2-d=276.
\]

The nonconstant native column \(q=y\), indexed by \((i,j)=(0,1)\), belongs
to the complete source window \(j<12\), \(i+j\le276\). In the sheared
coordinates the transported local chart is

\[
 x=t^3-(t^{-2}+v/3),\qquad y=t^{-2}+v/3,
\]

so the same native column pulls back to
\(q(t,v)=t^{-2}+v/3\), which is not regular. Direct exact differentiation
gives

\[
\begin{aligned}
J_{t,v}(B_c,q)= {}&4v\,t^{-3}+8v^2t^{-1}+t^2+
\frac{184}{27}tv^3+\frac{260}{81}t^3v^4+2ct^3\\
&+\frac{220}{243}t^5v^5+\frac{14c}{3}t^5v
+\frac{112}{729}t^7v^6+\frac{8c}{3}t^7v^2\\
&+\frac{32}{2187}t^9v^7+\frac{16c}{27}t^9v^3
+\frac{4}{6561}t^{11}v^8+\frac{4c}{81}t^{11}v^4.
\end{aligned}
\]

The chain rule verifies that this is \(t^2J_{X,Y}(P_c,Y)\) after the
transported shear. Thus the complete native column does not land in the
regular local source space on which \(\ell_c\) is defined.

There is also an exact failure of the most obvious attempted repair. Let
\(\pi_+\) discard the negative powers of \(t\) and retain the displayed
nonnegative weighted rows. Substitution into the reviewed nine-term
functional gives

\[
 \ell_c\!\left(\pi_+J_{t,v}(B_c,q)\right)=-\frac{71}{8}\ne0.
\]

Therefore the local dual is not the restriction of a dual obtained by simply
pulling complete native columns to the chart and discarding their boundary
poles. A different boundary correction, with a proved map on all complete
native columns and a proof that it preserves the target pairing, would be
required.

## Independent source-domain control

The displayed \(P_c\) is not a polynomial submersion for any \(c\). Put

\[
 X=4s^3,\qquad Y=\frac1{4s^2},\qquad
 c=\frac1s-\frac{3}{256s^8}.
\]

Then direct substitution gives \(P_{c,X}=P_{c,Y}=0\). Equivalently, for a
fixed \(c\), choose a nonzero root of

\[
 cs^8-s^7+\frac3{256}=0;
\]

such a root exists over \(\mathbf C\), since the polynomial is nonconstant
and its value at \(s=0\) is nonzero. Consequently the complete native-pencil
theorem's polynomial-submersion/constant-field hypotheses are not available
on this local slice. The local dual can still exclude a regular chart mate at
its stated scope, but that exclusion cannot be promoted to the native
\([e_0]\)-class without a separate non-submersion extension theorem.

## Verdict and first unsupported bridge

**VERDICT: PASS WITH SCOPE / exact negative adapter screen.** The local dual
remains valid at its reviewed scope. It does not lift through the natural
source-coordinate/regular-part adapter to the complete native pencil.

The first unsupported implication is

```text
regular weighted chart dual
  => left dual of the complete native pencil C_P(z).
```

The exact obstruction is that complete native columns need not have regular
pullbacks; the column \(q=y\) already has a \(t^{-2}\) pole and its Jacobian
response has negative powers. Independently, the slice is outside the
submersion hypotheses of the complete-pencil completeness theorem for every
parameter.

## Surviving conditional suffix and nonclaims

If a source-faithful chart adapter supplied a regular pullback for an actual
polynomial mate, the reviewed local dual would rule out that mate on this
slice. This does not identify the local and complete cokernels, prove a
global target-annihilator nonvanishing theorem, classify all residual slices,
or prove JC2.

The exact checker is
`check_y6_native_local_global_adapter.py`. It independently verifies the
degree/shear data, chart transport, determinant and chain rule, Laurent pole,
the \(-71/8\) regular-part failure, and the universal affine-critical-point
parameterization.
