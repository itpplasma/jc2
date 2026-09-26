# Independent review: m=7 local normalization correction

**Disposition: L1 passes for its stated ring-and-ideal hypotheses.** Its sign
is kappa(I) = -length(I/hO), hence -delta <= kappa(I) <= 0, without a
Gorenstein assumption. Its m=7 use remains conditional at each actual
isolated marked point; it supplies no sign or bound for the full T_iB.

## Independent proof

Write the finite normalization branches as B_b, with completed branch
rings C[[t_b]]. For each branch the leading coefficient at order
m_b = min_j ord_b(f_j) defines a nonzero linear functional on coefficient
vectors (a_j) in C^s: at least one generator has that order. Its vanishing
is a proper hyperplane. There are finitely many branches, so choose (a_j)
outside their union and put h = sum_j a_j f_j. Then ord_b(h) = m_b for
every branch. In each branch DVR, I B_b = h B_b = (t_b^m_b), so IB = hB.
Since h is nonzero on every branch, it avoids every minimal prime of the
reduced ring O, and is a nonzerodivisor.

Multiplication by h on the normalization sequence
0 -> O -> B -> C=B/O -> 0 gives

    0 -> C[h] -> O/hO -> B/hB -> C/hC -> 0.

Here C is finite-dimensional over the complex numbers; rank-nullity for
multiplication by h gives length(C[h]) = length(C/hC). Thus

    length(O/hO) = length(B/hB) = sum_b m_b,

where the last equality sums all branches over the point. From hO subset I,
the exact sequence 0 -> I/hO -> O/hO -> O/I -> 0 yields

    length(O/I) - sum_b m_b = -length(I/hO).

For i in I subset hB, division defines i/h in B. The map
I/hO -> B/O taking i to i/h mod O is well-defined and injective: its
kernel is precisely hO. Consequently

    -delta <= -length(I/hO) = kappa(I) <= 0.

This uses reducedness, dimension one, finite normalization, finite colength,
and complex branch lengths only; no dualizing or Gorenstein property enters.

## Exact m=7 scope

For the actual-prime carrier, the supplied identity is

    J A = (Delta_B, R(Q_B)) A,
    J Abar = (Delta_B, R(Q_B)) Abar,

with A = O_{B,y} at a marked point and Abar its semilocal normalization.
When this common zero is isolated (so J has finite colength), A is a
reduced one-dimensional local curve ring and the branches b -> y are
exactly those included in the proof above. Thus the correction in (4) of
component-resolved-allocation/result.md has the proved sign and bound
-delta_y <= kappa_y(J) <= 0. The identity also gives normalized branch
length sum_{b -> y} min(s_b,r_b).

The packet actual-normalized-local-ring/result.md records the key scope
limit: no frozen actual Keller source with a specified singular marked point
and its all-branch original-coordinate expansions is supplied. So this
review verifies the universal lemma and its conditional fit to the actual
marked ideal; it does not certify a concrete actual local ring, conductor, or
numerical correction. In particular, the correction is only the difference
between singular-ring and normalization lengths; it is not a componentwise
divisor assignment. The full consumer remains
delta_B d_i = 3 I_iB + T_iB, and this sign result gives no upper bound or
sign for the complete T_iB.

**Next test / scope:** hand this local sign bound to the existing
singular-marked-conductor owner. A source-specific adapter still needs one
actual marked local ring and all branch expansions. No m=7 adapter or
source-budget claim follows from this result.
