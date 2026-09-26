# m=7 full same-factor divisor test

**Disposition: precise block for the requested paired-row contradiction.** The
m=7 complete paired rows and the actual-source exact-J identity can be put on
the same retained factor and normalized curve. Their complete divisor equality
is exact, but it supplies no upper bound on the residual divisor or on the
resolution/conductor corrections. Thus this test does not force a negative
paired remainder. This is a limitation of the tested divisor route, not a
no-go for a different source-global estimate.

## Fixed m=7 source and factor

Keep the original polynomial Keller map \((P,Q)\), with
\(J_{x,y}(P,Q)=1\), and an actual reduced target component with irreducible
equation \(h(P,Q)=0\). Set \(H=h(P,Q)\), and let \(f\) be one actual
irreducible source factor of \(H\), with full complementary cofactor
\(K=H/f\). The discussion is on the normalization \(\widetilde C_f\) of
this same source factor. It does not identify \(f\) with a missing prime of
the finite normalizer. The m=7 chart, both marked components, all other
components, and every source-infinity branch remain in the source ledger.

The m=7 paired source-infinity identities for this polynomial factor are
\[
2N+v_0=12W_0+11W_1+E_0,\qquad
2N+v_1=11W_0+12W_1+E_1,
\]
where \(N=\deg f\), \(v_i=\operatorname{ord}_{M_i}(f)\) is signed,
\(W_i\) counts all finite marked branches with multiplicity and \(E_i\ge0\)
retains every other branch at the original source-infinity point. These are
the general m=7/m=9 source-plane rows; no m=9 target polynomial or m=9
constants are imported here.

## Exact Jacobian relation on the entire factor

The chain rule and the unchanged Keller identity give
\[
J_{x,y}(H,P)=-h_Q(P,Q).
\]
Applying the product rule to \(H=fK\), then restricting to \(f=0\), gives
\[
K\,J_{x,y}(f,P)=-h_Q(P,Q)|_{C_f}. \tag{1}
\]
For a nonvertical reduced target component, the right side is not identically
zero on its source factor: in characteristic zero an irreducible nonconstant
\(h\) cannot divide \(h_Q\) unless it is independent of \(Q\). The vertical
case is excluded from this derivative test and would require its own adapter.
Where (1) is nonzero, it is an identity of rational functions on the complete
normalization, so
\[
\operatorname{div}(K)+\operatorname{div}(J_{x,y}(f,P))
 =\operatorname{div}(h_Q(P,Q)|_{C_f}). \tag{2}
\]
It includes every unmarked finite point and every projective source-infinity
place. Taking degrees gives \(0+0=0\) for the two principal divisors on the
left and degree zero for the principal divisor on the right. It does not
bound any selected part of them. In particular, the right side can have
unmarked zeros and poles that balance the marked orders.

## Why the paired rows do not close the residual

At a forced branch in chart \(i\), write locally \(f=t^{v_i}u_i\) and
\(K=t^{-v_i}k_i\). The exact derivative equation (1) then constrains the
order of \(J(u_i,P)\) by the order of \(h_Q(P,Q)\) and the actual chart
Jacobian. The opposite powers \(t^{v_i}\) and \(t^{-v_i}\) cancel in (1).
The paired rows constrain \(v_0,v_1\) only through the two separate
nonnegative remainders \(E_0,E_1\). Equation (2) supplies no further
relation between those remainders: its unmarked divisor is not bounded by
\(N,W_0,W_1\), and its degree-zero identity is automatic.

On a common resolution, the complete pullback of the target equation contains
the strict transforms of both marked components, every retained and missing
component, and exceptional divisors. Restricting that divisor to another
component has the form of a marked contribution plus a residual sum of local
intersection multiplicities. Those multiplicities are nonnegative, but the
paired rows do not bound their total from above. Passing to the singular
factor ring instead of its normalization adds conductor/Tor length terms; (1)
does not determine their sign or size. Dropping these terms, an unmarked zero,
or an infinity pole would invalidate the complete divisor equality rather
than create an upper budget.

A contradiction would require a source-valid estimate controlling together
all unmarked finite orders, all source-infinity orders, and the resolution and
conductor corrections in terms of the same m=7 \((N,W_0,W_1)\) data. No such
estimate follows from (1), (2), or the paired rows. The m=7 normalizer line
identity and positive-\(xy\) capacity are separate ledgers: neither bounds
these same-factor residual terms. Accordingly this result does not complete
the m=7 adapter or the parent consumer.

## Provenance

Prepared in the assigned worktree at base commit
`ed9230009c89fd517192009ba057ac9b87f4ecdd`. This is an uncommitted worker
result confined to the assigned job subtree; no shared state or promotion was
changed. Exact file digest is recorded in the companion freeze record.
