# R30 note 20 — q=3 `[2,2,2]` midpoint rank-drop closure

19 September 2026. **AUTHOR-PROOF + EXACT-COMPUTATION-SCOPED; independent
review pending.** This note treats the remaining midpoint \(h=2k\) slice of
the literal packet-13 two-zero chart. The full q=3 frontier and JC2 remain
**OPEN**. Companion checker:
`check_q3_two-two-two_two_zero_midpoint.py`.

## Exact scope and legal normalization

Start with
\[
 W=(u-a)(u-a-h)(u-a-k),\qquad
 A_0=W^2,\qquad B_0=b(u-a)(u-a-h),
\]
where \(b\,h\,k\ne0\) and \(h=2k\). Retain the literal packet-13 bands, the
submersion hypothesis, \(\lambda=b_1+d_0\ne0\), and the fixed 24-unit
opposite-face budget. The root positions are \(a,a+2k,a+k\), and the third
root is a nonzero \(B_0\)-root.

Use only the legal nonzero scaling
\[
 u=k\widetilde u,\qquad s=k^{1/2}\widetilde s,\qquad
 b=k^{7/2}\widetilde b,
\]
and set
\[
 p=\frac ak,\qquad T=\widetilde b^{\,2}=\frac{b^2}{k^7}.
\]
The checker drops tildes, so the normalized roots are \(p,p+2,p+1\) and
\[
 W=(u-p)(u-p-2)(u-p-1),\qquad
 B_0=\beta(u-p)(u-p-2),\qquad \beta^2=T.
\]
This scaling uses \(k\ne0\) only. It does not divide by \(h-2k\), and it
retains the absolute position \(p\).

The note-17 shared-fiber bridge applies position-honestly on the stated
submersion and budget locus:
\[
 I_p+I_{p+2}=24-1=23,\qquad I_p,I_{p+2}\ge6.
\]
The third root contributes one because \(B_0(p+1)=-\beta\ne0\). Therefore
\(g_5=0\) is necessary at both midpoint zeros.

## 1. Rank-deficient \(J_2/J_3\) compatibility

Write the literal normalized packet as
\[
\begin{aligned}
 C_0&=M_0+M_1u+M_2u^2-2a_4u^3-2a_5u^4-2u^5,\\
 D_0&=d_0-\beta u,\\
 E_0&=u^4+a_5u^3+a_4u^2-(M_2+a_3)u-(M_1+a_2).
\end{aligned}
\]
At the roots \(p,p+2\), form the four exact equations \(J_2=J_3=0\)
linear in \(M_0,M_1,M_2,d_0\). The five \(4\times4\) augmented minors,
with the omitted column listed in checker order, are
\[
\begin{gathered}
4p^2\beta(p+2)^2,\quad
8p\beta(p+1)(p+2),\quad
4p\beta(p+2),\\
-2p\beta^2(p+2),\quad 0.
\end{gathered}
\]
Since \(\beta\ne0\), compatibility forces
\[
p(p+2)=0. \tag{1}
\]
This is a rank-deficient compatibility calculation: no \(p\), \(p+2\), or
\(h-2k\) factor is divided out. The root-separation units are explicit:
\[
W'(p)=W'(p+2)=2,\qquad B_0(p+1)=-\beta.
\]

At \(p=0\), the complete \(J_2/J_3\) solution, with \(d_0\) free, is
\[
 M_0=\frac{\beta^2}{4},\quad
 M_1=\frac{\beta^3-8d_0}{2\beta},\quad
 M_2=\frac{-\beta^3+80\beta+8d_0}{4\beta}. \tag{2}
\]
At \(p=-2\), it is
\[
 M_0=\frac{\beta^2}{4},\quad
 M_1=\frac{-\beta^3+8d_0}{2\beta},\quad
 M_2=\frac{-\beta^3-80\beta+8d_0}{4\beta}. \tag{3}
\]
The only division in (2)--(3) beyond rational constants is by the legal
\(\beta\ne0\).

## 2. Exact g5 systems and leakage factors

Put \(t=d_0/\beta\), \(T=\beta^2\). The primitive g5 numerators at the two
roots are as follows.

For \(p=0\), at roots \(0,2\):
\[
\begin{aligned}
 M_{0}^{(5)}&=3T^2+(24t-34)T+48t^2-128t+64,\\
 M_{2}^{(5)}&=3T^2+(24t-46)T+48t^2-192t+192.
\end{aligned} \tag{4}
\]
For \(p=-2\), at roots \(-2,0\):
\[
\begin{aligned}
 M_{-2}^{(5)}&=3T^2+(24t+46)T+48t^2+192t+192,\\
 M_{0}^{(5)}&=3T^2+(24t+34)T+48t^2+128t+64.
\end{aligned} \tag{5}
\]

Exact characteristic-zero Groebner bases are
\[
\begin{aligned}
\langle M_{0}^{(5)},M_{2}^{(5)}\rangle
  &: \bigl(3T+16t-32,\ (t-2)(t-4)\bigr),\\
\langle M_{-2}^{(5)},M_{0}^{(5)}\rangle
  &: \bigl(3T+16t+32,\ (t+2)(t+4)\bigr).
\end{aligned} \tag{6}
\]
Thus the simultaneous g5 candidates are
\[
(p,T,t)=(0,0,2),\ (0,-32/3,4),\quad
(-2,0,-2),\ (-2,32/3,-4).
\]

The packet's linear \(B_0\)-coefficient is \(b_1=-2\beta(p+1)\), so
\[
 \frac{\lambda}{\beta}=t-2p-2.
\]
Hence the legal leakage factors are
\[
 \ell_0=t-2,\qquad \ell_{-2}=t+2. \tag{7}
\]
The two \(T=0\) candidates are illegal already because \(\beta=0\) (and also
have \(\ell=0\)). The only legal g5 survivors are
\[
(p,T,t)=(0,-32/3,4),\qquad (-2,32/3,-4), \tag{8}
\]
with \(\lambda=2\beta\) and \(\lambda=-2\beta\), respectively.

The checker also computes the exact g6 equations. At the legal p=0 survivor,
the g6 values at roots \(0,2\) are
\[
 -\frac{16}{27},\qquad -\frac{400}{27}. \tag{9}
\]
At the legal p=-2 survivor, the g6 values at roots \(-2,0\) are
\[
 \frac{400}{27},\qquad \frac{16}{27}. \tag{10}
\]
Equivalently, for each of the two legal branches, adjoining either root's
g6 numerator to the g5 ideal and saturating by the full legal factor
\[
 D_0=T(t-2),\qquad D_{-2}=T(t+2)
\]
gives the exact unit ideal:
\[
\begin{aligned}
\langle M_0^{(5)},M_2^{(5)},g_{6,0},zD_0-1\rangle&=\langle1\rangle,\\
\langle M_0^{(5)},M_2^{(5)},g_{6,2},zD_0-1\rangle&=\langle1\rangle,\\
\langle M_{-2}^{(5)},M_0^{(5)},g_{6,-2},zD_{-2}-1\rangle&=\langle1\rangle,\\
\langle M_{-2}^{(5)},M_0^{(5)},g_{6,0},zD_{-2}-1\rangle&=\langle1\rangle.
\end{aligned} \tag{11}
\]
The checker obtains these bases over \(\mathbb Q\), not by finite-field
sampling.

## 3. Budget contradiction

By the bridge, both midpoint zeros must have contact at least six and their
contacts must sum to 23. At a legal g5 survivor, (9)--(10) show that both
g6 coefficients are nonzero, so both contacts are exactly six. This gives
\(I_p+I_{p+2}=12\), contradicting the required 23. Equations (1), (6), and
(11) therefore exclude the entire midpoint \(h=2k\) two-zero chart under the
literal packet, submersion, leakage, and fixed-budget hypotheses.

## Scope, failure criterion, and nonclaims

The denominator audit is explicit: \(k\ne0\) for normalization, \(\beta\ne0\)
for (2)--(3), constant root-separation units \(W'=2\), and the legal leakage
factors (7). No \(h-2k\), \(p\), \(p+2\), or absolute-position factor is
divided out. The bridge supplies the submersion-dependent compactified-fiber
capacity and the 24-unit budget; the new checker supplies only the exact
midpoint packet algebra and contacts through g6.

A failure criterion is a legal solution of the saturated systems (11), a
missing rank-compatible position beyond (1), or failure of the note-17 bridge
hypotheses. The result does not address generic \(h\ne2k\) (note 19), any
one-zero/double-zero or other multiplicity partition, finite fields,
generic-dimension inference, or unrestricted JC2.

## Verification

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_midpoint.py
```

The inherited bridge/corner replay is:

```text
python3 research/r30-general-polar-rules/check_q3_two-two-two_two_zero_genus_g6.py
```
