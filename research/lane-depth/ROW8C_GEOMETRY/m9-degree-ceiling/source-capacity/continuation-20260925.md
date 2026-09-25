# Source-degree capacity continuation — 2026-09-25

This adds a source-side Bézout bound to the existing m=9 capacity ledger. It
does not alter the prior `result.md`, the proof graph, queue, or PLAN. The
inputs are the hypothetical same-source polynomial Keller pair and its actual
finite normalizer; no Keller realization or source family is constructed.

## Claim

Let (F=(P,Q):\mathbb A^2\to\mathbb A^2) be the same hypothetical polynomial
Keller pair, with (J(P,Q)=1), generic degree
\(\mu=[\mathbb C(x,y):\mathbb C(P,Q)]\), and total degrees
\(d_P=\deg P\), (d_Q=\deg Q\). For a generic target point ((a,b)), let
\[
 \iota_\infty(P-a,Q-b)
 =\sum_{z\in L_\infty}
   i_z\bigl(\overline{P-a},\overline{Q-b}\bigr)
\]
be the sum of projective intersection multiplicities on the source line at
infinity (L_\infty\subset\mathbb P^2), where the bars are the degree-
homogenized curves. Then
\[
 \boxed{\mu+\iota_\infty(P-a,Q-b)=d_Pd_Q.}                 \tag{1}
\]
In particular, if (F) is nonlinear, then
\[
 \boxed{\mu\le d_Pd_Q-1.}                                \tag{2}
\]
This is a source-dependent bound, not a uniform numerical ceiling for the
m=9 carrier.

## Proof

Algebraic independence of `P,Q` makes `F` dominant and generically finite.
At the target generic point, put `K = C(P,Q)`. Base change gives
`C[x,y] ⊗_{C[P,Q]} K = L = C(x,y)`: this is a finite-dimensional domain
over `K`, hence a field, and its fraction field is `L`. Its `K`-dimension is
`μ`. Clearing denominators in monic equations for `x,y` makes the source
algebra finite after localizing the target ring; after further localization
it is locally free of rank `μ`. Its fibers on that open have scheme length
`μ`. Since `J(P,Q)=1`, every point of such a fiber is reduced and contributes
local intersection multiplicity one to
`P-a=Q-b=0`. Thus the total affine intersection multiplicity is exactly `μ`.

The degree-homogenized equations of these two curves have degrees (d_P,d_Q).
For a generic ((a,b)) they have no common component: a common affine
component would contradict generic finiteness, and neither curve contains
the whole line (L_\infty). Bézout therefore gives total projective
intersection number (d_Pd_Q). Splitting this sum into affine points and
points on (L_\infty) proves (1), with every source-infinity intersection
retained in (\iota_\infty\).

For the strict inequality, write (P_{d_P},Q_{d_Q}) for the top homogeneous
parts. If (d_P+d_Q>2), the highest-degree part of (J(P,Q)=1) is
\(J(P_{d_P},Q_{d_Q})\), so this homogeneous Jacobian is zero. On the chart
\(X\ne0\), write (P_{d_P}=X^{d_P}p(t)), (Q_{d_Q}=X^{d_Q}q(t)),
\(t=Y/X\). The equality of Jacobians gives
\(d_Pp q'-d_Qp'q=0\), hence
\(q^{d_P}=c p^{d_Q}\) for a nonzero constant (c): the derivative of
\(q^{d_P}/p^{d_Q}\) vanishes, so this ratio is constant over \(\mathbb C\).
The two top forms
therefore have a common zero on \(\mathbb P^1=L_\infty\). The two generic
fiber curves meet at that point, so its local intersection multiplicity is
positive and (\iota_\infty\ge1\). This proves (2). If
\(d_P=d_Q=1\), (F) is affine linear with determinant one and \(\mu=1\).

## Transfer to the complete m=9 prime/contact ledger

For every actual prime (B\mid\Gamma_3\), including retained and missing
primes, the reviewed finite-flat rank identity is
\(\mu=\sum_B\epsilon_B\delta_B\). The reviewed full m=9 divisor
restriction gives, for either (i\in\{0,1\}\),
\[
 4\delta_B=3I_{i,B}+T^{\rm ret}_{i,B}
                    +T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}.
\]
Here (I_{i,B}) is the complete (M_i)-intersection contribution, and the
three (T)'s retain every other retained-source, missing, and exceptional
component with its actual coefficient and intersection multiplicity. The
coefficients and intersection multiplicities are nonnegative, so this is the
complete positive finite-root contact capacity. Set
\[
 \mathcal C_i:=\sum_{B\mid\Gamma_3}\epsilon_B\bigl(
  3I_{i,B}+T^{\rm ret}_{i,B}+T^{\rm miss}_{i,B}+T^{\rm exc}_{i,B}\bigr).
\]
Summing the per-prime identity over the full actual prime list and using (1)
gives the new source-side equality and bound
\[
 \boxed{\mathcal C_i=4\mu=4d_Pd_Q-4\iota_\infty,\qquad
        \mathcal C_i\le4d_Pd_Q-4\quad(F\text{ nonlinear}).}       \tag{3}
\]
Every \((\epsilon_B,\delta_B)\) remains in the sum through its own prime;
no retained, missing, or exceptional contact is set to zero. The excluded
two-distinct-missing-prime marked-crossing antecedent is not used.

## Boundary of the result

The new \(\iota_\infty\) is an intersection number on the **source** line at
infinity for a generic affine fiber. It is distinct from points over target
infinity in the residue-map Riemann–Hurwitz and elliptic end-degree ledgers;
those target-infinity terms stay intact and are not identified with
\(\iota_\infty\). The finite-flat/different adjunction remainder, including
its conductor, bad-locus, exceptional, and infinity corrections, is not
replaced by zero or used in this proof. Conductors remain closed-point data
inside the reviewed normalized branch/contact ledger. Signed source values
\(a_B=\operatorname{ord}_B(xy)\) retain their recorded signs and are not
weights in (3).

The current m=9 source pins give no numerical bound for `d_P d_Q` or for
`d_P d_Q − iota_infinity`. As `d_P,d_Q` vary without a uniform bound, the
right side of (2) has no uniform numerical ceiling. This limits the estimate;
it does not assert that actual Keller maps of unbounded degree or `μ` exist.
Thus (2)–(3) do not imply `μ < 24`, actual admission of any curve-level
profile, an m=9 exclusion, or JC2. A numerical ceiling from this route needs
same-source data bounding `d_P d_Q − iota_infinity` (equivalently the generic
fiber degree), with the full projective source-infinity intersection profile.

**MODE / RESULT:** DISCOVER; proved source-degree capacity identity (1) and
strict nonlinear bound (2), transferred to the complete all-prime m=9 contact
budget in (3).

**FIRST GAP:** no pinned numerical control of `d_P,d_Q` or the full
source-infinity intersection profile, so no bound on `d_P d_Q − iota_infinity`.

**NON-CLAIMS:** no uniform (\mu) ceiling, no actual Keller realization,
no use of the ruled-out marked-crossing antecedent, and no m=9 or JC2
conclusion. The existing source-capacity directory contains no separate
review file; this continuation also awaits a fresh independent review.
