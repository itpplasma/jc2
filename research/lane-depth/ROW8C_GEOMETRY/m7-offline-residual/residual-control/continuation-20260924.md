# Equation-level residual family for the m=7 capsule

24 September 2026. **Exact target-equation family; no actual-source claim.**

## Statement

For every integer (k\ge1), the registered m=7 common-frame cubic equations
admit a finite degree-(k) map to a fixed Chau-normalized target curve for
which each individual cubic restriction has off-line zero-divisor degree
(4k). Thus the equation-level conditions alone give no uniform bound on
that degree as the covering degree (δ_B=k) grows. This is a family of
target curves and finite covers, not a Keller source or an actual normalizer
prime; it does not assign its cubic zeros to the source ledger (T_{iB}).

## Fixed m=7 frame and normalization

Choose
\[
 (\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1).
\]
Then (d=\beta_1-\beta_0=1), (A=\alpha+3(\beta_0+\beta_1)/4=3/4),
and (x_*=-1/3). The two common-frame cubics are
\[
 g_0(X,Y)=Y^2-X^3,\qquad
 g_1(X,Y)=Y^2-X^3+\tfrac34X+\tfrac14,
\]
so (g_1-g_0=\tfrac34(X-x_*)).

Keep the birational normalization of the fixed target curve
\[
 \nu_3(z)=(p(z),q(z))=(z^2,z^3+z).
\]
It has degrees (2=2n), (3=3n) with (n=1), and leading-ratio identity
\(\operatorname{lc}(q)^2=1=\lambda^2\operatorname{lc}(p)^3\). It is
birational since (z=q/(p+1)) on the dense open set (p+1\ne0).
Direct substitution gives
\[
 h_0(z)=g_0(p(z),q(z))=2z^4+z^2,
 \qquad
 h_1(z)=g_1(p(z),q(z))=2z^4+\tfrac74z^2+\tfrac14,
\]
and (h_1-h_0=\tfrac34(z^2+1/3)). In particular (d_0=d_1=4\le
6n-1=5), as required by the reviewed degree cap.

## Degree-(k) cover and divisor calculation

Let the normalization of the covering curve be (\widetilde B_k=\mathbb A^1_t)
and use the finite map
\[
 q_{B_k}:\mathbb A^1_t\longrightarrow\widetilde\Gamma_3=\mathbb A^1_z,
 \qquad z=t^k.
\]
It is finite of degree (\delta_{B_k}=k). Composing with (\nu_3), the
coordinate restrictions are
\[
 P_{B_k}=t^{2k},\qquad Q_{B_k}=t^{3k}+t^k,
\]
and (\Delta_k=P_{B_k}-x_*=t^{2k}+1/3). The pulled-back cubics are
\[
 H_{0,k}=2t^{4k}+t^{2k}=t^{2k}(2t^{2k}+1),
 \qquad
 H_{1,k}=2t^{4k}+\tfrac74t^{2k}+\tfrac14.
\]
Both have zero-divisor degree (4k=\delta_{B_k}d_i) on the affine
normalization (equivalently, their projective completions have a pole of
order (4k) at infinity).

Every one of these zeros is off the line (P_{B_k}=x_*). For (H_{0,k}),
the possible (z=t^k) values at its zeros satisfy (z^2=0) or (z^2=-1/2),
neither of which is (-1/3). For (H_{1,k}), putting (w=z^2) gives
\[
 8w^2+7w+1=0,\qquad w=\frac{-7\pm\sqrt{17}}{16}.
\]
Neither root is (-1/3): that substitution would require
\(\pm3\sqrt{17}=5\). Thus the off-line zero-divisor degree of each
individual restriction is exactly (4k), unbounded with (k). Multiplicities
are retained: (H_{0,k}) has order (2k) at (t=0); its other two
(z)-roots each pull back to (k) simple roots, while (H_{1,k}) has four
distinct nonzero (z)-roots each pulling back to (k) simple roots.

The common-frame and line identities persist under every cover:
\[
 H_{1,k}-H_{0,k}=\tfrac34\Delta_k,
 \operatorname{Res}_Y(g_0,g_1)(P_{B_k})=\tfrac9{16}\Delta_k^2.
\]
At every root of \(\Delta_k\), (H_{0,k}=H_{1,k}=-1/9\), so the line
divisor has no common zero with either restriction in this family. In
particular there are no common off-line zeros either, consistent with the
registered resultant condition.

## Scope boundary and handoff

This proves sharpness of the equation-level degree scaling: the exact bound
\(\deg_0(H_{i,k})=\delta_{B_k}d_i\) is realized with all those zeros off
the distinguished line and with fixed (n=1), fixed cubics, and an actual
finite map between curve normalizations. The construction meets the
registered common-frame identities, the (m=7) nonvanishing assumptions,
the ((2n,3n)) Chau degrees, the leading-ratio condition, and the finite
cover condition on (q_B).

It does **not** supply a polynomial map \(\mathbb A^2\to\mathbb A^2\) with
Jacobian one, its finite normalizer, the marked primes (M_i), or any actual
prime (B\to\Gamma_3). Consequently (4k\) is not asserted to be an
actual-source (T_{iB}); no values are assigned to (I_{iB}), retained-source
terms, other missing primes, exceptional terms, or signed (a_B). This
family cannot refute a stronger source theorem and does not close
\(\texttt{NORMALIZER_DIVISOR_BRIDGE}\).

**First remaining gap:** derive from the same original Keller pair and actual
normalizer an incidence or degree inequality that controls these individual
off-line zero divisors together with every term of (T_{iB}), preserving all
actual (B), multiplicities, exceptional terms, and signs of (a_B).

**Falsifier for this equation-level statement:** find an algebraic error in
the displayed substitutions, show any listed zero has (P_{B_k}=x_*), or
show (q_{B_k}) fails to be finite of degree (k). A source-level falsifier
would require an actual Keller pair and actual normalizer realizing the
claimed source incidence; this construction is expressly not one.

**Nonclaims:** no actual-source counterexample; no bound or assignment for
the complete (T_{iB}); no disposal of any actual (B), signed (a_B),
retained/missing/exceptional divisor term; no m=9 result and no JC2
conclusion.
