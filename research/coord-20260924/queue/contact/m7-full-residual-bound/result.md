# m=7 complete residual: exact stopping point

24 September 2026. **NARROWED; no source bound or source counterexample.**

## Exact source claim and carrier

The target is the full residual (T_{i,B}) in the reviewed exact m=7 carrier:
one original polynomial Keller pair (F=(P,Q):\mathbb A^2\to\mathbb A^2),
(J(P,Q)=1), its actual finite normalizer, the split first-free chart, the
two actual marked primes (M_0,M_1), all retained-source, missing, and
resolution-exceptional components, and an actual third active component
\(\Gamma_3\) with an actual missing prime (B\to\Gamma_3\). Retain the
common-frame equations
\[
g_i(X,Y)=(Y-\theta X-\zeta)^2-\lambda^2(X-\beta_i)
 (X+\alpha+\beta_i/2)^2,
\]
the m=7 assumptions (d=\beta_1-\beta_0\ne0) and
(A=\alpha+3(\beta_0+\beta_1)/4\ne0), the actual Chau normalization
\((p,q)\) of degrees \((2n,3n)\), and its leading-ratio identity.
For every actual (B), set (h_i=g_i(p,q)\circ q_B) and
\(\delta_B=\deg q_B\). The already reviewed, complete divisor equation is
\[
\delta_Bd_i=3I_{iB}+T_{iB},\qquad I_{iB},T_{iB}\ge0,
\]
where (T_{iB}) retains every term other than the coefficient-three
intersection with (M_i), including retained-source, every other missing
prime, and all exceptional contacts with full multiplicity.

## Cheapest decisive falsifier tried

Test the strongest cheap consequence of the actual-prime ideal identity,
namely that every zero of \(P_B-x_*\) must be a zero of (h_i\). Use the
reviewed exact target-curve control
\[
(\lambda,\theta,\zeta,\alpha,\beta_0,\beta_1)=(1,0,0,0,0,1),
\quad(p,q)=(z^2,z^3+z).
\]
Direct exact substitution gives
\[
x_*=-1/3,\quad R(Y)=Y^2+1/27,\quad
h_0=2z^4+z^2,\quad h_1=2z^4+\tfrac74z^2+\tfrac14,
\]
\[
h_1-h_0=\tfrac34(z^2+1/3).
\]
At each line root (z^2=-1/3), \(h_0=h_1=R(q)=-1/9\), so the line divisor
has no common zero with either cubic restriction there. A symbolic exact check
also reproduces these formulas. This falsifies line-to-cubic containment as a
consequence of the target equations or the scheme identity. It is not an
actual-source falsifier: the control supplies no original Keller pair, actual
normalizer, or actual (B).

The separate smooth-fibre control in the prior packet also cannot be promoted:
its Jacobian is \(-f(u)=-(u^2+4/27)\), not 1. These controls are useful only
to reject arguments using the cubic equations or the smooth fibre alone.

## What the actual source currently gives

Polynomial division in the actual boundary coordinate ring gives
\[
(h_i,\Delta_B)=(R(Q_B),\Delta_B),\quad
(h_0,h_1)=(R(Q_B),\Delta_B),\qquad \Delta_B=P_B-x_*.
\]
This exactly determines common scheme support and local multiplicities on the
line \(P_B=x_*\), including the double-root case. It says nothing about
zeros of (h_i) away from that line. The reviewed degree cancellation gives
\(0\le d_i\le6n-1\), hence for every sign of (a_B=v_B(xy)\),
\[
0\le T_{iB}\le \delta_B(6n-1)-3I_{iB}.
\]
This is not uniform as \(\delta_B\) grows.

The same original source supplies
\[
C(P)\ge4+2n\sum_{B\to\Gamma_3,\ a_B>0}a_B\delta_B,
\]
so the degree cap yields a weighted aggregate over \(a_B>0\) bounded by
\((6n-1)(C(P)-4)/(2n)\). The chart has no upper bound on (C(P)). This
aggregate does not cover \(a_B\le0\), and no signed cancellation estimate for
those terms is established. Thus it cannot bound the complete residual for all
actual primes and all signs.

## Precise first gap

No invalid bridge was found in the reviewed identities. The argument stops at
the first source-level incidence/degree step: there is no theorem assigning the
zeros of \(g_i(P,Q)\) on every actual \(B\to\Gamma_3\) to the marked prime
\(M_i\), nor bounding the sum of the other total-transform intersections.
The line-scheme identity only accounts for the intersection with
\(P_B=x_*\); the exact target control shows that even these line points can
avoid both cubic zero divisors at the equation level. Off-line cubic zeros and
the retained-source, other missing, and exceptional summands remain untouched.
The fibre ledger cannot repair the gap: it gives a complete one-variable
ledger on the smooth affine fibre (P=x_*), but does not map every point of
each (B)'s line divisor to that fibre completion, and has no information on
off-line zeros.

A source-valid continuation needs a new identity or inequality derived from
the same full polynomial pair (P,Q) and actual normalizer, controlling the
complete (T_{iB}) (or a sign-sensitive aggregate) while retaining all listed
terms and every sign of (a_B). The closest controls do not decide whether
such a theorem is true: the target curve fails the Keller/source adapter, and
the smooth-fibre control fails (J(P,Q)=1). No actual source falsifier or
source-derived residual bound is supplied here.

## Scope and handoff

This narrows only the m=7 residual-bound attempt. It does not refute the
stronger source theorem, bound (T_{iB}) independently of \(\delta_B\),
exclude the carrier, advance m=9, or imply JC2. Retain the already reviewed
actual-prime ideal identity and all ledger terms unchanged. The precise next
test is a full-source estimate of the residual divisor on actual (B), first
including cubic zeros with (P\ne x_*) and then summing every non-(M_i)
component with its multiplicity and (a_B)-sign.

## Sharpness and wall

- `sharpness_before`: L2 (control the uncontrolled residue degrees and all nonmarked local terms).
- `sharpness_after`: L2 (the complete residual (T_{iB}) and its required source control are explicit, but no finite or quantitative source restriction was obtained).
- `information_removed`: the target equations and the (P=x_*) scheme identity alone cannot imply line-divisor containment; the closest target-curve and fibre controls do not satisfy the full Keller-source premises.
- `wall`: unknown. These controls do not rule out a stronger theorem using the full source, and no actual-source bound or counterexample is known here.
- `next_test`: derive a same-source identity or inequality on actual (B) that controls off-line cubic zeros and every retained-source, missing, and exceptional term, with every (a_B)-sign retained.
