# Endpoint condition intersected with the full source convolution

26 September 2026. **SCOPED NO-GO; no m=9 exclusion or candidate.** On the
same embedded (t=xy,D=x^3y^2) coordinates, the endpoint theorem gives two
unit conditions on the extreme (D)-coefficients of the complete polynomial
(Q^2-P(P+1)^2). The exact-Jacobian equations give the full finite
coefficient convolution for (P,Q). I found no consequence forcing either
endpoint to have two terms: the latter convolution is the defining exact
Jacobian equation, while the endpoint conditions are already necessary for
every actual pair under the endpoint theorem. The m=9 restrictions do not
supply a fixed support bound or an elimination linking these conditions.

## Coefficient-level intersection

Write the one source pair, with finite supports, as
\[
P=\sum_a p_a(t)D^a,\qquad Q=\sum_a q_a(t)D^a,
\quad p_a,q_a\in\mathbb C[t,t^{-1}].
\]
Source polynomiality is termwise: if (t^mD^a) occurs, then
\(m+3a\ge0\) and \(m+2a\ge0\). Expanding the target polynomial in this
same ring gives every coefficient, including cancellations, as
\[
A_r(t)=\sum_{a+b=r}q_aq_b
-\sum_{a+b+c=r}p_ap_bp_c
-2\sum_{a+b=r}p_ap_b-p_r. \tag{1}
\]
After cancellations let (l,h) be the least and greatest indices with
\(A_r\ne0\). The endpoint theorem supplies precisely
\[
A_l(t)=c_lt^{u_l},\qquad A_h(t)=c_ht^{u_h},
\quad c_lc_h\ne0. \tag{2}
\]
The full exact-J equations on these same coefficients are
\[
\sum_{m+n=k\atop a+b=r}(mb-na)p_{m,a}q_{n,b}
=-\mathbf1_{(k,r)=(1,0)}
\quad\text{for every }(k,r), \tag{3}
\]
where the index convention follows from
\(P_tQ_D-P_DQ_t=-D^{-1}\). Equations (1)–(3) are a finite system for
any fixed pair of supports, but the support itself is unbounded and unknown.

This makes the precise elimination target explicit: use the actual m=9
boundary restrictions to show that (3) and the source-cone inequalities force
at least two nonzero (t)-coefficients in one of the two polynomials
(A_l,A_h), contradicting (2), or solve one fixed finite system with all
actual source restrictions. No such elimination follows from (3) alone.

## Scope controls

The exact-J convolution has no hidden extra implication from being written in
Laurent layers: it is equivalent to (J(P,Q)=1) for the specified finite
pair. For example (P=x,Q=y) has (J=1), is source-polynomial, and gives
\[
Q^2-P(P+1)^2=t^6D^{-2}-t^{-6}D^3-2t^{-4}D^2-t^{-2}D,
\]
whose two extreme coefficients are monomials. This is only an algebraic
control; it fails the assigned m=9 boundary/source assumptions and is not a
counterexample to them. It confirms that a contradiction must use those
assumptions, not only exact J and the source cone.

The transferred endpoint theorem already concerns the complete finite
pullback on every actual factor, with all multiplicities and source-infinity
places retained. It proves necessity of (2), not that m=9 boundary data make
(1) violate (2). The retained-branch result permits both (B_0=B_1) and
(B_0\ne B_1), with its ramification budget; it supplies no support bound
for (p_a,q_a) or a new coefficient identity. Finite-order chart lifts are
(N)-dependent and in the larger chart ring, so they are not a fixed finite
source pair and cannot fill this gap.

**First unsupported bridge:** a source-wide relation connecting the actual
m=9 boundary restrictions (including all retained, missing, exceptional,
and infinity contributions) to the extreme coefficient formulas (1), or a
fixed-support solution of (1)–(3) realizing all those restrictions. The
existing full finite convolution and endpoint condition do not provide it.
No pair is constructed; no source divisor is dropped; no m=7 transfer or
JC2 conclusion is claimed.

Inputs used: the assigned `nonlinear-rh/astra-xhigh-20260926T013522Z/result.md`
(endpoint theorem), `source-polynomiality/result.md` and its independent Luna
review (source cone and exact coefficient convolution), and the proof-graph
entry `ROW8C_M9_RETAINED_BRANCH_SUPPORT` (scope of retained-branch
ramification). This is a separate worker result only; no shared state is
promoted.
