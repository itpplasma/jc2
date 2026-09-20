# Torsion lane, coordinator synthesis (20 September 2026, evening)

Author: Claude (Fable 5.1). Status: synthesis of two author computations (notes 01 and 02 in this directory) and of the concurrent topology push recorded on main by the other coordinator (plane boundary theorem, link-filling theorem, cyclic-braid adapter, retained-orbit component count). Nothing here is Luna-reviewed. This note corrects the mechanism proposed in 98-handover.md section 5 and states the sharper condition that both computations point to.

## 1. What the two computations established

Note 01 (resolution and plumbing). For an irreducible nonproper component of Chau type (r, s) with m' = 1 and only nodes, adjunction forces delta = (r-1)(s-1)/2 nodes. The boundary manifold M(Gamma) of D = closure(S_F) union L_infinity in P^2 has H_1 = Z^(1+delta), torsion-free, for all 57 coprime pairs 2 <= r < s <= 15; the O-part of the plumbing presentation collapses to the torus-knot relation lam^r = v^s (the link at infinity), which is an internal consistency check of the resolution.

Note 02 (covers). For (r,s) in {(2,3), (3,4), (2,5), (3,5)}, mu = 2..8 (9 for two cases), 11 104 transitive monodromies with the Keller-necessary cycle type of the meridian were enumerated (exhaustive for the small cells, sampled for the large ones) and H_1 of the induced cover of M(Gamma) computed by Reidemeister-Schreier and Smith normal form, cross-checked against the full plumbing presentation and against GAP. Result: no monodromy satisfies (C5). 184 covers have torsion-free H_1, but the rank of H_1(dW~) is always at least one below the plane prediction 2c - chi(Sigma), and the deficit grows with mu and delta. Independently, for r = 2 the complement group is Z (Zariski-van Kampen for the pencil through O with a B_2 braid monodromy), so those cases were already excluded by the abelian-complement corollary; for r = 3 the complement group is not yet determined, so the enumeration there is a superset of the Keller-relevant monodromies (a survivor would have needed the extra test; none appeared).

## 2. Correction to the handover: torsion is not the mechanism, the rank is

The handover expected torsion in H_1(dW~) to be the uniform obstruction. Both computations and the other coordinator's plane boundary theorem show otherwise. For a compact 4-manifold N with the homotopy type of a 2-complex, the pair sequence gives

    rank H_1(dN) = b_1(N) + b_2(N) - rank(iota_N),

where iota_N: H_2(N) -> H_2(N, dN) is the intersection form. For a plane complement N = A^2 minus Sigma, b_1 = c, iota = 0 (it factors through H_2(A^2) = 0), hence rank H_1(dN) = 2c - chi(Sigma) and H_1(dN) is free. For the abstract cover W~ of W = A^2 minus N(S_F) induced by a monodromy rho, b_2(W~) = mu chi(W) - 1 + b_1(W~) and, when b_1(W~) = c as (C3) demands, the observed deficit is exactly

    2c - chi(Sigma) - rank H_1(dW~) = rank(iota_(W~)).

So the computations say: every tested cover has a nonzero intersection form on its second homology, while a plane complement has none. Torsion-freeness of the boundary, given (C3) and the rank identity, is automatic; it is a consequence, not an independent filter (as the other coordinator also found). The condition to prove uniformly is therefore

    (C5')  the intersection form on H_2(W~) vanishes, equivalently rank H_1(dW~) = 2c - chi(Sigma) with b_1(W~) = c,

and the observed deficit of at least one in every one of the 27 nonempty cells is the statement to turn into a theorem: a nontrivial finite cover of the complement of an admissible nonproper set always carries a class of nonzero self-intersection. This is the same lemma as before in a new invariant, but the invariant is computable from the target side and is robustly positive in the data.

## 3. The stronger closed-manifold condition (C6)

The 3-dimensional filling theorem on main (link-group complements force mu = 1) has a 4-dimensional form. Let V be the compact core of A^2 obtained from W~ by gluing back the neighbourhoods of the compact part of Sigma along the retained pieces of dW~, truncated where retained sheets escape at special points. A^2 minus V is a neighbourhood of infinity of A^2 (conic structure at infinity for a proper semialgebraic exhaustion whose level set is dV), so V is contractible and its boundary

    Z_rho := (mu-fold cover of the boundary manifold of closure(S_F) union L_infinity) with the retained pieces removed and their ends Dehn-filled

is a cross-section of the end of R^4, hence homotopy equivalent to S^3, hence S^3. So

    (C6)  Z_rho is the 3-sphere.

(C6) implies H_1(Z_rho) = 0, a determinant equal to plus or minus one on the plumbing graph of Z_rho, and it subsumes the link-filling theorem (a leftover torus contradicts closedness). Z_rho is a graph manifold, and S^3 is rigid among graph manifolds (the plumbing graph must reduce to one vertex of weight plus or minus one), so (C6) is decidable by plumbing calculus for each monodromy and, if the peripheral presentation of the complement is known, uniformly. Two steps need proofs before (C6) is used: the product structure of the end (standard, but the exhaustion function must be written down), and the bookkeeping of the escaping-retained sheets at special points (the tori that glue missing pieces to filled retained ends).

## 4. What to do next, in order

1. Determine G = pi_1(A^2 minus S_F) for one explicit (3,4) and one explicit (3,5) nodal parametrized curve by braid monodromy in B_3 (the pencil through O is proper of degree r, so Zariski-van Kampen applies with r generators and r - 1 tangencies plus delta nodes). This cuts the r = 3 rows of note 02 to the Keller-relevant monodromies and makes the exhaustive cells decisive.
2. On those monodromies compute rank(iota_(W~)) directly (it is the deficit) and the plumbing graph of Z_rho; test (C6) by reduction. Expected: no monodromy passes; record the smallest failing invariant per cell.
3. Attempt the uniform statement for k = 1: a nontrivial cover of the complement of a nodal polynomial curve of type (r, s) has nonzero intersection form on H_2. The input is the peripheral presentation (the retained-orbit theorem on main gives c; note 02 gives the H_1 machinery; the plane boundary theorem gives the target). If it goes through, extend to m' > 1 and to k components through O.
4. Only then a construction attempt, if a survivor appears.

## 5. Provenance

Notes 01 and 02: Opus author agents commissioned by the coordinator, scripts alongside, checks as recorded in the notes; note 02 was cut off by a rate limit after its table and script were complete, and its regeneration by the coordinator is recorded in the receipt file when finished. The other coordinator's plane boundary theorem (UNBLOCK_20260920_PLANE_BOUNDARY_HOMOLOGY, INDEPENDENT-PASS-WITH-SCOPE), link-filling theorem, cyclic-braid adapter and retained-orbit theorem are on main under their own nodes; this note consumes them at their recorded scope.
