# Independent Luna Max review of the R2 scalar correction

Reviewer: GPT-5.6 Luna, Max reasoning, via the configured Codex delegate. Thread `01a0d9e0-7fe7-7f21-9a4a-bdfc7918195b`. The exact model response follows.

**VERDICT: PASS for the correction; narrow REPAIR of the prior review.** The raw \(R_2\) and \(J_2\) extractions are valid. The prior general-\(\lambda\) solved-\(R_2\) bracket is false except when \(\lambda=1\).

### \(R_2\)

In the packet’s range \(D>2\), \([z^2]R=0\). Direct expansion gives
\[
0=hB_0^{h-1}B_2+\binom h2B_0^{h-2}B_1^2
-\lambda\left(kA_0^{k-1}A_2+\binom k2A_0^{k-2}A_1^2\right).
\]

Using \(\lambda A_0^k=B_0^h\),
\[
\frac{\lambda A_0^{k-1}}{B_0^{h-1}}=\frac{B_0}{A_0},
\qquad
\frac{\lambda A_0^{k-2}A_1^2}{B_0^{h-1}}
=B_0\left(\frac{A_1}{A_0}\right)^2.
\]
Therefore, with \(A_1/A_0=p/x^2\) and \(B_1/B_0=q/x^2\),
\[
\boxed{
B_2=\frac{k}{h}\frac{B_0}{A_0}A_2
+\frac{B_0}{h x^4}
\left(\binom k2p^2-\binom h2q^2\right)
}.
\]

Thus the correction is right under the stated compatibility relation. For the displayed profiles with \(\alpha,\beta\neq0\), that relation specializes to \(\lambda=\beta^h/\alpha^k\). If \(\lambda\) were unconstrained independently of \(A_0,B_0\), this cancellation would not be available.

The first exact failing identity in the prior derivation is the second displayed conversion: it incorrectly retained a factor \(\lambda\), effectively replacing
\[
\frac{\lambda A_0^{k-2}A_1^2}{B_0^{h-1}}
\]
by \(\lambda B_0(A_1/A_0)^2\), instead of \(B_0(A_1/A_0)^2\). Consequently,
\[
B_2^{\rm old}-B_2^{\rm corr}
=\frac{(\lambda-1)\binom k2p^2B_0}{h x^4},
\]
and its residual is
\[
R_2(B_2^{\rm old})
=(\lambda-1)\binom k2p^2\frac{B_0^h}{x^4}.
\]

### \(J_2\)

The frozen full-\(J\) identity is
\[
A'(wG-zG')-(pA-zA')G'
=h\kappa zB^{h-1},
\]
with the two derivatives understood in the coefficient variable. Since
\[
wG-zG'=\sum_j(w-j)G_jz^j,\qquad
pA-zA'=\sum_i(p-i)A_iz^i,
\]
the \(z^2\) coefficient is
\[
\begin{aligned}
&(w-2)A_0'G_2-pA_0G_2'
 +(w-1)A_1'G_1-(p-1)A_1G_1'\\
&\qquad +wA_2'G_0-(p-2)A_2G_0'.
\end{aligned}
\]
The right side is
\[
h\kappa[z^1]B^{h-1}
=h\kappa(h-1)B_0^{h-2}B_1.
\]
So the continuation’s \(J_2\) weights and right side are correct. The original verifier checks only the formal coefficient extraction; it does not test the solved \(B_2\) expression, compatibility substitution, or the \(J_2\) right side.

### Non-unit sample

Here
\[
A_0=2x^{16}(x^2-1)^4,\qquad
B_0=3x^{40}(x^2-1)^{10},
\]
and
\[
\lambda A_0^5=\frac9{32}\,2^5x^{80}(x^2-1)^{20}
=9x^{80}(x^2-1)^{20}=B_0^2.
\]
Thus compatibility holds.

With \(A_2=0\),
\[
B_2^{\rm corr}
=\frac{B_0}{2x^4}(10\cdot8^2-20^2)
=\frac{120B_0}{x^4},
\]
whereas the prior formula gives
\[
B_2^{\rm old}
=\frac{B_0}{2x^4}\left(\frac9{32}\,10\cdot8^2-20^2\right)
=-\frac{110B_0}{x^4}.
\]
The corrected residual is zero. The prior residual is
\[
-4140x^{76}(x-1)^{20}(x+1)^{20}\neq0.
\]

### Supersession and remaining bridge

The prior independent review needs a **narrow supersession**: withdraw only its general-\(\lambda\) solved-\(R_2\) formula and confirmation of that formula. Its raw coefficient extraction, \(J_2\) derivation, and scope limitations remain valid.

The first unresolved bridge after this repair is the same-array coupling of corrected \(R_2/J_2\) to the full-power row \(R_{D+2}\) (which determines \(G_2\) using higher \(A_i,B_i\)) and the remaining required rows/endpoints. This audit makes no membership, existence/exclusion, source-admission, or W16-status claim.